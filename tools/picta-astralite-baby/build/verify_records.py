"""Verify the baby ESL against the plan: every delta vs its forward source is planned, every planned edit landed,
the 'old' values in the manifest equal the source's values, and the 11 VOLI equal voli_expected.json."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = json.load(open(os.path.join(HERE, "apply_expected.json")))
MAN = json.load(open(os.path.join(HERE, "..", "design", "finalize", "records_manifest.json"), encoding="utf-8"))
VEXP = {v["editorid"]: v["expected"] for v in json.load(open(os.path.join(HERE, "voli_expected.json")))}
MOT = ["%06X:Mists of Tamriel.esp" % i for i in range(0x80B, 0x817)]
problems = []


def rows(p):
    with open(p, encoding="utf-8") as f:
        next(f)
        for line in f:
            yield json.loads(line)


pat = re.compile(r"^(?P<path>[^=]+?)=(?P<new>.*) \((?P<ref>[^)]*?\.esp) (?P<old>.*)\)$")
for fn in ("delta_masters.jsonl", "delta_summer.jsonl"):
    for r in rows(os.path.join(HERE, fn)):
        fid = r["formid"]
        exp = dict(EXP[fid])
        mot_expected = exp.pop("SkyStatics+", None)
        seen = set()
        old_by_field = {o["field"]: o.get("old") for o in MAN["overrides"][fid]["ops"]}
        for d in r["deltas"]:
            if d.startswith("SkyStatics"):
                seen.add("SkyStatics")
                if not mot_expected:
                    problems.append((fid, "unplanned SkyStatics change", d[:200]))
                continue
            m = pat.match(d)
            if not m:
                problems.append((fid, "unparsed delta", d[:200])); continue
            path, new, old = m.group("path"), m.group("new"), m.group("old")
            seen.add(path)
            if path not in exp:
                problems.append((fid, "UNPLANNED delta", d[:200])); continue
            if path.startswith("VisualEffectBegin") or path.startswith("VisualEffectEnd"):
                if round(float(new) * 255) != round(float(exp[path]) * 255 + 1e-3):
                    problems.append((fid, "value mismatch", path, new, exp[path]))
            elif new.strip() != exp[path]:
                problems.append((fid, "value mismatch", path, new, exp[path]))
            o = old_by_field.get(path)
            if isinstance(o, list) and old.strip() != f"{o[0]},{o[1]},{o[2]},0":
                problems.append((fid, "source old differs from design anchor", path, old, o))
        for path in exp:
            if path not in seen and not path.startswith("VisualEffectBegin") and not path.startswith("VisualEffectEnd"):
                problems.append((fid, "planned edit missing", path))
        if mot_expected and "SkyStatics" not in seen:
            problems.append((fid, "MoT statics missing"))

# VOLI values
with open(os.path.join(HERE, "voli_readback.jsonl"), encoding="utf-8") as f:
    next(f)
    for line in f:
        r = json.loads(line)
        got = {x["path"]: x.get("value") for x in r["fields"]}
        for k, v in VEXP[r["editorid"]].items():
            if abs(float(got[k]) - float(v)) > 1e-6:
                problems.append((r["editorid"], "VOLI field", k, got[k], v))
print("PROBLEMS:", len(problems))
for p in problems[:60]:
    print("  ", p)
