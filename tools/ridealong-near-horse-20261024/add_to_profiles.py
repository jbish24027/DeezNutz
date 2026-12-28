"""Enable 'houseCARL - Authoria - Ride Along Near Horse' in PICTA + HPH (2026-10-24), plugin right after RideAlong.esp."""
import os, shutil, subprocess, sys
out = subprocess.run(["tasklist"], stdout=subprocess.PIPE).stdout.decode("utf-8", "replace").lower()
if any(x in out for x in ("modorganizer.exe", "skyrimse.exe", "skse64_loader.exe")):
    sys.exit("MO2 or the game is running - stopped")
MOD, PLUG, AFTER, GROUP = "houseCARL - Authoria - Ride Along Near Horse", "Authoria - Ride Along Near Horse.esp", "RideAlong.esp", "-- Animations --"
tag = ".bak-pre-ridenearhorse-20261024"
def rd(p):
    b = open(p, "rb").read(); assert b"\r\n" in b, p
    return b.decode("utf-8").split("\r\n")
def wr(p, L): open(p, "wb").write("\r\n".join(L).encode("utf-8"))
for prof in ("DEEZ CS NUTZ - PICTA", "Authoria - Preset Studio - HPH"):
    D = os.path.join(r"C:\1. AUTHORIA\profiles", prof)
    for f in ("plugins.txt", "loadorder.txt", "modlist.txt", "plugingroups.txt"):
        b = os.path.join(D, f + tag)
        if not os.path.exists(b): shutil.copy2(os.path.join(D, f), b)
    p = os.path.join(D, "modlist.txt"); L = rd(p)
    assert "+" + MOD not in L and "-" + MOD not in L
    L.insert(L.index("+Ride Along - Horse Riding Companion"), "+" + MOD)
    wr(p, L)
    for f, pre in (("plugins.txt", "*"), ("loadorder.txt", "")):
        p = os.path.join(D, f); L = rd(p)
        names = [x.lstrip("*") for x in L]
        assert PLUG not in names
        L.insert(names.index(AFTER) + 1, pre + PLUG)
        wr(p, L)
    p = os.path.join(D, "plugingroups.txt"); L = rd(p)
    L.insert(len(L) - (1 if L[-1] == "" else 0), "%s|%s" % (PLUG, GROUP))
    wr(p, L)
    print(prof, "ok")
