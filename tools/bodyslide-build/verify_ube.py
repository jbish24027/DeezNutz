"""Check every UBE conversion (bsb/out_ube) against its 3BA source: opens with PyNifly, shape set, bone cap, rig nodes,
HDT + BODYTRI extra data, tri index bounds, UBE xml present. usage: python -I verify_ube.py"""
import os, sys, glob, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\coat-smp\pynifly-dl\io_scene_nifly")
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\cnf-convert")
SP = r"C:\Users\User\AppData\Local\Temp\claude\C--Users-User--claude-spares-spare-JUb0aT\19ec7e77-fc7c-4d19-8dfd-10b9d76764b9\scratchpad\bsb"
sys.path.insert(0, SP)
import nifbin as N, tri as T
from pyn.pynifly import NifFile
import bslib as B

SRC = os.path.join(SP, 'out_3ba', 'Meshes'); OUT = os.path.join(SP, 'out_ube', 'meshes', '!UBE')
XMLS = [r"C:\1. AUTHORIA\mods\Sons Of Skyrim SMP Reborn - 3BA Patch (BodySlide)", r"C:\1. AUTHORIA\mods\Sons Of Skyrim SMP Reborn - 3BA Output"]
problems = []; n = 0


def extras(path):
    b = open(path, 'rb').read(); h = N.parse_header(b); out = {}
    for t, o, s in h['blocks']:
        if t == 'NiStringExtraData':
            a, v = np.frombuffer(b, '<i4', 2, o); out[h['strings'][a]] = h['strings'][v]
    return out


for f in sorted(glob.glob(OUT + '/**/*_1.nif', recursive=True)):
    rel = os.path.relpath(f, OUT); stem = os.path.basename(rel)[:-6]
    src = os.path.join(SRC, rel)
    for w in '01':
        label = '%s_%s' % (rel[:-6], w); n += 1
        p = f[:-6] + '_' + w + '.nif'
        try:
            o = NifFile(p)
        except Exception as e:
            problems.append((label, 'cannot open')); continue
        s = NifFile(src[:-6] + '_' + w + '.nif')
        on = {x.name: x for x in o.shapes}; sn = {x.name: x for x in s.shapes}
        exp = {k for k in sn if not k.startswith('3BA')}
        got = set(on) - {'BaseShape'}
        if exp != got: problems.append((label, 'shape set differs: %s' % sorted(exp ^ got)[:4]))
        for k, x in on.items():
            if len(x.bone_ids) > 80: problems.append((label, '%s has %d bones' % (k, len(x.bone_ids))))
            if k in sn and (x.properties.vertexCount != sn[k].properties.vertexCount or x.properties.triangleCount != sn[k].properties.triangleCount):
                problems.append((label, 'counts changed in ' + k))
        ex_o = extras(p); ex_s = extras(src[:-6] + '_' + w + '.nif')
        if 'BODYTRI' not in ex_o: problems.append((label, 'no BODYTRI'))
        elif not ex_o['BODYTRI'].lower().startswith('!ube'): problems.append((label, 'BODYTRI not !UBE: ' + ex_o['BODYTRI']))
        hs = ex_s.get('HDT Skinned Mesh Physics Object')
        if hs and ex_o.get('HDT Skinned Mesh Physics Object') != hs: problems.append((label, 'HDT string lost'))
        if hs and not any(os.path.exists(os.path.join(r, hs)) for r in XMLS): problems.append((label, 'xml missing ' + hs))
        so = len([k for k in o.nodes if k not in B.skeleton_G.__defaults__ and True]) if False else None
        # rig nodes carried
        miss = [k for k in s.nodes if k.startswith(('WAL', 'FK', 'MK', 'MO', 'PL', 'RF', 'RL', 'SB', 'SC', 'SH', 'SL', 'SO', 'SW', 'WA', 'WH', 'SoS', 'Cape')) and k not in o.nodes and k not in sn]
        if miss: problems.append((label, 'rig nodes missing: %s' % miss[:3]))
    tr, _, _ = T.read_tri(f[:-6] + '.tri')
    o = NifFile(f)
    cnt = {x.name: x.properties.vertexCount for x in o.shapes}
    for nm, ms in tr:
        mx = max((int(m[1].max()) for m in ms.values() if len(m[1])), default=-1)
        if nm not in cnt: problems.append((rel, 'tri shape %s not in nif' % nm))
        elif mx >= cnt[nm]: problems.append((rel, 'tri index out of range in ' + nm))
print('checked %d nif files' % n, ' PROBLEMS:', len(problems))
for p in problems[:40]: print('  ', p)
