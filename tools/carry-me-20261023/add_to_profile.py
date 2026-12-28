"""Enable 'houseCARL - Authoria - Carry Me' in PICTA (2026-10-23). Plugin goes right after 0Kaidan.esp (its last master).
HPH is skipped: Piggyback Ride is off there."""
import os, shutil, subprocess, sys
out = subprocess.run(["tasklist"], stdout=subprocess.PIPE).stdout.decode("utf-8", "replace").lower()
if any(x in out for x in ("modorganizer.exe", "skyrimse.exe", "skse64_loader.exe")):
    sys.exit("MO2 or the game is running - stopped")
D = r"C:\1. AUTHORIA\profiles\DEEZ CS NUTZ - PICTA"
MOD, PLUG, AFTER, GROUP = "houseCARL - Authoria - Carry Me", "Authoria - Carry Me.esp", "0Kaidan.esp", "Quests and Newlands - Followers"
tag = ".bak-pre-carryme-20261023"


def rd(p):
    b = open(p, "rb").read(); assert b"\r\n" in b, p
    return b.decode("utf-8").split("\r\n")


def wr(p, L): open(p, "wb").write("\r\n".join(L).encode("utf-8"))


for f in ("plugins.txt", "loadorder.txt", "modlist.txt", "plugingroups.txt"):
    b = os.path.join(D, f + tag)
    if not os.path.exists(b): shutil.copy2(os.path.join(D, f), b)
p = os.path.join(D, "modlist.txt"); L = rd(p)
assert "+" + MOD not in L and "-" + MOD not in L
L.insert(L.index("+PiggybackRide"), "+" + MOD)      # just above Piggyback Ride = wins over it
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
print("PICTA ok")
