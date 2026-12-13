"""Which DDF lines does a PLAYER voice pack cover? Uses the official 'Vanilla Player Voices' packs
(one voice-type folder) as the authoritative slot list, and pulls each slot's text from the dialogue packs.
Writes plan.json: one entry per (targetPack, source json, line id, voice field) with text."""
import json, os, sys, glob, re, collections

R = sys.argv[1]            # folder holding off_dlg, nsfw_dlg, off_vanvoice, nsfw_vanvoice
OUT = sys.argv[2]
load = lambda p: json.load(open(p, encoding="utf-8-sig"))

# 1. every text-bearing node in the dialogue packs, by id
texts = {}
def walk(node, packid, src):
    if isinstance(node, dict):
        if "id" in node and isinstance(node["id"], str):
            for k, v in node.items():
                if isinstance(v, str) and k in ("text", "question", "answer", "questionText", "answerText"):
                    texts[(node["id"], k)] = (v, packid, src)
        for v in node.values(): walk(v, packid, src)
    elif isinstance(node, list):
        for v in node: walk(v, packid, src)
for d in ("off_dlg", "nsfw_dlg"):
    for p in glob.glob(os.path.join(R, d, "**", "*.json"), recursive=True):
        j = load(p)
        if j.get("pack", {}).get("type") != "dialogue": continue
        walk(j, j["pack"]["id"], os.path.basename(p))

# 2. slots from one female vanilla voice type in each player-voice pack
FIELD_TEXT = {"voice": "text", "voiceFemale": "text", "voiceMale": "text",
              "questionVoice": "question", "questionVoiceFemale": "question", "questionVoiceMale": "question",
              "answerVoice": "answer", "answerVoiceFemale": "answer", "answerVoiceMale": "answer"}
plan, missing, fields = [], [], collections.Counter()
for d in ("off_vanvoice", "nsfw_vanvoice"):
    vt = sorted(glob.glob(os.path.join(R, d, "**", "PlayerVoices", "*Female*"), recursive=True))
    vt = [v for v in vt if os.path.isdir(v)][0]
    print(d, "reference voice type:", os.path.basename(vt))
    for p in sorted(glob.glob(os.path.join(vt, "*.json"))):
        j = load(p)
        for lid, slots in j["voiceOverrides"].items():
            for field, path in slots.items():
                if "Male" in field and "Female" not in field: continue
                fields[field] += 1
                tk = FIELD_TEXT.get(field, "text")
                t = texts.get((lid, tk)) or texts.get((lid, "text"))
                if not t: missing.append((os.path.basename(p), lid, field)); continue
                plan.append({"targetPack": j["pack"]["targetPack"], "voice_json": os.path.basename(p),
                             "id": lid, "field": field, "text": t[0], "dialogue_json": t[2],
                             "ref_path": path})
uniq = collections.Counter(e["text"] for e in plan)
json.dump(plan, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("fields", dict(fields))
print("slots", len(plan), "distinct texts", len(uniq), "missing text", len(missing), missing[:5])
print("by pack", collections.Counter(e["targetPack"] for e in plan))
print("sample", [e["text"] for e in plan[::max(1, len(plan)//8)]][:8])
