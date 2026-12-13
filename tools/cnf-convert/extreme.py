"""Skin seen through the cloth with big body sliders applied from the mesh's own .tri (both shapes morphed together).
usage: python -I extreme.py <nif> <tri> <skin shape> <cloth shape> <Slider=value> [...]"""
import sys, os, struct
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\coat-smp\skill\scripts")
import visible as V
from smpkit import core as C


def read_tri(p):
    b = open(p, 'rb').read(); o = 4; ns = struct.unpack('<H', b[o:o + 2])[0]; o += 2; out = {}
    for _ in range(ns):
        L = b[o]; sn = b[o + 1:o + 1 + L].decode(); o += 1 + L; nm = struct.unpack('<H', b[o:o + 2])[0]; o += 2; d = {}
        for _ in range(nm):
            L = b[o]; mn = b[o + 1:o + 1 + L].decode(); o += 1 + L; mult, c = struct.unpack('<fH', b[o:o + 6]); o += 6
            r = np.frombuffer(b[o:o + 8 * c], dtype=np.dtype([('i', '<u2'), ('v', '<i2', 3)])); o += 8 * c
            d[mn] = (r['i'].astype(int), r['v'] * mult)
        out[sn] = d
    return out


if __name__ == '__main__':
    nif, tri, skin, cloth = sys.argv[1:5]
    test = {k: float(v) for k, v in (a.split('=') for a in sys.argv[5:])}
    T = read_tri(tri); n, sh = C.load(nif); S = {s.name: s for s in sh}; C.to_world(sh)
    P = {}
    for nm in (skin, cloth):
        p = S[nm].pos.copy()
        for m, v in test.items():
            if m in T.get(nm, {}): i, d = T[nm][m]; p[i] += v * d
        P[nm] = p
    missing = [m for m in test if m not in T.get(skin, {})]
    sel = (P[skin][:, 2] > 12) & (P[skin][:, 2] < 100)
    vis = V.visible_mask(P[skin], P[cloth], np.asarray(S[cloth].tris), sel)
    print('%s %s: skin seen through %d (heights %s)%s' % (os.path.basename(nif), test, vis.sum(),
          np.histogram(P[skin][vis, 2], bins=[0, 40, 50, 60, 70, 80, 100])[0].tolist(), ' | not sliders here: %s' % missing if missing else ''))
