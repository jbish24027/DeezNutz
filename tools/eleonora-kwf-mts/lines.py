"""Every player-menu text (DIAL FULL / INFO RNAM) in the given plugins -> lines.json. 2026-11-24.
usage: lines.py out.json plugin1 plugin2 ..."""
import struct, zlib, sys, json, os
from collections import Counter

def subs(d):
    o = 0
    while o + 6 <= len(d):
        t = d[o:o+4]; n = struct.unpack_from('<H', d, o+4)[0]
        if t == b'XXXX':
            big = struct.unpack_from('<I', d, o+6)[0]; o += 10
            t = d[o:o+4]; yield t, d[o+6:o+6+big]; o += 6 + big; continue
        yield t, d[o+6:o+6+n]; o += 6 + n

def read(p):
    b = open(p, 'rb').read(); name = os.path.basename(p)
    hs, hfl = struct.unpack_from('<II', b, 4)
    masters = [v[:-1].decode() for t, v in subs(b[24:24+hs]) if t == b'MAST']
    own = len(masters); rows = []
    def walk(o, end, cur):
        while o < end:
            t = b[o:o+4]; sz = struct.unpack_from('<I', b, o+4)[0]
            if t == b'GRUP':
                gtype = struct.unpack_from('<I', b, o+12)[0]; label = struct.unpack_from('<I', b, o+8)[0]
                walk(o+24, o+sz, label if gtype == 7 else cur); o += sz
            else:
                fl, fid = struct.unpack_from('<II', b, o+8); d = b[o+24:o+24+sz]
                if fl & 0x40000: d = zlib.decompress(d[4:])
                if t in (b'DIAL', b'INFO'):
                    text = None; edid = None; nresp = 0
                    for st, v in subs(d):
                        if (t == b'DIAL' and st == b'FULL') or (t == b'INFO' and st == b'RNAM'):
                            if len(v) > 1: text = v[:-1].decode('cp1252', 'replace')
                        if st == b'EDID': edid = v[:-1].decode('cp1252', 'replace')
                        if st == b'NAM1': nresp += 1
                    if text:
                        idx = fid >> 24
                        rows.append({'plugin': name, 'type': t.decode(), 'formid': '%06X' % (fid & 0xFFFFFF),
                                     'defined_in': masters[idx] if idx < own else name, 'override': idx < own,
                                     'edid': edid, 'text': text, 'topic': '%08X' % cur if t == b'INFO' else None})
                o += 24 + sz
    walk(24 + hs, len(b), 0)
    return {'plugin': name, 'localized': bool(hfl & 0x80), 'esl': bool(hfl & 0x200), 'masters': masters, 'rows': rows}

out = sys.argv[1]; res = [read(p) for p in sys.argv[2:]]
json.dump(res, open(out, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
for r in res:
    own = [x for x in r['rows'] if not x['override']]
    print('%-28s loc=%d esl=%d rows=%d own=%d distinct_own=%d masters=%s' % (r['plugin'], r['localized'], r['esl'], len(r['rows']), len(own), len({x['text'].strip() for x in own}), r['masters']))
