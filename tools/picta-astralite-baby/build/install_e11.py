"""Install (or with --update, refresh) the baby's E11 fork + Root twin from a verified stage branch.

Usage: python -I -B install_e11.py <branch> [--update]
  <branch> = alive | newly_on | alive_full | newly_on_full (stage built by design/finalize/build_stage2.py, VERIFY PASS)
  default : target mod folders must not exist; whole trees copied, md5-verified.
  --update: rewrite only files whose md5 differs from the stage; the baby twin keeps its own Root/enbcache/extexternal.sc.
"""
import hashlib, json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
STAGE = os.path.normpath(os.path.join(HERE, "..", "design", "finalize", "stage"))
MODS = r"C:\1. AUTHORIA\mods"
NAMES = ["Authoria - Picta x Astralite - E11", "Authoria - Picta x Astralite - Root twin"]
KEEP = os.path.normcase(os.path.join("Root", "enbcache", "extexternal.sc"))
LP = "\\\\?\\"


def md5(p):
    return hashlib.md5(open(LP + p, "rb").read()).hexdigest()


def walk(base):
    for dp, _, fn in os.walk(LP + base):
        for f in fn:
            p = os.path.join(dp, f)[len(LP):]
            yield os.path.relpath(p, base), p


branch = sys.argv[1]
update = "--update" in sys.argv
rep = json.load(open(os.path.join(HERE, "..", "design", "finalize", f"stage_report_{branch}.json")))
assert rep["verify"] == "PASS", rep["verify"]
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
running = [n for n in ("modorganizer", "skyrimse", "skse64", "usvfs") if n in out]
if running:
    sys.exit(f"STOP: running {running}")

if update and "--discard-edits" not in sys.argv:
    chk = subprocess.run([sys.executable, "-I", "-B", os.path.join(HERE, "fork_state.py"), "check"], capture_output=True, text=True)
    if chk.returncode != 0:
        print(chk.stdout)
        sys.exit("STOP: the installed fork/twin changed since the last install (in-game Effects 11 saves?). Capture them first, "
                 "or re-run with --discard-edits to overwrite them.")

for name in NAMES:
    src, dst = os.path.join(STAGE, branch, name), os.path.join(MODS, name)
    if not update and os.path.exists(dst):
        sys.exit(f"STOP: {dst} exists (use --update)")
    n_written = 0
    for rel, sp in walk(src):
        dp = os.path.join(dst, rel)
        if update and name.endswith("Root twin") and os.path.normcase(rel) == KEEP and os.path.exists(LP + dp):
            continue
        if update and os.path.exists(LP + dp) and md5(dp) == md5(sp):
            continue
        os.makedirs(LP + os.path.dirname(dp), exist_ok=True)
        shutil.copy2(LP + sp, LP + dp)
        n_written += 1
    bad = [rel for rel, sp in walk(src)
           if not (update and name.endswith("Root twin") and os.path.normcase(rel) == KEEP)
           and md5(os.path.join(dst, rel)) != md5(sp)]
    assert not bad, bad
    meta = os.path.join(dst, "meta.ini")
    if not os.path.exists(meta):
        open(meta, "w", encoding="utf-8", newline="\r\n").write(
            f"[General]\ngameName=SkyrimSE\nmodid=0\nversion=1.0\ncomments=Picta x Astralite baby ({branch}). Built by "
            f"_tools\\picta-astralite-baby. Enabled only in DEEZ CS NUTZ - PICTA x ASTRALITE.\nnotes=\ncategory=\"-1,\"\n")
    print(f"{name}: {n_written} files written, md5 == stage ({branch})")
open(os.path.join(HERE, "installed_branch.txt"), "w").write(branch + "\n")
# keep the stage manifest out of the game's Data folder
for name in NAMES:
    m = os.path.join(MODS, name, "manifest.json")
    if os.path.exists(m):
        shutil.move(m, os.path.join(HERE, f"stage_manifest_{branch}_{name.split(' - ')[-1].replace(' ', '_')}.json"))
subprocess.run([sys.executable, "-I", "-B", os.path.join(HERE, "baby_sync_twin.py"), "--write"], check=True)
subprocess.run([sys.executable, "-I", "-B", os.path.join(HERE, "fork_state.py"), "record"], check=True)
