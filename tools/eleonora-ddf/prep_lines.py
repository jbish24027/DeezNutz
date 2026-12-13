"""DDF plan.json (census.py) -> lines.json: one entry per distinct spoken text, in the make_voice format."""
import json, os, re, collections
HERE = os.path.dirname(os.path.abspath(__file__))
plan = json.load(open(os.path.join(HERE, "plan.json"), encoding="utf-8"))
odd = collections.Counter()


def spoken_of(t):
    s = " ".join(t.replace("\n", " ").split())
    s = re.sub(r"\*[^*]+\*", "", s).strip()          # *action* stage directions are not spoken
    # DDF inserts the partner's name itself (partnerNameVoiceAt); Bella's pack records the line without it
    s = re.sub(r"^\{partnerName\}\s*,\s*", "", s)
    s = re.sub(r"\s*,\s*\{partnerName\}(?=[.!?,])", "", s)
    s = s.replace("{partnerName}", "").strip()
    if re.search(r"[<>\[\]{}*_~#]", s): odd[t] += 1
    if s and s[0].islower(): s = s[0].upper() + s[1:]
    if s and not re.search(r"[.!?…]$", s): s += "."
    return s


by = {}
for e in plan:
    s = spoken_of(e["text"])
    if not s.strip("."): odd["EMPTY " + e["text"]] += 1; continue
    by.setdefault(s, {"spoken": s, "records": []})["records"].append(e)
lines = list(by.values())
for n, e in enumerate(lines, 1): e["number"] = n
json.dump({"lines": lines}, open(os.path.join(HERE, "lines.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("spoken lines", len(lines), "slots", sum(len(e["records"]) for e in lines))
for k, v in odd.items(): print("  odd:", repr(k))
