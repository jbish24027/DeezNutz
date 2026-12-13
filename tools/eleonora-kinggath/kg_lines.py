"""Player dialogue text from a LOCALIZED plugin (KingGath creations, 2026-11-11).
usage: kg_lines.py <plugin.esm> <english .strings> <out.json>
Every DIAL FULL / INFO RNAM is a string ID; resolved through the .strings table."""
import struct, zlib, sys, json, os
from collections import Counter
p, sp, out = sys.argv[1:4]
b = open(p, 'rb').read()
s = open(sp, 'rb').read()
cnt, dsz = struct.unpack_from('<II', s, 0); base = 8 + cnt * 8
STR = {}
for i in range(cnt):
    sid, off = struct.unpack_from('<II', s, 8 + i * 8)
    e = s.index(b'\0', base + off); raw = s[base + off:e]
    try: STR[sid] = raw.decode('utf-8')
    except UnicodeDecodeError: STR[sid] = raw.decode('cp1252', 'replace')

def subs(d):
    o = 0
    while o + 6 <= len(d):
        t = d[o:o+4]; n = struct.unpack_from('<H', d, o+4)[0]
        if t == b'XXXX':
            big = struct.unpack_from('<I', d, o+6)[0]; o += 10
            t = d[o:o+4]; yield t, d[o+6:o+6+big]; o += 6 + big; continue
        yield t, d[o+6:o+6+n]; o += 6 + n

hs = struct.unpack_from('<I', b, 4)[0]
masters = [v[:-1].decode() for t, v in subs(b[24:24+hs]) if t == b'MAST']
own = len(masters); name = os.path.basename(p)
rows = []; edid_of = {}
def walk(o, end, cur):
    while o < end:
        t = b[o:o+4]; sz = struct.unpack_from('<I', b, o+4)[0]
        if t == b'GRUP':
            gtype = struct.unpack_from('<I', b, o+12)[0]; label = struct.unpack_from('<I', b, o+8)[0]
            walk(o+24, o+sz, label if gtype == 7 else cur); o += sz
        else:
            fl, fid = struct.unpack_from('<II', b, o+8); d = b[o+24:o+24+sz]
            if t in (b'DIAL', b'INFO'):
                if fl & 0x40000: d = zlib.decompress(d[4:])
                text = None; edid = None
                for st, v in subs(d):
                    if st == b'EDID': edid = v[:-1].decode('cp1252', 'replace')
                    if ((t == b'DIAL' and st == b'FULL') or (t == b'INFO' and st == b'RNAM')) and len(v) == 4:
                        text = STR.get(struct.unpack('<I', v)[0])
                if t == b'DIAL': edid_of[fid] = edid
                if text and text.strip():
                    idx = fid >> 24
                    rows.append({'type': t.decode(), 'formid': '%06X' % (fid & 0xFFFFFF),
                                 'defined_in': masters[idx] if idx < own else name, 'override': idx < own,
                                 'text': text, 'edid': edid, 'topic': '%08X' % cur if t == b'INFO' else None})
            o += 24 + sz
walk(24 + hs, len(b), 0)
json.dump({'plugin': name, 'masters': masters, 'rows': rows}, open(out, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
ownr = [r for r in rows if not r['override']]; texts = sorted({r['text'].strip() for r in ownr})
print(name, 'masters', len(masters), '| rows', Counter((r['type'], r['override']) for r in rows))
print('own records', len(ownr), 'distinct texts', len(texts), 'words', sum(len(t.split()) for t in texts))
