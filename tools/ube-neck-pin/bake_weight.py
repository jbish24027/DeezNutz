"""UBE facegen head WEIGHT BAKE (2026-10-25).
Why: a UBE body's neck ring moves 0.85 units between weight 100 (_1) and weight 0 (_0); the head follows only through the
'SkinnyMorph' morph in meshes/!UBE/Head/femaleHead.tri, which the game never applies to a baked NPC head. A FaceGen head
exported at weight 100 (every GMS face) therefore sits 0.85 x (1 - weight/100) off the body ring once a SkyPatcher/plugin
gives the NPC a lower weight (Authoria - GMS Faces - Body Weights, 22 Oct). Replacers that exported at the NPC's weight
(OriSeranaUBE at 50, UBE Lydia at 79) measure 0.000. This tool bakes SkinnyMorph x (target - already-baked fraction) into
each listed head and recomputes the moved verts' normals and tangents (a position write with stale normals = lit crease).
Usage:  python bake_weight.py <backup-dir> <list.txt> [--dry | --stage <dir> | --apply]
  list.txt lines: <nif path>|<label>|<runtime weight>   (# comments allowed)
  --dry    measure + verify in memory, write nothing
  --stage  write the baked files under <dir>/<path relative to mods> for inspection, mods untouched
  --apply  write live (refuses while MO2 or the game runs); pristine originals + manifest.json go to <backup-dir>
Idempotent: the bake is always computed from the PRISTINE copy (backup if one exists, else the live file, which is then backed
up), so re-running after a weight change gives the right result and never double-bakes. A head already at its weight (|delta|
< 0.02) is left alone; one baked earlier for a different weight is restored to pristine first.
Gates per file (any failure = not written): 22 ring verts land on the body ring at the NPC's weight within 0.01; no triangle
flips, edges within x0.5..x2; stored-vs-geometric normal error on moved verts no worse than before + 2 deg; bitangent
convention check; byte diff vs pristine confined to the moved verts' position float4 and their normal/tangent bytes; file
size + block count unchanged; re-parse returns the intended positions.
Re-run after: facegen regeneration of a UBE woman, any change to GMS body weights.ini, or a UBE update replacing femaleHead.tri."""
import sys, os, struct, shutil, json, hashlib, subprocess, time, tempfile
import numpy as np
sys.path.insert(0, r'C:\1. AUTHORIA\_tools\ube-neck-pin\from-bodypin3')
sys.path.insert(0, r'C:\1. AUTHORIA\_tools\ube-neck-pin\from-neckfix-final')
sys.path.insert(0, 'C:/1. AUTHORIA/_tools/coat-smp/skill/scripts')
from nifparse import Nif, load_mesh
from headtri import parse as tri_parse
import smpkit; smpkit.init()
from smpkit.core import load as _load

MODS = r'C:\1. AUTHORIA\mods'
B0 = MODS + r'\Authoria - Bodyslide Output - UBE\Meshes\!UBE\Body\femalebody_tangent_0.nif'
B1 = MODS + r'\Authoria - Bodyslide Output - UBE\Meshes\!UBE\Body\femalebody_tangent_1.nif'
RACE = MODS + r'\Authoria - Fix - UBE Neck Seam\meshes\!UBE\Head\FemaleHead_tangent.nif'
TRI = MODS + r'\Authoria - Fix - Expression Strength Global\meshes\!UBE\Head\femaleHead.tri'
TRI_BASE = MODS + r'\Ultimate Body Enhancer\meshes\!UBE\Head\femaleHead.tri'
NV = 11498; HEAD = '00UBE_FemaleHead'; MIN_DELTA = 0.02
args = sys.argv[1:]
BK, LST = args[0], args[1]
MODE = 'dry'; STAGE = None
if '--stage' in args: MODE = 'stage'; STAGE = args[args.index('--stage') + 1]
if '--apply' in args: MODE = 'apply'
if '--dry' in args: MODE = 'dry'
if MODE == 'apply':
    tl = subprocess.run(['tasklist'], capture_output=True, text=True).stdout.lower()
    if 'modorganizer.exe' in tl or 'skyrimse.exe' in tl: sys.exit('REFUSED: MO2 or the game is running.')
TMPD = tempfile.mkdtemp(prefix='ube-bake-')          # scratch for re-parse checks; never inside mods/


def sha(b): return hashlib.sha256(b).hexdigest()


def walk_partition(nif, part_ref):
    r = nif.block_reader(part_ref); np_ = r.u32(); dsize = r.u32(); vsize = r.u32(); desc = r.u64()
    vbuf_off = r.o if dsize else None; r.o += dsize; parts = []
    for _ in range(np_):
        p = {}; nv = r.u16(); nt = r.u16(); nb = r.u16(); ns = r.u16(); nwpv = r.u16()
        p['bones'] = [r.u16() for _ in range(nb)]
        p['vertex_map'] = [r.u16() for _ in range(nv)] if r.u8() else list(range(nv))
        if r.u8(): r.o += 4 * nwpv * nv
        slens = [r.u16() for _ in range(ns)]
        if r.u8():
            if ns:
                for l in slens: r.o += 2 * l
            else: r.o += 6 * nt
        if r.u8(): r.o += nwpv * nv
        r.u16(); r.u64(); r.o += 6 * nt; parts.append(p)
    assert r.o - nif.block_offsets[part_ref] == nif.block_sizes[part_ref]
    return {'vbuf_off': vbuf_off, 'vsize': vsize, 'dsize': dsize, 'desc': desc, 'parts': parts}


def desc_offsets(desc):
    f = (desc >> 44) & 0xFFF
    return dict(vsize=(desc & 0xF) * 4, dyn=((desc >> 4) & 0xF) * 4, uv=((desc >> 8) & 0xF) * 4, nrm=((desc >> 16) & 0xF) * 4,
                tan=((desc >> 20) & 0xF) * 4, col=((desc >> 24) & 0xF) * 4, skin=((desc >> 28) & 0xF) * 4, flags=f,
                has_nrm=bool(f & 8), has_tan=bool(f & 16), full=bool(f & 1024))


def u8dec(b): return np.asarray(b, np.float64) / 255.0 * 2.0 - 1.0
def u8enc(v): return np.clip(np.rint((np.asarray(v, np.float64) + 1.0) * 127.5), 0, 255).astype(np.uint8)
def unit(v): return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)


def geo_normals(P, T):
    e = P[T]; fn = np.cross(e[:, 1] - e[:, 0], e[:, 2] - e[:, 0]); N = np.zeros_like(P)
    for k in range(3): np.add.at(N, T[:, k], fn)
    return unit(N)


def rotate_to(v, a, b):
    """rotate vectors v by the rotation that takes unit a -> unit b (per row, Rodrigues)"""
    axis = np.cross(a, b); s = np.linalg.norm(axis, axis=1); c = np.clip((a * b).sum(1), -1, 1)
    out = v.copy(); m = s > 1e-9; k = axis[m] / s[m][:, None]; vv = v[m]; cc = c[m][:, None]; ss = s[m][:, None]
    out[m] = vv * cc + np.cross(k, vv) * ss + k * (k * vv).sum(1, keepdims=True) * (1 - cc)
    return out


def angle_deg(a, b): return np.degrees(np.arccos(np.clip((unit(a) * unit(b)).sum(1), -1, 1)))


def head_block(nif, name=HEAD):
    for i in range(nif.num_blocks):
        if nif.btype(i) == 'BSDynamicTriShape':
            s = nif.parse_shape(i)
            if s['num_vertices'] == NV and (name is None or s['name'] == name): return i, s
    return None, None


def gates_geom(P0, P1, tris):
    mv = np.linalg.norm(P1 - P0, axis=1) > 1e-7; tm = mv[tris].any(1)
    def edges(P):
        e = P[tris]
        return np.stack([np.linalg.norm(e[:, 1] - e[:, 0], axis=1), np.linalg.norm(e[:, 2] - e[:, 1], axis=1), np.linalg.norm(e[:, 0] - e[:, 2], axis=1)], 1)
    ea, eb = edges(P0)[tm], edges(P1)[tm]; ok = ea > 1e-6; r = eb[ok] / ea[ok]
    def nrm(P):
        e = P[tris]; return unit(np.cross(e[:, 1] - e[:, 0], e[:, 2] - e[:, 0]))
    flip = int((((nrm(P0) * nrm(P1)).sum(1) < 0) & tm).sum())
    return int(mv.sum()), float(np.linalg.norm(P1 - P0, axis=1).max()), (float(r.min()) if len(r) else 1.0), (float(r.max()) if len(r) else 1.0), flip


# --- references: body rings (_0/_1 + stored normals), race-head ring indices, SkinnyMorph deltas
def body_ring(path):
    nif = Nif(path); _, shapes = load_mesh(path); sh = next(s for s in shapes if s['name'] == 'BaseShape'); P = np.array(sh['positions'], np.float64)
    bi = next(i for i in range(nif.num_blocks) if nif.btype(i) == 'BSTriShape' and nif.parse_shape(i)['name'] == 'BaseShape')
    si = nif.parse_skin_instance(nif.parse_shape(bi)['skin_ref']); pl = walk_partition(nif, si['partition_ref']); d = desc_offsets(pl['desc'])
    raw = np.frombuffer(nif.data, np.uint8, count=len(P) * pl['vsize'], offset=pl['vbuf_off']).reshape(len(P), pl['vsize'])
    return P, u8dec(raw[:, d['nrm']:d['nrm'] + 3])


P0, N0 = body_ring(B0); P1, N1 = body_ring(B1)
ring = np.where(P1[:, 2] >= 113.5)[0]; R0, R1 = P0[ring], P1[ring]
race = Nif(RACE); _, rs = head_block(race, None); HR = np.array(rs['positions'], np.float64)
dd = np.linalg.norm(HR[:, None] - R1[None], axis=2); ON = np.where(dd.min(1) < 0.05)[0]; J = dd.argmin(1)[ON]
RD = R0[J] - R1[J]                                            # ring displacement _1 -> _0 at the head's ring verts


def skinny(path):
    d, nv, verts, recs = tri_parse(path); assert nv == NV
    off, name, so, do = next(r for r in recs if r[1] == 'SkinnyMorph'); s = struct.unpack_from('<f', d, so)[0]
    return np.array([struct.unpack_from('<3h', d, do + i * 6) for i in range(nv)], np.float64) * s


D = skinny(TRI); Db = skinny(TRI_BASE)
print('refs: body ring %d verts, _0-_1 %.3f..%.3f | head ring verts %d | SkinnyMorph: %d verts move, max %.3f, Global vs base UBE tri max diff %.4f'
      % (len(ring), np.linalg.norm(RD, axis=1).min(), np.linalg.norm(RD, axis=1).max(), len(ON), int((np.linalg.norm(D, axis=1) > 0.01).sum()), np.linalg.norm(D, axis=1).max(), np.abs(D - Db).max()))
print('refs: race head + full SkinnyMorph vs _0 ring: max %.4f (must be ~0)' % np.linalg.norm((HR + D)[ON] - R0[J], axis=1).max())

manifest_path = os.path.join(BK, 'manifest.json'); manifest = json.load(open(manifest_path)) if os.path.exists(manifest_path) else {}
rows = []; written = 0; held = 0; skipped = 0
for line in [l.strip() for l in open(LST, encoding='utf-8') if l.strip() and not l.startswith('#')]:
    path, label, w = line.split('|')[0], line.split('|')[1], int(line.split('|')[2])
    rel = os.path.relpath(path, MODS); live = open(path, 'rb').read(); live_sha = sha(live); m = manifest.get(rel)
    bkp = os.path.join(BK, rel); note = 'first run'; pristine = live
    if m and live_sha == m.get('baked_sha') and os.path.exists(bkp): pristine = open(bkp, 'rb').read(); note = 'from pristine backup'
    elif m and live_sha == m.get('pristine_sha'): note = 'live = pristine'
    elif m and os.path.exists(bkp): note = 'LIVE CHANGED UPSTREAM -> new pristine'
    if pristine is live: nif = Nif(path)
    else:
        tp = os.path.join(TMPD, 'pristine.nif'); open(tp, 'wb').write(pristine); nif = Nif(tp)
    bi, s = head_block(nif)
    if bi is None: print('%-40s SKIP: no %s shape with %d verts' % (label, HEAD, NV)); skipped += 1; continue
    P = np.array(s['positions'], np.float64)
    si = nif.parse_skin_instance(s['skin_ref']); pl = walk_partition(nif, si['partition_ref']); dsc = desc_offsets(pl['desc'])
    assert pl['vsize'] == 24 and dsc['nrm'] == 4 and dsc['tan'] == 8 and dsc['skin'] == 12 and dsc['has_nrm'] and dsc['has_tan'], (label, dsc)
    vb = pl['vbuf_off']; VS = pl['vsize']
    raw = np.frombuffer(pristine, np.uint8, count=NV * VS, offset=vb).reshape(NV, VS)
    Ns = u8dec(raw[:, 4:7]); Ts = u8dec(raw[:, 8:11]); Bs = np.stack([np.zeros(NV), u8dec(raw[:, 7]), u8dec(raw[:, 11])], 1)
    end = nif.block_offsets[bi] + nif.block_sizes[bi]; dyn = end - NV * 16
    dynf = np.frombuffer(pristine, '<f4', count=NV * 4, offset=dyn).reshape(NV, 4).astype(np.float64); Bs[:, 0] = dynf[:, 3]
    assert np.allclose(dynf[:, :3], P, atol=1e-5)
    _, TT = _load(path); tris = np.array(next(t for t in TT if len(t.pos) == NV).tris)
    # already-baked fraction along the ring displacement, target, delta
    off1 = P[ON] - R1[J]; f0 = float((off1 * RD).sum() / (RD * RD).sum()); resid = float(np.linalg.norm(off1 - f0 * RD, axis=1).max())
    t = 1.0 - w / 100.0; a = t - f0
    if abs(a) < MIN_DELTA:
        act = 'already at weight' if live_sha == sha(pristine) else 'RESTORE pristine (baked for an old weight)'
        rows.append((label, w, f0, a, resid, 0.0, 0, 0.0, 0.0, act + ' [' + note + ']'))
        if act.startswith('RESTORE') and MODE == 'apply':
            open(path, 'wb').write(pristine); manifest[rel].update(baked_sha=sha(pristine), factor=0.0, weight=w); written += 1
        continue
    newP = P + a * D
    ring_after = float(np.linalg.norm(newP[ON] - (R0[J] * t + R1[J] * (1 - t)), axis=1).max())
    Gold = geo_normals(P, tris); Gnew = geo_normals(newP, tris)
    moved = np.where((np.linalg.norm(newP - P, axis=1) > 1e-7) | (angle_deg(Gold, Gnew) > 0.02))[0]
    pre_err = angle_deg(Ns[moved], Gold[moved]); conv = float(np.median(np.abs((np.cross(Ns, Ts) * Bs).sum(1))))
    handed = np.sign((np.cross(Ns, Ts) * Bs).sum(1)); handed[handed == 0] = 1.0
    Nn = Ns.copy(); Tn = Ts.copy(); Bn = Bs.copy()
    Nn[moved] = unit(rotate_to(Ns[moved], Gold[moved], Gnew[moved]))
    Tr = rotate_to(Ts[moved], Gold[moved], Gnew[moved]); Tn[moved] = unit(Tr - Nn[moved] * (Tr * Nn[moved]).sum(1, keepdims=True))
    Bn[moved] = np.cross(Nn[moved], Tn[moved]) * handed[moved][:, None]
    post_err = angle_deg(Nn[moved], Gnew[moved])
    nmv, mmax, rmin, rmax, flip = gates_geom(P, newP, tris)
    body_n = unit(N0[ring[J]] * t + N1[ring[J]] * (1 - t)); ring_nang = float(angle_deg(Nn[ON], body_n).max())
    ok = ring_after < 0.01 and flip == 0 and 0.5 <= rmin and rmax <= 2.0 and post_err.max() <= pre_err.max() + 2.0 and conv > 0.9
    # build bytes
    out = bytearray(pristine)
    for v in moved:
        o = vb + int(v) * VS; nb = u8enc(Nn[v]); tb = u8enc(Tn[v]); by = u8enc(Bn[v, 1:3])
        out[o + 4:o + 7] = nb.tobytes(); out[o + 7] = int(by[0]); out[o + 8:o + 11] = tb.tobytes(); out[o + 11] = int(by[1])
        struct.pack_into('<4f', out, dyn + 16 * int(v), float(newP[v, 0]), float(newP[v, 1]), float(newP[v, 2]), float(Bn[v, 0]))
    # byte-diff gate: every changed byte inside an allowed range
    diff = np.nonzero(np.frombuffer(bytes(out), np.uint8) != np.frombuffer(pristine, np.uint8))[0]
    allowed = np.zeros(len(out), bool)
    for v in moved:
        allowed[vb + int(v) * VS + 4: vb + int(v) * VS + 12] = True; allowed[dyn + 16 * int(v): dyn + 16 * int(v) + 16] = True
    stray = int((~allowed[diff]).sum())
    # re-parse gate (scratch dir, never inside mods/)
    tmp = os.path.join(TMPD, 'reparse.nif'); open(tmp, 'wb').write(bytes(out)); n2 = Nif(tmp); b2, s2 = head_block(n2); P2 = np.array(s2['positions'], np.float64)
    reparse = b2 == bi and n2.num_blocks == nif.num_blocks and len(out) == len(pristine) and np.allclose(P2, newP, atol=1e-5)
    ok = ok and stray == 0 and reparse
    uptodate = bytes(out) == live                               # live already holds exactly this result (idempotent re-run)
    rows.append((label, w, f0, a, resid, ring_after, len(moved), float(pre_err.max()), float(post_err.max()),
                 ('UP TO DATE' if uptodate else 'BAKE' if ok else 'HELD') + ' [%s] edges x%.2f..x%.2f flips %d conv %.2f ringN %.1fdeg stray %d reparse %s' % (note, rmin, rmax, flip, conv, ring_nang, stray, reparse)))
    if not ok: held += 1; continue
    if uptodate: continue
    if MODE == 'stage':
        dst = os.path.join(STAGE, rel); os.makedirs(os.path.dirname(dst), exist_ok=True); open(dst, 'wb').write(bytes(out)); written += 1
    elif MODE == 'apply':
        os.makedirs(os.path.dirname(bkp), exist_ok=True)
        if m and os.path.exists(bkp) and note.startswith('LIVE CHANGED'): shutil.move(bkp, bkp + '.pre-%s' % time.strftime('%Y%m%d-%H%M%S'))
        if not os.path.exists(bkp): open(bkp, 'wb').write(pristine)
        open(path, 'wb').write(bytes(out)); written += 1
        manifest[rel] = dict(pristine_sha=sha(pristine), baked_sha=sha(bytes(out)), weight=w, factor=round(a, 4), time=time.strftime('%Y-%m-%d %H:%M'), label=label)
if MODE == 'apply': os.makedirs(BK, exist_ok=True); json.dump(manifest, open(manifest_path, 'w'), indent=1)
shutil.rmtree(TMPD, ignore_errors=True)
print('\n%-40s %4s %6s %6s %6s %7s %6s %7s %7s  %s' % ('head', 'w', 'baked', 'delta', 'resid', 'ringAf', 'moved', 'nErrB', 'nErrA', 'verdict'))
for r in rows: print('%-40s %4d %6.2f %+6.2f %6.3f %7.3f %6d %7.2f %7.2f  %s' % r)
print('\nmode %s | heads %d | written %d | held %d | skipped %d' % (MODE, len(rows), written, held, skipped))
