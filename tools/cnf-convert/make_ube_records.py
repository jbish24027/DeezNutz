"""2026-10-25: build the houseCARL create spec for one UBE armor addon per women's Northern Folk dress (the UBE lane:
!UBE mesh + minted ARMA on the 16 UBE races + SkyPatcher armorAddonsToAdd), from the walk detail jsonl.
usage: python -I make_ube_records.py <cnf_detail.jsonl> <out dir>"""
import json, sys, os
rows = [json.loads(l) for l in open(sys.argv[1], encoding='utf-8')][1:]
OUT = sys.argv[2]
BS = chr(92)
F = lambda r: {x['path']: x.get('value') for x in r['fields']}
meshes = set(b.replace(BS, '/') for b in json.load(open(r"C:\1. AUTHORIA\_tools\coat-smp\designs\cnf_women_meshes.json")))
races = ["005734", "005735", "05A179", "05A17A", "05A184", "05A185", "05A18E", "05A18F", "05A198", "05A199", "05A1A2", "05A1A3", "05A1AC", "05A1AD", "05A1B0", "05A1B1"]
races = [r + ":UBE_AllRace.esp" for r in races]
arma2armo = {}
for r in rows:
    if r['type'] == 'Armor':
        for p, v in F(r).items():
            if p.startswith('Armature[') and v: arma2armo.setdefault(v, []).append(r['formid'])
recs, sp = [], []
for r in rows:
    if r['type'] != 'ArmorAddon': continue
    f = F(r); fem = f.get('WorldModel[1].File') or ''
    base = fem.replace(BS, '/')[:-6] if fem.lower().endswith('_1.nif') else ''
    if base not in meshes or 'Viking_Hardanger_black_f' in base: continue
    ops = [dict(field_path='Race', value='005734:UBE_AllRace.esp'),
           dict(field_path='AdditionalRaces', op='ReplaceAll', values=races),
           dict(field_path='BodyTemplate.FirstPersonFlags', value=f['BodyTemplate.FirstPersonFlags']),
           dict(field_path='BodyTemplate.ArmorType', value='Clothing'),
           dict(field_path='WorldModel.Male.File', value=f['WorldModel[0].File']),
           dict(field_path='WorldModel.Female.File', value='!UBE' + BS + fem),
           dict(field_path='Priority.Male', value=f.get('Priority[0]') or '5'),
           dict(field_path='Priority.Female', value=f.get('Priority[1]') or '5'),
           dict(field_path='WeightSliderEnabled.Male', value='True'),
           dict(field_path='WeightSliderEnabled.Female', value='True')]
    if f.get('FirstPersonModel[0].File'):
        ops.append(dict(field_path='FirstPersonModel.Male.File', value=f['FirstPersonModel[0].File']))
        ops.append(dict(field_path='FirstPersonModel.Female.File', value=f.get('FirstPersonModel[1].File') or f['FirstPersonModel[0].File']))
    eid = 'AuthCNF_UBE_' + r['editorid']
    recs.append(dict(record_type='ArmorAddon', editorid=eid, ops=ops))
    for armo in arma2armo.get(r['formid'], []): sp.append((armo, eid))
json.dump(recs, open(os.path.join(OUT, 'cnf_ube_records.json'), 'w'), indent=1)
json.dump(sp, open(os.path.join(OUT, 'cnf_ube_armo_map.json'), 'w'), indent=1)
print(len(recs), 'ARMA records;', len(sp), 'ARMO links; ARMAs with no ARMO:', [r['editorid'] for r in recs if r['editorid'] not in {e for _, e in sp}])
