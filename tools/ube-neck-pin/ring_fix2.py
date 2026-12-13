"""Outfit neck-ring match, round 2 (2026-10-24, Mjoll's seam). Same fix as ring_match.py (the outfit body copy's Head weight
on every neck-ring vert is set to the pinned naked UBE body's, the difference moving to/from the first FALLBACK bone), with
two gaps closed: (1) it scans every skinned shape of every file in a LIST (no census csv), and (2) a *_0.nif is matched
against the body's _0 ring (ring_match used the _1 ring for both, and the _0 rings sit 0.67 off it, so every _0 file was
silently skipped - half of all NPC weights kept the seam). Usage: python ring_fix2.py <backup-dir> <list.txt> [--dry]
--dry = the scan: prints MISMATCH per shape and writes <list>.scan.csv. Re-run after any BodySlide / converter rebuild."""
import os, sys, csv, struct, shutil
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'ring_match.py'), encoding='utf-8').read().split('\nbn_ = Nif(BODY)')[0]
argv = sys.argv; sys.argv = [argv[0], 'x', 'x']; rm = {'__file__': os.path.join(HERE, 'ring_match.py')}
exec(compile(src, 'ring_match', 'exec'), rm); sys.argv = argv
Nif, load_mesh, pf, HEAD = rm['Nif'], rm['load_mesh'], rm['pf'], rm['HEAD']
shape_ctx, weights, write = rm['shape_ctx'], rm['weights'], rm['write']
BK, LST = sys.argv[1], sys.argv[2]; DRY = '--dry' in sys.argv
BODY = {w: os.path.join(pf['MODS_ROOT'], 'Authoria - Bodyslide Output - UBE', 'Meshes', '!UBE', 'Body', 'femalebody_tangent_%s.nif' % w) for w in ('0', '1')}
RING = {}
for w, bpath in BODY.items():
    bn_ = Nif(bpath); _, bsh = load_mesh(bpath); bc = shape_ctx(bn_, bsh, 'BaseShape', bytearray(bn_.data))
    ring = np.where(bc['pos'][:, 2] >= 113.5)[0]
    RING[w] = (bc['pos'][ring], np.array([weights(bn_.data, bc, int(v))[0].get(HEAD, 0.0) for v in ring]))
    print('body _%s: %d ring verts, Head %.3f..%.3f' % (w, len(ring), RING[w][1].min(), RING[w][1].max()))

files = [l.strip() for l in open(LST, encoding='utf-8') if l.strip()]
rows = []; done = 0; skips = []
for path in files:
    w = '0' if path.lower().endswith('_0.nif') else '1'; RP, RW = RING[w]
    try: nif = Nif(path); _, shapes = load_mesh(path)
    except Exception as e: skips.append((path, '-', 'unreadable %r' % e)); continue
    buf = bytearray(nif.data); notes = []; touched = False
    for sh in shapes:
        if sh.get('positions') is None or len(sh['positions']) < 20: continue
        pos = np.asarray(sh['positions'], np.float32); cand = np.where(pos[:, 2] >= 112.5)[0]
        if not len(cand): continue
        d = np.linalg.norm(pos[cand][:, None, :] - RP[None, :, :], axis=2); on = cand[d.min(axis=1) < 0.05]; j = d.argmin(axis=1)[d.min(axis=1) < 0.05]
        if not len(on): continue
        c = shape_ctx(nif, shapes, sh['name'], buf)
        if c is None: skips.append((path, sh['name'], 'no skin fields')); continue
        bad = [(int(v), float(RW[k])) for v, k in zip(on, j) if abs(weights(buf, c, int(v))[0].get(HEAD, 0.0) - RW[k]) >= 0.005]
        rows.append((path, sh['name'], len(on), len(bad), 'MISMATCH' if bad else 'OK'))
        if not bad: continue
        if DRY: notes.append('%s: %d of %d ring verts off' % (sh['name'], len(bad), len(on))); continue
        n = miss = 0
        for v, t in bad:
            cur, names_ = weights(buf, c, v); h = cur.get(HEAD, 0.0)
            if HEAD not in names_: miss += 1; continue
            recv = next((b for b in pf['FALLBACK'] if b in names_), None)
            if recv is None: miss += 1; continue
            delta = t - h; cur[HEAD] = t
            if delta < 0: cur[recv] = cur.get(recv, 0.0) - delta
            else:
                need = delta
                for b in [recv] + sorted((b for b in cur if b not in (HEAD, recv)), key=lambda b: -cur[b]):
                    take = min(need, cur.get(b, 0.0)); cur[b] = cur.get(b, 0.0) - take; need -= take
                    if need <= 1e-6: break
            top = sorted(((b, x) for b, x in cur.items() if x > 1e-4), key=lambda kv: -kv[1])[:4]
            tot = sum(x for _, x in top); top = [(b, x / tot) for b, x in top]
            if write(buf, c, v, top): n += 1; touched = True
            else: miss += 1
        notes.append('%s:%d%s' % (sh['name'], n, ' (%d skipped)' % miss if miss else ''))
        if miss: skips.append((path, sh['name'], '%d verts could not take Head' % miss))
    rel = os.path.relpath(path, pf['MODS_ROOT'])
    if notes and DRY: print('  MISMATCH %-95s %s' % (rel, '; '.join(notes)))
    if DRY or not touched or bytes(buf) == nif.data: continue
    tmp = path + '.ring.tmp'; open(tmp, 'wb').write(bytes(buf)); _, sh2 = load_mesh(tmp)
    if not all(np.array_equal(np.asarray(a['positions'], np.float32), np.asarray(b['positions'], np.float32))
               for a, b in zip(shapes, sh2) if a.get('positions') is not None and b.get('positions') is not None):
        os.remove(tmp); print('  FAIL-POSCHK', rel); continue
    dst = os.path.join(BK, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not os.path.exists(dst): shutil.copy2(path, dst)
    os.replace(tmp, path); done += 1; print('  FIXED %-93s %s' % (rel, '; '.join(notes)))
with open(LST + '.scan.csv', 'w', newline='', encoding='utf-8') as f:
    cw = csv.writer(f); cw.writerow(['path', 'shape', 'ring_verts', 'off', 'verdict']); cw.writerows(rows)
mm = sum(r[4] == 'MISMATCH' for r in rows)
print('\nfiles %d | shapes on the ring %d | MISMATCH %d | fixed files %d | skips %d' % (len(files), len(rows), mm, done, len(skips)))
for p, nm, why in skips[:40]: print('  SKIP %-80s %-20s %s' % (os.path.relpath(p, pf['MODS_ROOT']), nm, why))
