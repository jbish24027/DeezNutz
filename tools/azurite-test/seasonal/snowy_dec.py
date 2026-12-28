"""December (and Jan) snow share per region under the old Astralite-era Snowy Holds patch = the 'old amount' target."""
import json, struct, sys
SP = r"C:\Users\User\AppData\Local\Temp\claude\C--1--AUTHORIA\7affda9b-bdba-42f1-947e-1a5e224178da\scratchpad"
sys.path.insert(0, SP)
from esp_read import load, subs, fk
from regn_compare import regions
import season_model as sm

M = r"C:\1. AUTHORIA\mods"
SNOWY = M + r"\houseCARL - Authoria - Patch - Snowy Holds Seasonal Snowfall\Authoria - Patch - Snowy Holds Seasonal Snowfall.esp"
SRC = [M + r"\[NoDelete] Mists of Tamriel\Mists of Tamriel.esp", M + r"\[NoDelete] Astralite Weathers\Astralite Weathers.esp",
       M + r"\[NoDelete] Soul Core Plugin and Assets\Astralite ENB.esp"]
FL = {1: "Pleasant", 2: "Cloudy", 4: "Rainy", 8: "Snow"}
flags = {k: v[1] for k, v in sm.load_flags(SP + r"\wthr_flags_test.jsonl").items()}
names = {}
for p in SRC:
    name = p.split("\\")[-1]; m, recs = load(p)
    for t, fid, f, data in recs:
        if t != "WTHR": continue
        k = fk(fid, m, name)
        for st, sd in subs(data):
            if st == b"EDID": names[k] = sd.rstrip(b"\0").decode()
            if st == b"DATA" and len(sd) > 11:
                flags[k] = ", ".join(v for b, v in FL.items() if sd[11] & b) or "0"

# global names: SWF globals by FormID from the SWF plugin
gname = {}
for p in [M + r"\Seasonal Weathers Framework - 1.01\Seasonal Weathers Framework.esp"]:
    m, recs = load(p)
    for t, fid, f, data in recs:
        if t == "GLOB":
            for st, sd in subs(data):
                if st == b"EDID": gname[fk(fid, m, "Seasonal Weathers Framework.esp")] = sd.rstrip(b"\0").decode()
R = {}
for k, (ed, ws) in regions(SNOWY).items():
    R[k] = {"edid": ed, "winner": "Snowy", "w": [{"w": w, "c": c, **({"g": g, "gn": gname.get(g, g)} if g else {})} for w, c, g in ws]}
fl2 = {k: ("", v) for k, v in flags.items()}
res = sm.model(R, fl2)
out = {k: {"edid": v["edid"], "Dec": v["per"]["Dec"][0], "Jan": v["per"]["Jan"][0], "Jul": v["per"]["Jul"][0], "unk": v["unknown_globals"]} for k, v in res.items()}
json.dump(out, open(SP + r"\snowy_dec.json", "w"))
for k, v in sorted(out.items(), key=lambda x: x[1]["edid"]): print(f'{v["edid"][:30]:30} Dec {v["Dec"]:3}%  Jan {v["Jan"]:3}%  Jul {v["Jul"]:3}% {v["unk"] or ""}')
