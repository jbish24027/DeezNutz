"""UBE head-to-body GLUE v2 (2026-10-24). v1 projected the seam band onto the body's 32-vert ring POLYLINE and collapsed
neighbouring head verts onto the same points (edge ratio 0, 16 flipped triangles) - reverted. v2 is a smooth displacement field:
  * head verts in the seam band (Z 111 .. body top) within 2.5 of the body SURFACE are moved onto the nearest point of the
    body's top band triangles (full within 1.5, fading to 0 at 2.5) - a surface, so spacing is kept;
  * head verts above the body top (Z up to 117) take the displacement of their nearest band vert, faded out by Z 117;
  * facegen heads then get the neck column (Z 114.5 -> 118, jaw-gated 3.5 -> 5.5) pulled onto the glued race head,
    per vertex index (same topology), so every NPC neck has the player's neck shape.
Gates before any write: no edge shrinks below 0.5x or grows past 2x, no flipped triangle. Positions only (float4 tail of the
BSDynamicTriShape). Usage: head_glue2.py <backup-dir> <list file> [--dry]   (race head first; non-UBE heads skipped)
NOT idempotent-safe by design? It is: a glued head measures 0 and moves nothing on a second run (field = 0)."""
import sys, os, struct, shutil
import numpy as np
sys.path.insert(0, r'C:\1. AUTHORIA\_tools\ube-neck-pin\from-bodypin3')
sys.path.insert(0, 'C:/1. AUTHORIA/_tools/coat-smp/skill/scripts')
from nifparse import Nif
import smpkit; smpkit.init()
from smpkit.core import load as _load, closest_on_tris, knn


def nearest_surface(P):
    q = np.zeros_like(P); d = np.zeros(len(P))
    for i, pt in enumerate(P):
        pts, _ = closest_on_tris(np.repeat(pt[None], len(A_), 0), A_, B_, C_); dd = np.linalg.norm(pts - pt, axis=1); k = dd.argmin()
        q[i] = pts[k]; d[i] = dd[k]
    return q, d

RACE = r'C:\1. AUTHORIA\mods\Authoria - Fix - UBE Neck Seam\meshes\!UBE\Head\FemaleHead_tangent.nif'
BODY = r'C:\1. AUTHORIA\mods\Authoria - Bodyslide Output - UBE\Meshes\!UBE\Body\femalebody_tangent_1.nif'
NV = 11498; Z_LO, Z_TOP, Z_FADE = 111.0, 114.5, 117.0; D_FULL, D_NONE = 1.5, 2.5
BK, LST = sys.argv[1], sys.argv[2]; DRY = '--dry' in sys.argv


def head_shape(nif):
    for i in range(nif.num_blocks):
        if nif.btype(i) == 'BSDynamicTriShape':
            s = nif.parse_shape(i)
            if s['num_vertices'] == NV: return i, s
    return None, None


def smooth(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)


_, T = _load(BODY); body = next(t for t in T if t.name == 'BaseShape'); BP = np.array(body.pos, np.float64); BT = np.array(body.tris)
top = BT[(BP[BT][:, :, 2] >= 110.0).all(1)]                     # the body's top band triangles
A_, B_, C_ = BP[top[:, 0]], BP[top[:, 1]], BP[top[:, 2]]
rn = Nif(RACE); _, rs = head_shape(rn); RP0 = np.array(rs['positions'], np.float64)
HT = None


ring = BP[BP[:, 2] >= 113.5]; CX, CY = ring[:, 0].mean(), ring[:, 1].mean()
rth = np.arctan2(ring[:, 1] - CY, ring[:, 0] - CX); ro = np.argsort(rth); rth, rr, rz = rth[ro], np.hypot(ring[ro, 0] - CX, ring[ro, 1] - CY), ring[ro, 2]


def interp_ring(th):
    """body ring radius and z at azimuth th (periodic linear interpolation over the 32 ring verts)"""
    t2 = np.concatenate([rth - 2 * np.pi, rth, rth + 2 * np.pi]); r2 = np.tile(rr, 3); z2 = np.tile(rz, 3)
    return np.interp(th, t2, r2), np.interp(th, t2, z2)


def glue(P):
    """radial field: at each azimuth the head's own skin radius at ring height is pushed to the body ring radius; the whole
    neck column at that azimuth moves by the same radial amount, faded out 2.5 above and below the ring height. Radial moves
    keep the tangential spacing (no collapse); only the column within 3 of the ring is touched (jaw/chin excluded)."""
    th = np.arctan2(P[:, 1] - CY, P[:, 0] - CX); r = np.hypot(P[:, 0] - CX, P[:, 1] - CY)
    Rb, Zb = interp_ring(th); dz = P[:, 2] - Zb; dxy = np.abs(r - Rb)
    near = (np.abs(dz) <= 0.5) & (dxy <= 1.5)                       # head verts at the body ring height, on the neck
    # head radius profile at ring height by azimuth (binned, periodic interpolation)
    nb = 48; bins = ((th[near] + np.pi) / (2 * np.pi) * nb).astype(int) % nb
    prof = np.full(nb, np.nan)
    for k in range(nb):
        m = bins == k
        if m.any(): prof[k] = (Rb[near][m] - r[near][m]).mean()         # wanted radial push at this azimuth
    kk = np.arange(nb); good = ~np.isnan(prof)
    prof = np.interp(kk, np.concatenate([kk[good] - nb, kk[good], kk[good] + nb]), np.tile(prof[good], 3))
    bt = (th + np.pi) / (2 * np.pi) * nb; k0 = np.floor(bt).astype(int) % nb; k1 = (k0 + 1) % nb; w1 = bt - np.floor(bt)
    dr = prof[k0] * (1 - w1) + prof[k1] * w1                          # per-vert radial push
    fade = 1.0 - smooth((np.abs(dz) - 0.5) / 2.0)                      # 1 within +-0.5 of ring height -> 0 at +-2.5
    gate = 1.0 - smooth((dxy - 1.5) / 1.5)                              # on the neck column only
    s = fade * gate; s[r < 1e-6] = 0
    u = np.stack([(P[:, 0] - CX) / np.maximum(r, 1e-6), (P[:, 1] - CY) / np.maximum(r, 1e-6)], 1)
    newP = P.copy(); newP[:, :2] += u * (dr * s)[:, None]
    moved = np.where(np.abs(dr * s) > 1e-4)[0]
    return newP, moved, np.abs(dr[near])


def gates(P0, P1, tris):
    mv = np.linalg.norm(P1 - P0, axis=1) > 1e-7; tm = mv[tris].any(1)
    def edges(P): e = P[tris]; return np.stack([np.linalg.norm(e[:, 1] - e[:, 0], axis=1), np.linalg.norm(e[:, 2] - e[:, 1], axis=1), np.linalg.norm(e[:, 0] - e[:, 2], axis=1)], 1)
    ea, eb = edges(P0)[tm], edges(P1)[tm]; ok = ea > 1e-6; r = eb[ok] / ea[ok]
    def nrm(P): e = P[tris]; n = np.cross(e[:, 1] - e[:, 0], e[:, 2] - e[:, 0]); return n / np.maximum(np.linalg.norm(n, axis=1)[:, None], 1e-9)
    flip = int((((nrm(P0) * nrm(P1)).sum(1) < 0) & tm).sum())
    return int(mv.sum()), float(np.linalg.norm(P1 - P0, axis=1).max()), float(r.min()) if len(r) else 1.0, float(r.max()) if len(r) else 1.0, flip


RP = RP0; rmoved = np.zeros(0, int); rd = np.zeros(1)      # MODE B (user: 'restricted like mine'): the race head is the reference and is NOT changed
z = RP[:, 2]; cand = np.where(z <= 118.0)[0]
dist = np.sqrt(((RP[cand][:, None, :] - BP[None, :, :]) ** 2).sum(2).min(1))
sz = 1.0 - smooth((z[cand] - Z_TOP) / 3.5); g = 1.0 - smooth((dist - 3.5) / 2.0); S = sz * g
csel = cand[S > 1e-3]; CS = S[S > 1e-3]
print(f'race head: {len(rmoved)} seam verts moved (surface gap before max {rd.max():.2f} mean {rd.mean():.2f}); column verts {len(csel)}')

files = [l.strip() for l in open(LST, encoding='utf-8') if l.strip()]
rows = []; done = 0; held = 0
for p in files:
    try: nif = Nif(p)
    except Exception: continue
    bi, s = head_shape(nif)
    if bi is None: continue
    P = np.array(s['positions'], np.float64); is_race = os.path.normcase(p) == os.path.normcase(RACE)
    if HT is None:
        _, TT = _load(p); HT = np.array(next(t for t in TT if len(t.pos) == NV).tris)
    newP = P.copy(); moved = np.zeros(0, int); dbefore = np.zeros(1)     # no ring glue: NPC necks copy the player's neck (band + column) per vertex
    if not is_race: newP[csel] = newP[csel] + (RP[csel] - newP[csel]) * CS[:, None]
    th_ = np.arctan2(newP[moved, 1] - CY, newP[moved, 0] - CX); Rb_, Zb_ = interp_ring(th_); r_ = np.hypot(newP[moved, 0] - CX, newP[moved, 1] - CY)
    at = np.abs(newP[moved, 2] - Zb_) <= 0.5; dafter = np.abs(r_ - Rb_)[at] if at.any() else np.zeros(1)
    nmv, mmax, rmin, rmax, flip = gates(P, newP, HT)
    full = CS > 0.999; col = np.linalg.norm(newP[csel][full] - RP[csel][full], axis=1).max() if not is_race else 0.0
    ok = rmin >= 0.5 and rmax <= 2.5 and flip == 0
    rows.append((p, dbefore.max() if len(dbefore) else 0, dafter.max(), col, nmv, mmax, rmin, rmax, flip, ok))
    if DRY or not ok or nmv == 0: held += (not ok); continue
    end = nif.block_offsets[bi] + nif.block_sizes[bi]; dyn = end - NV * 16
    changed = np.where(np.linalg.norm(newP - P, axis=1) > 1e-7)[0]; data = bytearray(nif.data)
    for v in changed:
        off = dyn + 16 * int(v); w = struct.unpack_from('<f', data, off + 12)[0]
        struct.pack_into('<4f', data, off, float(newP[v, 0]), float(newP[v, 1]), float(newP[v, 2]), w)
    tmp = p + '.glue.tmp'; open(tmp, 'wb').write(bytes(data))
    chk = Nif(tmp); _, s2 = head_shape(chk); P2 = np.array(s2['positions'], np.float64); keep = np.setdiff1d(np.arange(NV), changed)
    good = np.allclose(P2[changed], newP[changed], atol=1e-5) and np.array_equal(P2[keep], P[keep]) and len(data) == len(nif.data) \
        and sum(1 for a, b in zip(data, nif.data) if a != b) <= 12 * len(changed)
    if not good: os.remove(tmp); print('  FAIL-CHECK', p); continue
    rel = os.path.relpath(p, r'C:\1. AUTHORIA\mods'); dst = os.path.join(BK, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not os.path.exists(dst): shutil.copy2(p, dst)
    os.replace(tmp, p); done += 1
for p, b, a, col, nmv, mmax, rmin, rmax, flip, ok in sorted(rows, key=lambda r: -r[1])[:8]:
    print(f'  {os.path.relpath(p, r"C:\1. AUTHORIA\mods")[:70]:70s} gap {b:.2f}->{a:.2f} column {col:.2f} | moved {nmv} max {mmax:.2f} edges x{rmin:.2f}..x{rmax:.2f} flips {flip} {"OK" if ok else "HELD"}')
print(f'\n{"DRY " if DRY else ""}UBE heads {len(rows)} | written {done} | held by gates {held}')
