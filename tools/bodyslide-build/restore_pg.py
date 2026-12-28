"""Re-tick 'Authoria - PG Output - PBR' and put PGPatcher.esp / PG_1.esp back at their old slots (one profile).
Slots come from the pre-run backups (*.bak-ubepaths-20261030): each plugin goes right after the plugin that preceded it.
usage: python -X utf8 -I restore_pg.py [--write]   (MO2 and the game must be closed)"""
import os, sys, shutil, subprocess

PROF = r"C:\1. AUTHORIA\profiles\DEEZ CS NUTZ - AZURITE E11 TEST"
BAK = ".bak-ubepaths-20261030"
MOD = "Authoria - PG Output - PBR"
PLUGINS = ["PGPatcher.esp", "PG_1.esp"]
dry = "--write" not in sys.argv


def rd(fn):
    return open(os.path.join(PROF, fn), "rb").read().decode("utf-8").split("\n")


def key(l):
    return l.rstrip("\r").lstrip("*")


out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer" not in out and "skyrimse" not in out, "MO2 or the game is running"

new = {}
# modlist: untick -> tick
ml = rd("modlist.txt")
i = [n for n, l in enumerate(ml) if l.rstrip("\r") == "-" + MOD]
assert len(i) == 1, i
ml[i[0]] = ml[i[0]].replace("-" + MOD, "+" + MOD, 1)
new["modlist.txt"] = ml

for fn, star in (("plugins.txt", True), ("loadorder.txt", False)):
    cur, old = rd(fn), rd(fn + BAK)
    for p in PLUGINS:
        assert not any(key(l) == p for l in cur), p + " already present in " + fn
        oi = [n for n, l in enumerate(old) if key(l) == p]
        assert len(oi) == 1
        # nearest earlier plugin in the backup that still exists in the current file
        pred = None
        for n in range(oi[0] - 1, -1, -1):
            if any(key(l) == key(old[n]) for l in cur):
                pred = key(old[n]); break
        ci = [n for n, l in enumerate(cur) if key(l) == pred][0]
        cur.insert(ci + 1, ("*" if star else "") + p)
        print(fn, p, "after", pred, "-> line", ci + 2)
    new[fn] = cur

# plugingroups.txt (MO2 prunes these lines too): same rule, lines are 'plugin|group'
cur, old = rd("plugingroups.txt"), rd("plugingroups.txt" + BAK)
for p in PLUGINS:
    line = p + "|Authoria - Outputs"
    assert not any(l.rstrip("\r") == line for l in cur), line + " already present"
    oi = [n for n, l in enumerate(old) if l.rstrip("\r") == line]
    assert len(oi) == 1
    pred = None
    for n in range(oi[0] - 1, -1, -1):
        if any(l.rstrip("\r") == old[n].rstrip("\r") for l in cur):
            pred = old[n].rstrip("\r"); break
    ci = [n for n, l in enumerate(cur) if l.rstrip("\r") == pred][0]
    cur.insert(ci + 1, line)
    print("plugingroups.txt", p, "after", pred, "-> line", ci + 2)
new["plugingroups.txt"] = cur

if dry:
    sys.exit("dry run")
for fn, lines in new.items():
    shutil.copyfile(os.path.join(PROF, fn), os.path.join(PROF, fn + ".bak-pgrestore-20261030"))
    open(os.path.join(PROF, fn), "wb").write("\n".join(lines).encode("utf-8"))
print("done")
