"""Install 'Authoria - IVBOS Character Voices' into MO2: copy the staged folder, write meta.ini, and insert
'+<mod>' directly above '+IVBOS - Mod Patches' in every profile's modlist.txt (line endings kept, backup first).
Usage: python -I install_mod.py [--dry]"""
import os, sys, shutil, filecmp

ROOT = r'C:\1. AUTHORIA'
MOD = 'Authoria - IVBOS Character Voices'
ANCHOR = '+IVBOS - Mod Patches'
STAGE = os.path.join(ROOT, '_staging', MOD)
DEST = os.path.join(ROOT, 'mods', MOD)
TAG = '.bak-ivbos-voices-20261025'
dry = '--dry' in sys.argv

# 1. mod folder (adds/updates files; never deletes anything already there)
n = 0
for dp, _, fs in os.walk(STAGE):
    for f in fs:
        if f.startswith('_tmp'):
            continue
        src = os.path.join(dp, f)
        dst = os.path.join(DEST, os.path.relpath(src, STAGE))
        if os.path.exists(dst) and filecmp.cmp(src, dst, shallow=False):
            continue
        n += 1
        if not dry:
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
meta = os.path.join(DEST, 'meta.ini')
if not dry and not os.path.exists(meta):
    with open(meta, 'w', newline='\r\n') as fh:
        fh.write('[General]\ngameName=SkyrimSE\nmodid=0\nversion=1.0.0\nnewestVersion=\ncategory=""\ninstallationFile=\n'
                 'repository=\nnotes="Authoria IVBOS re-voice: notes in their writer\'s voice (OmniVoice clones), rest Eleonora. '
                 'Loose xwm at IVBOS paths, no plugin. Tools: _tools\\\\ivbos-voices"\n')
print('files copied:', n)

# 2. modlists
for p in sorted(os.listdir(os.path.join(ROOT, 'profiles'))):
    ml = os.path.join(ROOT, 'profiles', p, 'modlist.txt')
    if not os.path.isfile(ml):
        continue
    raw = open(ml, 'rb').read()
    nl = b'\r\n' if b'\r\n' in raw else b'\n'
    lines = raw.split(nl)
    names = [l.decode('utf-8') for l in lines]
    if any(x[1:] == MOD for x in names if x[:1] in '+-'):
        print('%-42s already listed' % p)
        continue
    idx = [i for i, x in enumerate(names) if x == ANCHOR]
    if len(idx) != 1:
        print('%-42s ANCHOR count %d - skipped' % (p, len(idx)))
        continue
    lines.insert(idx[0], ('+' + MOD).encode('utf-8'))
    if not dry:
        shutil.copy2(ml, ml + TAG)
        open(ml, 'wb').write(nl.join(lines))
    print('%-42s inserted at line %d (%s)' % (p, idx[0] + 1, 'CRLF' if nl == b'\r\n' else 'LF'))
