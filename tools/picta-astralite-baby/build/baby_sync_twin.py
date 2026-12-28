"""Mirror the baby E11 fork's enbseries.ini + 4 .fx.ini into the baby Root twin (run after any in-game Effects 11 Save
made in the baby, and last in every update). Default = report only; --write copies (MO2 + game must be closed)."""
import hashlib, os, shutil, subprocess, sys

FORK = r"C:\1. AUTHORIA\mods\Authoria - Picta x Astralite - E11"
TWIN = r"C:\1. AUTHORIA\mods\Authoria - Picta x Astralite - Root twin\Root"
FILES = ["enbseries.ini", r"enbseries\enbadaptation.fx.ini", r"enbseries\enbbloom.fx.ini", r"enbseries\enbeffect.fx.ini",
         r"enbseries\enbeffectpostpass.fx.ini"]


def md5(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()


write = "--write" in sys.argv
if write:
    out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
    running = [n for n in ("modorganizer", "skyrimse", "skse64", "usvfs") if n in out]
    if running:
        sys.exit(f"STOP: running {running}")
stale = 0
for rel in FILES:
    a, b = os.path.join(FORK, rel), os.path.join(TWIN, rel)
    same = os.path.exists(b) and md5(a) == md5(b)
    if not same:
        stale += 1
        if write:
            shutil.copy2(a, b)
    print(("in sync " if same else ("COPIED  " if write else "STALE   ")) + rel)
print(f"{stale} file(s) {'copied' if write else 'out of sync'}")
