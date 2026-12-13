"""Which skin points can actually be SEEN through a garment: a ray from each skin point towards a far camera (front,
back, left, right, and four diagonals, level) that hits no garment triangle = visible. Skin near openings (hands, neck,
hem) is visible by design; anything else visible is a real poke-through.
usage: python -I visible.py <nif> <skin shape> <garment shape> [zmin zmax]"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\coat-smp\skill\scripts")
import bslib as B
from smpkit import core as C


def hits(orig, d, A, Bv, Cv, chunk=256):
    e1, e2 = Bv - A, Cv - A
    hit = np.zeros(len(orig), bool)
    for a in range(0, len(orig), chunk):
        o = orig[a:a + chunk][:, None, :]
        p = np.cross(d[None, None, :], e2[None]); det = np.einsum('ntk,ntk->nt', np.broadcast_to(e1[None], p.shape), p)
        ok = np.abs(det) > 1e-9; inv = np.where(ok, 1.0 / np.where(ok, det, 1), 0)
        t0 = o - A[None]; u = np.einsum('ntk,ntk->nt', t0, p) * inv
        q = np.cross(t0, e1[None]); v = np.einsum('k,ntk->nt', d, q) * inv
        t = np.einsum('ntk,ntk->nt', np.broadcast_to(e2[None], q.shape), q) * inv
        hit[a:a + chunk] = (ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (t > 1e-4)).any(1)
    return hit


def visible_mask(bp, gp, gt, sel):
    A, Bv, Cv = gp[gt[:, 0]], gp[gt[:, 1]], gp[gt[:, 2]]
    vis = np.zeros(len(bp), bool); idx = np.where(sel)[0]
    for ang in np.radians(np.arange(0, 360, 45)):
        d = np.array([np.sin(ang), -np.cos(ang), 0.0])
        vis[idx] |= ~hits(bp[idx] + d * 0.01, d, A, Bv, Cv)
    return vis


if __name__ == '__main__':
    f, sk, gn = sys.argv[1:4]
    zmin, zmax = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (-1e9, 1e9)
    n, sh = C.load(f); S = {s.name: s for s in sh}; C.to_world(sh)
    bp = S[sk].pos; g = S[gn]; gp = g.pos; gt = np.asarray(g.tris)
    sel = (bp[:, 2] >= zmin) & (bp[:, 2] <= zmax)
    A, Bv, Cv = gp[gt[:, 0]], gp[gt[:, 1]], gp[gt[:, 2]]
    vis = np.zeros(len(bp), bool)
    for ang in np.radians(np.arange(0, 360, 45)):
        d = np.array([np.sin(ang), -np.cos(ang), 0.0])
        idx = np.where(sel)[0]
        vis[idx] |= ~hits(bp[idx] + d * 0.01, d, A, Bv, Cv)
    z = bp[vis, 2]
    print('%s: %d of %d skin points in z %.0f..%.0f visible from some side; by height %s' % (
        os.path.basename(f), vis.sum(), sel.sum(), zmin, zmax, np.histogram(z, bins=[0, 20, 40, 50, 60, 70, 80, 100, 130])[0].tolist()))
