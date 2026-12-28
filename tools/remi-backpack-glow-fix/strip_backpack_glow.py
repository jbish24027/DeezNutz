"""Remi backpack: PG Patcher's PBR pass gave 4 Dwemer scrap shapes a glow map
(slot 2 = dwarvenspidercenturion_g.dds) + External_Emittance, so they glow orange.
This copies the PG output meshes into a fix mod with the glow removed (PBR kept).
Usage: python -I strip_backpack_glow.py [--write]
"""
import os, struct, sys, shutil, subprocess, datetime

sys.path.insert(0, r'C:\1. AUTHORIA\_tools\magic-pariah-mm-rig')
from nifrw import Doc

ROOT = r'C:\1. AUTHORIA'
SRC = os.path.join(ROOT, 'mods', 'Authoria - PG Output - PBR', 'meshes', 'Fuse00', 'Armor', 'Backpack')
MOD = 'Authoria - Remi Backpack PBR Glow Fix'
DST = os.path.join(ROOT, 'mods', MOD, 'meshes', 'Fuse00', 'Armor', 'Backpack')
PROFILE = os.path.join(ROOT, 'profiles', 'DEEZ CS NUTZ - AZURITE E11 TEST', 'modlist.txt')
ANCHOR = '+Authoria - PG Output - PBR'
EXT_EMIT = 0x20000000
WRITE = '--write' in sys.argv


def shader_fields(b):
    n_extra = struct.unpack_from('<I', b, 8)[0]
    o = 12 + 4 * n_extra + 4          # past extra refs + controller
    f1, f2 = struct.unpack_from('<II', b, o)
    texset = struct.unpack_from('<i', b, o + 8 + 16)[0]
    return o, f1, f2, texset


def read_texset(b):
    n = struct.unpack_from('<I', b, 0)[0]
    o = 4; out = []
    for _ in range(n):
        ln = struct.unpack_from('<I', b, o)[0]; o += 4
        out.append(bytes(b[o:o + ln])); o += ln
    assert o == len(b)
    return out


def build_texset(paths):
    out = bytearray(struct.pack('<I', len(paths)))
    for p in paths:
        out += struct.pack('<I', len(p)) + p
    return out


def process(path):
    doc = Doc(path)
    changed = []
    for i, (t, b) in enumerate(doc.blocks):
        if t != 'BSLightingShaderProperty':
            continue
        o, f1, f2, ts = shader_fields(b)
        if not f1 & EXT_EMIT:
            continue
        struct.pack_into('<I', b, o, f1 & ~EXT_EMIT)
        tex = read_texset(doc.blocks[ts][1])
        old = tex[2]
        tex[2] = b''
        doc.blocks[ts][1] = build_texset(tex)
        # which shape owns this shader (for the report)
        owner = '?'
        for j, (t2, b2) in enumerate(doc.blocks):
            if t2 == 'BSTriShape' and struct.pack('<i', i) in bytes(b2):
                owner = doc.name_of(j)
        changed.append((owner, old.decode('latin1')))
    return doc, changed


def running():
    out = subprocess.run(['tasklist'], capture_output=True, text=True).stdout.lower()
    return [n for n in ('modorganizer.exe', 'skyrimse.exe', 'skse64_loader.exe') if n in out]


files = sorted(f for f in os.listdir(SRC) if f.lower().endswith('.nif'))
results = {}
for f in files:
    doc, ch = process(os.path.join(SRC, f))
    results[f] = (doc, ch)
    print(f, '->', len(ch), 'shapes')
    for owner, old in ch:
        print('    ', owner, '| removed glow:', old)

if not WRITE:
    print('dry run; pass --write')
    sys.exit(0)

r = running()
if r:
    print('ABORT: running:', r); sys.exit(1)

os.makedirs(DST, exist_ok=True)
for f, (doc, ch) in results.items():
    if ch:
        doc.save(os.path.join(DST, f))
        chk, again = process(os.path.join(DST, f))
        assert not again, 'glow still present in ' + f
        # everything except the edited shader/texture-set blocks must be untouched
        src = Doc(os.path.join(SRC, f)); new = Doc(os.path.join(DST, f))
        assert src.strings == new.strings and src.roots == new.roots and src.groups == new.groups
        assert [t for t, _ in src.blocks] == [t for t, _ in new.blocks]
        diff = [i for i, (a, b2) in enumerate(zip(src.blocks, new.blocks)) if a[1] != b2[1]]
        assert len(diff) == 2 * len(ch), (f, diff)
        assert all(src.blocks[i][0] in ('BSLightingShaderProperty', 'BSShaderTextureSet') for i in diff)
        print('verified', f, '- only', len(diff), 'blocks differ')
with open(os.path.join(ROOT, 'mods', MOD, 'meta.ini'), 'w', newline='\r\n') as fh:
    fh.write('[General]\ncomments=Removes the orange glow PG Patcher (PBR) put on 4 Dwemer scrap shapes of Remi\'s backpack. Must sit directly above Authoria - PG Output - PBR. Rebuild with _tools\\remi-backpack-glow-fix after a PGPatcher re-run.\n')

raw = open(PROFILE, 'rb').read()
lines = raw.splitlines(keepends=True)
names = [l.rstrip(b'\r\n').decode('utf-8') for l in lines]
if ('+' + MOD) in names or ('-' + MOD) in names:
    print('modlist already has the mod')
else:
    idx = names.index(ANCHOR)
    eol = b'\r\n' if lines[idx].endswith(b'\r\n') else b'\n'
    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M')
    shutil.copy2(PROFILE, PROFILE + '.bak-remibackpack-' + stamp)
    lines.insert(idx, ('+' + MOD).encode('utf-8') + eol)
    open(PROFILE, 'wb').write(b''.join(lines))
    print('modlist: inserted above', ANCHOR, 'at line', idx + 1)
print('done')
