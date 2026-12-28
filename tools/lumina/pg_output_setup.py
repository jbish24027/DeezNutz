# LUMINA gets its own PGPatcher output. 2026-12-20. MO2 + game closed.
#   python pg_output_setup.py setup      one-time: backup, new folder, modlists, retarget
#   python pg_output_setup.py target lumina|pbr     switch PGPatcher's output folder later
import os, shutil, subprocess, sys
R = r"C:\1. AUTHORIA"; M = R + r"\mods"; P = R + r"\profiles"
PBR = "Authoria - PG Output - PBR"; LUM = "Authoria - PG Output - LUMINA"
CFG = R + r"\tools\PGPatcher-1.2.0\cfg\settings.json"; BAK = R + r"\_lane-state\pg-output-pbr-backup-20261220"
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer.exe" not in out and "skyrimse.exe" not in out and "pgpatcher.exe" not in out, "MO2, the game or PGPatcher is running"
def count(d): return sum(len(f) for _, _, f in os.walk(d))
def target(name):
    t = open(CFG, encoding="utf-8").read(); esc = lambda n: (M + "\\" + n).replace("\\", "\\\\")
    cur = [n for n in (PBR, LUM) if '"dir": "%s"' % esc(n) in t]; assert len(cur) == 1, cur
    if cur[0] != name:
        t = t.replace('"dir": "%s"' % esc(cur[0]), '"dir": "%s"' % esc(name)); open(CFG, "w", encoding="utf-8", newline="").write(t)
    print("PGPatcher output ->", name)
if sys.argv[1] == "target": target({"lumina": LUM, "pbr": PBR}[sys.argv[2]]); sys.exit(0)
src = os.path.join(M, PBR); n0 = count(src)
if not os.path.exists(BAK): shutil.copytree(src, BAK)
assert count(BAK) == n0; print("backup ok", n0, "files ->", BAK)
dst = os.path.join(M, LUM); assert not os.path.exists(dst)
shutil.copytree(src, dst); assert count(dst) == n0
open(os.path.join(dst, "meta.ini"), "w", encoding="utf-8", newline="\r\n").write("[General]\ngameName=SkyrimSE\nmodid=0\nversion=\ncomments=PGPatcher output for the LUMINA profile only. Seeded from the PBR output 2026-12-20 so its plugins keep their slots until the first run.\n\n[installedFiles]\nsize=0\n")
print("created", LUM)
for prof in sorted(os.listdir(P)):
    f = os.path.join(P, prof, "modlist.txt")
    if not os.path.isfile(f): continue
    ls = open(f, "rb").read().split(b"\n"); res = []; hit = 0
    for l in ls:
        b = l.rstrip(b"\r"); eol = l[len(b):]
        if b[1:] == PBR.encode():
            hit += 1
            if prof == "LUMINA": res.append(b"+" + LUM.encode() + eol); l = b"-" + PBR.encode() + eol
            else: res.append(b"-" + LUM.encode() + eol)
        res.append(l)
    assert hit == 1, (prof, hit)
    shutil.copy2(f, f + ".bak-pglumina-20261220"); open(f, "wb").write(b"\n".join(res)); print("modlist", prof)
shutil.copy2(CFG, CFG + ".bak-pglumina-20261220"); target(LUM)
