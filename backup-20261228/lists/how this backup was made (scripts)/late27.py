"""Base-list mod folders: files created on 27 July AFTER the main 13:00 bulk install (14:00 onward).
   mode 'measure' prints sizes; mode 'copy' copies them into '03 Our edits in other mods' and checks them."""
import os, sys, csv, datetime, shutil, hashlib, collections

MODE, WORK = sys.argv[1], sys.argv[2]
MODS = r"C:\1. AUTHORIA\mods"
DEST = r"D:\ARR R11 backups"
A = datetime.datetime(2026, 7, 27, 14).timestamp()
B = datetime.datetime(2026, 7, 28).timestamp()
GB = 1024 ** 3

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

base = []
with open(os.path.join(WORK, "all-mods.csv"), encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        if r["class"] == "base-mod":
            base.append(r["mod folder"])
have = set()
with open(os.path.join(WORK, "edits.csv"), encoding="utf-8") as f:
    rd = csv.reader(f); next(rd)
    for mod, rel, size in rd:
        have.add((mod, rel))

hits = []
per = collections.defaultdict(lambda: [0, 0])
hours = collections.Counter()
for nm in base:
    top = lp(os.path.join(MODS, nm))
    for dp, dn, fn in os.walk(top):
        for n in fn:
            p = os.path.join(dp, n)
            rel = p[len(top) + 1:]
            if rel.lower() == "meta.ini" or (nm, rel) in have:
                continue
            try:
                st = os.stat(p)
            except OSError:
                continue
            if A <= st.st_ctime < B:
                hits.append((nm, rel, st.st_size))
                per[nm][0] += 1; per[nm][1] += st.st_size
                hours[datetime.datetime.fromtimestamp(st.st_ctime).strftime("%H")] += 1
print(f"files created 27 July 14:00-24:00 in base-list mod folders: {len(hits)} files, {sum(x[2] for x in hits) / GB:.2f} GB, {len(per)} folders")
print("by hour:", dict(sorted(hours.items())))
for k, v in sorted(per.items(), key=lambda kv: -kv[1][1])[:20]:
    print(f"   {v[1] / GB:6.2f} GB {v[0]:6d} files  {k}")

tot = {}
with open(os.path.join(WORK, "all-mods.csv"), encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        tot[r["mod folder"]] = r
whole = {k: v for k, v in per.items() if v[0] >= 0.95 * max(1, int(tot[k]["files"]) - 1)}
part = {k: v for k, v in per.items() if k not in whole}
print(f"\nWHOLE folders placed late (>=95% of files): {len(whole)} folders, {sum(v[1] for v in whole.values()) / GB:.2f} GB")
arch_yes = [k for k in whole if tot[k]["archive found on disk at"]]
has_id = [k for k in whole if not tot[k]["archive found on disk at"] and tot[k]["nexus id"].lstrip("-").isdigit() and int(tot[k]["nexus id"]) > 0]
neither = [k for k in whole if k not in arch_yes and k not in has_id]
print(f"   download on disk: {len(arch_yes)} ({sum(whole[k][1] for k in arch_yes) / GB:.1f} GB) | Nexus ID only: {len(has_id)} ({sum(whole[k][1] for k in has_id) / GB:.1f} GB) | neither: {len(neither)} ({sum(whole[k][1] for k in neither) / GB:.1f} GB)")
for k in sorted(neither, key=lambda k: -whole[k][1])[:30]:
    print(f"      {whole[k][1] / GB:6.2f} GB  {k}   <= {tot[k]['install archive recorded']}")
print(f"PARTIAL (late files inside an older folder): {len(part)} folders, {sum(v[0] for v in part.values())} files, {sum(v[1] for v in part.values()) / GB:.2f} GB")
for k, v in sorted(part.items(), key=lambda kv: -kv[1][1])[:15]:
    print(f"      {v[1] / GB:6.2f} GB {v[0]:6d} of {tot[k]['files']} files  {k}")
with open(os.path.join(WORK, "late-27-july-folders.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["mod folder", "size GB", "nexus id", "nexus link", "version", "install archive recorded", "archive still on disk at", "copied in full to backup"])
    for k in sorted(whole):
        r = tot[k]
        link = f"https://www.nexusmods.com/skyrimspecialedition/mods/{r['nexus id']}" if k in has_id or (k in arch_yes and r['nexus id'].lstrip('-').isdigit() and int(r['nexus id']) > 0) else ""
        w.writerow([k, f"{whole[k][1] / GB:.2f}", r["nexus id"], link, r["version"], r["install archive recorded"], r["archive found on disk at"], "yes" if k in neither else "no"])
LIM = 100 * 1024 * 1024
ph = [x for x in hits if x[0] in part]
small = [x for x in ph if x[2] <= LIM]
big = [x for x in ph if x[2] > LIM]
print(f"partial split: small (<=100 MB) {len(small)} files {sum(x[2] for x in small) / GB:.2f} GB | big {len(big)} files {sum(x[2] for x in big) / GB:.2f} GB")
import collections as _c
ext = _c.Counter(os.path.splitext(x[1])[1].lower() for x in big)
print("big file types:", dict(ext))
with open(os.path.join(WORK, "late-27-july-big-files-not-copied.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["mod folder", "file", "size GB", "nexus id", "install archive recorded", "archive still on disk at"])
    for nm, rel, size in big:
        r = tot[nm]
        w.writerow([nm, rel, f"{size / GB:.2f}", r["nexus id"], r["install archive recorded"], r["archive found on disk at"]])
with open(os.path.join(WORK, "late-neither.txt"), "w", encoding="utf-8") as f:
    for k in sorted(neither):
        f.write(k + "\n")
if MODE == "part":
    hits = small
    MODE = "copy"
if MODE == "copy":
    ok = bad = 0
    with open(os.path.join(DEST, "06 Lists", "edited-files-backed-up.csv"), "a", newline="", encoding="utf-8") as ef, \
         open(os.path.join(DEST, "06 Lists", "checksums.csv"), "a", newline="", encoding="utf-8-sig") as cf:
        ew = csv.writer(ef); cw = csv.writer(cf)
        for nm, rel, size in hits:
            s = os.path.join(MODS, nm, rel)
            d = os.path.join(DEST, "03 Our edits in other mods", nm, rel)
            os.makedirs(lp(os.path.dirname(d)), exist_ok=True)
            shutil.copy2(lp(s), lp(d))
            a, b = h(s), h(d)
            if a == b:
                ok += 1
                ew.writerow([nm, rel, size])
                cw.writerow([d[len(DEST) + 1:], size, b, s])
            else:
                bad += 1
                print("   MISMATCH", s)
    print(f"copied and checked: {ok} ok, {bad} bad")
