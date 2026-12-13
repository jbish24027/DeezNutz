"""KingGath Bards College + Sigil -> Eleonora line plan, 2026-11-11.
Reads bard_lines.json / spirit_lines.json (kg_lines.py) -> plan.json: one entry per distinct SPOKEN text,
with every record (plugin + FormID) that shows it. Tags in ( ) and name tokens are not spoken;
developer placeholder topics and pure-tag topics are skipped."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))

def spoken_of(shown):
    t = shown.strip()
    if re.fullmatch(r"\S+", t) and "_" in t: return None            # editor-ID placeholder
    t = re.sub(r"\([^)]*\)", " ", t)                                 # (Persuade) (50 gold) (Dramatic) ...
    t = re.sub(r"My name is <Alias=Player>\.\s*", "", t)
    t = re.sub(r"<[^>]*>", " ", t)
    t = re.sub(r"\*[^*]*\*", " ", t)                                 # *yawn*
    t = " ".join(t.split())
    if not re.search(r"[A-Za-z]", t): return None
    if not re.search(r"[.!?][\"']?$", t): t += "."
    return t

plan, skipped = {}, []
for n in ("bard", "spirit"):
    d = json.load(open(os.path.join(HERE, n + "_lines.json"), encoding="utf-8"))
    for r in d["rows"]:
        if r["override"]:
            skipped.append((d["plugin"], r["formid"], r["text"], "master topic")); continue
        s = spoken_of(r["text"])
        if s is None:
            skipped.append((d["plugin"], r["formid"], r["text"], "placeholder / tag only")); continue
        e = plan.setdefault(s.lower(), {"spoken": s, "records": []})
        e["records"].append({"plugin": d["plugin"], "formid": "00" + r["formid"], "type": r["type"], "shown_text": r["text"].strip()})
out = list(plan.values())
for i, e in enumerate(out, 1): e["number"] = i
json.dump({"lines": out, "skipped": skipped}, open(os.path.join(HERE, "plan.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
from collections import Counter
print("spoken lines", len(out), "| records", Counter(r["plugin"] for e in out for r in e["records"]), "| skipped", len(skipped),
      "| words", sum(len(e["spoken"].split()) for e in out))
