"""2026-10-24: one bounding sphere for every visible garment shape of a rigged nif. Skyrim picks each shape's point lights
by its bounding sphere; a skirt cut out of a bodice gets its own (lower) sphere, so in a room with several lights the two
halves of one dress light differently (Fralia: black bodice, brown skirt). Giving every textured garment shape the union
sphere makes them pick the same lights again. Body shapes (3BA / BaseShape / HIMBO*) and the hidden colliders (no shader)
are left alone. In-place byte patch (16 bytes per shape), no re-serialisation.
usage: bounds_union.py <root dir> [--dry]   (every *_0.nif / *_1.nif under it)"""
import os, sys, struct
sys.path.insert(0, r'C:\1. AUTHORIA\_tools\ube-neck-pin\from-bodypin3')
from nifparse import Nif
BODY = ('3BA', 'BaseShape', 'HIMBO', 'MaleBody', 'FemaleBody')
dry = '--dry' in sys.argv; root = sys.argv[1]
n_files = n_shapes = 0
for dp, dn, fs in os.walk(root):
    for f in fs:
        if not f.lower().endswith(('_0.nif', '_1.nif')): continue
        p = os.path.join(dp, f); nif = Nif(p); data = bytearray(nif.data); sph = []
        for i in range(nif.num_blocks):
            if nif.btype(i) not in ('BSTriShape', 'BSDynamicTriShape'): continue
            s = nif.parse_shape(i)
            if s.get('shader_ref', -1) < 0 or s['name'].startswith(BODY): continue
            r = nif.block_reader(i); r.u32(); n = r.u32(); r.o += 4 * n; r.i32(); r.u32(); r.o += 4 * 13; r.i32()
            c = struct.unpack_from('<3f', data, r.o); rad = struct.unpack_from('<f', data, r.o + 12)[0]
            sph.append((r.o, c, rad, s['name']))
        if len(sph) < 2: continue
        lo = [min(c[k] - rad for _, c, rad, _ in sph) for k in range(3)]; hi = [max(c[k] + rad for _, c, rad, _ in sph) for k in range(3)]
        cen = [(lo[k] + hi[k]) / 2 for k in range(3)]; R = max(((c[0]-cen[0])**2 + (c[1]-cen[1])**2 + (c[2]-cen[2])**2) ** 0.5 + rad for _, c, rad, _ in sph)
        changed = 0
        for off, c, rad, nm in sph:
            if abs(rad - R) > 0.01 or max(abs(c[k] - cen[k]) for k in range(3)) > 0.01:
                struct.pack_into('<4f', data, off, cen[0], cen[1], cen[2], R); changed += 1
        if changed and not dry: open(p, 'wb').write(data)
        n_files += bool(changed); n_shapes += changed
        if dry or n_files <= 3: print(f'{os.path.relpath(p, root)}: {len(sph)} garment shapes -> centre z {cen[2]:.1f} r {R:.1f} ({changed} changed: {", ".join(nm for _, _, _, nm in sph)})')
print(f'{"DRY " if dry else ""}{n_shapes} shapes in {n_files} files')
