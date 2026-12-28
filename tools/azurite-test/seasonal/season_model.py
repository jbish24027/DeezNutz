"""Month-by-month snow/rain share per region. Usage: season_model.py regions.json wthr_flags.jsonl out.json
Chance with a global = the global's value that month. Azurite SeasonWinter/SeasonRain and SWF globals are modelled;
any other global is reported as 'unknown' and counted at its static chance."""
import json, sys, re
SP = r"C:\Users\User\AppData\Local\Temp\claude\C--1--AUTHORIA\7affda9b-bdba-42f1-947e-1a5e224178da\scratchpad"
MO = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
SEASON = {"Jan": "Winter", "Feb": "Winter", "Dec": "Winter", "Mar": "Spring", "Apr": "Spring", "May": "Spring",
          "Jun": "Summer", "Jul": "Summer", "Aug": "Summer", "Sep": "Autumn", "Oct": "Autumn", "Nov": "Autumn"}
SWF = json.load(open(SP + r"\swf_values.json"))
AZW = dict(zip(MO, [10, 10, 5, 5, 5, 0, 0, 0, 5, 5, 5, 10]))
AZR = dict(zip(MO, [0, 0, 10, 10, 0, 0, 0, 0, 0, 0, 0, 0]))

def gval(name, m):
    if name is None: return None
    if name == "SeasonWinter": return AZW[m]
    if name == "SeasonRain": return AZR[m]
    if name == "GlobalGloomDUPLICATE001": return 0
    g = re.match(r"(SN_)?Season_(Common|Spring|Summer|Autumn|Winter)_(\w+)$", name)
    if g:
        if g.group(2) != "Common" and g.group(2) != SEASON[m]: return 0
        return SWF[("SN_" if g.group(1) else "P_") + g.group(3)][m]
    return "unknown"

def wclass(flags, edid):
    e = (edid or "").lower()
    if "ash" in e and "snow" not in e: return "other"      # Solstheim ash storms are ash, allowed all year
    if e.startswith("helios_"):                             # Helios interior twins are all flagged Pleasant
        if "snow" in e or "blizzard" in e: return "snow"
        if "rain" in e: return "rain"
        return "other"
    if "Snow" in flags: return "snow"
    if "Rainy" in flags: return "rain"
    return "other"

def load_flags(p):
    out = {}
    for l in list(open(p, encoding="utf-8"))[1:]:
        r = json.loads(l); fl = next((f.get("value", "") for f in r["fields"] if f["path"] == "Flags"), "")
        out[r["formid"]] = (r["editorid"], fl)
    return out

def model(regions, flags):
    res = {}
    for fid, reg in regions.items():
        per = {}; unk = set()
        for m in MO:
            tot = snow = rain = 0
            for e in reg["w"]:
                if "w" not in e: continue
                v = gval(e.get("gn") if e.get("g") else None, m)
                if v == "unknown": unk.add(e.get("gn")); v = e["c"]
                c = e["c"] if v is None else v
                ed, fl = flags.get(e["w"], ("?", ""))
                k = wclass(fl, ed); tot += c
                if k == "snow": snow += c
                elif k == "rain": rain += c
            per[m] = (round(100 * snow / tot) if tot else 0, round(100 * rain / tot) if tot else 0)
        res[fid] = {"edid": reg["edid"], "winner": reg["winner"], "per": per, "unknown_globals": sorted(unk)}
    return res

if __name__ == "__main__":
    regions = json.load(open(sys.argv[1])); flags = load_flags(sys.argv[2])
    res = model(regions, flags); json.dump(res, open(sys.argv[3], "w"))
    bad = []
    for fid, r in res.items():
        s_bad = [m for m in MO if SEASON[m] in ("Spring", "Summer") and r["per"][m][0] > 0]
        r_bad = [m for m in ("Dec", "Jan", "Feb") if r["per"][m][1] > 0]
        if s_bad or r_bad: bad.append((r["winner"], r["edid"], fid, s_bad, r_bad, r["per"]["Jul"][0], r["per"]["Jan"][1], r["unknown_globals"]))
    bad.sort()
    print("regions breaking the rules:", len(bad), "of", len(res))
    for b in bad:
        print(f"{b[0][:34]:34} {b[1][:30]:30} snow Jul {b[5]:3}% spr/sum months {len(b[3])} | rain Jan {b[6]:3}% winter months {len(b[4])} {b[7] or ''}")
