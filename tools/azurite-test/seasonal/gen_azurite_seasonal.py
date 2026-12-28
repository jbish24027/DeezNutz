"""Generate the Azurite Seasonal REGN lists (Picta Seasonal rules) from the LIVE test-profile winners.
Rules: snow only on SWF Autumn/Winter globals; rain only on SWF Spring/Summer/Autumn (plain lane); Azurite SeasonRain
(spring-only rain) -> Season_Spring_*; GlobalGloom entries (always off) kept; non-precip kept as is; December snow
share fitted to the old Snowy Holds amount by choosing how many snow entries carry into autumn/winter.
Writes ops.json (housecarl_apply ops), predicted.json (region lists for the model)."""
import json, sys, re, itertools
SP = r"C:\Users\User\AppData\Local\Temp\claude\C--1--AUTHORIA\7affda9b-bdba-42f1-947e-1a5e224178da\scratchpad"
sys.path.insert(0, SP)
import season_model as sm

L = json.load(open(SP + r"\regn_live.json"))
FL = sm.load_flags(SP + r"\wthr_flags_test.jsonl")
GN = {v: k for k, v in json.load(open(SP + r"\swf_globals.json")).items()}   # name -> formid
SNOWY = json.load(open(SP + r"\snowy_dec.json"))
BEFORE = json.load(open(SP + r"\model_before.json"))
SWF = json.load(open(SP + r"\swf_values.json"))

SCOPE = {"WeatherDA02", "WeatherMountainsNoPrecip", "WeatherSnowNoPrecip", "WeatherTundraMarshNoPrecip",
         "WeatherDarklightTower", "WeatherLabyrinthian", "WeatherLabyrinthianMaze", "WeatherDeepwoodRedoubt",
         "WeatherJaphetsFolly", "Region206DUPLICATE000", "PassPassBoundary", "WeatherSancreTor",
         "WeatherDLC2SolstheimSnowHeavy", "CYRWeatherBruma", "CYRWeatherMountainsSnow", "CYRWeatherGreatForestNorth",
         "CYRWeatherHighlands", "CYRWeatherMountains", "CYRWeatherBlackwood", "CYRWeatherGoldCoast",
         "WyrmstoothForest", "WyrmstoothMarsh", "WyrmstoothRegion"}
regs = {k: v for k, v in L.items() if v["winner"] == "Azurite Weathers III.esp" or v["edid"] in SCOPE}
found = {v["edid"] for v in regs.values()}
assert SCOPE <= found, SCOPE - found
# Bruma regions carry the same EditorIDs in several masters; keep only exterior Bruma ones that break rules
DEFAULT_TARGET = {"SN": 75, "P": 35}

def cls(w):
    ed, fl = FL.get(w, ("?", "")); return sm.wclass(fl, ed), ed

def storm(ed): return "storm" in ed.lower() or "blizzard" in ed.lower()

def ent(w, gname):
    assert gname in GN, gname
    return {"w": w, "c": 0, "g": GN[gname], "gn": gname}

def snow_share(ws, month):
    tot = sn = 0
    for e in ws:
        v = sm.gval(e.get("gn"), month); v = e["c"] if v is None else (e["c"] if v == "unknown" else v)
        tot += v; sn += v if cls(e["w"])[0] == "snow" else 0
    return 100 * sn / tot if tot else 0

BYED = {v["edid"]: k for k, v in regs.items()}
DONOR_OTHER = {"WeatherCoastFog": "WeatherCoast", "WeatherDA02": "WeatherMountains", "WeatherJaphetsFolly": "WeatherCoast",
               "WeatherSkaalVillage01": "WeatherDLC2SolstheimSnow"}
DONOR_SNOW = {"WyrmstoothForest": "WeatherSnow", "WyrmstoothMarsh": "WeatherSnow", "WyrmstoothRegion": "WeatherSnow"}
def others_of(edid): return [dict(e) for e in L[BYED[edid]]["w"] if cls(e["w"])[0] == "other" and not e.get("g")]
def snows_of(edid): return list(dict.fromkeys(e["w"] for e in L[BYED[edid]]["w"] if cls(e["w"])[0] == "snow"))
ops, pred, report = [], {}, []
for fid, r in sorted(regs.items(), key=lambda x: x[1]["edid"]):
    jul_before = max(BEFORE[fid]["per"]["Jul"][0], SNOWY.get(fid, {}).get("Jul", 0))
    lane = "SN_" if jul_before >= 30 or any((e.get("gn") or "").startswith("SN_") for e in r["w"]) else ""
    keep, snow_w = [], []
    for e in r["w"]:
        k, ed = cls(e["w"]); g = e.get("gn") if e.get("g") else None
        if g == "GlobalGloomDUPLICATE001": keep.append(e); continue
        if k == "snow":
            if g and re.match(r"(SN_)?Season_(Autumn|Winter)_Snow", g): keep.append(e)
            else: snow_w.append(e["w"])
        elif k == "rain":
            b = "Rain_Storm" if storm(ed) else "Rain"
            if g and re.match(r"(SN_)?Season_(Spring|Summer|Autumn)_Rain", g): keep.append(e)
            elif g == "SeasonRain": keep.append(ent(e["w"], f"Season_Spring_{b}"))
            else: keep += [ent(e["w"], f"Season_{s}_{b}") for s in ("Spring", "Summer", "Autumn")]
        else:
            keep.append(e)
    if r["edid"] in DONOR_OTHER: keep += others_of(DONOR_OTHER[r["edid"]])
    if r["edid"] in DONOR_SNOW: snow_w += snows_of(DONOR_SNOW[r["edid"]])
    # unique snow weathers in list order (duplicates in source lists only weighted chance)
    uniq = list(dict.fromkeys(snow_w))
    target = SNOWY.get(fid, {}).get("Dec") or DEFAULT_TARGET["SN" if lane else "P"]
    best = None
    if uniq:
        cyc = list(itertools.islice(itertools.cycle(sorted(uniq, key=lambda w: storm(cls(w)[1]))), 0, 12))
        for n in range(1, 13):
            for light in range(0, n + 1):      # 'light' picks ride the Snow_Storm bucket (lower weight) instead of Snow
                pick = cyc[:n]
                ws = keep + [ent(w, f"{lane}Season_{s}_{'Snow_Storm' if (storm(cls(w)[1]) or i < light) else 'Snow'}")
                             for i, w in enumerate(pick) for s in ("Autumn", "Winter")]
                d = abs(snow_share(ws, "Dec") - target)
                if best is None or d < best[0] - 0.5: best = (d, ws, n)
        final = best[1]
    else:
        final = keep
    # every month must keep something to roll, with no snow outside autumn/winter
    for m in sm.MO:
        tot = sum((e["c"] if sm.gval(e.get("gn"), m) in (None, "unknown") else sm.gval(e.get("gn"), m)) for e in final)
        if tot == 0: report.append((r["edid"], "EMPTY in " + m))
    pred[fid] = {"edid": r["edid"], "winner": "AzuriteSeasonal", "w": final}
    report.append((r["edid"], f"lane {'SN' if lane else 'P'} snow weathers {len(uniq)} picked {best[2] if best else 0} "
                              f"Dec target {target} -> {round(snow_share(final, 'Dec'))}"))
    composes = []
    for e in final:
        f = {"Weather": e["w"], "Chance": str(e["c"])}
        if e.get("g"): f["Global"] = e["g"]
        composes.append({"type": "WeatherType", "fields": f})
    ops.append({"formid": fid, "field_path": "Weather.Weathers", "op": "ReplaceAll", "composes": composes})

json.dump(ops, open(SP + r"\ops_azurite_seasonal.json", "w"), indent=0)
json.dump(pred, open(SP + r"\predicted.json", "w"))
for x in report: print(f"{x[0][:32]:32} {x[1]}")
print("regions", len(ops), "entries", sum(len(o["composes"]) for o in ops))
