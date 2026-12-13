"""Outfit neck-ring match (2026-10-22). Outfit body copies (BaseShape etc.) whose Head weights on the neck ring
differ from the pinned naked UBE body open a seam when the head turns. For each listed shape, every vert sitting on
the body ring (Z >= 113.5, within 0.05 of a body ring vert) gets the body's Head weight; the difference goes to or
comes from the first FALLBACK bone (Spine2 normally). Same vbuf + every-partition write path as pin_files.py.
Usage: python ring_match.py <backup-dir> <ring_scan.csv> [--dry]
Re-run after any BodySlide or converter rebuild of these outfits."""
import os, sys, csv, struct, shutil
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'pin_files.py'), encoding='utf-8').read().split('\ntargets =')[0]
pf = {'__file__': os.path.join(HERE, 'pin_files.py')}
argv = sys.argv; sys.argv = [argv[0], 'x']; exec(compile(src, 'pin_files', 'exec'), pf); sys.argv = argv
Nif, load_mesh, f16_encode = pf['Nif'], pf['load_mesh'], pf['f16_encode']
HEAD = 'NPC Head [Head]'
BK, CSV = sys.argv[1], sys.argv[2]; DRY = '--dry' in sys.argv
BODY = os.path.join(pf['MODS_ROOT'], 'Authoria - Bodyslide Output - UBE', 'Meshes', '!UBE', 'Body', 'femalebody_tangent_1.nif')


def shape_ctx(nif, shapes, name, buf):
    for i in range(nif.num_blocks):
        if nif.btype(i) not in ('BSTriShape', 'BSDynamicTriShape'): continue
        s2 = nif.parse_shape(i)
        if s2['name'] != name or s2['skin_ref'] < 0: continue
        si = nif.parse_skin_instance(s2['skin_ref']); pl = pf['walk_partition'](nif, si['partition_ref'])
        if not pl['vsize']: continue
        n = pl['dsize'] // pl['vsize']
        sh = next((s for s in shapes if s['name'] == name and s.get('positions') is not None and len(s['positions']) == n), None)
        if sh is None: continue
        dso = pf['skin_offset'](pl['desc'], pl['dsize'], pl['vsize'], nif.btype(i) == 'BSDynamicTriShape')
        if dso is None: return None
        inst = si['bone_names']
        local = len(pl['parts']) == 1 and pl['parts'][0]['bones'] != list(range(len(inst)))
        vp = {}
        for pidx, p in enumerate(pl['parts']):
            for lk, gv in enumerate(p['vertex_map']): vp.setdefault(gv, []).append((pidx, lk))
        return dict(pl=pl, dso=dso, inst=inst, local=local, vp=vp, pos=np.array(sh['positions'], np.float32))
    return None


def weights(buf, c, v):
    ws, bi = pf['read_vbuf'](buf, c['pl'], c['dso'], v)
    occ = c['vp'].get(v)
    names = [c['inst'][b] for b in c['pl']['parts'][occ[0][0]]['bones']] if c['local'] and occ else c['inst']
    cur = {}
    for w, b in zip(ws, bi):
        if w > 0 and b < len(names): cur[names[b]] = cur.get(names[b], 0.0) + w
    return cur, names


def write(buf, c, v, top):
    pl, occ = c['pl'], c['vp'].get(v, [])
    wn = [c['inst'][b] for b in pl['parts'][occ[0][0]]['bones']] if c['local'] else c['inst']
    if any(bn not in wn for bn, _ in top): return False
    for pidx, lk in occ:  # every partition must hold every bone, else skip the vert everywhere
        pn = [c['inst'][b] for b in pl['parts'][pidx]['bones']]
        if pl['parts'][pidx]['w_off'] is not None and any(bn not in pn for bn, _ in top): return False
    base = pl['vbuf_off'] + v * pl['vsize'] + c['dso']
    for k in range(4):
        bn, w = top[k] if k < len(top) else (top[0][0], 0.0)
        struct.pack_into('<H', buf, base + 2 * k, f16_encode(w))
        struct.pack_into('<B', buf, base + 8 + k, wn.index(bn))
    for pidx, lk in occ:
        p = pl['parts'][pidx]
        if p['w_off'] is None or p['bi_off'] is None: continue
        pn = [c['inst'][b] for b in p['bones']]
        for s in range(p['nwpv']):
            bn, w = top[s] if s < len(top) else (top[0][0], 0.0)
            struct.pack_into('<f', buf, p['w_off'] + 4 * (p['nwpv'] * lk + s), w)
            struct.pack_into('<B', buf, p['bi_off'] + p['nwpv'] * lk + s, pn.index(bn))
    return True


bn_ = Nif(BODY); _, bsh = load_mesh(BODY)
bc = shape_ctx(bn_, bsh, 'BaseShape', bytearray(bn_.data))
ring = np.where(bc['pos'][:, 2] >= 113.5)[0]
RP = bc['pos'][ring]; RW = np.array([weights(bn_.data, bc, int(v))[0].get(HEAD, 0.0) for v in ring])

jobs = {}
for r in csv.DictReader(open(CSV, encoding='utf-8')):
    if r['verdict'] == 'MISMATCH': jobs.setdefault(r['path'], []).append(r['shape'])
print('files %d shapes %d' % (len(jobs), sum(map(len, jobs.values()))))
done = 0; skips = []
for path, names in sorted(jobs.items()):
    nif = Nif(path); _, shapes = load_mesh(path); buf = bytearray(nif.data); notes = []
    for nm in names:
        c = shape_ctx(nif, shapes, nm, buf)
        if c is None: skips.append((path, nm, 'no skin fields')); continue
        d = np.linalg.norm(c['pos'][:, None, :] - RP[None, :, :], axis=2)
        j = d.argmin(axis=1); ok = np.where(d.min(axis=1) < 0.05)[0]
        n = miss = 0
        for v in ok:
            v = int(v); t = float(RW[j[v]])
            cur, names_ = weights(buf, c, v)
            h = cur.get(HEAD, 0.0)
            if abs(h - t) < 0.005: continue
            if HEAD not in names_:
                miss += 1; continue
            recv = next((b for b in pf['FALLBACK'] if b in names_), None)
            if recv is None: miss += 1; continue
            delta = t - h  # >0: Head gains, taken from recv first then the other non-Head bones
            cur[HEAD] = t
            if delta < 0: cur[recv] = cur.get(recv, 0.0) - delta
            else:
                need = delta
                for b in [recv] + sorted((b for b in cur if b not in (HEAD, recv)), key=lambda b: -cur[b]):
                    take = min(need, cur.get(b, 0.0)); cur[b] = cur.get(b, 0.0) - take; need -= take
                    if need <= 1e-6: break
            top = sorted(((b, w) for b, w in cur.items() if w > 1e-4), key=lambda kv: -kv[1])[:4]
            tot = sum(w for _, w in top); top = [(b, w / tot) for b, w in top]
            if write(buf, c, v, top): n += 1
            else: miss += 1
        notes.append('%s:%d%s' % (nm, n, ' (%d skipped)' % miss if miss else ''))
        if miss: skips.append((path, nm, '%d verts could not take Head' % miss))
    rel = os.path.relpath(path, pf['MODS_ROOT'])
    if DRY:
        print('  DRY %-95s %s' % (rel, '; '.join(notes))); continue
    if bytes(buf) == nif.data: continue
    tmp = path + '.ring.tmp'; open(tmp, 'wb').write(bytes(buf))
    _, sh2 = load_mesh(tmp)
    if not all(np.array_equal(np.asarray(a['positions'], np.float32), np.asarray(b['positions'], np.float32))
               for a, b in zip(shapes, sh2) if a.get('positions') is not None and b.get('positions') is not None):
        os.remove(tmp); print('  FAIL-POSCHK', rel); continue
    dst = os.path.join(BK, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not os.path.exists(dst): shutil.copy2(path, dst)
    os.replace(tmp, path); done += 1
    print('  FIXED %-93s %s' % (rel, '; '.join(notes)))
print('\nfixed files: %d | skip notes: %d' % (done, len(skips)))
for p, nm, why in skips: print('  SKIP %-80s %-20s %s' % (os.path.relpath(p, pf['MODS_ROOT']), nm, why))
