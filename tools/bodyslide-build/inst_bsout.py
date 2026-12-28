import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from inst import INST, PROFILE, closed, Profiles

dry = "--write" not in sys.argv
ANCHOR = "Authoria - Bodyslide Output - HIMBO"
JOBS = [
    ("Sons Of Skyrim SMP Reborn - HIMBO Output", os.path.join(HERE, "bsb", "out_himbo")),
    ("Sons Of Skyrim SMP Reborn - 3BA Output", os.path.join(HERE, "bsb", "out_3ba")),
]
NOTE = ("Built 2026-10-30 by Claude (no BodySlide window) from the 'Sons Of Skyrim SMP Reborn' BodySlide packs at the user's "
        "'- Zeroed Sliders -' preset (set defaults; _0 = small, _1 = big; BuildMorphs on -> .tri). Method checked against a mesh "
        "BodySlide itself built: vertex positions identical, .tri equal to 0.0001. Enabled in profile '%s' only. "
        "PGPatcher must be re-run: its output mod holds PBR copies of the OLD Sons meshes and wins over these.\n" % PROFILE)
prof = os.path.join(INST, "profiles", PROFILE)
for name, src in JOBS:
    n = sum(len(f) for _, _, f in os.walk(src))
    print("%-48s %d files from %s" % (name, n, src))
if dry:
    sys.exit()
assert closed(), "MO2 or the game is running - stop"
ini = open(os.path.join(INST, "ModOrganizer.ini"), "rb").read().decode("utf-8", "replace")
print([l for l in ini.splitlines() if l.lower().startswith("selected_profile")])


def rd(fn):
    return open(os.path.join(prof, fn), "rb").read().decode("utf-8").replace("\r\n", "\n").rstrip("\n").split("\n")


def wr(fn, lines):
    open(os.path.join(prof, fn), "wb").write(("\n".join(lines) + "\n").encode("utf-8"))


shutil.copyfile(os.path.join(prof, "modlist.txt"), os.path.join(prof, "modlist.txt.bak-bodyslide-20261030"))
for name, src in JOBS:
    dest = os.path.join(INST, "mods", name)
    assert not os.path.exists(dest), dest
    shutil.copytree(src, dest)
    open(os.path.join(dest, "authoria-build-note.txt"), "w", encoding="utf-8").write(NOTE)
wr("modlist.txt", rd("modlist.txt"))                  # LF-normalise first so the helper's anchor search works
P = Profiles(names=[PROFILE])
pr = P.items[0]
pr.add_mod(JOBS[0][0], ANCHOR, "above")
pr.add_mod(JOBS[1][0], JOBS[0][0], "above")
wr("modlist.txt", pr.data["modlist.txt"])
print("done")
