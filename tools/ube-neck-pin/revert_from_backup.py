"""Restore every file in a _backups/<name>/ tree back into C:/1. AUTHORIA/mods, hash-verified.
Usage: python revert_from_backup.py "<backup dir>" [--dry]
Refuses to run while ModOrganizer.exe or SkyrimSE.exe is running."""
import sys, os, shutil, hashlib, subprocess
BK = sys.argv[1]; DRY = '--dry' in sys.argv
MODS = r'C:\1. AUTHORIA\mods'
tl = subprocess.run(['tasklist'], capture_output=True, text=True).stdout.lower()
if not DRY and ('modorganizer.exe' in tl or 'skyrimse.exe' in tl):
    sys.exit('REFUSED: MO2 or the game is running. Close both, then re-run.')
def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for c in iter(lambda: f.read(1 << 20), b''): h.update(c)
    return h.hexdigest()
n = same = 0
for root, _, files in os.walk(BK):
    for fn in files:
        src = os.path.join(root, fn); rel = os.path.relpath(src, BK); dst = os.path.join(MODS, rel)
        if not os.path.exists(dst): print('  MISSING in mods:', rel); continue
        if md5(src) == md5(dst): same += 1; continue
        n += 1
        if DRY: print('  would restore', rel); continue
        shutil.copy2(src, dst)
        if md5(src) != md5(dst): sys.exit('HASH MISMATCH after copy: ' + rel)
        print('  restored', rel)
print(f'{"DRY " if DRY else ""}done: {n} restored, {same} already identical')
