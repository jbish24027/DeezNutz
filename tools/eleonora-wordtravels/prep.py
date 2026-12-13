"""Word Travels 1.3.3 player lines -> plan.json for the Eleonora voice run (2026-11-12).
Reads WordTravels.esp directly (DIAL FULL = topic text, INFO RNAM = prompt). One spoken line per distinct text."""
import collections, json, os, re, struct, sys, zlib

ESP = r"C:\1. AUTHORIA\mods\Word Travels\WordTravels.esp"
if len(sys.argv) > 1:
    ESP = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN = os.path.basename(ESP)
b = open(ESP, "rb").read()
hs = struct.unpack_from("<I", b, 4)[0]
rows = []


def subs(d):
    q = 0
    while q + 6 <= len(d):
        s = d[q:q + 4]; l = struct.unpack_from("<H", d, q + 4)[0]
        yield s, d[q + 6:q + 6 + l]; q += 6 + l


def walk(o, e):
    while o < e:
        if b[o:o + 4] == b"GRUP":
            gs = struct.unpack_from("<I", b, o + 4)[0]; walk(o + 24, o + gs); o += gs; continue
        t = b[o:o + 4]; ds, fl, fid = struct.unpack_from("<III", b, o + 4); d = b[o + 24:o + 24 + ds]
        if fl & 0x40000:
            d = zlib.decompress(d[4:])
        key = None
        if t == b"DIAL":
            key = b"FULL"
        elif t == b"INFO":
            key = b"RNAM"
        if key:
            for s, v in subs(d):
                if s == key:
                    txt = v.rstrip(b"\0").decode("cp1252").strip()
                    if txt:
                        rows.append((t.decode(), "%08X" % (fid & 0xFFFFFF), txt))
        o += 24 + ds


walk(24 + hs, len(b))
groups = collections.OrderedDict()
skipped = []
for typ, fid, txt in rows:
    spoken = re.sub(r"\([^)]*\)", " ", txt)          # stage directions in ( )
    spoken = " ".join(spoken.split())
    if "<" in txt or not re.search(r"[A-Za-z]", spoken):
        skipped.append({"formid": fid, "type": typ, "text": txt}); continue
    groups.setdefault(spoken, []).append({"plugin": PLUGIN, "formid": fid, "type": typ, "shown_text": txt})
lines = [{"spoken": s, "records": r, "number": i + 1} for i, (s, r) in enumerate(groups.items())]
json.dump({"lines": lines, "skipped": skipped}, open(os.path.join(HERE, "plan.json"), "w", encoding="utf-8"),
          indent=1, ensure_ascii=False)
print("records", len(rows), "| spoken lines", len(lines), "| skipped", len(skipped))
print("longest", max(len(l["spoken"]) for l in lines), "| chars total", sum(len(l["spoken"]) for l in lines))
for s in skipped[:8]:
    print("  skip:", s)
