"""Merge the heavy-mode shard manifests into manifest.json and report (2026-11-12)."""
import json, os, glob, collections
OUT = r"C:\1. AUTHORIA\Notes and Files\ELEONORA LINES\12 - KINGGATH BARDS COLLEGE + SIGIL"
HERE = os.path.dirname(os.path.abspath(__file__))
m = {}
for p in [os.path.join(OUT, "manifest.json")] + sorted(glob.glob(os.path.join(OUT, "manifest.part*.json"))):
    for e in json.load(open(p, encoding="utf-8")): m[e["number"]] = e
want = {e["number"] for e in json.load(open(os.path.join(HERE, "plan.json"), encoding="utf-8"))["lines"]}
missing = sorted(want - set(m)); nofile = [n for n, e in m.items() if not os.path.isfile(e["best_file"])]
print("lines", len(m), "of", len(want), "| missing", len(missing), missing[:10], "| file missing", len(nofile))
print("flags", collections.Counter(f for e in m.values() for f in e["best_flags"]))
if not missing and not nofile:
    tmp = os.path.join(OUT, "manifest.json.tmp")
    json.dump([m[k] for k in sorted(m)], open(tmp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    os.replace(tmp, os.path.join(OUT, "manifest.json")); print("MERGED")
