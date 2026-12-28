"""Encode the Carry Me wavs to .fuz (with lips) and install:
  NPC lines -> mods\\houseCARL - Authoria - Carry Me\\Sound\\Voice\\Authoria - Carry Me.esp\\<voicetype>\\<quest10>_<topic15>_<formid>_1.fuz
  Luna's two answers -> Eleonora DBReV pack (dbrev_line_<formid>.fuz + dialogue_ref.txt)
  + the compiled quest script. Refuses while MO2 or the game runs. Dry run unless --go."""
import json, os, shutil, subprocess, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lines import L

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN = "Authoria - Carry Me.esp"
MOD = r"C:\1. AUTHORIA\mods\houseCARL - Authoria - Carry Me"
PACK = r"C:\1. AUTHORIA\mods\Eleonora DBReV\Sound\DBReV\eleonora"
MAN = r"C:\1. AUTHORIA\Notes and Files\CARRY ME VOICES\manifest.json"
BIN = r"D:\1. MOD STUFF\1. SKYRIM FILES\- 1 TOOLS\- DBReV crap\- DBReV\DBVReV\bin"
FFMPEG, XWMA, FACEFX, BMLFUZ, FONIX = (os.path.join(BIN, n) for n in
    ("ffmpeg.exe", "xWMAEncode.exe", "FaceFXWrapper.exe", "BmlFuzEncode.exe", "FonixData.cdf"))
ENC = os.path.join(HERE, "enc")
GO = "--go" in sys.argv
VT = {"Kaidan": "KaiVoice", "Val Serano": "AX_ValVoice", "Gore": "HD1GoreVoice"}
TAG = {"Kaidan": "K", "Val Serano": "V", "Gore": "G"}
PBR_Q = "00PBR_Control"
STYLE_TOPIC = {"back": "00PBR_StylePiggyback", "arms": "00PBR_StyleBridal", "chest": "00PBR_StyleFront", "shoulders": "00PBR_StyleShoulder"}


def run(cmd, timeout=120):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout,
                       creationflags=subprocess.CREATE_NO_WINDOW)
    return p.returncode, p.stdout.decode("utf-8", "replace")


def encode(wav, text):
    os.makedirs(ENC, exist_ok=True)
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
if any(x in out for x in ("modorganizer.exe", "skyrimse.exe", "skse64_loader.exe")):
    sys.exit("MO2 or the game is running - stopped")

ID = {}
for ln in open(os.path.join(HERE, "created_esl.jsonl"), encoding="utf-8"):
    r = json.loads(ln)
    if r.get("editorid") and r.get("formid", "").endswith(PLUGIN):
        ID[r["editorid"]] = r["formid"].split(":")[0]
man = json.load(open(MAN, encoding="utf-8"))

jobs = []   # (dest, wav, text, ref_line or None)
for lid, sp, slot, tag, extra, text in L:
    wav, spoken = man[lid]["wav"], man[lid]["spoken"]
    if slot == "LUNA":
        infos = ["AuthCarry_Yes"] if extra == "yes" else ["AuthCarry_No_K29", "AuthCarry_No_K30"]
        for e in infos:
            fid = "00" + ID[e].upper()
            jobs.append((os.path.join(PACK, PLUGIN, "dbrev_line_%s.fuz" % fid), wav, spoken, "%s | %s | %s" % (PLUGIN, fid, text)))
        continue
    if slot in ("ASK", "DOWN"):
        edid, q, t = "AuthCarry_%s_%s" % ("Ask" if slot == "ASK" else "Down", lid), PBR_Q, "00PBR_Request"
    elif slot == "STYLE":
        edid, q, t = "AuthCarry_Style_%s_%s" % (extra, TAG[sp]), PBR_Q, STYLE_TOPIC[extra]
    elif slot in ("HURT", "TIRED"):
        edid, q, t = "AuthCarry_Offer_" + lid, "AuthCarryMe", "AuthCarryHello"
    else:
        edid, q, t = "AuthCarry_No_" + lid, "AuthCarryMe", "AuthCarryNo"
    name = "%s_%s_%s_1.fuz" % (q, t[:25 - len(q)], "00" + ID[edid].upper())
    jobs.append((os.path.join(MOD, "Sound", "Voice", PLUGIN, VT[sp], name), wav, spoken, None))

refs, nolip = [], 0
for dest, wav, text, ref in jobs:
    fuz, lip_ok = encode(wav, text)
    nolip += not lip_ok
    print(("GO " if GO else "DRY ") + "%s  lips=%s" % (dest.replace(r"C:\1. AUTHORIA\mods" + "\\", ""), lip_ok))
    if GO:
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copy2(fuz, dest)
        if ref: refs.append(ref)
if GO:
    os.makedirs(os.path.join(MOD, "Scripts", "Source"), exist_ok=True)
    shutil.copy2(os.path.join(HERE, "build", "Scripts", "AuthCarryMeQuest.pex"), os.path.join(MOD, "Scripts"))
    shutil.copy2(os.path.join(HERE, "src", "AuthCarryMeQuest.psc"), os.path.join(MOD, "Scripts", "Source"))
    if refs:
        ref = os.path.join(PACK, "dialogue_ref.txt")
        raw = open(ref, "rb").read()
        nl = "\r\n" if b"\r\n" in raw else "\n"
        with open(ref, "ab") as f:
            if raw and not raw.endswith(nl.encode()): f.write(nl.encode())
            f.write((nl.join(refs) + nl).encode("utf-8"))
print(("installed " if GO else "dry run ") + "%d files, %d without lips" % (len(jobs), nolip))
