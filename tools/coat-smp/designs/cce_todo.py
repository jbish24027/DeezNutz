"""2026-10-31: the Alternate Perspective start dress (ClothesFarmClothes02 = REQ_Cloth_Farm_Body_2) wears Common Clothing
Expanded's 0CCE_Tunic2AA via Authoria - Haberdashery.esp -> 0CCE/f/Dress/0CCE_Dress2 (UBE: !UBE/0CCE/...). Writes
cce_todo.json (winner per lane, AZURITE profile) for women_survey.py -> make_prisoner_designs.py."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)).replace(os.sep, '/') + '/'
M = 'C:/1. AUTHORIA/mods/'
on = [l[1:] for l in open('C:/1. AUTHORIA/profiles/DEEZ CS NUTZ - AZURITE E11 TEST/modlist.txt', encoding='utf-8').read().splitlines() if l.startswith('+')]
ITEMS = [('CCEDress2', '0CCE/f/Dress/0CCE_Dress2_1.nif')]
todo = []
for d, rel in ITEMS:
    for body, pre in (('UBE', 'meshes/!UBE/'), ('3BA', 'meshes/')):
        r = pre + rel
        win = next((m for m in on if os.path.exists(M + m + '/' + r)), None)
        hdt = bool(win) and b'HDT Skinned Mesh Physics Object' in open(M + win + '/' + r, 'rb').read()
        print(body, r, '->', win, '| has SMP' if hdt else '| no SMP')
        if win and not hdt:
            todo.append(dict(design=d, builder='skirt', body=body, mod=win, src=M + win + '/' + r, path=r.replace('/', '\\')))
json.dump(dict(todo=todo), open(HERE + 'cce_todo.json', 'w'), indent=1)
