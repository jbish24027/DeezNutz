"""2026-10-31: install ONLY the WPrisoner_* designs' staged files into 'Authoria - SMP Vanilla Coats' (rebuild.py --install refused:
a stale Hardanger _0 sits in stage/m, older than the installed hand-fixed copy, and '!UBE' vs '!ube' case made siblings look foreign).
Same safety as install_stage.py: MO2 + game closed, backups outside the mods tree, hashes verified, winner report per profile."""
import os, sys, glob, shutil, hashlib, subprocess, datetime, runpy
ROOT = r"C:\1. AUTHORIA"
STAGE = os.path.join(ROOT, r"_tools\coat-smp\designs\stage\m")
MOD = os.path.join(ROOT, r"mods\Authoria - SMP Vanilla Coats")
BK = r"D:\1. MOD STUFF\- ARR STUFF\coat-smp-backups\%s-prisoner" % datetime.datetime.now().strftime("%Y%m%d-%H%M")
tl = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
if "modorganizer.exe" in tl or "skyrimse.exe" in tl:
    sys.exit("MO2 or the game is running - nothing written")
rels = []
import json, re
only = sys.argv[1] if len(sys.argv) > 1 and re.fullmatch(r'women|men|dress|sweep\d+', sys.argv[1]) else None
if only: sys.argv.pop(1)
pats = {'women': [r"designs\women\w_wprisoner_*.py"], 'men': [r"designs\robe_mprisoner_*.py"],       # men: 10-31 round 2
        'dress': [r"designs\women\w_wccedress2_*.py"]}                                              # AP start dress: round 3
if only and only.startswith('sweep'):        # long-skirt sweep batch N: the designs index.json lists for that batch
    SW = os.path.join(ROOT, r"_tools\coat-smp\designs\women\sweep")
    LOGS = os.path.join(ROOT, r"_tools\coat-smp\designs\out\logs")
    pats[only], held = [], []
    for n, v in json.load(open(os.path.join(SW, 'index.json')))['index'].items():
        if v['batch'] != int(only[5:]): continue
        vl = os.path.join(LOGS, n + '_verify.log')      # only designs whose LAST verify passed with no FAIL line
        ok = os.path.exists(vl) and 'FAIL' not in open(vl, encoding='utf-8', errors='replace').read() and \
            os.path.getmtime(vl) >= os.path.getmtime(os.path.join(LOGS, n + '_build.log'))
        (pats[only] if ok else held).append(os.path.join(SW, 'w_' + n.lower() + '.py') if ok else n)
    print(f'{only}: {len(pats[only])} designs pass, held back {len(held)}: {held}')
for f in [f for k in ([only] if only else ['women', 'men', 'dress']) for p in pats[k] for f in glob.glob(os.path.join(ROOT, r"_tools\coat-smp", p))]:
    t = next(iter(runpy.run_path(f)['DESIGN']['targets'].values()))
    rels += [t['out'].format(i).replace('/', '\\') for i in (0, 1)] + [t['xml']]
    # the body-morph .tri retri.py rebuilt for it (the nif's BODYTRI path), when staged
    m = re.search(rb'([!A-Za-z0-9_ \\/.-]{1,200}\.tri)\x00?', open(os.path.join(STAGE, rels[-2]), 'rb').read(), re.I)
    if m:
        tri = 'meshes\\' + m.group(1).decode('latin1').replace('/', '\\')
        if os.path.exists(os.path.join(STAGE, tri)): rels.append(tri)
        else: print('no staged .tri (run retri.py):', tri)
h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
new = rep = same = 0
for r in rels:
    src = os.path.join(STAGE, r); dst = os.path.join(MOD, r)
    if not os.path.exists(src): sys.exit("missing in stage: " + r)
    if os.path.exists(dst) and h(dst) == h(src): same += 1; continue
    if os.path.exists(dst):
        b = os.path.join(BK, r); os.makedirs(os.path.dirname(b), exist_ok=True); shutil.copy2(dst, b); rep += 1
    else:
        new += 1
    os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst)
bad = [r for r in rels if h(os.path.join(MOD, r)) != h(os.path.join(STAGE, r))]
print(f"{len(rels)} files: {new} new, {same} unchanged, {rep} replaced (backups {BK if rep else '-'}); hash mismatches {len(bad)}")
for prof in sys.argv[1:]:
    on = [l[1:] for l in open(os.path.join(ROOT, "profiles", prof, "modlist.txt"), encoding="utf-8").read().splitlines() if l.startswith("+")]
    lost = [(r, next((m for m in on if os.path.exists(os.path.join(ROOT, "mods", m, r))), None)) for r in rels]
    lost = [(r, w) for r, w in lost if w != "Authoria - SMP Vanilla Coats"]
    print(f"{prof}: coats mod wins {len(rels) - len(lost)} of {len(rels)}" + "".join(f"\n   LOSES {r} to {w}" for r, w in lost))
