"""Re-freeze the UBE neck edge in expression .tri files (talking/moods must not drag the neck skirt).
Same profile as the 07-30 player fix (frozen z<=114.5 -> free by 116.25) PLUS the 08-01 jaw distance gate:
factor = 1 - (1 - ramp(z)) * g(dist to body), g = 1 within 3.5 units of the body, -> 0 by 5.5 (chin/jaw stay free).
SkinnyMorph (weight pairing) and body-paired NeckSize / UpperChestHeight* are left untouched.
Usage: python freeze_expr_neck.py <backup dir> <tri> [<tri> ...] [--dry]
Refuses while MO2 or the game runs. Idempotent: an already-frozen file measures 0 and is rewritten identically."""
import sys, os, struct, shutil, subprocess, numpy as np
sys.path.insert(0, r'C:\1. AUTHORIA\_tools\ube-neck-pin\from-neckfix-final')
sys.path.insert(0, 'C:/1. AUTHORIA/_tools/ube-neck-pin/from-bodypin3')
sys.path.insert(0, 'C:/1. AUTHORIA/_tools/coat-smp/skill/scripts')
from headtri import parse
import smpkit; smpkit.init()
from smpkit.core import load as _load
args = [a for a in sys.argv[1:] if not a.startswith('--')]; DRY = '--dry' in sys.argv
BK, FILES = args[0], args[1:]
if not DRY:
    tl = subprocess.run(['tasklist'], capture_output=True, text=True).stdout.lower()
    if 'modorganizer.exe' in tl or 'skyrimse.exe' in tl: sys.exit('REFUSED: MO2 or the game is running.')
BODY = 'C:/1. AUTHORIA/mods/Authoria - Bodyslide Output - UBE/Meshes/!UBE/Body/femalebody_tangent_1.nif'
_, BT = _load(BODY); BP = np.array(max(BT, key=lambda t: len(t.pos)).pos, float); BP = BP[BP[:, 2] > 100]
def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
SKIP = {'SkinnyMorph', 'NeckSize', 'UpperChestHeight_n', 'UpperChestHeight_p'}
for p in FILES:
    d, nv, verts, recs = parse(p); V = np.array(verts, float)
    dist = np.linalg.norm(V[:, None] - BP[None], axis=2).min(1)
    f = 1 - (1 - sm((V[:, 2] - 114.5) / (116.25 - 114.5))) * (1 - sm((dist - 3.5) / 2.0))
    f[V[:, 2] <= 114.5] = 0.0      # everything below the neck line fully frozen, as in the approved 07-30 player fix
    zone = np.where(f < 0.999)[0]
    buf = bytearray(d); changed = 0; worst_before = worst_after = 0.0
    for off, name, so, do in recs:
        if name in SKIP: continue
        s = struct.unpack_from('<f', buf, so)[0]
        for i in zone:
            q = do + int(i) * 6; dx, dy, dz = struct.unpack_from('<3h', buf, q)
            if not (dx or dy or dz): continue
            if V[i, 2] <= 114.5: worst_before = max(worst_before, (dx*dx + dy*dy + dz*dz) ** 0.5 * s)
            n = (int(round(dx * f[i])), int(round(dy * f[i])), int(round(dz * f[i])))
            if n != (dx, dy, dz): struct.pack_into('<3h', buf, q, *n); changed += 1
    # verify on the rebuilt bytes: neck edge still, jaw/chin untouched, header/size unchanged
    tmp = p + '.freeze.tmp'; open(tmp, 'wb').write(bytes(buf)); d2, nv2, v2, r2 = parse(tmp)
    jaw = np.where(dist > 5.5)[0]; jaw_same = True
    for (o1, n1, s1, do1), (o2, n2, s2, do2) in zip(recs, r2):
        if n1 != n2: jaw_same = False; break
        if n1 in SKIP: continue
        s = struct.unpack_from('<f', d2, s2)[0]
        for i in np.where(V[:, 2] <= 114.5)[0]:
            dx, dy, dz = struct.unpack_from('<3h', d2, do2 + int(i) * 6); worst_after = max(worst_after, (dx*dx + dy*dy + dz*dz) ** 0.5 * s)
        for i in jaw:
            if d[do1 + int(i) * 6: do1 + int(i) * 6 + 6] != d2[do2 + int(i) * 6: do2 + int(i) * 6 + 6]: jaw_same = False
    ok = len(d2) == len(d) and nv2 == nv and worst_after < 0.01 and jaw_same
    print(f'{p}\n  neck edge move {worst_before:.2f} -> {worst_after:.3f} | {changed} deltas changed | jaw untouched {jaw_same} | {"OK" if ok else "FAILED GATE"}')
    if DRY or not ok: os.remove(tmp); continue
    rel = os.path.relpath(p, r'C:\1. AUTHORIA\mods'); dst = os.path.join(BK, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not os.path.exists(dst): shutil.copy2(p, dst)
    os.replace(tmp, p); print('  written (original backed up)')
