"""2026-10-31: skirt-builder designs for the mod outfits of the long-skirt sweep (sweep_todo.json + sweep_survey.json), same rules
as make_women_designs.py (its plan() / TEMPLATE reused; belt 70 -> clamped 66..74 and >= 6 under the cloth top), plus the fixes
learned on the prisoner clothes: trousers counted as skirt (legs, between == 3) go to pants; floor skirts get 7 rows + ground_z.
Writes women/sweep/w_<design>_<lane>_<mesh>.py and women/sweep/index.json. usage: make_sweep_designs.py [batch ...]"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)).replace(os.sep, '/') + '/'
src = open(HERE + 'make_women_designs.py', encoding='utf-8').read()
src = src[:src.index('index, bad, done_src')]
src = src.replace("'women_todo.json'", "'sweep_todo.json'").replace("'women_survey.json'", "'sweep_survey.json'")
g = {'__file__': HERE + 'make_women_designs.py'}
exec(src, g)
plan, TEMPLATE, BODYU, BODY3 = g['plan'], g['TEMPLATE'], g['BODYU'], g['BODY3']
OUT = HERE + 'women/sweep/'
# build round 1 (batch 1): the slit finder left an angle in no panel (Nibenese robes) -> one closed panel set, as Thalmor / Chef;
# SKIP = a broken source (_0 / _1 point counts differ) or a build that loses triangles (Synod robe: kept 1086 of 5807)
NO_SLITS = {'S014', 'S015', 'S016', 'S017', 'S018', 'S019'}
SKIP = {'S022', 'S026', 'S041', 'S042', 'S047', 'S092'}
# build round 2 (batches 2-6): cloth that does not go all the way round (panels, tassets, slit skirts: 'no skirt surface near',
# empty chain arrays) -> the aprons' open-cloth recipe; a skirt resting 0.02 inside the thin body's leg colliders -> leg_margin 0.25
# (Smith precedent); a floor hem resting on the builder's VirtualGround (ground_z) -> no ground plane
OPEN = {'S065', 'S073', 'S093', 'S115', 'S118', 'S126', 'S133', 'S134', 'S138', 'S140', 'S141', 'S143', 'S144', 'S146', 'S148', 'S150', 'S153'}
LEGM = {'S036', 'S037', 'S038', 'S040', 'S044'}
DROPVG = {'S122', 'S123'}
# pose-sheet review (batches 2-6): NOT skirts - trousers, tights, leggings, shorts, bodysuits, leg armour the sweep took for cloth
# between the legs; skirt physics would flap the trouser legs
NOT_SKIRT = {'S046', 'S064', 'S065', 'S066', 'S074', 'S076', 'S077', 'S078', 'S079', 'S080', 'S081', 'S082', 'S083', 'S084',
             'S105', 'S106', 'S107', 'S108', 'S109', 'S110', 'S113', 'S114', 'S118', 'S119', 'S132', 'S136', 'S137', 'S146',
             'S147', 'S148', 'S150'}
SKIP |= NOT_SKIRT
os.makedirs(OUT, exist_ok=True)
batches = {int(b) for b in sys.argv[1:] if b != '--fresh'} or None
idx_path = OUT + 'index.json'
index = json.load(open(idx_path)) if os.path.exists(idx_path) and '--fresh' not in sys.argv else dict(index={}, bad={})
sys.argv = [a for a in sys.argv if a != '--fresh']
for r in g['todo']:
    if batches and r['batch'] not in batches: continue
    if r['design'] in SKIP: index['bad'][f"W{r['design']}_{r['body']}"] = 'skipped (see SKIP)'; continue
    sv = g['surv'].get(r['src'])
    rel = r['path'][len('meshes\\'):].replace('\\', '/')
    base = re.sub(r'_1\.nif$', '', os.path.basename(rel), flags=re.I)
    lane = 'U' if r['body'] == 'UBE' else '3'
    nm = re.sub(r'[^A-Za-z0-9_]', '', f"W{r['design']}_{lane}_{base}")
    if not sv or 'error' in sv:
        index['bad'][nm] = 'survey failed: ' + str((sv or {}).get('error'))[:120]; continue
    p, why = plan(r['path'], sv, dict(belt=70.0))
    if p is None:
        index['bad'][nm] = why; continue
    if p['pants'] is None:
        # trousers that plan() took for skirt (two tubes reaching below z 40) -> pants colliders
        kind, k, isl, extras, zc = p['pieces'][0][2]
        sh = next(s for s in sv['shapes'] if s['name'] == p['pieces'][0][1])
        tr = tuple(c['k'] for c in sh['comps'] if c['legs'] and c['z'][0] < 40 and c['k'] in extras)
        if tr:
            p['pieces'][0] = (p['pieces'][0][0], p['pieces'][0][1], (kind, k, isl, tuple(e for e in extras if e not in tr), zc), p['pieces'][0][3])
            p['pants'] = (sh['name'], tr)
            p['hem'] = min(c['z'][0] for c in sh['comps'] if c['k'] == k or (c['k'] in extras and c['k'] not in tr))
            p['floor'] = p['hem'] < 25; p['nrow'] = 7 if p['floor'] else 5
    legs = (f"pants={p['pants'][0]!r}, pants_comps={p['pants'][1]!r}, pants_zmax={p['belt'] + 2.5}," if p['pants']
            else f"pants=None, legs_body={BODYU if r['body'] == 'UBE' else BODY3},")
    expect = p['expect'] if len(p['expect']) > 1 else next(iter(p['expect'].values()))
    txt = TEMPLATE.format(title=f"{r['item']} (sweep {r['design']}, women, {r['body']})", body=r['body'], mod=r['mod'], name=nm,
                          prefix='AS' + r['design'][1:] + lane, leg_zmin=6.0, nrow=p['nrow'],
                          row_margin=[1, 1, 1.5, 2, 2.5, 3, 3][:p['nrow']], src=r['src'].replace('_1.nif', '_{}.nif'),
                          out='meshes/' + rel.replace('_1.nif', '_{}.nif'), xml='Sweep\\' + nm + '.xml', pieces=p['pieces'],
                          static=p['static'], legs=legs, belt=round(p['belt'], 1), anchor=round(p['belt'] + 2.0, 1), expect=expect,
                          ground='\n        ground_z=-1.5,' if p['floor'] and r['design'] not in DROPVG else '',
                          slits=r['design'] not in NO_SLITS, panels=2,
                          extra='\n    leg_margin=0.25,' if r['design'] in LEGM else '',
                          open='\n        slit_max_hw=170.0,' if r['design'] in OPEN else '')
    txt = txt.replace('GENERATED by make_women_designs.py (2026-10-23) - edit the rules there',
                      'GENERATED by make_sweep_designs.py (2026-10-31) - edit the rules there')
    open(OUT + f'w_{nm.lower()}.py', 'w', encoding='utf-8').write(txt)
    index['bad'].pop(nm, None)
    index['index'][nm] = dict(item=r['item'], batch=r['batch'], body=r['body'], mod=r['mod'], belt=p['belt'], hem=p['hem'],
                              pieces=[(a, b) for a, b, *_ in p['pieces']], pants=p['pants'])
json.dump(index, open(idx_path, 'w'), indent=1)
done = [n for n, v in index['index'].items() if not batches or v['batch'] in batches]
print(len(done), 'designs;', len(index['bad']), 'without a plan:', list(index['bad'].items())[:12])
