"""Record / check the installed state of the baby's E11 fork + Root twin (protects in-game Effects 11 editor saves).

  python -I -B fork_state.py record   -> writes installed_manifest.json (md5 of every installed fork/twin file)
  python -I -B fork_state.py check    -> lists files changed since the last record (= in-game editor saves etc.); exit 1 if any
The twin's Root/enbcache/extexternal.sc is ignored (every game session rewrites it).
"""
import hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MODS = r"C:\1. AUTHORIA\mods"
NAMES = ["Authoria - Picta x Astralite - E11", "Authoria - Picta x Astralite - Root twin"]
OUT = os.path.join(HERE, "installed_manifest.json")
SKIP = {os.path.normcase(os.path.join("Root", "enbcache", "extexternal.sc")), "meta.ini"}
LP = "\\\\?\\"


def state():
    s = {}
    for name in NAMES:
        base = os.path.join(MODS, name)
        for dp, _, fn in os.walk(LP + base):
            for f in fn:
                p = os.path.join(dp, f)[len(LP):]
                rel = os.path.relpath(p, base)
                if os.path.normcase(rel) in SKIP:
                    continue
                s[name + "|" + rel] = hashlib.md5(open(LP + p, "rb").read()).hexdigest()
    return s


if __name__ == "__main__":
    if sys.argv[1] == "record":
        json.dump(state(), open(OUT, "w"), indent=0, sort_keys=True)
        print("recorded", OUT)
    else:
        old, now = json.load(open(OUT)), state()
        changed = sorted(k for k in now if k in old and old[k] != now[k])
        added = sorted(set(now) - set(old))
        gone = sorted(set(old) - set(now))
        for k in changed:
            print("CHANGED", k)
        for k in added:
            print("ADDED  ", k)
        for k in gone:
            print("MISSING", k)
        print(f"{len(changed)} changed, {len(added)} added, {len(gone)} missing since last record")
        sys.exit(1 if (changed or added or gone) else 0)
