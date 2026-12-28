import json, sys, collections, re
F = sys.argv[1]
rows = [json.loads(l) for l in open(F, encoding="utf-8")][1:]
out = {}
for r in rows:
    ws = collections.defaultdict(dict)
    for f in r["fields"]:
        m = re.match(r"Weather\.Weathers\[(\d+)\]\.(Weather|Chance|Global)$", f["path"])
        if not m: continue
        i, k = int(m.group(1)), m.group(2)
        if k == "Chance": ws[i]["c"] = int(f["value"])
        elif "value" in f:
            ws[i][k[0].lower()] = f["value"]; ws[i][k[0].lower() + "n"] = (f.get("link") or {}).get("editorid")
    out[r["formid"]] = {"edid": r["editorid"], "winner": r["winner"], "w": [ws[i] for i in sorted(ws)]}
json.dump(out, open(sys.argv[2], "w"), indent=0)
wset = {x["w"] for v in out.values() for x in v["w"] if "w" in x}
gset = collections.Counter(x.get("gn") or x.get("g") for v in out.values() for x in v["w"] if x.get("g"))
print("regions", len(out), "| distinct weathers", len(wset), "| globals used", len(gset))
for g, n in gset.most_common(): print("  ", g, n)
open(sys.argv[3], "w").write("\n".join(sorted(wset)))
