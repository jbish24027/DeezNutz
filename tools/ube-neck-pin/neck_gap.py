"""Geometry neck gap: for each UBE facegen head, distance from every body neck-ring vert to the nearest head vert."""
import sys, os, glob
import numpy as np
sys.path.insert(0, r'C:/Users/User/AppData/Local/Temp/claude/C--1--AUTHORIA/b9a87f9f-844d-48e6-97f9-91a42cb52bda/scratchpad/tools')
argv = sys.argv; sys.argv = ['x']; import ring_weights as rw; sys.argv = argv
B = r'C:/1. AUTHORIA/mods/Authoria - Bodyslide Output - UBE/Meshes/!UBE/Body/femalebody_tangent_1.nif'
bp, bw = rw.head_weights(B, 'BaseShape'); RP = bp[np.where(bp[:, 2] >= 113.5)[0]]
def gap(path, shape='00UBE_FemaleHead'):
    hp, hw = rw.head_weights(path, shape); return np.linalg.norm(hp[None] - RP[:, None], axis=2).min(axis=1)
H = r'C:/1. AUTHORIA/mods/Authoria - Fix - UBE Neck Seam/meshes/!UBE/Head/FemaleHead_tangent.nif'
try:
    import nifparse; _, hs = nifparse.load_mesh(H); hn = next(s['name'] for s in hs if s.get('positions') is not None and len(s['positions']) == 11498)
    print('race head (%s) max gap %.3f' % (hn, gap(H, hn).max()))
except BaseException as e: print('race head check skipped', e)
res = []
for f in [l.strip() for l in open(sys.argv[1], encoding='utf-8') if l.strip()]:
    try: g = gap(f)
    except BaseException: continue
    res.append((g.max(), int((g > 0.05).sum()), f))
res.sort(reverse=True)
print(len(res), 'UBE heads')
for r in res: print('%.3f  %2d  %s' % r)
