"""Find every character preset and gather copies in one folder of the backup.
   measure: list what exists.   copy: copy + checksum-check into '08 Character presets'."""
import os, sys, csv, shutil, hashlib, collections

MODE, WORK = sys.argv[1], sys.argv[2]
DEST = r"D:\ARR R11 backups"
OUT = os.path.join(DEST, "08 Character presets")
GB = 1024 ** 3
MB = 1024 ** 2
ROOTS = [  # (where to look, label used in the backup)
    (r"C:\1. AUTHORIA\mods", "from MO2 mods"),
    (r"C:\1. AUTHORIA\overwrite", "from MO2 overwrite"),
    (r"C:\1. AUTHORIA\profiles", "from MO2 profiles"),
    (r"C:\1. AUTHORIA\Stock Game", "from Stock Game"),
    (r"C:\Users\User\Documents\My Games\Skyrim Special Edition", "from Documents My Games"),
    (r"D:\- ARR STUFF", "from D ARR STUFF"),
    (r"D:\1. MOD STUFF", "from D MOD STUFF"),
    (r"C:\Users\User\Desktop", "from Desktop"),
    (r"C:\Users\User\Documents", "from Documents"),
    (r"C:\Users\User\Downloads", "from Downloads"),
]

def lp(p):
    return p if p.startswith("\\\\?\\") else "\\\\?\\" + p

def h(path):
    x = hashlib.blake2b(digest_size=16)
    with open(lp(path), "rb") as f:
        while True:
            b = f.read(4 * 1024 * 1024)
            if not b:
                break
            x.update(b)
    return x.hexdigest()

def kind(path_lower, name_lower):
    if name_lower.endswith(".jslot"):
        return "RaceMenu presets (jslot)"
    if "\\skse\\plugins\\chargen\\" in path_lower and "\\presets\\" not in path_lower:
        return "RaceMenu exported heads (CharGen)"
    if "\\calientetools\\bodyslide\\sliderpresets\\" in path_lower and name_lower.endswith(".xml"):
        return "BodySlide body presets"
    return None

found = []
seen_docs = set()
for top, label in ROOTS:
    if not os.path.isdir(top):
        continue
    for dp, dn, fn in os.walk(lp(top)):
        low = dp.lower()
        if label in ("from Documents",) and "\\my games\\skyrim special edition" in low:
            continue
        if "authoria-repo\\.git" in low or "\\node_modules" in low:
            dn[:] = []
            continue
        for n in fn:
            p = os.path.join(dp, n)
            k = kind(p.lower(), n.lower())
            if k:
                try:
                    st = os.stat(p)
                except OSError:
                    continue
                found.append((k, label, p[4:], p[len(lp(top)) + 1:], st.st_size, st.st_mtime))

by = collections.defaultdict(lambda: [0, 0])
for k, label, p, rel, size, m in found:
    by[(k, label)][0] += 1; by[(k, label)][1] += size
for (k, label), v in sorted(by.items()):
    print(f"  {v[0]:6d} files {v[1] / MB:9.1f} MB  {k:34s} {label}")
print(f"TOTAL {len(found)} files, {sum(x[4] for x in found) / GB:.2f} GB")

js = [x for x in found if x[0].startswith("RaceMenu presets")]
tops = collections.Counter()
for k, label, p, rel, size, m in js:
    tops[(label, rel.split("\\")[0])] += 1
print("\njslot presets by folder:")
for (label, t), c in sorted(tops.items(), key=lambda kv: -kv[1])[:40]:
    print(f"  {c:5d}  {label} \\ {t}")

if MODE == "copy":
    ok = bad = 0
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(DEST, "06 Lists", "character-presets.csv"), "w", newline="", encoding="utf-8-sig") as lf, \
         open(os.path.join(DEST, "06 Lists", "checksums.csv"), "a", newline="", encoding="utf-8-sig") as cf:
        lw = csv.writer(lf); cw = csv.writer(cf)
        lw.writerow(["kind", "file in backup", "original location", "size", "last changed"])
        import datetime
        for k, label, p, rel, size, m in found:
            d = os.path.join(OUT, k, label, rel)
            os.makedirs(lp(os.path.dirname(d)), exist_ok=True)
            shutil.copy2(lp(p), lp(d))
            b = h(d)
            if h(p) == b:
                ok += 1
                lw.writerow([k, d[len(DEST) + 1:], p, size, datetime.datetime.fromtimestamp(m).strftime("%Y-%m-%d %H:%M")])
                cw.writerow([d[len(DEST) + 1:], size, b, p])
            else:
                bad += 1
                print("   MISMATCH", p)
    print(f"\ncopied and checked: {ok} ok, {bad} bad")
