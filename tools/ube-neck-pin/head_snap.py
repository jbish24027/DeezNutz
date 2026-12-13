"""UBE NPC neck snap (2026-10-24). Baked FaceGen heads carry the NPC's chargen sliders leaked into the neck skirt: the ring
(Z <= 112.5) matches the race head, but the column just above it sits 0.4-0.95 units off (Saadia, Mjoll) - a step right over
the seam that the player's race head (skirt frozen by Authoria - Fix - UBE Neck Seam) never shows. This snaps the neck column
of every UBE facegen head to the race head's positions: full at Z <= 114.5, smoothstep out by Z 118, and only within the
neck column (nearest body vert within 3.5 units -> 1, 5.5 -> 0, the free_jaw gate), so jaw/chin keep the NPC's face.
Positions of a BSDynamicTriShape live in its float4 block tail (nifparse dyn data); nothing else is touched.
Usage: head_snap.py <backup-dir> <list file> [--dry]   (list = facegen nif paths; non-UBE heads are skipped)"""
import sys, os, struct, shutil
import numpy as np
sys.path.insert(0, r'C:\1. AUTHORIA\_tools\ube-neck-pin\from-bodypin3')
from nifparse import Nif
RACE = r'C:\1. AUTHORIA\mods\Authoria - Fix - UBE Neck Seam\meshes\!UBE\Head\FemaleHead_tangent.nif'
BODY = r'C:\1. AUTHORIA\mods\Authoria - Bodyslide Output - UBE\Meshes\!UBE\Body\femalebody_tangent_1.nif'
NV = 11498
BK, LST = sys.argv[1], sys.argv[2]; DRY = '--dry' in sys.argv


def head_shape(nif):
    for i in range(nif.num_blocks):
        if nif.btype(i) == 'BSDynamicTriShape':
            s = nif.parse_shape(i)
            if s['num_vertices'] == NV: return i, s
    return None, None


def smooth(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)


rn = Nif(RACE); _, rs = head_shape(rn); RP = np.array(rs['positions'], np.float64)
sys.path.insert(0, 'C:/1. AUTHORIA/_tools/coat-smp/skill/scripts')
import smpkit; smpkit.init()
from smpkit.core import load as _load
_, _T = _load(BODY); BP = np.array(next(t for t in _T if t.name == 'BaseShape').pos, np.float64)   # skinned body: positions via pynifly
z = RP[:, 2]
cand = np.where(z <= 118.0)[0]
d2 = ((RP[cand][:, None, :] - BP[None, :, :]) ** 2).sum(2).min(1); dist = np.sqrt(d2)
sz = 1.0 - smooth((z[cand] - 114.5) / 3.5)          # 1 at <=114.5 -> 0 at 118
g = 1.0 - smooth((dist - 3.5) / 2.0)                 # 1 within 3.5 of the body -> 0 at 5.5
S = sz * g                                           # snap strength per candidate vert
sel = cand[S > 1e-3]; SS = S[S > 1e-3]
print(f'race head: {len(sel)} neck-column verts get snapped (full {int((SS > 0.999).sum())})')

files = [l.strip() for l in open(LST, encoding='utf-8') if l.strip()]
done = skipped = 0; rows = []
for p in files:
    try: nif = Nif(p)
    except Exception as e: skipped += 1; continue
    bi, s = head_shape(nif)
    if bi is None: continue
    P = np.array(s['positions'], np.float64)
    end = nif.block_offsets[bi] + nif.block_sizes[bi]; dyn = end - NV * 16
    full = SS > 0.999
    before = np.linalg.norm(P[sel][full] - RP[sel][full], axis=1)
    newP = P.copy(); newP[sel] = P[sel] + (RP[sel] - P[sel]) * SS[:, None]
    after = np.linalg.norm(newP[sel][full] - RP[sel][full], axis=1)
    rows.append((p, before.max(), before.mean(), after.max()))
    if DRY or before.max() < 0.02: continue
    data = bytearray(nif.data)
    for v in sel:
        off = dyn + 16 * int(v); w = struct.unpack_from('<f', data, off + 12)[0]
        struct.pack_into('<4f', data, off, float(newP[v, 0]), float(newP[v, 1]), float(newP[v, 2]), w)
    tmp = p + '.snap.tmp'; open(tmp, 'wb').write(bytes(data))
    chk = Nif(tmp); bi2, s2 = head_shape(chk); P2 = np.array(s2['positions'], np.float64)
    ok = np.allclose(P2[sel], newP[sel], atol=1e-5) and np.array_equal(P2[np.setdiff1d(np.arange(NV), sel)], P[np.setdiff1d(np.arange(NV), sel)]) \
        and len(data) == len(nif.data) and sum(1 for a, b in zip(data, nif.data) if a != b) <= 12 * len(sel)
    if not ok: os.remove(tmp); print('  FAIL-CHECK', p); continue
    rel = os.path.relpath(p, r'C:\1. AUTHORIA\mods'); dst = os.path.join(BK, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not os.path.exists(dst): shutil.copy2(p, dst)
    os.replace(tmp, p); done += 1
rows.sort(key=lambda r: -r[1])
for p, bmax, bmean, amax in rows[:12]: print(f'  {os.path.relpath(p, r"C:\1. AUTHORIA\mods")[:95]:95s} off max {bmax:.2f} mean {bmean:.2f} -> {amax:.2f}')
print(f'\n{"DRY " if DRY else ""}UBE heads {len(rows)} | needing snap (>0.02) {sum(1 for r in rows if r[1] >= 0.02)} | written {done} | unreadable {skipped}')
