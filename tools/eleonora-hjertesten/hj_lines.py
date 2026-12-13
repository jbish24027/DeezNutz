import struct, zlib, sys, json
p = sys.argv[1]; out = sys.argv[2]
b = open(p, 'rb').read()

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
own = len(masters)

rows = []
def walk(o, end, cur_dial):
    while o < end:
        t = b[o:o+4]; sz = struct.unpack_from('<I', b, o+4)[0]
        if t == b'GRUP':
            gtype = struct.unpack_from('<I', b, o+12)[0]
            label = struct.unpack_from('<I', b, o+8)[0]
            walk(o+24, o+sz, label if gtype == 7 else cur_dial); o += sz
        else:
            fl, fid = struct.unpack_from('<II', b, o+8); d = b[o+24:o+24+sz]
            if fl & 0x40000: d = zlib.decompress(d[4:])
            if t in (b'DIAL', b'INFO'):
                text = None; nam1 = []
                for st, v in subs(d):
                    if (t == b'DIAL' and st == b'FULL') or (t == b'INFO' and st == b'RNAM'):
                        if len(v) > 1: text = v[:-1].decode('cp1252', 'replace')
                    if st == b'NAM1': nam1.append(v[:-1].decode('cp1252', 'replace'))
                if text:
                    idx = fid >> 24
                    rows.append({'type': t.decode(), 'formid': '%06X' % (fid & 0xFFFFFF),
                                 'defined_in': masters[idx] if idx < own else 'DT_Hjertesten Hall.esp',
                                 'override': idx < own, 'text': text,
                                 'topic': '%08X' % cur_dial if t == b'INFO' else None})
            o += 24 + sz
walk(24 + hs, len(b), 0)
json.dump({'masters': masters, 'rows': rows}, open(out, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
from collections import Counter
print('masters', masters)
print(Counter((r['type'], r['defined_in']) for r in rows))
