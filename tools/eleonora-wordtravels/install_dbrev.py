"""Encodes the Skills of the Wild Eleonora wavs to fuz (with lips) and copies them into the user's DBReV pack."""
import json, os, shutil, subprocess, sys

BIN = r"D:\1. MOD STUFF\1. SKYRIM FILES\- 1 TOOLS\- DBVO crap\- DBReV\DBVReV\bin"
if not os.path.isdir(BIN):
    BIN = r"D:\1. MOD STUFF\1. SKYRIM FILES\- 1 TOOLS\- DBReV crap\- DBReV\DBVReV\bin"
FFMPEG, XWMA, FACEFX, BMLFUZ, FONIX = (os.path.join(BIN, n) for n in
    ("ffmpeg.exe", "xWMAEncode.exe", "FaceFXWrapper.exe", "BmlFuzEncode.exe", "FonixData.cdf"))
HERE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(HERE, "enc")
MAN = r"C:\1. AUTHORIA\Notes and Files\ELEONORA LINES\14 - WORD TRAVELS\manifest.json"
PLAN = os.path.join(HERE, "plan.json")
DEST = r"C:\1. AUTHORIA\mods\Eleonora DBReV\Sound\DBReV\eleonora\WordTravels.esp"

out = subprocess.run(["powershell", "-NoProfile", "-Command",
                      "Get-Process ModOrganizer,SkyrimSE -ErrorAction SilentlyContinue | ForEach-Object { $_.Name + '|' + $_.Path }"],
                     capture_output=True, text=True).stdout.lower()
ENC_ONLY = '--encode-only' in sys.argv
for line in ([] if ENC_ONLY else out.splitlines()):
    assert "skyrimse" not in line.split("|")[0] and "1. authoria" not in line, line


def run(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)
    return p.returncode, p.stdout.decode("utf-8", "replace")


os.makedirs(ENC, exist_ok=True)
if not ENC_ONLY: os.makedirs(DEST, exist_ok=True)
plan = {l["number"]: l for l in json.load(open(PLAN, encoding="utf-8"))["lines"]}
n = lips = 0
for m in json.load(open(MAN, encoding="utf-8")):
    base = os.path.join(ENC, "%04d" % m["number"])
    fuz, xwm, lip, w16 = base + ".fuz", base + ".xwm", base + ".lip", base + "_16k.wav"
    if os.path.exists(fuz):
        lips += os.path.exists(lip)
        for r in plan[m["number"]]["records"]:
            (ENC_ONLY or shutil.copy2(fuz, os.path.join(DEST, "dbrev_line_%s.fuz" % r["formid"]))); n += 1
        continue
    rc, o = run([XWMA, "/b", "48000", m["best_file"], xwm])
    assert rc == 0 and os.path.exists(xwm), o
    run([FFMPEG, "-y", "-i", m["best_file"], "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le", w16])
    text = " ".join(plan[m["number"]]["spoken"].replace('"', "").split())
    rc2, _ = run([FACEFX, "Skyrim", "USEnglish", FONIX, w16, lip, text])
    ok = rc2 == 0 and os.path.exists(lip) and os.path.getsize(lip) > 0
    rc, o = run([BMLFUZ, fuz, xwm, lip] if ok else [BMLFUZ, "-nolip", fuz, xwm])
    assert rc == 0 and os.path.exists(fuz), o
    lips += ok
    for r in plan[m["number"]]["records"]:
        (ENC_ONLY or shutil.copy2(fuz, os.path.join(DEST, "dbrev_line_%s.fuz" % r["formid"])))
        n += 1
print("fuz files installed", n, "| lines with lips", lips, "of", len(plan))
print('encode only' if ENC_ONLY else '%d files in %s' % (len(os.listdir(DEST)), DEST))
