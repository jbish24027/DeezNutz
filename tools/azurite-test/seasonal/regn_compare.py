import struct, sys, json, collections
sys.path.insert(0, r"C:\Users\User\AppData\Local\Temp\claude\C--1--AUTHORIA\7affda9b-bdba-42f1-947e-1a5e224178da\scratchpad")
from esp_read import load, subs, fk

def regions(p):
    name = p.replace("\\", "/").split("/")[-1]
    m, recs = load(p); out = {}
    for t, fid, flags, data in recs:
        if t != "REGN": continue
        edid = ""; cur = None; ws = []
        for st, sd in subs(data):
            if st == b"EDID": edid = sd.rstrip(b"\0").decode()
            elif st == b"RDAT": cur = struct.unpack("<I", sd[:4])[0]
            elif st == b"RDWT" and cur == 3:
                for j in range(0, len(sd), 12):
                    w, c, g = struct.unpack("<III", sd[j:j + 12])
                    ws.append((fk(w, m, name), c, fk(g, m, name) if g else None))
        out[fk(fid, m, name)] = (edid, ws)
    return out

def wnames(p):
    name = p.replace("\\", "/").split("/")[-1]; m, recs = load(p); r = {}
    for t, fid, flags, data in recs:
        if t != "WTHR": continue
        for st, sd in subs(data):
            if st == b"EDID": r[fk(fid, m, name)] = sd.rstrip(b"\0").decode(); break
    return r

if __name__ == "__main__":
    AZ = r"C:\1. AUTHORIA\mods\[NoDelete] Azurite Weathers III\Azurite Weathers III.esp"
    SWF = r"C:\Users\User\AppData\Local\Temp\claude\C--1--AUTHORIA\7affda9b-bdba-42f1-947e-1a5e224178da\scratchpad\azurite-stage2\swf\Seasonal Weathers Framework - Vanilla.esp"
    a, s = regions(AZ), regions(SWF); wn = wnames(AZ)
    nm = lambda k: wn.get(k, k)
    print("Azurite regions:", len(a), "| SWF-Vanilla regions:", len(s), "| shared:", len(set(a) & set(s)))
    print("SWF-only regions:", [s[k][0] for k in sorted(set(s) - set(a))])
    print("Azurite-only regions:", [a[k][0] for k in sorted(set(a) - set(s))])
    gl = collections.Counter(g for k in s for (_, _, g) in s[k][1])
    print("SWF globals used:", len(gl), "| entries without global:", gl.get(None, 0))
    for k in sorted(set(a) & set(s)):
        aw = {w for w, c, g in a[k][1]}; sw = {w for w, c, g in s[k][1]}
        lost = sorted(nm(x) for x in aw - sw); extra = sorted(nm(x) for x in sw - aw)
        print(f"{a[k][0][:26]:26} az {len(aw):2} swf {len(sw):2} | Azurite weathers SWF lacks: {lost[:6]} | SWF-only: {extra[:6]}")
    json.dump({"az": {k: v for k, v in a.items()}, "swf": {k: v for k, v in s.items()}}, open(r"C:\Users\User\AppData\Local\Temp\claude\C--1--AUTHORIA\7affda9b-bdba-42f1-947e-1a5e224178da\scratchpad\regn_az_swf.json", "w"))
