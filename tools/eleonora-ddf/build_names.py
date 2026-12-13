"""Install the DDF partner-name work into the staging FOMOD's DDF folder. Dry run unless --go.
- name clips -> Sound/.../PlayerVoices/Eleonora/<Base|Relationship>/PartnerNames/<EditorID>.fuz
                                                       and .../PartnerNames/<Plugin>/<local id>.fuz
  (DDF 3.1 looks in the folder of the line's own fuz + 'PartnerNames', by EditorID first, then plugin|local id)
- the 7 {partnerName} line fuz are replaced by the gapped versions (same paths as the voice json uses)
- a small dialogue pack re-lists those 7 line IDs (same text and topic conditions, copied from the official
  pack) with partnerNameVoiceAt, at a higher priority, so DDF knows where to splice the name in."""
import copy, glob, json, os, shutil, sys
sys.path.insert(0, r"D:\1. MOD STUFF\authoria-repo\tools\eleonora-hjertesten")
from stage_fomod_enc import encode

HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = r"C:\1. AUTHORIA\Notes and Files\ELEONORA LINES\11 - DDF NAMES"
DDF = r"C:\1. AUTHORIA\_staging\eleonora-fomod-20261024\Eleonora - Player Voice\DDF"
OFFICIAL = os.path.join(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else
                        r"C:\Users\User\AppData\Local\Temp\claude\13f6b3c3713f681a\ba6adb9e-1718-4ed8-b5dc-1b0984394a7b\scratchpad\ddfpacks\off_dlg",
                        "TMSDynamicDialogue", "Packs", "DDF_Official_Pack", "Dialogues")
GO = "--go" in sys.argv
names = json.load(open(os.path.join(NAMES, "names.json"), encoding="utf-8"))
lines = json.load(open(os.path.join(NAMES, "lines.json"), encoding="utf-8"))["lines"]
at = {l["id"]: l for l in lines}
plan = json.load(open(os.path.join(HERE, "plan.json"), encoding="utf-8"))
slot = {e["id"]: e for e in plan if e["id"] in at}
assert len(slot) == 7, slot.keys()

# 1. gapped line fuz, at the paths the Eleonora voice json already points to
folders = set()
for lid, l in at.items():
    parts = slot[lid]["ref_path"].split("/")
    rel = ["TMSDynamicDialogue", parts[1], "PlayerVoices", "Eleonora"] + parts[4:]
    dest = os.path.join(DDF, "Sound", *rel)
    folders.add(os.path.dirname(dest))
    if GO:
        fuz, _ = encode(l["wav"], l["spoken_for_lips"]); shutil.copy2(fuz, dest)
print("gapped lines", len(at), "| name folders", sorted(f.split("Eleonora\\")[-1] for f in folders))

# 2. name clips
n_files = 0
for nm in names:
    fuz = encode(nm["wav"], nm["spoken"])[0] if GO else None
    for npc in nm["npcs"]:
        plugin = npc["formid"].split(":", 1)[1]
        rt = npc["runtime"].upper()
        local = rt[-3:] if rt.startswith("FE") else rt[-6:]
        for folder in folders:
            targets = [os.path.join(folder, "PartnerNames", plugin, local + ".fuz")]
            if npc["editorid"]: targets.append(os.path.join(folder, "PartnerNames", npc["editorid"] + ".fuz"))
            for t in targets:
                n_files += 1
                if GO:
                    os.makedirs(os.path.dirname(t), exist_ok=True); shutil.copy2(fuz, t)
print("name clips", len(names), "| name files", n_files)

# 3. override dialogue pack
pack = {"pack": {"id": "eleonora.ddf.partnernames.001", "name": "Eleonora - partner name timing", "type": "dialogue",
                 "schemaVersion": "3.1", "priority": 100}, "DISABLED": False}
for p in glob.glob(os.path.join(OFFICIAL, "*.json")):
    j = json.load(open(p, encoding="utf-8-sig"))
    for key, topic in j.items():
        if not isinstance(topic, dict) or "lines" not in topic: continue
        keep = [l for l in topic["lines"] if l.get("id") in at]
        if not keep: continue
        t = copy.deepcopy(topic); t["lines"] = []
        for l in keep:
            l = copy.deepcopy(l); l["partnerNameVoiceAt"] = at[l["id"]]["partnerNameVoiceAt"]; t["lines"].append(l)
        pack[key] = t
got = sum(len(v["lines"]) for k, v in pack.items() if isinstance(v, dict) and "lines" in v)
print("override pack topics", [k for k in pack if k not in ("pack", "DISABLED")], "lines", got)
assert got == 7
if GO:
    p = os.path.join(DDF, "TMSDynamicDialogue", "Packs", "Eleonora_PartnerNames", "TMS_DD_Eleonora_PartnerNames.json")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(pack, open(p, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("WROTE" if GO else "dry run")
