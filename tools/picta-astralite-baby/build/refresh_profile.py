"""Refresh 'DEEZ CS NUTZ - PICTA x ASTRALITE' from today's 'DEEZ CS NUTZ - PICTA' lists (2026-10-29).

Same result as make_profile.py, for an EXISTING baby profile: the list/ini files are rebuilt from the Picta lane, the four
baby mods (which MO2 parked, disabled, at the top of the Picta modlist) are moved to their design slots and enabled, the
Picta Root twin is switched off, the baby ESL goes right after Picta Seasonal.esp. Old baby files are moved to a backup
folder first; the baby's own saves stay; the newest Picta Tamriel save pair is copied in with the 'PXA - ' prefix.
Run with --write; default is a dry run.
"""
import os, shutil, subprocess, sys

WRITE = "--write" in sys.argv
ROOT = r"C:\1. AUTHORIA\profiles"
SRC = os.path.join(ROOT, "DEEZ CS NUTZ - PICTA")
DST = os.path.join(ROOT, "DEEZ CS NUTZ - PICTA x ASTRALITE")
BAK = r"C:\1. AUTHORIA\_backups\2026-10-29 - Picta x Astralite profile (pre refresh)"
FILES = ["settings.ini", "modlist.txt", "plugins.txt", "loadorder.txt", "plugingroups.txt", "lockedorder.txt",
         "archives.txt", "initweaks.ini", "Skyrim.ini", "SkyrimPrefs.ini", "skyrimcustom.ini"]
ESP = "Authoria - Patch - Picta x Astralite.esp"
BABY = ["houseCARL - Authoria - Patch - Picta x Astralite", "Authoria - Picta x Astralite - Root twin",
        "Authoria - Picta x Astralite - Mist assets", "Authoria - Picta x Astralite - E11"]
MODLIST_INSERTS = [  # (new line, insert directly ABOVE this existing line)
    ("+Authoria - Picta x Astralite - E11", "+Authoria - Picta - Bottled raindrop"),
    ("+Authoria - Picta x Astralite - Root twin", "+Authoria - Picta ENB - Root twin"),
    ("+houseCARL - Authoria - Patch - Picta x Astralite", "+houseCARL - Authoria - Patch - Picta Seasonal"),
    ("+Authoria - Picta x Astralite - Mist assets", "+[NoDelete] Mists of Tamriel"),
]
MODLIST_FLIPS = [("+Authoria - Picta ENB - Root twin", "-Authoria - Picta ENB - Root twin")]
NEW_SAVE = "Save2_08187965_0_507269736F6E6572_Tamriel_000022_20261025150835_1_1"


def running():
    out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
    return [n for n in ("modorganizer", "skyrimse", "skse64", "usvfs") if n in out]


def read_lines(p):
    raw = open(p, "rb").read()
    assert b"\r\n" in raw, p
    txt = raw.decode("utf-8")
    trailing = txt.endswith("\r\n")
    lines = txt.split("\r\n")
    if trailing:
        lines = lines[:-1]
    return lines, trailing


def join(lines, trailing):
    return ("\r\n".join(lines) + ("\r\n" if trailing else "")).encode("utf-8")


def one(lines, s):
    idx = [i for i, l in enumerate(lines) if l == s]
    assert len(idx) == 1, (s, idx)
    return idx[0]


out = {}
ml, t = read_lines(os.path.join(SRC, "modlist.txt"))
for name in BABY:
    hits = [i for i, l in enumerate(ml) if l[1:] == name]
    assert len(hits) == 1 and ml[hits[0]][0] == "-", (name, hits)
    del ml[hits[0]]
for new, anchor in MODLIST_INSERTS:
    i = one(ml, anchor); ml.insert(i, new); print(f"modlist: {new!r} above {anchor!r} (line {i + 1})")
for old, new in MODLIST_FLIPS:
    i = one(ml, old); ml[i] = new; print(f"modlist: line {i + 1} {old!r} -> {new!r}")
out["modlist.txt"] = join(ml, t)

pl, t = read_lines(os.path.join(SRC, "plugins.txt"))
assert not any(l.lstrip("*") == ESP for l in pl), "ESP already in Picta plugins.txt"
i = one(pl, "*Authoria - Patch - Picta Seasonal.esp"); pl.insert(i + 1, "*" + ESP)
print(f"plugins.txt: '*{ESP}' at line {i + 2}")
out["plugins.txt"] = join(pl, t)

lo, t = read_lines(os.path.join(SRC, "loadorder.txt"))
assert ESP not in lo
i = one(lo, "Authoria - Patch - Picta Seasonal.esp"); lo.insert(i + 1, ESP)
print(f"loadorder.txt: '{ESP}' at line {i + 2}")
out["loadorder.txt"] = join(lo, t)

pg, t = read_lines(os.path.join(SRC, "plugingroups.txt"))
entry = ESP + "|Authoria - Custom Patches"
head = 1 if pg and pg[0].startswith("#") else 0
keys = [l.split("|")[0].lower() for l in pg[head:]]
assert ESP.lower() not in keys
pos = next(i for i, k in enumerate(keys) if k > ESP.lower())
pg.insert(head + pos, entry)
print(f"plugingroups.txt: '{entry}' at line {head + pos + 1} (between {pg[head + pos - 1]!r} and {pg[head + pos + 1]!r})")
out["plugingroups.txt"] = join(pg, t)

# lockstep sanity
plugs = [l[1:] for l in pl if l.startswith("*")]
lo_set = [l for l in lo if not l.startswith("#")]
it = iter(lo_set)
assert all(any(p == x for x in it) for p in plugs), "plugins.txt not a subsequence of loadorder.txt"
grp = {l.split("|")[0] for l in pg if not l.startswith("#")}
assert set(lo_set) == grp, "plugingroups does not cover loadorder exactly"
print(f"enabled mods: {sum(1 for l in ml if l.startswith('+'))}, active plugins: {len(plugs)}")

if not WRITE:
    print("DRY RUN OK - nothing written")
    sys.exit(0)
if running():
    sys.exit(f"STOP: running {running()}")
os.makedirs(BAK)
for f in os.listdir(DST):
    p = os.path.join(DST, f)
    if f == "saves":
        continue
    shutil.move(p, os.path.join(BAK, f))
for f in FILES:
    if f in out:
        open(os.path.join(DST, f), "wb").write(out[f])
    else:
        shutil.copy2(os.path.join(SRC, f), os.path.join(DST, f))
shutil.copytree(os.path.join(SRC, "CRDW Automatic Mode"), os.path.join(DST, "CRDW Automatic Mode"))
for ext in (".ess", ".skse"):
    shutil.copy2(os.path.join(SRC, "saves", NEW_SAVE + ext), os.path.join(DST, "saves", "PXA - " + NEW_SAVE + ext))
print("WROTE profile", DST, "| old files in", BAK)
