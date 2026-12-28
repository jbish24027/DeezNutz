import sys, struct
sys.path.insert(0, r'C:\1. AUTHORIA\_tools\magic-pariah-mm-rig')
from nifrw import Doc
src, dst = sys.argv[1], sys.argv[2]
raw = open(src, 'rb').read()
d = Doc(src)
assert d.tobytes() == raw, 'round-trip not byte-exact'
n = 0
for i, (t, b) in enumerate(d.blocks):
    if t != 'BSLightingShaderProperty': continue
    st = struct.unpack_from('<I', b, 0)[0]
    if st == 6:
        tint = struct.unpack_from('<3f', b, len(b) - 12)
        assert all(0 <= x <= 4 for x in tint), tint
        struct.pack_into('<I', b, 0, 0)
        d.blocks[i][1] = b[:-12]
        n += 1
        print(d.name_of(i), 'HairTint->Default, dropped tint', [round(x, 3) for x in tint])
    else:
        print(d.name_of(i), 'type', st, '(left)')
d.save(dst)
d2 = Doc(dst); assert d2.tobytes() == open(dst, 'rb').read()
print('changed', n, 'blocks; reload ok')
