"""2026-10-31: women's farm clothes 01 / 03 / 04 never got physics (women_todo.json only held women's meshes paired with a men's
long design; only Farm02 dressB was built). User: "the farm dress ... I start in ... I'd like that to be SMP too ... any long
skirt". Writes farm_women_todo.json (winner per lane in the AZURITE profile) for women_survey.py -> make_prisoner_designs.py."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)).replace(os.sep, '/') + '/'
M = 'C:/1. AUTHORIA/mods/'
on = [l[1:] for l in open('C:/1. AUTHORIA/profiles/DEEZ CS NUTZ - AZURITE E11 TEST/modlist.txt', encoding='utf-8').read().splitlines() if l.startswith('+')]
ITEMS = [('Farm01', 'clothes/farmclothes01/torsof_1.nif'), ('Farm03', 'clothes/farmclothes03/farmerrobef_1.nif'),
         ('Farm03', 'clothes/farmclothes03/farmerrobefB_1.nif'), ('Farm03', 'clothes/farmclothes03/farmerrobefplus_1.nif'),
         ('Farm04', 'clothes/farmclothes04/robef_1.nif'), ('Farm04', 'clothes/farmclothes04/robefB_1.nif')]
todo = []
for d, rel in ITEMS:
    for body, pre in (('UBE', 'meshes/!UBE/'), ('3BA', 'meshes/')):
        r = pre + rel
        win = next((m for m in on if os.path.exists(M + m + '/' + r)), None)
        print(body, r, '->', win)
        if win and win != 'Authoria - SMP Vanilla Coats':
            todo.append(dict(design=d, builder='skirt', body=body, mod=win, src=M + win + '/' + r, path=r.replace('/', '\\')))
json.dump(dict(todo=todo), open(HERE + 'farm_women_todo.json', 'w'), indent=1)
