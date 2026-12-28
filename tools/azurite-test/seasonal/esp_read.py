"""Minimal Skyrim SE plugin reader: record counts per type, and REGN weather lists (RDWT)."""
import struct, zlib, sys, json, collections

def header(d):
    sz = struct.unpack("<I", d[4:8])[0]; body = d[24:24 + sz]; i = 0; m = []
    while i < len(body):
        t = body[i:i + 4]; l = struct.unpack("<H", body[i + 4:i + 6])[0]
        if t == b"MAST": m.append(body[i + 6:i + 6 + l].rstrip(b"\0").decode())
        i += 6 + l
    return m, 24 + sz

def subs(data):
    i = 0; big = None
    while i < len(data):
        t = data[i:i + 4]; l = struct.unpack("<H", data[i + 4:i + 6])[0]
        if t == b"XXXX": big = struct.unpack("<I", data[i + 6:i + 10])[0]; i += 10; continue
        if big is not None: l = big; big = None
        yield t, data[i + 6:i + 6 + l]; i += 6 + l

def records(d, start):
    i = start
    stack = [(start, len(d))]
    while i < len(d):
        t = d[i:i + 4]
        if t == b"GRUP":
            i += 24; continue
        sz, flags, fid = struct.unpack("<III", d[i + 4:i + 16])
        data = d[i + 24:i + 24 + sz]
        if flags & 0x40000: data = zlib.decompress(data[4:])
        yield t.decode(), fid, flags, data
        i += 24 + sz

def load(p):
    d = open(p, "rb").read(); masters, start = header(d)
    return masters, list(records(d, start))

def fk(fid, masters, self_name):
    idx = fid >> 24; low = fid & 0xFFFFFF
    owner = masters[idx] if idx < len(masters) else self_name
    return "%06X:%s" % (low, owner)

if __name__ == "__main__":
    for p in sys.argv[1:]:
        name = p.replace("\\", "/").split("/")[-1]
        m, recs = load(p)
        c = collections.Counter(r[0] for r in recs)
        print(name, "| masters", m, "|", dict(c))
