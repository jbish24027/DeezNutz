"""Install Azurite Enhanced (FOMOD: recommended edited sun, 4K clouds, MoT patch, Sunsets patch) and Alluring Sunsets
into the AZURITE E11 TEST profile only. Lists edited at exact slots, per-line endings kept. Run with MO2 + game closed."""
import os, shutil, subprocess, sys

R = r"C:\1. AUTHORIA"
P = R + r"\profiles\DEEZ CS NUTZ - AZURITE E11 TEST"
STAGE = sys.argv[1]
TAG = ".bak-pre-azurite-enh-20261030"
AZ = "[NoDelete] Azurite Weathers III"
ENH = "Azurite Weathers III - Enhanced"
SUN = "Azurite Weathers - Alluring Sunsets and Sunrises"
NEW_PLUGINS = ["Azurite Sunsets.esp", "Azurite Weathers III - Enhanced.esp",
               "Azurite Weathers III - Enhanced - Mists of Tamriel patch.esp",
               "Azurite Weathers III - Enhanced - Azurite Sunsets patch.esp"]
GROUP = "Visuals - Seasons and Landscape"

tl = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert not any(x in tl for x in ("modorganizer.exe", "skyrimse.exe", "skse64_loader")), "MO2 or game is running"

def rl(fn): return open(fn, "rb").read().splitlines(keepends=True)
def txt(l): return l.rstrip(b"\r\n").decode("utf-8", "replace")
def end(l): return l[len(l.rstrip(b"\r\n")):] or b"\n"
def mk(t, e): return t.encode("utf-8") + e

# ---- mod folders
for n in (ENH, SUN): assert not os.path.exists(os.path.join(R, "mods", n)), "already exists: " + n
src = os.path.join(STAGE, "alluring", SUN)
shutil.copytree(src, os.path.join(R, "mods", SUN))
e = os.path.join(STAGE, "enhanced"); dst = os.path.join(R, "mods", ENH); os.makedirs(dst)
for f in ("Azurite Weathers III - Enhanced.esp", "Azurite Weathers III - Enhanced.ini"):
    shutil.copy2(os.path.join(e, "payload", f), dst)
shutil.copytree(os.path.join(e, "payload", "textures"), os.path.join(dst, "textures"))
for opt in ("edited-sun", "4k-clouds"):
    shutil.copytree(os.path.join(e, "options", opt, "textures"), os.path.join(dst, "textures"), dirs_exist_ok=True)
for f in NEW_PLUGINS[2:]: shutil.copy2(os.path.join(e, "options", f), dst)
open(os.path.join(dst, "meta.ini"), "w", newline="\r\n").write(
    "[General]\ngameName=SkyrimSE\nmodid=150269\nversion=1.3.1\nnewestVersion=1.3.1\n"
    "installationFile=Azurite Weathers III - Enhanced-150269-1-3-1-1757459029.7z\nrepository=Nexus\n"
    "comments=FOMOD: Edited Sun (recommended), 4K Clouds, MoT patch, Alluring Sunsets patch; Darker Nights skipped\n")

# ---- profile lists
for f in ("modlist.txt", "plugins.txt", "loadorder.txt", "plugingroups.txt"):
    shutil.copy2(os.path.join(P, f), os.path.join(P, f + TAG))

mp = os.path.join(P, "modlist.txt"); out = []; done = False
for ln in rl(mp):
    if txt(ln) == "+" + AZ:
        out += [mk("+" + ENH, end(ln)), mk("+" + SUN, end(ln))]; done = True
    out.append(ln)
assert done; open(mp, "wb").write(b"".join(out))

def after(fn, anchor, names):
    res = []; done = False
    for ln in rl(fn):
        res.append(ln)
        if txt(ln) == anchor:
            res += [mk(n, end(ln)) for n in names]; done = True
    assert done, fn
    open(fn, "wb").write(b"".join(res))
after(os.path.join(P, "plugins.txt"), "*Azurite Weathers III.esp", ["*" + n for n in NEW_PLUGINS])
after(os.path.join(P, "loadorder.txt"), "Azurite Weathers III.esp", NEW_PLUGINS)

gp = os.path.join(P, "plugingroups.txt"); lines = rl(gp); todo = sorted(NEW_PLUGINS, key=str.lower); res = []
for ln in lines:
    s = txt(ln)
    while todo and s and not s.startswith("#") and s.lower() > (todo[0] + "|").lower():
        res.append(mk(todo.pop(0) + "|" + GROUP, end(ln)))
    res.append(ln)
for n in todo: res.append(mk(n + "|" + GROUP, b"\r\n"))
open(gp, "wb").write(b"".join(res))
print("installed; backups", TAG)
