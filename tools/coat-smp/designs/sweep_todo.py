"""2026-10-31: mod outfits from the long-skirt sweep (user picked "Mod outfits (~186)"). From skirt_sweep.json: every 'long' women's
mesh whose item is clothes (not armour / creature), minus the undistributed Northern Folk dresses and Kids in Nirn children's
clothes. One row per lane mesh, source = the AZURITE winner (a PG Output copy keeps its PBR shader). Items get a batch number
(30 items each, sorted by path) -> sweep_todo.json. Then women_survey.py sweep_todo.json sweep_survey.json -> make_sweep_designs.py."""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__)).replace(os.sep, '/') + '/'
M = 'C:/1. AUTHORIA/mods/'
d = json.load(open(HERE + 'skirt_sweep.json'))['results']


def kind(p):
    if re.search(r'child|kid|rsc|younglings|^rsr/', p): return 'child'
    if re.search(r'^armor|/armor|cuirass|plate|mail|heavy', p): return 'armor'
    if re.search(r'^actors|/actors/|creature|skin|naked|body|^mihail', p): return 'other'
    if 'maidendressesofnorway' in p: return 'cnf'
    return 'clothes'


items = {}
for k, v in d.items():
    if v.get('cls') != 'long': continue
    base = k[5:] if k.startswith('!ube/') else k
    if kind(base) != 'clothes': continue
    if not base.endswith('_1.nif'): continue          # _0 rows are the same item; a mesh with no _0/_1 pair has no weight to build
    items.setdefault(base, []).append((k, v))
todo = []
for i, base in enumerate(sorted(items)):
    for k, v in sorted(items[base]):
        lane = 'UBE' if k.startswith('!ube/') else '3BA'
        mod = v['mod']
        real = None                                   # the on-disk spelling (paths in the sweep are lower case)
        for dp, _, fs in os.walk(M + mod + '/meshes/' + os.path.dirname(k)):
            for f in fs:
                if f.lower() == os.path.basename(k): real = os.path.join(dp, f).replace(os.sep, '/')
            break
        if not real or not os.path.exists(real[:-6] + '_0.nif') and not os.path.exists(real[:-6] + '_0.NIF'): continue
        rel = real[len(M + mod + '/'):]
        todo.append(dict(design='S%03d' % i, item=base, batch=i // 30 + 1, builder='skirt', body=lane, mod=mod, src=real,
                         path=rel.replace('/', '\\'), hem=v['hem'], shape=v['shape']))
json.dump(dict(todo=todo), open(HERE + 'sweep_todo.json', 'w'), indent=1)
print(len(items), 'items,', len(todo), 'lane meshes,', max(r['batch'] for r in todo), 'batches')
