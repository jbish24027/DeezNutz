import sys, struct
sys.path.insert(0, r'C:\1. AUTHORIA\_tools\magic-pariah-mm-rig')
from nifrw import Doc, block_refs
src, dst = sys.argv[1], sys.argv[2]
raw = open(src, 'rb').read(); d = Doc(src); assert d.tobytes() == raw
ts = [i for i, (t, b) in enumerate(d.blocks) if t == 'BSShaderTextureSet' and b'04' + bytes([92]) + b'hl.dds' in bytes(b).lower()]
assert len(ts) == 1, ts
hits = [i for i, (t, b) in enumerate(d.blocks) if t == 'BSLightingShaderProperty' and ts[0] in block_refs(t, b)]
assert len(hits) == 1, hits
i = hits[0]; b = d.blocks[i][1]
assert struct.unpack_from('<I', b, 0)[0] == 6
print('hairline baked tint', [round(x, 3) for x in struct.unpack_from('<3f', b, len(b) - 12)])
struct.pack_into('<I', b, 0, 0); d.blocks[i][1] = b[:-12]
d.save(dst); assert Doc(dst).tobytes() == open(dst, 'rb').read(); print('ok block', i)
