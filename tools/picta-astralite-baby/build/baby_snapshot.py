"""Fingerprint the Picta lane (read-only) so the baby build can prove it left Picta untouched.

Usage: python -I -B baby_snapshot.py <out.json>
       python -I -B baby_snapshot.py --compare <before.json> <after.json>
Covered: every file in the PICTA and HPH profile folders (saves excluded), every file in the Picta-lane mods the baby
reads or shadows, and the shared Community Shaders SettingsUser.json. The Picta Root twin's enbcache\\extexternal.sc is
listed separately because every Picta game session legitimately rewrites it.
"""
import hashlib, json, os, sys

ROOT = r"C:\1. AUTHORIA"
PROFILES = ["DEEZ CS NUTZ - PICTA", "Authoria - Preset Studio - HPH"]
MODS = [
    "Authoria - Picta 1.1.2 - Darkened to 1.0.1",
    "Authoria - Patch - Picta 1.1.1 - Darkened to 1.0.1",
    "houseCARL - Authoria - Patch - Picta Seasonal",
    "Authoria - Picta ENB - Root twin",
    "[NoDelete] Picta ENB 1.1.2 - Data (shipped)",
    "Authoria - Picta - July Depth of Field (AMON ADOF)",
    "Authoria - Picta - Bottled raindrop",
    "[NoDelete] Silent Horizons 2 - Data",
    "Authoria - ReShade - Picta lane preset",
    "[NoDelete] Mists of Tamriel",
    "[NoDelete] Soul Core Plugin and Assets",
    "[NoDelete] Astralite Weathers",
    "[NoDelete] Picta - Weathers of Aurbis 1.1.1 (shipped)",
    "Authoria - Helios - Picta exit weather",
    "Helios",
]
EXTRA = [r"overwrite\SKSE\Plugins\CommunityShaders\SettingsUser.json"]
LP = "\\\\?\\"


def md5(p):
    h = hashlib.md5()
    with open(LP + p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def snapshot():
    out = {}
    for prof in PROFILES:
        base = os.path.join(ROOT, "profiles", prof)
        for dp, dn, fn in os.walk(LP + base):
            dn[:] = [d for d in dn if d.lower() != "saves"]
            for f in fn:
                p = os.path.join(dp, f)[len(LP):]
                out[os.path.relpath(p, ROOT)] = md5(p)
    for m in MODS:
        base = os.path.join(ROOT, "mods", m)
        for dp, _, fn in os.walk(LP + base):
            for f in fn:
                p = os.path.join(dp, f)[len(LP):]
                out[os.path.relpath(p, ROOT)] = md5(p)
    for e in EXTRA:
        out[e] = md5(os.path.join(ROOT, e))
    return out


if __name__ == "__main__":
    if sys.argv[1] == "--compare":
        a, b = json.load(open(sys.argv[2])), json.load(open(sys.argv[3]))
        changed = sorted(k for k in a if k in b and a[k] != b[k])
        gone = sorted(set(a) - set(b))
        new = sorted(set(b) - set(a))
        print(f"files {len(a)} -> {len(b)}; changed {len(changed)}; removed {len(gone)}; added {len(new)}")
        for k in changed + ["REMOVED " + g for g in gone] + ["ADDED " + n for n in new]:
            print("  ", k)
    else:
        snap = snapshot()
        json.dump(snap, open(sys.argv[1], "w"), indent=0, sort_keys=True)
        print("fingerprinted", len(snap), "files ->", sys.argv[1])
