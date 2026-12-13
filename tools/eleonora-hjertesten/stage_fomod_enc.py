"Shared fuz encoder (xWMA + FaceFX lips + BmlFuz), split out of stage_fomod.py 2026-11-04."
import os, subprocess, hashlib
BIN = r"D:\1. MOD STUFF\1. SKYRIM FILES\- 1 TOOLS\- DBVO crap\- DBReV\DBVReV\bin"
if not os.path.isdir(BIN):
    BIN = r"D:\1. MOD STUFF\1. SKYRIM FILES\- 1 TOOLS\- DBReV crap\- DBReV\DBVReV\bin"
FFMPEG, XWMA, FACEFX, BMLFUZ, FONIX = (os.path.join(BIN, n) for n in
    ("ffmpeg.exe", "xWMAEncode.exe", "FaceFXWrapper.exe", "BmlFuzEncode.exe", "FonixData.cdf"))
ENC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "enc")



def run(cmd, timeout=120):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout,
                       creationflags=subprocess.CREATE_NO_WINDOW)
    return p.returncode, p.stdout.decode("utf-8", "replace")


def encode(wav, text):
    os.makedirs(ENC, exist_ok=True)
    base = os.path.join(ENC, hashlib.md5((wav + "|" + text).encode()).hexdigest()[:12])
    fuz, xwm, lip, w16 = base + ".fuz", base + ".xwm", base + ".lip", base + "_16k.wav"
    if os.path.exists(fuz):
        return fuz, os.path.exists(lip)
    rc, out = run([XWMA, "/b", "48000", wav, xwm])
    if rc or not os.path.exists(xwm): raise RuntimeError("xWMAEncode failed: " + out)
    run([FFMPEG, "-y", "-i", wav, "-ar", "16000", "-ac", "1", "-sample_fmt", "s16", w16])
    rc2, _ = run([FACEFX, "Skyrim", "USEnglish", FONIX, w16, lip, " ".join(text.replace('"', "").split())], timeout=90)
    lip_ok = rc2 == 0 and os.path.exists(lip) and os.path.getsize(lip) > 0
    rc, out = run([BMLFUZ, fuz, xwm, lip] if lip_ok else [BMLFUZ, "-nolip", fuz, xwm])
    if rc or not os.path.exists(fuz): raise RuntimeError("BmlFuzEncode failed: " + out)
    return fuz, lip_ok


