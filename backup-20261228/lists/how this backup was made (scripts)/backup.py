"""Authoria custom-work backup.  Stages:  plan | copy | verify
   plan   - read-only. Classifies every mod folder, builds the copy list, writes lists to WORK.
   copy   - copies what the plan lists into DEST. Never deletes or changes a source file.
   verify - re-reads source and backup, compares size + checksum, writes a report.
"""
import os, sys, re, csv, json, time, datetime, subprocess, shutil, hashlib, collections
from concurrent.futures import ThreadPoolExecutor

STAGE = sys.argv[1]
WORK = sys.argv[2]
DEST = r"D:\ARR R11 backups"
ROOT = r"C:\1. AUTHORIA"
MODS = ROOT + r"\mods"
HOME = r"C:\Users\User"
GB = 1024 ** 3

def dts(y, m, d, h=0):
    return datetime.datetime(y, m, d, h).timestamp()

CUT = dts(2026, 7, 28)          # anything created/changed from here on is "since the base install"
SWEEP0 = dts(2026, 7, 22)       # early-work window, 22-27 July
BASE_LATE = dts(2026, 7, 27, 15)

NAMED = re.compile(r"(?i)(^housecarl|authoria|auhoria|auhtoria)")
SKIP_OUT = re.compile(r"(?i)(xlodgen output|dyndolod output|grass cache|pg output|bodyslide output|"
                      r"ube converter output|npc merge|3dnpc merge)")

DN = {  # destination folder names
    "ours": "01 Our mods",
    "hand": "02 Hand-placed mods",
    "edits": "03 Our edits in other mods",
    "inst": "04 MO2 instance",
    "out": "05 Outside MO2",
    "lists": "06 Lists",
    "nodl": "07 Cannot be re-downloaded",
}

INSTANCE_DIRS = ["profiles", "overwrite", "_tools", "tools", "_staging", "Notes and Files", "_backups",
                 "backups", "_maintenance", "_lane-state", "_previews", "plugins", "downloads",
                 "crashDumps", "logs", ".claude"]
INSTANCE_XD = [ROOT + r"\_lane-state\pg-output-pbr-backup-20261220"]
INSTANCE_FILES_SKIP = re.compile(r"(?i)\.(exe|dll)$|^nexuscatmap\.dat$|^splash\.png$")

OUTSIDE = [  # (source, name in backup, excluded sub-folders)
    (r"D:\Mods\Code", "D - Mods - Code (DLL source)", []),
    (r"C:\stb", "C - stb (SkyTimber build)", []),
    (HOME + r"\fpb", "User - fpb (Follower Provisions build)", []),
    (r"D:\BANTER VOICE", "D - BANTER VOICE", []),
    (r"D:\BANTER BUILD", "D - BANTER BUILD", []),
    (r"D:\OmniVoice", "D - OmniVoice (no caches)",
     [r"D:\OmniVoice\.hf", r"D:\OmniVoice\.venv", r"D:\OmniVoice\.uvcache", r"D:\OmniVoice\.uvpython", r"D:\OmniVoice\.uvtool"]),
    (r"D:\Modding Tools", "D - Modding Tools", []),
    (r"D:\1. MOD STUFF\- ARR STUFF", "D - MOD STUFF - ARR STUFF (PRIVATE keys inside)", []),
    (r"D:\1. MOD STUFF\authoria-repo\notes", "authoria-repo notes", []),
    (HOME + r"\Documents\My Games\Skyrim Special Edition", "Documents - My Games - Skyrim Special Edition", []),
    (HOME + r"\AppData\Local\Skyrim Special Edition", "AppData Local - Skyrim Special Edition", []),
    (HOME + r"\Documents\houseCARL", "Documents - houseCARL", []),
    (HOME + r"\Desktop\Notes", "Desktop - Notes", []),
    (HOME + r"\.claude\skills", "Claude - skills (field notes inside)", []),
    (HOME + r"\.claude\plugins", "Claude - plugins", []),
    (HOME + r"\.codex\skills", "Codex - skills (Requiem patching)", []),
    (HOME + r"\.claude\projects\C--1--AUTHORIA", "Claude - project memory and session history", []),
    (HOME + r"\AppData\Local\Temp\claude", "Claude - session scratchpads (helper scripts)", []),
]
OUTSIDE_FILES = [
    (r"D:\1. MOD STUFF\authoria-repo\README.md", "authoria-repo notes"),
    (r"D:\1. MOD STUFF\authoria-repo\ADDED-MODS.md", "authoria-repo notes"),
]
VOLATILE = ("Claude - project memory and session history", "Claude - session scratchpads (helper scripts)")

def lp(p):
    return p if p.startswith("\\\\?\\") else "\\\\?\\" + p

def unlp(p):
    return p[4:] if p.startswith("\\\\?\\") else p

def walk(top, excl=()):
    """Yields (full_path, stat) for every file under top, skipping excluded folders (exact paths)."""
    ex = {lp(x).lower() for x in excl}
    stack = [lp(top)]
    while stack:
        d = stack.pop()
        try:
            it = os.scandir(d)
        except OSError:
            continue
        with it:
            for e in it:
                try:
                    if e.is_dir(follow_symlinks=False):
                        if e.is_symlink() or e.path.lower() in ex:
                            continue
                        stack.append(e.path)
                    else:
                        yield e.path, e.stat(follow_symlinks=False)
                except OSError:
                    continue

def read_meta(p):
    d = {}
    try:
        with open(os.path.join(p, "meta.ini"), "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                m = re.match(r"\s*(installationFile|modid|version|nexusFileStatus|url|repository)\s*=\s*(.*)$", line)
                if m and m.group(1) not in d:
                    d[m.group(1)] = m.group(2).strip()
    except OSError:
        pass
    return d

def ts(t):
    return datetime.datetime.fromtimestamp(t).strftime("%Y-%m-%d %H:%M") if t else ""

def log(*a):
    print(*a, flush=True)

# ----------------------------------------------------------------------------- plan
def plan():
    os.makedirs(WORK, exist_ok=True)
    t0 = time.time()
    # archives on disk
    arch = {}
    for top in (ROOT + r"\downloads", r"D:\1. MOD STUFF\1. SKYRIM FILES", HOME + r"\Downloads"):
        for dp, dn, fn in os.walk(top):
            for n in fn:
                arch.setdefault(n.lower(), os.path.join(dp, n))
    # profiles
    profs = {}
    for e in os.scandir(ROOT + r"\profiles"):
        if e.is_dir():
            d = {}
            try:
                with open(os.path.join(e.path, "modlist.txt"), "r", encoding="utf-8", errors="replace") as f:
                    lines = [l.rstrip("\r\n") for l in f if l[:1] in "+-*"]
                for i, l in enumerate(lines):
                    d[l[1:]] = f"{'on' if l[0] == '+' else 'off'} #{len(lines) - i}"
            except OSError:
                pass
            profs[e.name] = d
    pnames = sorted(profs)

    jobs = []           # tree copies
    edits = []          # single-file copies: (mod, rel, size)
    sweep = collections.defaultdict(lambda: [0, 0])
    rows = []
    cls_tot = collections.defaultdict(lambda: [0, 0, 0])   # folders, files, bytes
    var_old = [0, 0]
    skyking = [0, 0]
    for e in sorted(os.scandir(MODS), key=lambda x: x.name.lower()):
        if not e.is_dir():
            continue
        nm = e.name
        ct = e.stat().st_ctime
        meta = read_meta(e.path)
        inst = meta.get("installationFile", "")
        base = lp(e.path)
        if nm.endswith("_separator"):
            cls = "separator"
        elif NAMED.search(nm):
            cls = "skipped-output" if SKIP_OUT.search(nm) else "ours"
        elif ct >= CUT and not inst:
            cls = "hand-placed"
        elif ct >= CUT:
            cls = "added-mod"
            mid = meta.get("modid", "")
            has_id = mid.lstrip("-").isdigit() and int(mid) > 0
            on_disk = os.path.basename(inst.replace("/", "\\")).lower() in arch
            if inst.lower().startswith("skyking toolkit"):
                cls = "skyking-conversion"
            elif not on_disk and not has_id:
                cls = "added-mod-no-source"
        else:
            cls = "base-mod"
        size = files = esize = efiles = 0
        for p, st in walk(e.path):
            size += st.st_size
            files += 1
            if cls in ("added-mod", "base-mod"):
                rel = p[len(base) + 1:]
                if rel.lower() == "meta.ini":
                    continue
                m, c = st.st_mtime, st.st_ctime
                if cls == "added-mod":
                    hit = (m > ct + 120) or (c > ct + 1860)
                    if max(m, c) > ct + 1860:
                        var_old[0] += 1; var_old[1] += st.st_size
                else:
                    hit = max(m, c) >= CUT
                    if not hit and ((SWEEP0 <= m < CUT) or (BASE_LATE <= c < CUT)):
                        sweep[nm][0] += 1; sweep[nm][1] += st.st_size
                if hit:
                    edits.append((nm, rel, st.st_size))
                    esize += st.st_size; efiles += 1
        if cls == "skyking-conversion":
            skyking[0] += 1; skyking[1] += size
            jobs.append({"src": e.path, "dst": os.path.join(DEST, DN["nodl"], "Skyking PBR conversions", nm), "xd": [], "group": "nodl"})
        elif cls == "added-mod-no-source":
            jobs.append({"src": e.path, "dst": os.path.join(DEST, DN["nodl"], "No download and no Nexus ID", nm), "xd": [], "group": "nodl"})
        if cls == "ours":
            jobs.append({"src": e.path, "dst": os.path.join(DEST, DN["ours"], nm), "xd": [], "group": "ours"})
        elif cls == "hand-placed":
            jobs.append({"src": e.path, "dst": os.path.join(DEST, DN["hand"], nm), "xd": [], "group": "hand"})
        cls_tot[cls][0] += 1; cls_tot[cls][1] += files; cls_tot[cls][2] += size
        af = arch.get(os.path.basename(inst.replace("/", "\\")).lower(), "") if inst else ""
        rows.append([nm, cls, ts(ct), meta.get("modid", ""), meta.get("version", ""), inst, af,
                     size, files, esize, efiles] + [profs[p].get(nm, "") for p in pnames])

    with open(os.path.join(WORK, "all-mods.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["mod folder", "class", "folder created", "nexus id", "version", "install archive recorded",
                    "archive found on disk at", "size bytes", "files", "edited bytes backed up", "edited files backed up"]
                   + ["profile: " + p for p in pnames])
        w.writerows(rows)
    with open(os.path.join(WORK, "re-download-list.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["mod folder", "nexus id", "nexus link", "version", "install archive recorded",
                    "archive still on disk at", "installed size GB", "folder created", "our edited files backed up"])
        for r in rows:
            if r[1] == "added-mod":
                link = f"https://www.nexusmods.com/skyrimspecialedition/mods/{r[3]}" if r[3].isdigit() and int(r[3]) > 0 else ""
                w.writerow([r[0], r[3], link, r[4], r[5], r[6], f"{r[7] / GB:.2f}", r[2], r[10]])
    with open(os.path.join(WORK, "skipped-machine-output.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["folder", "size GB", "files", "why skipped"])
        for r in rows:
            if r[1] == "skipped-output":
                w.writerow([r[0], f"{r[7] / GB:.2f}", r[8], "machine-built output, a tool rebuilds it"])
        w.writerow([r"_lane-state\pg-output-pbr-backup-20261220", "6.55", "28078", "copy of PG output"])
        w.writerow([r"D:\OmniVoice caches (.hf .venv .uvcache .uvpython .uvtool)", "25.9", "", "voice model and Python environment, re-downloadable"])
    with open(os.path.join(WORK, "edits.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["mod", "relpath", "size"])
        w.writerows(edits)
    with open(os.path.join(WORK, "sweep.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["mod", "files", "bytes"])
        for k, v in sorted(sweep.items(), key=lambda kv: -kv[1][1]):
            w.writerow([k, v[0], v[1]])

    # instance + outside tree jobs
    for d in INSTANCE_DIRS:
        p = os.path.join(ROOT, d)
        if os.path.isdir(p):
            jobs.append({"src": p, "dst": os.path.join(DEST, DN["inst"], d),
                         "xd": [x for x in INSTANCE_XD if x.lower().startswith(p.lower() + "\\")], "group": "inst"})
    loose = []
    for e in os.scandir(ROOT):
        if e.is_file() and not INSTANCE_FILES_SKIP.search(e.name):
            loose.append([e.path, os.path.join(DEST, DN["inst"], e.name)])
    for src, name, xd in OUTSIDE:
        if os.path.isdir(src):
            jobs.append({"src": src, "dst": os.path.join(DEST, DN["out"], name), "xd": xd,
                         "group": "volatile" if name in VOLATILE else "out"})
        else:
            log("MISSING source:", src)
    for src, name in OUTSIDE_FILES:
        if os.path.isfile(src):
            loose.append([src, os.path.join(DEST, DN["out"], name, os.path.basename(src))])

    gt = collections.defaultdict(lambda: [0, 0, 0])
    for j in jobs:
        s = n = 0
        for p, st in walk(j["src"], j["xd"]):
            s += st.st_size; n += 1
        j["bytes"] = s; j["files"] = n
        gt[j["group"]][0] += 1; gt[j["group"]][1] += n; gt[j["group"]][2] += s
    with open(os.path.join(WORK, "jobs.json"), "w", encoding="utf-8") as f:
        json.dump({"jobs": jobs, "loose": loose}, f, indent=1)

    eb = sum(x[2] for x in edits)
    total = sum(j["bytes"] for j in jobs) + eb
    free = shutil.disk_usage("D:\\").free
    log(f"plan took {time.time() - t0:.0f}s")
    log("\n== mod folders by class ==")
    for k in ("ours", "hand-placed", "skyking-conversion", "added-mod-no-source", "added-mod", "base-mod", "skipped-output", "separator"):
        v = cls_tot[k]
        log(f"  {k:15s} {v[0]:5d} folders {v[1]:8d} files {v[2] / GB:8.2f} GB")
    log(f"\n== edits inside other mods: {len(edits)} files, {eb / GB:.2f} GB, in {len({x[0] for x in edits})} folders")
    log(f"   (added mods with the older, looser rule would have been {var_old[0]} files, {var_old[1] / GB:.2f} GB)")
    log(f"== early-window sweep candidates (22-27 July, NOT in the plan yet): {sum(v[0] for v in sweep.values())} files, "
        f"{sum(v[1] for v in sweep.values()) / GB:.2f} GB in {len(sweep)} folders")
    for k, v in sorted(sweep.items(), key=lambda kv: -kv[1][1])[:12]:
        log(f"      {v[1] / GB:6.2f} GB {v[0]:6d} files  {k}")
    log(f"== Skyking Toolkit conversions among added mods: {skyking[0]} folders, {skyking[1] / GB:.2f} GB (copied in full)")
    log("\n== copy jobs ==")
    for k in ("ours", "hand", "nodl", "inst", "out", "volatile"):
        v = gt[k]
        log(f"  {k:9s} {v[0]:4d} trees {v[1]:8d} files {v[2] / GB:8.2f} GB")
    log(f"  loose files: {len(loose)}")
    log(f"\nTOTAL to copy: {total / GB:.1f} GB   |   D: free: {free / GB:.1f} GB   |   left after: {(free - total) / GB:.1f} GB")
    log("\n== 12 biggest trees ==")
    for j in sorted(jobs, key=lambda j: -j["bytes"])[:12]:
        log(f"  {j['bytes'] / GB:6.2f} GB {j['files']:7d} files  {j['src']}")

# ----------------------------------------------------------------------------- copy
def robo(src, dst, xd, logf):
    cmd = ["robocopy", src, dst, "/E", "/COPY:DAT", "/DCOPY:DAT", "/R:1", "/W:1", "/MT:16", "/XJ",
           "/NP", "/NFL", "/NDL", "/NJH", "/UNILOG+:" + logf]
    if xd:
        cmd += ["/XD"] + xd
    return subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode

def copy():
    with open(os.path.join(WORK, "jobs.json"), encoding="utf-8") as f:
        J = json.load(f)
    need = sum(j["bytes"] for j in J["jobs"])
    free = shutil.disk_usage("D:\\").free
    if need > free - 8 * GB:
        log(f"STOP: need {need / GB:.1f} GB, only {free / GB:.1f} GB free"); sys.exit(2)
    for k in DN.values():
        os.makedirs(os.path.join(DEST, k), exist_ok=True)
    logs = os.path.join(DEST, "_logs")
    os.makedirs(logs, exist_ok=True)
    t0 = time.time()
    res = []
    # lists + every meta.ini
    L = os.path.join(DEST, DN["lists"])
    for n in ("all-mods.csv", "re-download-list.csv", "skipped-machine-output.csv"):
        shutil.copy2(os.path.join(WORK, n), os.path.join(L, n))
    shutil.copy2(os.path.join(WORK, "edits.csv"), os.path.join(L, "edited-files-backed-up.csv"))
    nmeta = 0
    for e in os.scandir(MODS):
        if e.is_dir():
            s = os.path.join(e.path, "meta.ini")
            if os.path.isfile(s):
                d = os.path.join(L, "meta-ini (every mod)", e.name)
                os.makedirs(lp(d), exist_ok=True)
                shutil.copy2(lp(s), lp(os.path.join(d, "meta.ini")))
                nmeta += 1
    log(f"lists + {nmeta} meta.ini copied  [{time.time() - t0:.0f}s]")
    # single edited files
    fails = []
    n = 0
    with open(os.path.join(WORK, "edits.csv"), encoding="utf-8") as f:
        rd = csv.reader(f); next(rd)
        for mod, rel, size in rd:
            s = os.path.join(MODS, mod, rel)
            d = os.path.join(DEST, DN["edits"], mod, rel)
            try:
                os.makedirs(lp(os.path.dirname(d)), exist_ok=True)
                shutil.copy2(lp(s), lp(d))
                n += 1
            except OSError as ex:
                fails.append([s, str(ex)])
    log(f"edited files copied: {n}, failed: {len(fails)}  [{time.time() - t0:.0f}s]")
    for src, dst in J["loose"]:
        try:
            os.makedirs(lp(os.path.dirname(dst)), exist_ok=True)
            shutil.copy2(lp(src), lp(dst))
        except OSError as ex:
            fails.append([src, str(ex)])
    # trees, volatile ones last
    order = [j for j in J["jobs"] if j["group"] != "volatile"] + [j for j in J["jobs"] if j["group"] == "volatile"]
    done = 0
    lastg = None
    for i, j in enumerate(order):
        if j["group"] != lastg:
            log(f"-- group {j['group']}  [{time.time() - t0:.0f}s, {done / GB:.1f} GB so far]")
            lastg = j["group"]
        rc = robo(j["src"], j["dst"], j["xd"], os.path.join(logs, f"robocopy-{j['group']}.log"))
        done += j["bytes"]
        res.append([j["group"], j["src"], j["dst"], rc, j["files"], j["bytes"]])
        if rc >= 8:
            log(f"   robocopy code {rc}: {j['src']}")
    with open(os.path.join(logs, "copy-results.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["group", "source", "backup", "robocopy code (below 8 = ok)", "files", "bytes"])
        w.writerows(res)
    with open(os.path.join(logs, "copy-failures.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["source", "error"])
        w.writerows(fails)
    bad = [r for r in res if r[3] >= 8]
    log(f"\nCOPY DONE in {(time.time() - t0) / 60:.1f} min. trees: {len(res)}, with robocopy errors: {len(bad)}, single-file failures: {len(fails)}")
    log(f"D: free now: {shutil.disk_usage('D:' + chr(92)).free / GB:.1f} GB")

# ----------------------------------------------------------------------------- verify
def h(path):
    x = hashlib.blake2b(digest_size=16)
    with open(lp(path), "rb") as f:
        while True:
            b = f.read(4 * 1024 * 1024)
            if not b:
                break
            x.update(b)
    return x.hexdigest()

def check(pair):
    src, dst, group = pair
    try:
        ss = os.stat(lp(src))
    except OSError:
        return (group, src, dst, "source-gone", 0, "")
    try:
        ds = os.stat(lp(dst))
    except OSError:
        return (group, src, dst, "MISSING", ss.st_size, "")
    if ss.st_size != ds.st_size:
        return (group, src, dst, "SIZE", ss.st_size, "")
    try:
        a = h(src); b = h(dst)
    except OSError as ex:
        return (group, src, dst, "READ-ERROR", ss.st_size, "")
    return (group, src, dst, "ok" if a == b else "DIFFERENT", ss.st_size, b)

def verify():
    with open(os.path.join(WORK, "jobs.json"), encoding="utf-8") as f:
        J = json.load(f)
    t0 = time.time()
    pairs = []
    for j in J["jobs"]:
        base = lp(j["src"])
        for p, st in walk(j["src"], j["xd"]):
            pairs.append((unlp(p), os.path.join(j["dst"], p[len(base) + 1:]), j["group"]))
    with open(os.path.join(WORK, "edits.csv"), encoding="utf-8") as f:
        rd = csv.reader(f); next(rd)
        for mod, rel, size in rd:
            pairs.append((os.path.join(MODS, mod, rel), os.path.join(DEST, DN["edits"], mod, rel), "edits"))
    for src, dst in J["loose"]:
        pairs.append((src, dst, "loose"))
    log(f"checking {len(pairs)} files ...")
    tot = collections.defaultdict(lambda: collections.Counter())
    byt = collections.Counter()
    bad = []
    L = os.path.join(DEST, DN["lists"])
    with open(os.path.join(L, "checksums.csv"), "w", newline="", encoding="utf-8-sig") as cf:
        cw = csv.writer(cf)
        cw.writerow(["file in backup", "size", "blake2b-128", "original location"])
        with ThreadPoolExecutor(max_workers=6) as ex:
            for i, r in enumerate(ex.map(check, pairs, chunksize=64)):
                group, src, dst, status, size, hx = r
                tot[group][status] += 1
                if status == "ok":
                    byt[group] += size
                    cw.writerow([dst[len(DEST) + 1:], size, hx, src])
                else:
                    bad.append(r)
                if i and i % 100000 == 0:
                    log(f"   {i} checked  [{time.time() - t0:.0f}s]")
    with open(os.path.join(DEST, "_logs", "verify-problems.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["group", "source", "backup", "problem", "size"])
        for r in bad:
            w.writerow(r[:5])
    log(f"\nVERIFY DONE in {(time.time() - t0) / 60:.1f} min")
    for g in sorted(tot):
        c = tot[g]
        log(f"  {g:9s} ok {c['ok']:8d} ({byt[g] / GB:7.2f} GB) | missing {c['MISSING']} | size {c['SIZE']} | different {c['DIFFERENT']} | read-error {c['READ-ERROR']} | source-gone {c['source-gone']}")
    log(f"TOTAL ok: {sum(c['ok'] for c in tot.values())} files, {sum(byt.values()) / GB:.2f} GB;  problems: {len(bad)}")
    for r in bad[:25]:
        log("   ", r[3], r[1])

{"plan": plan, "copy": copy, "verify": verify}[STAGE]()
