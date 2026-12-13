"""Khajiit Will Follow (+ Vigilant / Forgotten City patches) and More to Say -> Eleonora line plan, 2026-11-24.
Reads lines.json (lines.py) -> plan.json: one entry per distinct SPOKEN text with every record that shows it."""
import json, os, re
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))

FIX = {  # name / pronoun tokens the voice cannot fill in
 "Sorry to disappoint, but I'm not a draugr. Name's <Alias=Player>. Who are you?": "Sorry to disappoint, but I'm not a draugr. Who are you?",
 "This one is just as furry as you. <Alias.PronounCap=Player> knows those looks.": "This one is just as furry as you. She knows those looks.",
 "This one is khajiit. <Alias.PronounCap=Player> is familiar. You...missed all of the fur perhaps?": "This one is khajiit. She is familiar. You... missed all of the fur perhaps?",
 "You have <alias=Follower>'s pelt. How did you get it?": "You have the pelt. How did you get it?",
 "<alias.pronounposobjCap=Follower> pelt gave you comfort?": "The pelt gave you comfort?",
 "I'm sorry. <Alias=Follower> needs it.": "I'm sorry. My friend needs it.",
 "Glad to have you back, <alias=KWFFollower>.": "Glad to have you back.",
 "No, sorry. I'm <Alias=Player>.": "No, sorry.",
}

def spoken_of(shown):
    t = FIX.get(shown.strip(), shown.strip())
    if re.fullmatch(r"\S+", t) and "_" in t: return None
    t = re.sub(r"\([^)]*\)", " ", t)
    t = re.sub(r"\[[^\]]*\]", " ", t)
    t = re.sub(r"My name is <Alias=Player>\.\s*", "", t)
    t = re.sub(r"<[^>]*>", " ", t)
    t = t.replace("*", "")                                      # *really* = emphasis in these mods, keep the word
    t = " ".join(t.split())
    if not re.search(r"[A-Za-z]", t): return None
    if not re.search(r"[.!?][\"']?$", t): t += "."
    return t

plan, skipped = {}, []
for d in json.load(open(os.path.join(HERE, "lines.json"), encoding="utf-8")):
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
kwf = {"khajiitwillfollow.esp", "kwfpatch_vigilant.esp", "kwfpatch_fc.esp"}
a = sum(1 for e in out if any(r["plugin"].lower() in kwf for r in e["records"]))
b = sum(1 for e in out if any(r["plugin"].lower() not in kwf for r in e["records"]))
print("spoken lines", len(out), "| KWF", a, "| MTS", b, "| records", sum(len(e["records"]) for e in out),
      "| skipped", Counter(s[3] for s in skipped), "| words", sum(len(e["spoken"].split()) for e in out))
for s in skipped:
    if s[3] != "master topic": print("  skip", s[:3])
odd = [e["records"][0]["shown_text"] for e in out if re.search(r"[<\[*]", e["records"][0]["shown_text"])]
print("markup lines", len(odd)); [print("  ", o) for o in odd[:25]]
