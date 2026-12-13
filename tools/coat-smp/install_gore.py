"""2026-10-24: install designs/stage/gore (Gore's armor + final armor SMP) as the NEW mod 'Authoria - SMP Gore' and register it
enabled directly above 'Authoria - SMP Vanilla Coats' in every profile that has '+Gore'. MO2 + game must be closed. Replaced
files are backed up outside mods/; modlist.txt backed up as .bak-goresmp-20261024 (byte-preserving, CRLF kept). Idempotent.
Then reports which mod wins each staged path per profile."""
import os, sys, shutil, hashlib, subprocess, datetime
ROOT = r"C:\1. AUTHORIA"
STAGE = os.path.join(ROOT, r"_tools\coat-smp\designs\stage\gore")
NEW, ANCHOR = "Authoria - SMP Gore", "Authoria - SMP Vanilla Coats"
MOD = os.path.join(ROOT, "mods", NEW)
BK = r"D:\1. MOD STUFF\- ARR STUFF\coat-smp-backups\gore-%s" % datetime.datetime.now().strftime("%Y%m%d-%H%M")
tl = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
if "modorganizer.exe" in tl or "skyrimse.exe" in tl:
    sys.exit("MO2 or the game is running - nothing written")
h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
rels = [os.path.relpath(os.path.join(d, f), STAGE) for d, _, fs in os.walk(STAGE) for f in fs]
new = rep = same = 0
for r in rels:
    dst = os.path.join(MOD, r); src = os.path.join(STAGE, r)
    if os.path.exists(dst):
        if h(dst) == h(src): same += 1; continue
        b = os.path.join(BK, r); os.makedirs(os.path.dirname(b), exist_ok=True); shutil.copy2(dst, b); rep += 1
    else:
        new += 1
    os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst)
bad = [r for r in rels if h(os.path.join(MOD, r)) != h(os.path.join(STAGE, r))]
print(f"{len(rels)} staged files: {new} new, {rep} replaced (backed up to {BK if rep else '-'}), {same} unchanged; hash mismatches {len(bad)}")
for prof in sorted(os.listdir(os.path.join(ROOT, "profiles"))):
    p = os.path.join(ROOT, "profiles", prof, "modlist.txt")
    if not os.path.exists(p): continue
    raw = open(p, "rb").read(); nl = b"\r\n" if b"\r\n" in raw else b"\n"; lines = raw.split(nl)
    names = [l[1:].decode("utf-8") for l in lines if l[:1] in (b"+", b"-")]
    if "+Gore".encode() not in lines or ANCHOR not in names: continue
    if NEW not in names:
        i = next(k for k, l in enumerate(lines) if l[:1] in (b"+", b"-") and l[1:].decode("utf-8") == ANCHOR)
        if not os.path.exists(p + ".bak-goresmp-20261024"): open(p + ".bak-goresmp-20261024", "wb").write(raw)
        lines.insert(i, b"+" + NEW.encode("utf-8")); open(p, "wb").write(nl.join(lines))
        print(f"{prof}: registered at line {i + 1}")
    on = [l[1:].decode("utf-8") for l in lines if l[:1] == b"+"]
    lost = [(r, w) for r in rels for w in [next((m for m in on if os.path.exists(os.path.join(ROOT, "mods", m, r))), None)] if w != NEW]
    print(f"{prof}: {NEW} wins {len(rels) - len(lost)} of {len(rels)}" + "".join(f"\n   LOSES {r} to {w}" for r, w in lost))
