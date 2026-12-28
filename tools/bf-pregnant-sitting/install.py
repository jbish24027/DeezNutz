"""Install the staged 'Authoria - BF Pregnant Sitting' mod into PICTA + HPH.
Refuses to run while MO2 or Skyrim is open. Backs up each modlist.txt first and keeps
its line endings. The mod goes directly above '+Beeing Female NG' (no plugin, so
plugins.txt / loadorder.txt / plugingroups are untouched)."""
import os, shutil, subprocess, sys, time

ROOT = r"C:\1. AUTHORIA"
MOD = "Authoria - BF Pregnant Sitting"
STAGE = os.path.join(ROOT, r"_tools\bf-pregnant-sitting\stage", MOD)
PROFILES = ["DEEZ CS NUTZ - PICTA", "Authoria - Preset Studio - HPH"]
ANCHOR = "+Beeing Female NG"

tasks = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
for p in ("modorganizer.exe", "skyrimse.exe", "skse64_loader.exe"):
    if p in tasks:
        sys.exit(f"ABORT: {p} is running")

dst = os.path.join(ROOT, "mods", MOD)
if os.path.exists(dst):
    sys.exit("ABORT: mod folder already exists")
shutil.copytree(STAGE, dst)
with open(os.path.join(dst, "meta.ini"), "w", encoding="utf-8", newline="\r\n") as f:
    f.write("[General]\ngameName=SkyrimSE\nmodid=0\nversion=1.0.0\ncomments=Player uses MFSAO hands-in-lap sitting poses in Beeing Female 2nd/3rd trimester\n")

stamp = time.strftime("%Y%m%d-%H%M%S")
for prof in PROFILES:
    path = os.path.join(ROOT, "profiles", prof, "modlist.txt")
    raw = open(path, "rb").read()
    nl = b"\r\n" if b"\r\n" in raw else b"\n"
    lines = raw.decode("utf-8").split(nl.decode())
    if any(l[1:] == MOD for l in lines if l):
        print(prof, "already listed"); continue
    idx = lines.index(ANCHOR)
    shutil.copy2(path, path + f".bak-pre-bf-pregnant-sitting-{stamp}")
    lines.insert(idx, "+" + MOD)
    open(path, "wb").write(nl.decode().join(lines).encode("utf-8"))
    print(prof, "inserted at line", idx + 1)
