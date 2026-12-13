"""Hjertesten Hall -> Eleonora line plan, 2026-11-04.
Reads hj_lines.json (every DIAL FULL / INFO RNAM player text in dt_hjertesten hall.esp)
and writes plan.json: one entry per distinct SPOKEN text, with every FormID that shows it.
Game tags like (250) / (persuade) are not spoken; pure labels and name-alias lines are skipped."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN = "DT_Hjertesten Hall.esp"
rows = json.load(open(os.path.join(HERE, "hj_lines.json"), encoding="utf-8"))["rows"]

SKIP = {"(take as prisoner)", "(remain silent)", "DTFollowerHousesSharedInfos", "Fix NPC's Vendor Status"}
FIX = {  # shown text (tags removed) -> what she says
    "Great work with the farm! Any new harvests for me": "Great work with the farm! Any new harvests for me?",
    "There's a cave in the property I want to turn it into a treasure room.":
        "There's a cave on the property. I want to turn it into a treasure room.",
    "Guards Armor": "Guard armor.",
    "Hjertesten's Guard Armor": "Hjertesten's guard armor.",
}


def spoken_of(shown):
    t = shown.strip()
    if t in SKIP or re.fullmatch(r"For <Alias=[^>]+>\.", t):
        return None
    t = re.sub(r"<Alias[^>]*>\s*", "", t)                  # leading spouse name tag
    t = re.sub(r"\s*\((?:[\d,]+(?: septims)?|persuade|intimidate|bribe)\)\s*$", "", t, flags=re.I)
    t = FIX.get(t, t).strip()
    if not re.search(r"[.!?]$", t):
        t += "."
    return t


plan, skipped = {}, []
for r in rows:
    if r["override"]:
        skipped.append((r["formid"], r["text"], "vanilla topic, already voiced")); continue
    s = spoken_of(r["text"])
    if s is None:
        skipped.append((r["formid"], r["text"], "label / name line")); continue
    e = plan.setdefault(s, {"spoken": s, "records": []})
    e["records"].append({"plugin": PLUGIN, "formid": "00" + r["formid"], "type": r["type"], "shown_text": r["text"]})

out = list(plan.values())
for n, e in enumerate(out, 1):
    e["number"] = n
json.dump({"lines": out, "skipped": skipped}, open(os.path.join(HERE, "plan.json"), "w", encoding="utf-8"),
          indent=1, ensure_ascii=False)
print("spoken lines", len(out), "records", sum(len(e["records"]) for e in out), "skipped", len(skipped))
for s in skipped: print("  skip", s)
