"""2026-10-23 (women's long clothes, guard feel): survey every women's mesh on the work list (scratchpad women_todo.json) into
women_survey.json - per shape: points, z range, texture, and per welded component its size, z range, mean angle, x extent,
'between' (cloth between the legs at z 35-55) and 'legs' (two tubes, nothing between); for the components reaching below z 60
their texture islands (size, z range, mean |x|, |x| max below z 70). make_women_designs.py turns this into design files.
usage: women_survey.py <women_todo.json> <out.json>"""
import sys, json, os
import numpy as np
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\coat-smp\skill\scripts")
import smpkit
C = smpkit.init()
from coat.build_coat_rig import islands

todo = json.load(open(sys.argv[1]))['todo']
out, seen = {}, set()
for r in todo:
    src = r['src']
    if not src or src in seen: continue
    seen.add(src)
    try:
        n, T = C.load(src); C.to_world(T)
    except Exception as e:
        out[src] = dict(error=repr(e)); continue
    shapes = []
    for t in T:
        p = t.pos
        ent = dict(name=t.name, n=len(p), z=(float(p[:, 2].min()), float(p[:, 2].max())), tex=(t.tex[0] if t.tex else ''), comps=[])
        if len(p) >= 4:
            lab = C.welded_components(p, t.tris); isl = None
            for k in range(lab.max() + 1):
                m = lab == k; q = p[m]
                between = int(((q[:, 2] > 35) & (q[:, 2] < 55) & (np.abs(q[:, 0]) < 2.5) & (np.abs(q[:, 1]) > 3)).sum())
                mid = (q[:, 2] > 25) & (q[:, 2] < 50)
                legs = bool(mid.sum() > 20 and (q[mid, 0] < -3).any() and (q[mid, 0] > 3).any() and not (np.abs(q[mid, 0]) < 1.5).any())
                c = dict(k=k, n=int(m.sum()), z=(float(q[:, 2].min()), float(q[:, 2].max())), a=float(np.degrees(np.arctan2(q[:, 0].mean(), q[:, 1].mean()))),
                         x=(float(q[:, 0].min()), float(q[:, 0].max())), between=between, legs=legs)
                if q[:, 2].min() < 60 and m.sum() >= 20:
                    if isl is None: isl = islands(t.tris, len(p))
                    c['islands'] = []
                    for ri in sorted(set(isl[m].tolist())):
                        mm = (isl == ri) & m; qq = p[mm]; lo = qq[:, 2] < 70
                        c['islands'].append(dict(id=int(ri), n=int(mm.sum()), z=(float(qq[:, 2].min()), float(qq[:, 2].max())),
                                                 xm=float(np.abs(qq[:, 0]).mean()), xlo=float(np.abs(qq[lo, 0]).max()) if lo.any() else 0.0))
                ent['comps'].append(c)
        shapes.append(ent)
    out[src] = dict(shapes=shapes)
    print(os.path.basename(src), len(shapes), 'shapes')
json.dump(out, open(sys.argv[2], 'w'), indent=0)
