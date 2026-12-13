"""2026-10-31 long-skirt sweep (user: "any long skirt to be smp"; the AP start dress showed mod-swapped meshes were never checked).
in : housecarl dump of every ARMA's female world model (jsonl, fields WorldModel[1].File + BodyTemplate.FirstPersonFlags)
out: <out>.json - per winning women's body mesh with NO 'HDT Skinned Mesh Physics Object': its cloth that hangs below the hips
     (hem z, whether it spans the legs), classed long (hem < 45) / short (45..58) / none.
Winners = loose files of the enabled mods in the given profile (top of modlist wins), with the !UBE twin of each path too.
BSA-only meshes are counted, not read. Run: python skirt_sweep.py <arma.jsonl> <out.json> [profile]"""
import sys, os, json, re
from concurrent.futures import ProcessPoolExecutor
ROOT = 'C:/1. AUTHORIA/'
BODYTEX = re.compile(r'femalebody|malebody|body_\d|skin', re.I)
SKIPSHAPE = re.compile(r'colision|collision|virtualground|proxy|^3ba|baseshape|cbbe|^body$', re.I)


def winners(prof):
    on = [l[1:] for l in open(ROOT + f'profiles/{prof}/modlist.txt', encoding='utf-8').read().splitlines() if l.startswith('+')]
    idx = {}
    for m in reversed(on):                      # lowest priority first, higher ones overwrite
        base = ROOT + 'mods/' + m + '/meshes/'
        for d, _, fs in os.walk(base):
            for f in fs:
                if f.lower().endswith('.nif'):
                    idx[os.path.relpath(os.path.join(d, f), base).replace('\\', '/').lower()] = m
    return idx


def survey(job):
    rel, mod = job
    path = ROOT + 'mods/' + mod + '/meshes/' + rel
    try:
        raw = open(path, 'rb').read()
        if b'HDT Skinned Mesh Physics Object' in raw:
            return rel, mod, dict(smp=True)
        sys.path.insert(0, ROOT + '_tools/coat-smp/skill/scripts')
        import numpy as np, smpkit
        C = smpkit.init()
        n, T = C.load(path); C.to_world(T)
        best = None
        for t in T:
            tex = t.tex[0] if t.tex else ''
            if SKIPSHAPE.search(t.name) or BODYTEX.search(os.path.basename(tex)) or len(t.pos) < 30: continue
            p = t.pos
            lab = C.welded_components(p, t.tris)
            for k in range(lab.max() + 1):
                q = p[lab == k]
                if len(q) < 30: continue
                zlo = float(q[:, 2].min())
                mid = (q[:, 2] > 35) & (q[:, 2] < 58)
                between = int((mid & (np.abs(q[:, 0]) < 2.5)).sum())
                across = bool(mid.sum() > 10 and (q[mid, 0] < -3).any() and (q[mid, 0] > 3).any())
                legs = bool(across and not (np.abs(q[mid, 0]) < 1.5).any())   # two tubes = trousers / boots
                if legs or not (between >= 3 or across): continue
                if best is None or zlo < best['hem']:
                    best = dict(hem=round(zlo, 1), shape=t.name, n=int(len(q)))
        cls = 'none' if best is None else 'long' if best['hem'] < 45 else 'short' if best['hem'] < 58 else 'none'
        return rel, mod, dict(smp=False, cls=cls, **(best or {}))
    except Exception as e:
        return rel, mod, dict(error=repr(e)[:200])


if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    prof = sys.argv[3] if len(sys.argv) > 3 else 'DEEZ CS NUTZ - AZURITE E11 TEST'
    paths = {}
    for line in list(open(src, encoding='utf-8'))[1:]:
        r = json.loads(line)
        f = {x['path']: x for x in r['fields']}
        m = (f.get('WorldModel[1].File') or {}).get('value')
        slots = set((f.get('BodyTemplate.FirstPersonFlags') or {}).get('slots') or [])
        if not m or not slots & {32, 49, 52, 53, 54}: continue     # body, or the slots skirts / pelvis pieces use
        m = m.replace('\\', '/').lower()
        if m.startswith('meshes/'): m = m[7:]
        paths.setdefault(m, []).append(r['editorid'])
    idx = winners(prof)
    jobs, bsa = [], []
    for m in paths:
        for cand in {m, m if m.startswith('!ube/') else '!ube/' + m}:
            if cand in idx: jobs.append((cand, idx[cand]))
            elif cand == m: bsa.append(m)
    print(len(paths), 'body-slot women paths;', len(jobs), 'loose winners to read;', len(bsa), 'not loose (BSA / missing)', flush=True)
    res = {}
    with ProcessPoolExecutor(8) as ex:
        for i, (rel, mod, d) in enumerate(ex.map(survey, jobs, chunksize=8)):
            d['mod'] = mod; d['armas'] = paths.get(rel[5:] if rel.startswith('!ube/') and rel not in paths else rel, [])[:3]
            res[rel] = d
            if i % 500 == 0: print(i, flush=True)
    json.dump(dict(results=res, bsa=bsa), open(out, 'w'), indent=1)
    c = {}
    for d in res.values(): k = 'smp' if d.get('smp') else d.get('cls', 'error'); c[k] = c.get(k, 0) + 1
    print('done', c, flush=True)
