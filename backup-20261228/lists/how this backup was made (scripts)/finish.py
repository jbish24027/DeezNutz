"""Last pieces: late-27-July folders with no download source, extra lists, script copies, final re-sync
   of the two live folders, and a final count of the backup."""
import os, sys, csv, shutil, subprocess, hashlib

WORK = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
DEST = r"D:\ARR R11 backups"
MODS = r"C:\1. AUTHORIA\mods"
HOME = r"C:\Users\User"
GB = 1024 ** 3
L = os.path.join(DEST, "06 Lists")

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

def robo(src, dst):
    return subprocess.run(["robocopy", src, dst, "/E", "/COPY:DAT", "/DCOPY:DAT", "/R:1", "/W:1", "/MT:16", "/XJ",
                           "/NP", "/NFL", "/NDL", "/NJH", "/UNILOG+:" + os.path.join(DEST, "_logs", "robocopy-finish.log")],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode

# 1. late-27-July whole folders with neither a saved download nor a Nexus ID (BodySlide output excluded)
names = [n.strip() for n in open(os.path.join(WORK, "late-neither.txt"), encoding="utf-8") if n.strip()]
ok = bad = 0
tot = 0
with open(os.path.join(L, "checksums.csv"), "a", newline="", encoding="utf-8-sig") as cf:
    cw = csv.writer(cf)
    for nm in names:
        if nm.lower() == "my ube output":
            continue
        src = os.path.join(MODS, nm)
        dst = os.path.join(DEST, "07 Cannot be re-downloaded", "No download and no Nexus ID", nm)
        rc = robo(src, dst)
        base = lp(src)
        for dp, dn, fn in os.walk(base):
            for n in fn:
                s = os.path.join(dp, n)
                d = os.path.join(lp(dst), s[len(base) + 1:])
                try:
                    if os.path.getsize(s) == os.path.getsize(d) and h(s) == h(d):
                        ok += 1; tot += os.path.getsize(s)
                        cw.writerow([d[4 + len(DEST) + 1:], os.path.getsize(s), h(d), s[4:]])
                    else:
                        bad += 1; print("  MISMATCH", s)
                except OSError:
                    bad += 1; print("  MISSING", s)
        print(f"  robocopy {rc}  {nm}")
print(f"late no-source folders: {ok} files ok ({tot / GB:.2f} GB), {bad} bad")

# 2. extra lists
shutil.copy2(os.path.join(WORK, "late-27-july-folders.csv"), os.path.join(L, "mods-placed-27-july-afternoon.csv"))
shutil.copy2(os.path.join(WORK, "late-27-july-big-files-not-copied.csv"), os.path.join(L, "big-files-placed-27-july-afternoon-not-copied.csv"))
with open(os.path.join(L, "skipped-machine-output.csv"), "a", newline="", encoding="utf-8-sig") as f:
    csv.writer(f).writerow(["my UBE output", "8.84", "4551", "BodySlide output, a tool rebuilds it"])

# 3. the scripts that made this backup
sd = os.path.join(L, "how this backup was made (scripts)")
os.makedirs(sd, exist_ok=True)
for n in os.listdir(HERE):
    if n.endswith(".py"):
        shutil.copy2(os.path.join(HERE, n), os.path.join(sd, n))

# 4. final re-sync of the two folders that change while this session runs
for src, name in ((HOME + r"\.claude\projects\C--1--AUTHORIA", "Claude - project memory and session history"),
                  (HOME + r"\AppData\Local\Temp\claude", "Claude - session scratchpads (helper scripts)")):
    print("  re-sync", robo(src, os.path.join(DEST, "05 Outside MO2", name)), name)

# 5. final count of the backup
print("\n== backup contents ==")
gt = gf = 0
for e in sorted(os.scandir(DEST), key=lambda x: x.name):
    if e.is_dir():
        s = n = 0
        for dp, dn, fn in os.walk(lp(e.path)):
            for x in fn:
                try:
                    s += os.path.getsize(os.path.join(dp, x)); n += 1
                except OSError:
                    pass
        sub = sum(1 for x in os.scandir(e.path) if x.is_dir())
        print(f"  {s / GB:7.2f} GB {n:7d} files {sub:4d} folders  {e.name}")
        gt += s; gf += n
print(f"  {gt / GB:7.2f} GB {gf:7d} files  TOTAL")
print(f"D: free now: {shutil.disk_usage('D:' + chr(92)).free / GB:.1f} GB")
rows = sum(1 for _ in open(os.path.join(L, "checksums.csv"), encoding="utf-8-sig")) - 1
print(f"checksum list rows: {rows}")
