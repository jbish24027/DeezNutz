"""Open every built NIF with PyNifly (independent reader) + its source, compare structure, check tri indices and BODYTRI/HDT extra data."""
import sys, os, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\coat-smp\pynifly-dl\io_scene_nifly")
import numpy as np
import bsbuild as BB, tri, nifbin as N
from pyn.pynifly import NifFile

MODS = "C:/1. AUTHORIA/mods/"
JOBS = {
    '3ba': MODS + "Sons Of Skyrim SMP Reborn - 3BA Patch (BodySlide)/CalienteTools/BodySlide",
    'himbo': MODS + "Sons Of Skyrim SMP Reborn - HIMBO Patch (BodySlide)/CalienteTools/BodySlide",
}
problems = []; checked = 0; maxdisp = 0.0
for key, root in JOBS.items():
    out = os.path.join(HERE, 'out_' + key)
    for osp in sorted(glob.glob(root + "/SliderSets/*.osp")):
        for S in BB.parse_osp(osp):
            src = os.path.join(root, "ShapeData", S['folder'], S['source'])
            sn = NifFile(src)
            sshapes = {s.name: s for s in sn.shapes}
            tri_path = os.path.join(out, S['outpath'], S['outfile'] + '.tri')
            T, _, _ = tri.read_tri(tri_path)
            tri_idx_max = {n: max((int(m[1].max()) for m in ms.values() if len(m[1])), default=-1) for n, ms in T}
            for w in ('0', '1'):
                f = os.path.join(out, S['outpath'], '%s_%s.nif' % (S['outfile'], w))
                label = '%s %s_%s' % (key, S['name'], w)
                try:
                    on = NifFile(f)
                except Exception as e:
                    problems.append((label, 'pynifly cannot open: %s' % e)); continue
                oshapes = {s.name: s for s in on.shapes}
                if set(oshapes) != set(sshapes):
                    problems.append((label, 'shape set differs')); continue
                for nm, s in sshapes.items():
                    o = oshapes[nm]
                    if (s.properties.vertexCount, s.properties.triangleCount, len(s.bone_ids)) != (o.properties.vertexCount, o.properties.triangleCount, len(o.bone_ids)):
                        problems.append((label, 'counts differ in ' + nm))
                    if s.tris != o.tris:
                        problems.append((label, 'triangles differ in ' + nm))
                    d = np.abs(np.array(s.verts) - np.array(o.verts)).max() if len(s.verts) else 0.0
                    maxdisp = max(maxdisp, float(d))
                    if d > 5.0:
                        problems.append((label, '%s vertex moved %.2f' % (nm, d)))
                    if nm in tri_idx_max and tri_idx_max[nm] >= s.properties.vertexCount:
                        problems.append((label, 'tri index out of range in ' + nm))
                # extra data
                b = open(f, 'rb').read(); h = N.parse_header(b)
                ex = []
                for t, o_, sz in h['blocks']:
                    if t == 'NiStringExtraData':
                        a, v = np.frombuffer(b, '<i4', 2, o_); ex.append((h['strings'][a], h['strings'][v]))
                names = [e[0] for e in ex]
                if 'BODYTRI' not in names:
                    problems.append((label, 'no BODYTRI'))
                sb = open(src, 'rb').read(); sh = N.parse_header(sb)
                sex = [(sh['strings'][a], sh['strings'][v]) for t, o_, sz in sh['blocks'] if t == 'NiStringExtraData' for a, v in [np.frombuffer(sb, '<i4', 2, o_)]]
                for e in sex:
                    if e not in ex:
                        problems.append((label, 'lost extra data %s' % (e,)))
                checked += 1
print('checked nif files:', checked, ' max vertex displacement vs source: %.3f' % maxdisp)
print('PROBLEMS:', len(problems))
for p in problems[:40]:
    print('  ', p)
