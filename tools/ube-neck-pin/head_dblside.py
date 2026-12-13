"""Set Double_Sided (SLSF2 0x10) on the UBE head shape (11498 verts) of facegen nifs, like the race head fix.
Usage: head_dblside.py <backup-dir> <list file> [--dry]"""
import sys, os, struct, shutil
sys.path.insert(0, r'C:/1. AUTHORIA/_tools/ube-neck-pin/from-bodypin3')
from nifparse import Nif
MODS = r'C:/1. AUTHORIA/mods'
def head_sf(path):
    nif = Nif(path)
    for i in range(nif.num_blocks):
        if nif.btype(i) not in ('BSTriShape', 'BSDynamicTriShape'): continue
        s = nif.parse_shape(i)
        if s.get('num_vertices') != 11498 or s['shader_ref'] < 0: continue
        j = s['shader_ref']; assert nif.btype(j) == 'BSLightingShaderProperty', nif.btype(j)
        r = nif.block_reader(j); r.u32(); r.u32(); n = r.u32(); r.o += 4 * n; r.i32()
        off = r.o; sf1, sf2 = struct.unpack_from('<II', nif.data, off)
        return nif, off, sf1, sf2, s['name']
    return None
race = head_sf(r'C:/1. AUTHORIA/mods/Authoria - Fix - UBE Neck Seam/meshes/!UBE/Head/FemaleHead_tangent.nif')
print('race head %s SF1 %#x SF2 %#x' % (race[4], race[2], race[3])); assert race[3] & 0x10
bk, lst = sys.argv[1], sys.argv[2]; dry = '--dry' in sys.argv
n = 0
for p in [l.strip() for l in open(lst, encoding='utf-8') if l.strip()]:
    h = head_sf(p)
    if not h: print('  no UBE head', p); continue
    nif, off, sf1, sf2, nm = h
    if sf2 & 0x10: print('  already', p); continue
    print('  %s SF1 %#x SF2 %#x -> %#x  %s' % (nm, sf1, sf2, sf2 | 0x10, os.path.relpath(p, MODS)))
    if dry: continue
    rel = os.path.relpath(p, MODS); d = os.path.join(bk, rel); os.makedirs(os.path.dirname(d), exist_ok=True)
    if not os.path.exists(d): shutil.copy2(p, d)
    b = bytearray(nif.data); struct.pack_into('<I', b, off + 4, sf2 | 0x10); open(p, 'wb').write(bytes(b))
    assert head_sf(p)[3] == sf2 | 0x10; n += 1
print('flagged', n)
