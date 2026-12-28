import struct, zlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import masters, flags

def records(path, want_sub=None):
    """yield (type, formid, flags, {sub: first-bytes}) for every record; want_sub = set of subrecord tags to capture (all occurrences as list)"""
    d = open(path, "rb").read()
    def walk(i, endp):
        while i < endp:
            t = d[i:i + 4]
            if t == b"GRUP":
                sz = struct.unpack("<I", d[i + 4:i + 8])[0]
                yield from walk(i + 24, i + sz)
                i += sz
            else:
                sz, fl, fid = struct.unpack("<III", d[i + 4:i + 16])
                subs = {}
                if want_sub is not None and t != b"TES4":
                    body = d[i + 24:i + 24 + sz]
                    if fl & 0x00040000:
                        try: body = zlib.decompress(body[4:])
                        except Exception: body = b""
                    j = 0; big = None
                    while j + 6 <= len(body):
                        st = body[j:j + 4]; l = struct.unpack("<H", body[j + 4:j + 6])[0]
                        if st == b"XXXX": big = struct.unpack("<I", body[j + 6:j + 10])[0]; j += 10; continue
                        if big is not None: l = big; big = None
                        if st in want_sub: subs.setdefault(st, []).append(body[j + 6:j + 6 + l])
                        j += 6 + l
                yield t.decode("latin1"), fid, fl, subs
                i += 24 + sz
    yield from walk(0, len(d))

def summary(path):
    ms = masters(path); n = len(ms); cnt = {}; new = 0; tot = 0
    for t, fid, fl, _ in records(path):
        if t == "TES4": continue
        tot += 1; cnt[t] = cnt.get(t, 0) + 1
        if (fid >> 24) >= n: new += 1
    f = flags(path)
    return dict(masters=ms, esl=bool(f & 0x200), esm=bool(f & 1), total=tot, new=new, types=cnt)

if __name__ == "__main__":
    for p in sys.argv[1:]:
        s = summary(p)
        print(os.path.basename(p), "| ESL" if s["esl"] else "| full", "ESM" if s["esm"] else "", "| recs", s["total"], "new", s["new"], "|", dict(sorted(s["types"].items(), key=lambda x: -x[1])[:10]))
        print("     masters:", s["masters"])
