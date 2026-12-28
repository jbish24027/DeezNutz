"""Install the UBE conversions as ONE new mod for ONE profile. usage: python -I inst_ubeout.py [--write]"""
import os, sys, shutil
sys.path.insert(0, r"C:\Users\User\AppData\Local\Temp\claude\C--Users-User--claude-spares-spare-JUb0aT\19ec7e77-fc7c-4d19-8dfd-10b9d76764b9\scratchpad")
from inst import INST, PROFILE, closed, Profiles

dry = "--write" not in sys.argv
SP = r"C:\Users\User\AppData\Local\Temp\claude\C--Users-User--claude-spares-spare-JUb0aT\19ec7e77-fc7c-4d19-8dfd-10b9d76764b9\scratchpad\bsb\out_ube"
NAME = "Sons Of Skyrim SMP Reborn - UBE Output"
ANCHOR = "Authoria - Bodyslide Output - UBE - My Builds"
NOTE = ("Built 2026-10-30 by Claude from the Reborn 3BA meshes (bodyslide-build\\convert_ube_smp.py): DayOnly's 3BA->UBE garment "
        "field, UBE body kept where the 3BA body pieces were, rig bones + HDT xml carried, UBE slider .tri. Enabled in profile '%s' only. "
        "UNTESTED in game. To fall back to the old UBE Sons meshes just untick this mod. PGPatcher must be re-run (its output wins over these).\n" % PROFILE)
n = sum(len(f) for _, _, f in os.walk(SP))
print("%s: %d files from %s" % (NAME, n, SP))
if dry:
    sys.exit()
assert closed(), "MO2 or the game is running - stop"
prof = os.path.join(INST, "profiles", PROFILE)


def rd(fn):
    return open(os.path.join(prof, fn), "rb").read().decode("utf-8").replace("\r\n", "\n").rstrip("\n").split("\n")


def wr(fn, lines):
    open(os.path.join(prof, fn), "wb").write(("\n".join(lines) + "\n").encode("utf-8"))


shutil.copyfile(os.path.join(prof, "modlist.txt"), os.path.join(prof, "modlist.txt.bak-ube-20261030"))
dest = os.path.join(INST, "mods", NAME)
assert not os.path.exists(dest), dest
shutil.copytree(SP, dest)
open(os.path.join(dest, "authoria-build-note.txt"), "w", encoding="utf-8").write(NOTE)
wr("modlist.txt", rd("modlist.txt"))
P = Profiles(names=[PROFILE]); pr = P.items[0]
pr.add_mod(NAME, ANCHOR, "above")
wr("modlist.txt", pr.data["modlist.txt"])
print("done")
