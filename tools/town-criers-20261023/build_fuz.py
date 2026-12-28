"""Encode the generated crier wavs to .fuz (xwm + lip) and place them in the crier patch mod folder.
Usage: build_fuz.py <scratch> [--go]   (dry run without --go; refuses while MO2/game run)
File name = <QuestEditorID>_<TopicEditorID>_<00 + 6-hex local INFO id>_<responseNumber>.fuz under
Sound\\Voice\\<patch plugin>\\<VoiceType>\\ (the convention the mod's own files follow)."""
import json, os, shutil, subprocess, sys, hashlib
S = sys.argv[1]; GO = "--go" in sys.argv
PLUGIN = "Authoria - Patch - Skyrim Town Criers.esp"
MOD = r"C:\1. AUTHORIA\mods\houseCARL - Authoria - Patch - Skyrim Town Criers"
BIN = r"D:\1. MOD STUFF\1. SKYRIM FILES\- 1 TOOLS\- DBReV crap\- DBReV\DBVReV\bin"
FFMPEG, XWMA, FACEFX, BMLFUZ, FONIX = (os.path.join(BIN, n) for n in ("ffmpeg.exe", "xWMAEncode.exe", "FaceFXWrapper.exe", "BmlFuzEncode.exe", "FonixData.cdf"))
ENC = os.path.join(S, "criers", "enc"); os.makedirs(ENC, exist_ok=True)
QUEST = {"WR": "TCWhiterunProclamation", "Sol": "TCSolitudeProclamation", "Wh": "TCWindhelmProclamation", "Rif": "TCRiftenProclamation"}
VOICE = {"WR": "FemaleDarkElf", "Sol": "MaleEvenToned", "Wh": "MaleBrute", "Rif": "FemaleYoungEager"}
def run(cmd, timeout=120):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout, creationflags=subprocess.CREATE_NO_WINDOW)
    return p.returncode, p.stdout.decode("utf-8", "replace")
def encode(wav, text):
    base = os.path.join(ENC, hashlib.md5((wav + "|" + text).encode()).hexdigest()[:12])
    fuz, xwm, lip, w16 = base + ".fuz", base + ".xwm", base + ".lip", base + "_16k.wav"
    for p in (fuz, xwm, lip, w16):
        if os.path.exists(p): os.remove(p)
    rc, out = run([XWMA, "/b", "48000", wav, xwm])
    if rc or not os.path.exists(xwm): raise RuntimeError("xWMAEncode failed: " + out)
    run([FFMPEG, "-y", "-i", wav, "-ar", "16000", "-ac", "1", "-sample_fmt", "s16", w16])
    rc2, _ = run([FACEFX, "Skyrim", "USEnglish", FONIX, w16, lip, " ".join(text.replace('"', "").split())], timeout=90)
    lip_ok = rc2 == 0 and os.path.exists(lip) and os.path.getsize(lip) > 0
    rc, out = run([BMLFUZ, fuz, xwm, lip] if lip_ok else [BMLFUZ, "-nolip", fuz, xwm])
    if rc or not os.path.exists(fuz): raise RuntimeError("BmlFuzEncode failed: " + out)
    return fuz, lip_ok
out = subprocess.run(["tasklist"], stdout=subprocess.PIPE).stdout.decode("utf-8", "replace").lower()
if any(x in out for x in ("modorganizer.exe", "skyrimse.exe", "skse64_loader.exe")): sys.exit("MO2 or the game is running - stopped")
# INFO editorid -> (local formid, topic editorid) from the compacted patch read-back
infos = {}
for line in open(os.path.join(S, "criers", "patch_records.jsonl"), encoding="utf-8"):
    r = json.loads(line)
    if r.get("type") != "DialogResponses": continue
    topic = next((f["value"] for f in r["fields"] if f["path"] == "*parent.EditorID"), None)
    infos[r["editorid"]] = (r["formid"].split(":")[0].upper(), topic)
results = json.load(open(os.path.join(S, "criers", "voice_results.json"), encoding="utf-8"))
log = []; nolip = []
for key, v in sorted(results.items()):
    fid, topic = infos[v["info_editorid"]]
    q = QUEST[v["city"]]
    name = "%s_%s_00%s_%d.fuz" % (q, topic[:25 - len(q)], fid, v["n"])  # quest + topic together = 25 chars (vanilla rule)
    dest = os.path.join(MOD, "Sound", "Voice", PLUGIN, VOICE[v["city"]], name)
    if not GO: print("would write", dest); continue
    fuz, lip_ok = encode(v["wav"], v["spoken"])
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copy2(fuz, dest)
    if not lip_ok: nolip.append(dest)
    log.append({"dest": dest, "src": v["wav"], "lip": lip_ok, "text": v["text"]})
json.dump(log, open(os.path.join(S, "criers", "fuz_log.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("written", len(log), "no-lip", len(nolip), ("DRY RUN" if not GO else ""))
