r"""Step 3: encode every banter wav for the plugin (local, parallel, resumable).
Follower lines -> .fuz with lips (xWMAEncode + FaceFXWrapper + BmlFuzEncode, the Carry Me chain).
Luna lines     -> .xwm (played by SNDR on the player; no lips).
Output tree = BSA source root: D:\BANTER BUILD\data\<dest from plan\voice_jobs.jsonl>.
Resumable: a job is skipped when its output is newer than its wav, so re-voiced wavs re-encode on the next run.
Usage: encode_all.py [workers]   Log: D:\BANTER BUILD\encode.log, failures in encode-fail.jsonl."""
import json, os, re, sys, subprocess, tempfile, time, glob
from multiprocessing import Pool

H = os.path.dirname(os.path.abspath(__file__))
ROOT = r"D:\BANTER BUILD\data"
LOG = r"D:\BANTER BUILD\encode.log"
FAIL = r"D:\BANTER BUILD\encode-fail.jsonl"
BIN = r"D:\1. MOD STUFF\1. SKYRIM FILES\- 1 TOOLS\- DBReV crap\- DBReV\DBVReV\bin"
FFMPEG, XWMA, FACEFX, BMLFUZ, FONIX = (os.path.join(BIN, n) for n in
    ("ffmpeg.exe", "xWMAEncode.exe", "FaceFXWrapper.exe", "BmlFuzEncode.exe", "FonixData.cdf"))
TMP = r"D:\BANTER BUILD\tmp"


def run(cmd, timeout=120):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout,
                       creationflags=subprocess.CREATE_NO_WINDOW)
    return p.returncode, p.stdout.decode("utf-8", "replace")


def spoken_text():
    out = {}
    for p in glob.glob(r"D:\BANTER VOICE\*\done.jsonl"):
        for ln in open(p, encoding="utf-8"):
            r = json.loads(ln)
            t = r.get("spoken") or r.get("text") or ""
            out[r["id"]] = re.sub(r"\s+", " ", t.replace("[sigh]", "").replace("[B OW1]", "bow")).strip(" ,")
    return out


def job(j):
    dest = os.path.join(ROOT, j["dest"])
    wav = j["wav"]
    try:
        if os.path.exists(dest) and os.path.getmtime(dest) >= os.path.getmtime(wav):
            return "skip", j
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        base = os.path.join(TMP, "%d_%s" % (os.getpid(), os.path.basename(dest).rsplit(".", 1)[0]))
        xwm = base + ".xwm"
        for p in (xwm, base + ".lip", base + "_16k.wav", base + ".fuz"):
            if os.path.exists(p): os.remove(p)
        rc, out = run([XWMA, "/b", "48000", wav, xwm])
        if rc or not os.path.exists(xwm):
            raise RuntimeError("xWMAEncode: " + out[-300:])
        if j["kind"] == "xwm":
            os.replace(xwm, dest)
            return "ok", j
        w16, lip, fuz = base + "_16k.wav", base + ".lip", base + ".fuz"
        run([FFMPEG, "-y", "-loglevel", "error", "-i", wav, "-ar", "16000", "-ac", "1", "-sample_fmt", "s16", w16])
        rc2, _ = run([FACEFX, "Skyrim", "USEnglish", FONIX, w16, lip, " ".join(j["say"].replace('"', "").split())], timeout=90)
        lip_ok = rc2 == 0 and os.path.exists(lip) and os.path.getsize(lip) > 0
        rc, out = run([BMLFUZ, fuz, xwm, lip] if lip_ok else [BMLFUZ, "-nolip", fuz, xwm])
        if rc or not os.path.exists(fuz):
            raise RuntimeError("BmlFuzEncode: " + out[-300:])
        os.replace(fuz, dest)
        for p in (xwm, lip, w16):
            if os.path.exists(p): os.remove(p)
        return ("ok" if lip_ok else "nolip"), j
    except Exception as e:
        return "fail:" + str(e)[:300], j


def main():
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    os.makedirs(TMP, exist_ok=True)
    say = spoken_text()
    jobs = []
    for ln in open(os.path.join(H, "plan", "voice_jobs.jsonl"), encoding="utf-8"):
        j = json.loads(ln)
        lid = os.path.basename(j["wav"])[:-4]
        j["say"] = say.get(lid, j["text"])
        jobs.append(j)
    t0, n = time.time(), {"ok": 0, "nolip": 0, "skip": 0, "fail": 0}
    with Pool(workers) as pool, open(LOG, "a", encoding="utf-8") as log, open(FAIL, "a", encoding="utf-8") as fl:
        log.write("== start %s, %d jobs, %d workers\n" % (time.strftime("%H:%M"), len(jobs), workers)); log.flush()
        for i, (st, j) in enumerate(pool.imap_unordered(job, jobs, chunksize=8), 1):
            k = st.split(":")[0]
            n[k] += 1
            if k == "fail":
                fl.write(json.dumps({"wav": j["wav"], "dest": j["dest"], "err": st}) + "\n"); fl.flush()
            if i % 1000 == 0 or i == len(jobs):
                log.write("%s %d/%d %s %.0fs\n" % (time.strftime("%H:%M"), i, len(jobs), n, time.time() - t0)); log.flush()
        log.write("== DONE %s %s\n" % (time.strftime("%H:%M"), n))


if __name__ == "__main__":
    main()
