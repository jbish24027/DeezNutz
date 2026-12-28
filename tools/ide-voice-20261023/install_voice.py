"""Encode the chosen Eleonora takes (manifest.json in an ELEONORA LINES folder) to .fuz with lips and add them to
the Eleonora DBReV pack under <plugin>/dbrev_line_<formid8>.fuz. Usage: install_voice.py "<folder name>" [--go]
Refuses while MO2 or the game runs. Dry run unless --go."""
import json, os, shutil, subprocess, sys, hashlib
FOLDER = sys.argv[1]
MAN = os.path.join(r"C:\1. AUTHORIA\Notes and Files\ELEONORA LINES", FOLDER, "manifest.json")
PACK = r"C:\1. AUTHORIA\mods\Eleonora DBReV\Sound\DBReV\eleonora"
BIN = r"D:\1. MOD STUFF\1. SKYRIM FILES\- 1 TOOLS\- DBReV crap\- DBReV\DBVReV\bin"
FFMPEG, XWMA, FACEFX, BMLFUZ, FONIX = (os.path.join(BIN, n) for n in ("ffmpeg.exe", "xWMAEncode.exe", "FaceFXWrapper.exe", "BmlFuzEncode.exe", "FonixData.cdf"))
ENC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "enc")
GO = "--go" in sys.argv
def run(cmd, timeout=120):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout, creationflags=subprocess.CREATE_NO_WINDOW)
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
if any(x in out for x in ("modorganizer.exe", "skyrimse.exe", "skse64_loader.exe")): sys.exit("MO2 or the game is running - stopped")
man = json.load(open(MAN, encoding="utf-8")); done = 0; nolip = []; log = []
for m in man:
    if m.get("skipped") or not m.get("best_file"): continue
    dest = os.path.join(PACK, m["plugin"], "dbrev_line_%s.fuz" % m["formid"])
    if not GO: print("would write", dest); continue
    fuz, lip_ok = encode(m["best_file"], m["spoken"])
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if os.path.exists(dest): shutil.copy2(dest, dest + ".bak-20261023")
    shutil.copy2(fuz, dest); done += 1
    if not lip_ok: nolip.append(dest)
    log.append({"dest": dest, "src": m["best_file"], "lip": lip_ok})
json.dump(log, open(os.path.join(os.path.dirname(MAN), "install_log.json"), "w", encoding="utf-8"), indent=1)
print("installed", done, "no-lip", len(nolip), ("DRY RUN" if not GO else ""))
