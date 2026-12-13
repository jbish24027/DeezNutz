# Dynamic Combat Collision 1.4.3 (Nexus 189119): the DLL calls three Actor virtuals through the VR slot numbers.
# On SE/AE each lands one slot late:  IsDead 0x99 (DLL uses 0x9A), IsInCombat 0xE3 (0xE4 = UpdateCombat),
# IsInFaction 0xF9 (0xFA = ForEachPerk, which runs the faction's destructor -> dead CurrentFollowerFaction/CurrentHireling).
# This rewrites the 18 call displacements to the SE/AE slots. Nothing else changes.
import sys, re, struct, hashlib, pefile
src, dst = sys.argv[1], sys.argv[2]
d = bytearray(open(src, 'rb').read())
assert hashlib.md5(d).hexdigest() == '6bbd61afcf002b672736725f4d65bc58', 'unexpected DLL (mod updated?) - re-check before patching'
pe = pefile.PE(data=bytes(d))
t = [s for s in pe.sections if s.Name.startswith(b'.text')][0]
a, b = t.PointerToRawData, t.PointerToRawData + t.SizeOfRawData
plan = {0x4d0: (0x4c8, 11), 0x720: (0x718, 1), 0x7d0: (0x7c8, 6)}
for old, (new, want) in plan.items():
    hits = [a + m.start() for m in re.finditer(rb'\xff[\x90-\x93\x95-\x97]' + re.escape(struct.pack('<I', old)), bytes(d[a:b]))]
    assert len(hits) == want, (hex(old), len(hits))
    for h in hits:
        # every site is  mov rax,[reg] ... call [rax+disp]  on an Actor; modrm 0x90 = [rax+disp32]
        assert d[h + 1] == 0x90, hex(h)
        d[h + 2:h + 6] = struct.pack('<I', new)
    print(hex(old), '->', hex(new), len(hits), 'sites')
open(dst, 'wb').write(d)
print('written', dst, hashlib.md5(d).hexdigest())
