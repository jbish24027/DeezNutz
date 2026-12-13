"""UBE head-to-body GLUE (2026-10-24, user: "where the head/neck meets the body needs to be glued together").
Measured: the naked UBE body's top ring (32 verts, Z 113.6-114.5) and the race head's neck skirt sit 0.20 apart on average
(0.66 max), and the baked NPC facegen heads add another 0.3-0.95 in the column above (chargen sliders leaked into the neck).
Every outfit body copy already matches the naked body ring (0.04). So the BODY ring is the master:
  1. every head vert within RING_R of the body's top-edge polyline is projected ONTO that polyline (exact contact), with a
     smooth falloff for verts RING_R..RING_R+BLEND away so the skirt bends, not steps;
  2. (facegen heads only) the neck column above (Z 114.5 -> 118, within 3.5 of the body -> 5.5 jaw gate) is pulled to the
     glued race head's positions, so every NPC neck has the player's neck shape.
Positions of a BSDynamicTriShape live in the float4 tail of its block; nothing else in the file is touched; every write is
re-read and byte-counted. Usage: head_glue.py <backup-dir> <list file> [--dry]  (race head first in the list; non-UBE skipped)"""
import sys, os, struct, shutil
import numpy as np
sys.path.insert(0, r'C:\1. AUTHORIA\_tools\ube-neck-pin\from-bodypin3')
sys.path.insert(0, 'C:/1. AUTHORIA/_tools/coat-smp/skill/scripts')
from nifparse import Nif
import smpkit; smpkit.init()
from smpkit.core import load as _load
RACE = r'C:\1. AUTHORIA\mods\Authoria - Fix - UBE Neck Seam\meshes\!UBE\Head\FemaleHead_tangent.nif'
BODY = r'C:\1. AUTHORIA\mods\Authoria - Bodyslide Output - UBE\Meshes\!UBE\Body\femalebody_tangent_1.nif'
NV = 11498; RING_R = 1.0; BLEND = 2.0
BK, LST = sys.argv[1], sys.argv[2]; DRY = '--dry' in sys.argv


def head_shape(nif):
    for i in range(nif.num_blocks):
        if nif.btype(i) == 'BSDynamicTriShape':
            s = nif.parse_shape(i)
            if s['num_vertices'] == NV: return i, s
    return None, None


def smooth(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)


_, T = _load(BODY); body = next(t for t in T if t.name == 'BaseShape'); BP = np.array(body.pos, np.float64)
ring = BP[BP[:, 2] >= 113.5]; cx, cy = ring[:, 0].mean(), ring[:, 1].mean()
order = np.argsort(np.arctan2(ring[:, 1] - cy, ring[:, 0] - cx)); poly = ring[order]            # closed polyline round the neck
A = poly; Bp = np.roll(poly, -1, axis=0)


def project(P):
    """nearest point on the ring polyline for each row of P, and its distance"""
    AB = Bp - A; L2 = (AB * AB).sum(1) + 1e-12
    t = ((P[:, None, :] - A[None]) * AB[None]).sum(2) / L2[None]; t = np.clip(t, 0, 1)
    Q = A[None] + t[:, :, None] * AB[None]; d = np.linalg.norm(P[:, None, :] - Q, axis=2)
    k = d.argmin(1); return Q[np.arange(len(P)), k], d[np.arange(len(P)), k]


def glue_ring(P):
    """step 1: the seam band (|z - ring z| <= 0.6) is projected onto the ring polyline in 3D; the skirt just below keeps its
    own z and takes the polyline's XY (a vertical wall under the ring, inside the shoulders); falloff by XY distance"""
    z = P[:, 2]; cand = np.where((z >= 111.0) & (z <= 115.5))[0]
    Q, d = project(P[cand])
    dxy = np.linalg.norm((P[cand] - Q)[:, :2], axis=1)
    s = 1.0 - smooth((dxy - RING_R) / BLEND)
    band = np.abs(P[cand, 2] - Q[:, 2]) <= 0.6
    tgt = P[cand].copy(); tgt[:, :2] = Q[:, :2]; tgt[band, 2] = Q[band, 2]
    new = P.copy(); new[cand] = P[cand] + (tgt - P[cand]) * s[:, None]
    return new, cand[(s > 0.999) & band], d


rn = Nif(RACE); _, rs = head_shape(rn); RP0 = np.array(rs['positions'], np.float64)
RP, _, d0 = glue_ring(RP0)                                                   # the glued race head = column reference
z = RP[:, 2]; cand = np.where(z <= 118.0)[0]
dist = np.sqrt(((RP[cand][:, None, :] - BP[None, :, :]) ** 2).sum(2).min(1))
sz = 1.0 - smooth((z[cand] - 114.5) / 3.5); g = 1.0 - smooth((dist - 3.5) / 2.0); S = sz * g
csel = cand[S > 1e-3]; CS = S[S > 1e-3]
print(f'body ring {len(ring)} verts; race head seam-band verts glued: {len(_)}; column verts {len(csel)}')

files = [l.strip() for l in open(LST, encoding='utf-8') if l.strip()]
rows = []; done = 0
for p in files:
    try: nif = Nif(p)
    except Exception: continue
    bi, s = head_shape(nif)
    if bi is None: continue
    P = np.array(s['positions'], np.float64); is_race = os.path.normcase(p) == os.path.normcase(RACE)
    newP, rsel, dring = glue_ring(P)
    if not is_race: newP[csel] = newP[csel] + (RP[csel] - newP[csel]) * CS[:, None]
    _, dA = project(P[rsel]); _, dB = project(newP[rsel]); fullc = CS > 0.999; col = np.linalg.norm(newP[csel][fullc] - RP[csel][fullc], axis=1) if not is_race else np.zeros(1)
    rows.append((p, dA.max(), dA.mean(), dB.max(), np.linalg.norm(P[csel][fullc] - RP[csel][fullc], axis=1).max() if not is_race else 0.0, col.max()))
    if DRY: continue
    end = nif.block_offsets[bi] + nif.block_sizes[bi]; dyn = end - NV * 16
    changed = np.where(np.linalg.norm(newP - P, axis=1) > 1e-7)[0]
    data = bytearray(nif.data)
    for v in changed:
        off = dyn + 16 * int(v); w = struct.unpack_from('<f', data, off + 12)[0]
        struct.pack_into('<4f', data, off, float(newP[v, 0]), float(newP[v, 1]), float(newP[v, 2]), w)
    tmp = p + '.glue.tmp'; open(tmp, 'wb').write(bytes(data))
    chk = Nif(tmp); _, s2 = head_shape(chk); P2 = np.array(s2['positions'], np.float64)
    keep = np.setdiff1d(np.arange(NV), changed)
    ok = np.allclose(P2[changed], newP[changed], atol=1e-5) and np.array_equal(P2[keep], P[keep]) and len(data) == len(nif.data) \
        and sum(1 for a, b in zip(data, nif.data) if a != b) <= 12 * len(changed)
    if not ok: os.remove(tmp); print('  FAIL-CHECK', p); continue
    rel = os.path.relpath(p, r'C:\1. AUTHORIA\mods'); dst = os.path.join(BK, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not os.path.exists(dst): shutil.copy2(p, dst)
    os.replace(tmp, p); done += 1
rows.sort(key=lambda r: -r[1])
for p, a, am, b, c, cb in rows[:10]: print(f'  {os.path.relpath(p, r"C:\1. AUTHORIA\mods")[:88]:88s} seam band->ring max {a:.2f} mean {am:.2f} -> {b:.2f} | neck column vs race {c:.2f} -> {cb:.2f}')
print(f'\n{"DRY " if DRY else ""}UBE heads {len(rows)} | written {done}')
