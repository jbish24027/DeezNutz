import os, struct
R = r"C:\1. AUTHORIA"
M = R + r"\mods"
DATA = R + r"\Stock Game\Data"
PLUG = (".esp", ".esm", ".esl")

def rl(fn): return open(fn, "rb").read().splitlines(keepends=True)
def txt(l): return l.rstrip(b"\r\n").decode("utf-8", "replace")
def end(l): return l[len(l.rstrip(b"\r\n")):] or b"\r\n"
def mk(t, e): return t.encode("utf-8") + e

def modlist(profile):
    """returns list of (flag, name) top = highest priority"""
    out = []
    for l in rl(os.path.join(R, "profiles", profile, "modlist.txt")):
        s = txt(l)
        if s[:1] in "+-*": out.append((s[0], s[1:]))
    return out

def plugin_locations(profile, enabled_override=None):
    """lowercase plugin name -> (path, modname); highest priority enabled mod wins"""
    loc = {}
    ow = R + r"\overwrite"
    if os.path.isdir(ow):
        for f in os.listdir(ow):
            if f.lower().endswith(PLUG): loc.setdefault(f.lower(), (os.path.join(ow, f), "<overwrite>"))
    for flag, n in modlist(profile):
        on = (flag == "+") if enabled_override is None else enabled_override(flag, n)
        if not on or n.endswith("_separator"): continue
        p = os.path.join(M, n)
        if not os.path.isdir(p): continue
        for f in os.listdir(p):
            if f.lower().endswith(PLUG): loc.setdefault(f.lower(), (os.path.join(p, f), n))
    for f in os.listdir(DATA):
        if f.lower().endswith(PLUG): loc.setdefault(f.lower(), (os.path.join(DATA, f), "<game>"))
    return loc

def masters(path):
    with open(path, "rb") as fh: d = fh.read(1 << 17)
    if d[:4] != b"TES4": return []
    sz = struct.unpack("<I", d[4:8])[0]
    if 24 + sz > len(d):
        with open(path, "rb") as fh: d = fh.read(24 + sz)
    body = d[24:24 + sz]; i = 0; r = []
    while i + 6 <= len(body):
        t = body[i:i + 4]; l = struct.unpack("<H", body[i + 4:i + 6])[0]
        if t == b"MAST": r.append(body[i + 6:i + 6 + l].rstrip(b"\0").decode("utf-8", "replace"))
        i += 6 + l
    return r

def flags(path):
    with open(path, "rb") as fh: d = fh.read(24)
    return struct.unpack("<I", d[8:12])[0]

def active_plugins(profile):
    return [txt(l)[1:] for l in rl(os.path.join(R, "profiles", profile, "plugins.txt")) if l.startswith(b"*")]

def loadorder(profile):
    return [txt(l) for l in rl(os.path.join(R, "profiles", profile, "loadorder.txt")) if txt(l) and not txt(l).startswith("#")]
