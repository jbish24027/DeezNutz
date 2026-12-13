"""2026-10-23: rebuild the body-morph .tri for every SMP-rigged mesh in the stage. The builders cut the skirt into new shapes
(and add hidden colliders), so the source's .tri (BodySlide / HIMBO / OBody morphs, keyed by shape name + point index) no longer
fits. For each staged nif that carries a BODYTRI link: read the SOURCE nif + its .tri, give every point of every staged shape the
morphs of the nearest source point that has them (same-named shape first, then any shape; hidden copies within REACH units),
and write <stage>/meshes/<BODYTRI path>. Points with no source point within REACH (leg colliders made from the body) take the
body's own .tri when the design names one (legs_body / --body).
usage: retri.py <designs ...>     (skirt-builder design files, or vanilla_clothes.py for the coat builder)"""
import os, sys, re, struct, glob
import numpy as np
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\coat-smp\skill\scripts")
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\coat-smp\pynifly-dl\io_scene_nifly")
import smpkit
C = smpkit.init()
from smpkit.core import load
import importlib.util as _u
_sp = _u.spec_from_file_location('tripfile', 'C:/1. AUTHORIA/_tools/coat-smp/pynifly-dl/io_scene_nifly/tri/tripfile.py')
_tm = _u.module_from_spec(_sp); _sp.loader.exec_module(_tm); TripFile = _tm.TripFile
MODS = 'C:/1. AUTHORIA/mods/'
REACH = 4.0


def bodytri(path):
    """the BODYTRI link (the .tri morph file path) of a nif: the header string ending .tri whose uint32 length prefix matches
    (pynifly does not list root extra data)"""
    import re as _re, struct as _st
    b = open(path, 'rb').read()
    if b.find(b'BODYTRI') < 0: return None
    for m in _re.finditer(rb'[^\x00-\x1f]{1,255}?\.tri', b):
        for a in range(m.start(), max(m.start() - 255, 4), -1):
            if _st.unpack('<I', b[a - 4:a])[0] == m.end() - a:
                return b[a:m.end()].decode('latin-1')
    return None


def find_tri(src_nif, rel):
    """the .tri next to the source: the source's own mod first, then any mod (sorted, first hit)"""
    rel = rel.replace('\\', '/')
    beside = os.path.join(os.path.dirname(src_nif), os.path.basename(rel))     # 2026-10-25: a staged source outside mods/ (cnf-convert)
    if os.path.exists(beside): return beside.replace('\\', '/')
    mod = src_nif.replace('\\', '/').split('/mods/', 1)[1].split('/')[0] if '/mods/' in src_nif.replace('\\', '/') else ''
    for root in ([MODS + mod + '/meshes/'] if mod else []) + sorted(glob.glob(MODS + '*/meshes/')):
        p = root + rel
        if os.path.exists(p): return p
        # case-insensitive
        d = os.path.dirname(p)
        if os.path.isdir(d):
            hit = [f for f in os.listdir(d) if f.lower() == os.path.basename(p).lower()]
            if hit: return d + '/' + hit[0]
    return None


def read_tri(p):
    t = TripFile(); t.read(open(p, 'rb')); return t.shapes


def dense(morphs, n):
    out = {}
    for m, lst in morphs.items():
        a = np.zeros((n, 3))
        for i, v in lst:
            if i < n: a[i] = v
        out[m] = a
    return out


def write_tri(path, shapes):
    parts = [b'PIRT', struct.pack('<H', len(shapes))]
    for sname, morphs in shapes:
        keep = [(m, d) for m, d in morphs.items() if np.abs(d).max() > 1e-5]
        e = sname.encode('iso-8859-15'); parts.append(bytes([len(e)]) + e + struct.pack('<H', len(keep)))
        for m, d in keep:
            idx = np.where(np.abs(d).max(1) > 1e-5)[0]
            mult = float(np.abs(d[idx]).max()) / 32767.0
            q = np.round(d[idx] / mult).astype('<i2')
            me = m.encode('iso-8859-15'); parts.append(bytes([len(me)]) + me + struct.pack('<fH', mult, len(idx)))
            rec = np.zeros(len(idx), dtype=np.dtype([('i', '<u2'), ('v', '<i2', 3)])); rec['i'] = idx; rec['v'] = q
            parts.append(rec.tobytes())
    parts.append(struct.pack('<H', 0))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'wb').write(b''.join(parts))


def pool(nif_path, tri_path):
    """[(shape name, positions (n,3), {morph: dense})] for the shapes the .tri names"""
    tri = read_tri(tri_path); _, T = load(nif_path); C.to_world(T)
    return [(t.name, t.pos, dense(tri[t.name], len(t.pos))) for t in T if t.name in tri]


def retri(src1, out1, stage, body=None, log=print):
    rel = bodytri(out1)
    if not rel: log(f'  {os.path.basename(out1)}: no BODYTRI link - skipped'); return False
    tp = find_tri(src1, rel)
    if not tp: log(f'  {os.path.basename(out1)}: source .tri {rel} not found - skipped'); return False
    P = pool(src1, tp)
    if not P: log(f'  {os.path.basename(out1)}: the .tri names no shape of the source - skipped'); return False
    names = sorted({m for _, _, d in P for m in d})
    BP = []
    if body:
        btri = find_tri(body[0], bodytri(body[0]) or '') if bodytri(body[0]) else None
        if btri: BP = pool(body[0], btri)
    _, T = load(out1); C.to_world(T)
    shapes, far = [], 0
    for t in T:
        if len(t.pos) == 0 or t.name == 'VirtualGround': continue
        cand = [p for p in P if p[0] == t.name] + [p for p in P if p[0] != t.name]
        best_d = np.full(len(t.pos), np.inf); best_c = np.full(len(t.pos), -1); best_j = np.zeros(len(t.pos), int)
        srcs = cand + BP
        for ci, (nm, pos, d) in enumerate(srcs):
            j, v = C.knn(pos, t.pos, 1); j, v = j[:, 0], v[:, 0].astype(float)
            v_eff = v - (0.05 if nm == t.name else 0.0)        # the same-named shape wins a tie
            upd = v_eff < best_d
            best_d[upd] = v_eff[upd]; best_c[upd] = ci; best_j[upd] = j[upd]
        M = {m: np.zeros((len(t.pos), 3)) for m in names}
        ok_ = (best_c >= 0) & (best_d <= REACH); far += int((~ok_).sum())
        for ci, (nm, pos, d) in enumerate(srcs):
            sel = np.where(ok_ & (best_c == ci))[0]
            if not len(sel): continue
            for m, arr in d.items():
                if m not in M: M[m] = np.zeros((len(t.pos), 3))
                M[m][sel] = arr[best_j[sel]]
        shapes.append((t.name, M))
    dst = stage.rstrip('/') + '/meshes/' + rel.replace('\\', '/')
    write_tri(dst, shapes)
    log(f'  {os.path.basename(out1)}: {len(shapes)} shapes, {len(names)} morphs from {os.path.relpath(tp, MODS)}; points beyond {REACH}: {far} -> {os.path.relpath(dst, stage)}')
    return True


def jobs_of(path):
    """(src_1, out_1, stage, body) per target of a design file"""
    out = []
    if path.endswith('vanilla_clothes.py'):
        sys.path.insert(0, r"C:\1. AUTHORIA\_tools\coat-smp\skill\scripts\coat")
        import build_coat_rig as W
        W.use_designs(path)
        for d, Dz in W.DESIGNS.items():
            m = Dz.get('m')
            if m: out.append((m['src'].format(1), m['out'].format(1), m['stage'], None))
        return out
    d = smpkit.load_design(path)
    for g, t in d['targets'].items():
        lb = t.get('legs_body')
        out.append((t['src'].format(1), d['stage'].rstrip('/') + '/' + t['out'].format(1), d['stage'], (lb['nif'].format(1),) if lb else None))
    return out


if __name__ == '__main__':
    n = ok = 0
    for f in sys.argv[1:]:
        for src1, out1, stage, body in jobs_of(f):
            n += 1
            if not os.path.exists(out1): print(f'  {out1}: not built - skipped'); continue
            ok += bool(retri(src1, out1, stage, body))
    print(f'{ok} of {n} .tri files written')
