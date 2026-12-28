"""Create profile 'DEEZ CS NUTZ - PICTA x ASTRALITE' as a byte copy of 'DEEZ CS NUTZ - PICTA' plus the baby list lines.

Equivalent to MO2's own profile Copy (recursive copy, MO2 closed); .bak files left out; saves = complete .ess+.skse pairs,
renamed with a 'PXA - ' prefix (Seasons keys per-save state by save name in the shared overwrite). Lists edited in
lockstep, CRLF kept. Run with --write; default is a dry run that prints the planned list edits.
"""
import os, shutil, subprocess, sys

WRITE = "--write" in sys.argv
ROOT = r"C:\1. AUTHORIA\profiles"
SRC = os.path.join(ROOT, "DEEZ CS NUTZ - PICTA")
DST = os.path.join(ROOT, "DEEZ CS NUTZ - PICTA x ASTRALITE")
FILES = ["settings.ini", "modlist.txt", "plugins.txt", "loadorder.txt", "plugingroups.txt", "lockedorder.txt",
         "archives.txt", "initweaks.ini", "Skyrim.ini", "SkyrimPrefs.ini", "skyrimcustom.ini"]
ESP = "Authoria - Patch - Picta x Astralite.esp"

MODLIST_INSERTS = [  # (new line, insert directly ABOVE this existing line)
    ("+Authoria - Picta x Astralite - E11", "+Authoria - Picta - Bottled raindrop"),
    ("+Authoria - Picta x Astralite - Root twin", "+Authoria - Picta ENB - Root twin"),
    ("+houseCARL - Authoria - Patch - Picta x Astralite", "+houseCARL - Authoria - Patch - Picta Seasonal"),
    ("+Authoria - Picta x Astralite - Mist assets", "+[NoDelete] Mists of Tamriel"),
]
MODLIST_FLIPS = [("+Authoria - Picta ENB - Root twin", "-Authoria - Picta ENB - Root twin")]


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


if running():
    sys.exit(f"STOP: running {running()}")
if os.path.exists(DST):
    sys.exit("STOP: target profile folder exists")

out = {}
ml, t = read_lines(os.path.join(SRC, "modlist.txt"))
for new, anchor in MODLIST_INSERTS:
    assert not any(l[1:] == new[1:] for l in ml), new
    i = one(ml, anchor); ml.insert(i, new); print(f"modlist: {new!r} above {anchor!r} (line {i + 1})")
for old, new in MODLIST_FLIPS:
    i = one(ml, old); ml[i] = new; print(f"modlist: line {i + 1} {old!r} -> {new!r}")
out["modlist.txt"] = join(ml, t)

pl, t = read_lines(os.path.join(SRC, "plugins.txt"))
i = one(pl, "*Authoria - Patch - Picta Seasonal.esp"); pl.insert(i + 1, "*" + ESP)
print(f"plugins.txt: '*{ESP}' at line {i + 2}")
out["plugins.txt"] = join(pl, t)

lo, t = read_lines(os.path.join(SRC, "loadorder.txt"))
i = one(lo, "Authoria - Patch - Picta Seasonal.esp"); lo.insert(i + 1, ESP)
print(f"loadorder.txt: '{ESP}' at line {i + 2}")
out["loadorder.txt"] = join(lo, t)

pg, t = read_lines(os.path.join(SRC, "plugingroups.txt"))
entry = ESP + "|Authoria - Custom Patches"
body = pg[1:] if pg and pg[0].startswith("#") else pg
keys = [l.split("|")[0].lower() for l in body]
assert keys == sorted(keys), "plugingroups not sorted case-insensitively"
pos = next(i for i, k in enumerate(keys) if k > ESP.lower())
head = 1 if pg and pg[0].startswith("#") else 0
pg.insert(head + pos, entry)
print(f"plugingroups.txt: '{entry}' at line {head + pos + 1} (between {pg[head + pos - 1]!r} and {pg[head + pos + 1]!r})")
out["plugingroups.txt"] = join(pg, t)

# lockstep sanity on the new lists
plugs = [l[1:] for l in pl if l.startswith("*")]
lo_set = [l for l in lo if not l.startswith("#")]
it = iter(lo_set)
assert all(any(p == x for x in it) for p in plugs), "plugins.txt not a subsequence of loadorder.txt"
grp = {l.split("|")[0] for l in pg if not l.startswith("#")}
assert set(lo_set) == grp, "plugingroups does not cover loadorder exactly"
outputs = lo_set.index(next(l for l in lo_set if "Outputs" in l or l.lower().startswith("dyndolod"))) if False else None

saves = []
sd = os.path.join(SRC, "saves")
for f in sorted(os.listdir(sd)):
    if f.endswith(".ess") and os.path.getsize(os.path.join(sd, f)) > 0:
        sk = f[:-4] + ".skse"
        if os.path.exists(os.path.join(sd, sk)):
            saves.append((f, sk))
print("saves to copy:", [s[0] for s in saves])

if not WRITE:
    print("DRY RUN OK - nothing written")
    sys.exit(0)
if running():
    sys.exit(f"STOP: running {running()}")
os.makedirs(os.path.join(DST, "saves"))
for f in FILES:
    if f in out:
        open(os.path.join(DST, f), "wb").write(out[f])
    else:
        shutil.copy2(os.path.join(SRC, f), os.path.join(DST, f))
shutil.copytree(os.path.join(SRC, "CRDW Automatic Mode"), os.path.join(DST, "CRDW Automatic Mode"))
for ess, sk in saves:
    for f in (ess, sk):
        shutil.copy2(os.path.join(sd, f), os.path.join(DST, "saves", "PXA - " + f))
print("WROTE profile", DST)
