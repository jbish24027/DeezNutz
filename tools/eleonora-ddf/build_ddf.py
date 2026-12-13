"""Build the Eleonora DDF player voice pack from the DDF manifest, and add a 'Dynamic Dialogue Framework (DDF)'
choice to the public FOMOD's framework page. Dry run unless --go. Touches only _staging.
Layout follows the official Bella / Vanilla Player Voice packs:
  Data/TMSDynamicDialogue/Packs/<pack>/Player_EleonoraVoice/<same json names>   (type=voice, one voiceProfile)
  Data/Sound/TMSDynamicDialogue/<root>/PlayerVoices/Eleonora/<part>/<same fuz names>"""
import json, os, shutil, sys
sys.path.insert(0, r"D:\1. MOD STUFF\authoria-repo\tools\eleonora-hjertesten")
from stage_fomod_enc import encode

HERE = os.path.dirname(os.path.abspath(__file__))
MAN = r"C:\1. AUTHORIA\Notes and Files\ELEONORA LINES\10 - DDF\manifest.json"
ROOT = r"C:\1. AUTHORIA\_staging\eleonora-fomod-20261024\Eleonora - Player Voice"
XML = os.path.join(ROOT, "fomod", "ModuleConfig.xml")
OUTDIR = os.path.join(ROOT, "DDF")
PROFILE, NAME = "eleonora.player", "Eleonora"
PACKDIR = {"DDF_Official_Pack": "DDF_Official_Pack", "NSFW1": "DDF_NSFW1_Pack"}
GO = "--go" in sys.argv

man = json.load(open(MAN, encoding="utf-8"))
plan = json.load(open(os.path.join(HERE, "plan.json"), encoding="utf-8"))
if len(man) != len(json.load(open(os.path.join(HERE, "lines.json"), encoding="utf-8"))["lines"]):
    sys.exit("manifest incomplete - stopped")

files = {}     # (packdir, voice_json) -> {"pack": ..., "voiceOverrides": {...}}
n_fuz = n_lip = 0
for m in man:
    fuz, lip_ok = encode(m["best_file"], m["spoken"]) if GO else (None, None)
    n_lip += bool(lip_ok)
    for r in m["records"]:
        parts = r["ref_path"].split("/")          # TMSDynamicDialogue/<root>/VoiceTypes/<vt>/<part>/<file>.fuz
        assert parts[0] == "TMSDynamicDialogue" and parts[2] == "VoiceTypes", r["ref_path"]
        rel = "/".join(["TMSDynamicDialogue", parts[1], "PlayerVoices", NAME] + parts[4:])
        key = (PACKDIR[parts[1]], r["voice_json"])
        f = files.setdefault(key, {"pack": {"id": r["targetPack"] + ".eleonora", "name": NAME, "type": "voice",
                                            "voiceProfile": PROFILE, "targetPack": r["targetPack"]},
                                   "DISABLED": False, "voiceOverrides": {}})
        f["voiceOverrides"].setdefault(r["id"], {})[r["field"]] = rel
        n_fuz += 1
        if GO:
            dest = os.path.join(OUTDIR, "Sound", *rel.split("/"))
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copy2(fuz, dest)
for (pd, vj), body in files.items():
    if GO:
        p = os.path.join(OUTDIR, "TMSDynamicDialogue", "Packs", pd, "Player_EleonoraVoice", vj)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        json.dump(body, open(p, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("voice jsons", len(files), "| fuz slots", n_fuz, "| lines with lips", n_lip if GO else "n/a")

xml = open(XML, encoding="utf-8").read()
if 'flag name="fw_ddf"' in xml:
    print("FOMOD already has the DDF choice - XML left alone"); sys.exit()
choice = ('<plugin name="Dynamic Dialogue Framework (DDF) - OStim scene lines"><description>Adds Eleonora as a player voice '
          'for Dynamic Dialogue Framework (OStim), covering the DDF Official Dialogue Pack and the DDF NSFW Dialogue Pack '
          'Vol.1 (971 lines, with lip sync). Install the dialogue pack(s) you use, then pick "Eleonora" under Player Voice '
          'Profile in DDF\'s SKSE Menu Framework page. Adult content. Pre-ticked when TMS_DynamicDialogue.esp is active. '
          'Can be ticked together with DBReV or DBVO.</description><image path="fomod\\images\\eleonora.jpg" />'
          '<conditionFlags><flag name="fw_ddf">On</flag></conditionFlags><typeDescriptor><dependencyType>'
          '<defaultType name="Optional"/><patterns><pattern><dependencies operator="And"><fileDependency '
          'file="TMS_DynamicDialogue.esp" state="Active"/></dependencies><type name="Recommended"/></pattern></patterns>'
          '</dependencyType></typeDescriptor></plugin>').replace("DDF's", "DDF&apos;s")
g = xml.index('<group name="Which player-voice framework do you use?"')
end = xml.index('</plugins>', g)
xml2 = xml[:end] + choice + xml[end:]
c = xml2.index('<patterns>', xml2.index('<conditionalFileInstalls>')) + len('<patterns>')
xml2 = xml2[:c] + ('<pattern><dependencies operator="And"><flagDependency flag="fw_ddf" value="On"/></dependencies>'
                   '<files><folder source="DDF" destination="" priority="0" /></files></pattern>') + xml2[c:]
if GO:
    shutil.copy2(XML, XML + ".bak-20261104-ddf")
    open(XML, "w", encoding="utf-8", newline="").write(xml2)
print(("WROTE" if GO else "dry run:") + " ModuleConfig.xml +%d chars" % (len(xml2) - len(xml)))
