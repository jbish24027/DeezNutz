p = r"C:\1. AUTHORIA\mods\Authoria - Picta x Astralite - Root twin\meta.ini"
raw = open(p, "rb").read().decode("utf-8")
eol = "\r\n" if "\r\n" in raw else "\n"
lines = raw.split(eol)
n = 0
for i, l in enumerate(lines):
    if l.startswith("comments="):
        lines[i] = ("comments=BABY-ONLY Root Builder twin of the Picta x Astralite E11 fork (enbseries.ini + 4 fx ini mirrored by "
                    "_tools/picta-astralite-baby/build/baby_sync_twin.py). Enabled only in DEEZ CS NUTZ - PICTA x ASTRALITE, "
                    "in place of Authoria - Picta ENB - Root twin.")
        n += 1
assert n == 1
open(p, "wb").write(eol.join(lines).encode("utf-8"))
assert "\b" not in open(p, encoding="utf-8").read()
print("fixed")
