"""RaceMenu preset neck fix (2026-11-13): make every UBE .jslot preset match the 'bish' presets at the neck.
  1. actor.weight -> 100   (the body's weight morph, SkinnyMorph, only moves ~1,600 verts around the neck, up to 0.91;
                            at weight < 100 the body neck ring leaves the head)
  2. head sculpt deltas frozen in the neck column (z<=114.5 fully, ramp to free by 116.25, jaw distance gate 3.5->5.5)
Skips bish*.jslot. Pristine copies + manifest go to the backup dir. Idempotent.
usage: python preset_neck_fix.py <backup-dir> [--apply]"""
import sys, os, json, glob, shutil, subprocess, hashlib
import numpy as np
sys.path.insert(0, r'C:\1. AUTHORIA\_tools\ube-neck-pin\from-bodypin3')
from nifparse import load_mesh

BK = sys.argv[1]; APPLY = '--apply' in sys.argv
MODS = r'C:\1. AUTHORIA\mods'; NV = 11498
if APPLY:
    tl = subprocess.run(['tasklist'], capture_output=True, text=True).stdout.lower()
    if 'modorganizer.exe' in tl or 'skyrimse.exe' in tl: sys.exit('REFUSED: MO2 or the game is running.')

_, hs = load_mesh(MODS + r'\Authoria - Fix - UBE Neck Seam\meshes\!UBE\Head\FemaleHead_tangent.nif')
H = np.array(max(hs, key=lambda s: len(s['positions']))['positions'], np.float64); assert len(H) == NV
_, bs = load_mesh(MODS + r'\Authoria - Bodyslide Output - UBE\Meshes\!UBE\Body\femalebody_tangent_1.nif')
P = np.array(next(s for s in bs if s['name'] == 'BaseShape')['positions'], np.float64); top = P[P[:, 2] > 105]
dist = np.array([np.linalg.norm(top - h, axis=1).min() for h in H])
def sstep(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
KEEP = 1 - (1 - sstep(H[:, 2], 114.5, 116.25)) * (1 - sstep(dist, 3.5, 5.5))     # 0 = frozen, 1 = free
FROZEN = KEEP < 1e-9

files = []
for root in (MODS, r'C:\1. AUTHORIA\overwrite'):
    files += glob.glob(root + r'\**\CharGen\Presets\**\*.jslot', recursive=True)
done = 0; rows = []; manifest = {}
for p in sorted(files):
    name = os.path.basename(p)
    if name.lower().startswith('bis'): continue                     # the user's own presets (bish*, bisshhh) are the reference
    rel = p.replace('C:\\1. AUTHORIA\\', ''); b = os.path.join(BK, rel); live = open(p, 'rb').read()
    raw = open(b, 'rb').read() if os.path.exists(b) else live      # ALWAYS recompute from the pristine copy (no double-scaling)
    bom = raw.startswith(b'\xef\xbb\xbf'); text = raw.decode('utf-8-sig')
    if '!UBE' not in text and 'UBE_AllRace' not in text: continue
    j = json.loads(text); a = j.get('actor') or {}; w0 = a.get('weight'); m = j.get('morphs') or {}
    div = m.get('sculptDivisor') or 1; before = after = 0.0
    if w0 is not None and abs(float(w0) - 100) > 1e-6: a['weight'] = 100
    for s in (m.get('sculpt') or []):
        if s.get('vertices') != NV or not s.get('data') or 'head' not in str(s.get('host', '')).lower(): continue
        out = []
        for e in s['data']:
            i = e[0]
            if not (0 <= i < NV): out.append(e); continue        # stray index in the preset: leave as authored
            d = np.array(e[1:4], np.float64); mag = np.linalg.norm(d) / div
            if FROZEN[i]: before = max(before, mag)
            if KEEP[i] < 1.0:
                nd = [int(round(x)) for x in d * KEEP[i]]
                e = [i] + nd + list(e[4:])
            if FROZEN[i]: after = max(after, np.linalg.norm(e[1:4]) / div)
            if any(e[1:4]): out.append(e)
        s['data'] = out
    new = json.dumps(j, ensure_ascii=False, indent='\t').encode('utf-8'); json.loads(new.decode('utf-8'))
    new = (b'\xef\xbb\xbf' if bom else b'') + new
    semantic = json.loads(live.decode('utf-8-sig')) != j; changed = semantic
    rows.append((name, w0, before, after, changed))
    if not changed: continue
    done += 1
    if APPLY:
        if not os.path.exists(b): os.makedirs(os.path.dirname(b), exist_ok=True); shutil.copy2(p, b)
        manifest[rel] = hashlib.sha256(raw).hexdigest()
        with open(p, 'wb') as f: f.write(new)
for name, w0, b, a, c in rows:
    print('%-40s weight %-6s -> 100 | seam sculpt %.3f -> %.3f | %s' % (name[:40], ('%g' % float(w0)) if w0 is not None else '-', b, a, 'CHANGED' if c else 'already fixed'))
if APPLY and manifest:
    mp = os.path.join(BK, 'manifest.json'); old = json.load(open(mp)) if os.path.exists(mp) else {}
    old.update({k: v for k, v in manifest.items() if k not in old}); json.dump(old, open(mp, 'w'), indent=1)
print('\n%d UBE presets checked, %d %s' % (len(rows), done, 'written' if APPLY else 'would change (dry run)'))
