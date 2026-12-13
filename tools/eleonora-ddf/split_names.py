"""Split the DDF partner-name work out of the main DDF option into its own FOMOD folder 'DDFNames'
(experimental, unticked). Main DDF option gets the normal, un-gapped 7 name lines back. Dry run unless --go.
Touches only the staging FOMOD."""
import json, os, shutil, sys
sys.path.insert(0, r"D:\1. MOD STUFF\authoria-repo\tools\eleonora-hjertesten")
from stage_fomod_enc import encode

ROOT = r"C:\1. AUTHORIA\_staging\eleonora-fomod-20261111\Eleonora - Player Voice"
DDF, NM = os.path.join(ROOT, "DDF"), os.path.join(ROOT, "DDFNames")
MAN = r"C:\1. AUTHORIA\Notes and Files\ELEONORA LINES\10 - DDF\manifest.json"
GO = "--go" in sys.argv
if os.path.exists(NM): sys.exit("DDFNames already exists - stopped")

moves = [os.path.join("TMSDynamicDialogue", "Packs", "Eleonora_PartnerNames")]
V = os.path.join("Sound", "TMSDynamicDialogue", "DDF_Official_Pack", "PlayerVoices", "Eleonora")
moves += [os.path.join(V, p, "PartnerNames") for p in ("Base", "Relationship")]
for m in moves:
    assert os.path.isdir(os.path.join(DDF, m)), m
    print("move", m)
    if GO:
        os.makedirs(os.path.dirname(os.path.join(NM, m)), exist_ok=True)
        shutil.move(os.path.join(DDF, m), os.path.join(NM, m))

n = 0
for e in json.load(open(MAN, encoding="utf-8")):
    for r in e["records"]:
        if ".name." not in r["id"] or "{partnerName}" not in r["text"]: continue
        parts = r["ref_path"].split("/")
        rel = os.path.join("Sound", "TMSDynamicDialogue", parts[1], "PlayerVoices", "Eleonora", *parts[4:])
        src = os.path.join(DDF, rel); assert os.path.isfile(src), src
        n += 1; print("line", r["id"], "|", e["spoken"])
        if GO:
            os.makedirs(os.path.dirname(os.path.join(NM, rel)), exist_ok=True)
            shutil.move(src, os.path.join(NM, rel))          # gapped version -> names option
            fuz, lip = encode(e["best_file"], e["spoken"]); assert lip
            shutil.copy2(fuz, src)                            # normal version -> main option
assert n == 7, n
print("WROTE" if GO else "dry run")
