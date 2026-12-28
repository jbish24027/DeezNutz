import os, shutil, struct

R = r"C:\1. AUTHORIA"
SRC = R + r"\profiles\DEEZ CS NUTZ - PICTA"
NAME = "DEEZ CS NUTZ - AZURITE E11 TEST"
NEW = R + "\\profiles\\" + NAME
M = R + r"\mods"
AZ = "[NoDelete] Azurite Weathers III"
P7 = "Authoria - NAT E11 Preset 7 (test)"
TL = "Authoria - NAT III E11 True Light Edit 4.0 (test)"
CORE = "Authoria - Effects 11 Core - NAT (plain)"
KEEP_ON = {"Authoria - ReShade - Picta lane preset"}

for n in (AZ, P7, TL):
    assert os.path.isdir(os.path.join(M, n)), "mod missing " + n
PARTIAL = os.path.exists(NEW)   # left by an earlier failed run of this script; refreshed in place below

def rl(fn): return open(fn, "rb").read().splitlines(keepends=True)
def txt(l): return l.rstrip(b"\r\n").decode("utf-8", "replace")
def end(l): return l[len(l.rstrip(b"\r\n")):] or b"\n"
def mk(t, e): return t.encode("utf-8") + e

def ign(d, names):
    rel = os.path.relpath(d, SRC)
    if rel == ".": return [x for x in names if x.lower() == "saves"]
    if rel.lower().startswith("crdw automatic mode"): return [x for x in names if x.lower() == "cache"]
    return []
shutil.copytree(SRC, NEW, ignore=ign, dirs_exist_ok=True)
os.makedirs(NEW + r"\saves", exist_ok=True)

# ---- modlist (top line = highest priority)
mp = NEW + r"\modlist.txt"
out = []; off = []
for ln in rl(mp):
    s = txt(ln)
    if s[:1] in "+-":
        nm = s[1:]
        if nm == "Praedys Sky AIO": out.append(mk("+" + AZ, end(ln)))
        if nm == CORE:
            out.append(mk("+" + TL, end(ln))); out.append(mk("+" + P7, end(ln))); ln = mk("+" + nm, end(ln))
        elif "picta" in nm.lower() and nm not in KEEP_ON and s[0] == "+":
            ln = mk("-" + nm, end(ln)); off.append(nm)
    out.append(ln)
open(mp, "wb").write(b"".join(out))
print("picta-lane mods switched off:", len(off))

off_plugins = set()
for n in off:
    p = os.path.join(M, n)
    if os.path.isdir(p):
        for f in os.listdir(p):
            if f.lower().endswith((".esp", ".esm", ".esl")): off_plugins.add(f)
print("plugins from those mods:", len(off_plugins), sorted(off_plugins))

def edit(fn, star, anchor, newname):
    res = []; done = False
    for ln in rl(fn):
        s = txt(ln); e = end(ln)
        if star and s.startswith("*") and s[1:] in off_plugins: ln = mk(s[1:], e)
        res.append(ln)
        if not done and s == ("*" if star else "") + anchor:
            res.append(mk(("*" if star else "") + newname, e)); done = True
    assert done, fn
    open(fn, "wb").write(b"".join(res))
edit(NEW + r"\plugins.txt", True, "Mists of Tamriel.esp", "Azurite Weathers III.esp")
edit(NEW + r"\loadorder.txt", False, "Mists of Tamriel.esp", "Azurite Weathers III.esp")

gp = NEW + r"\plugingroups.txt"; res = []; done = False
for ln in rl(gp):
    s = txt(ln)
    if not done and s and not s.startswith("#") and s.lower() > "azurite weathers iii.esp":
        res.append(mk("Azurite Weathers III.esp|Visuals - Seasons and Landscape", end(ln))); done = True
    res.append(ln)
assert done
open(gp, "wb").write(b"".join(res))

# ---- master check on the new profile's active plugins
mods_on = [txt(l)[1:] for l in rl(mp) if l[:1] == b"+"]
loc = {}
for n in mods_on:
    p = os.path.join(M, n)
    if not os.path.isdir(p): continue
    for f in os.listdir(p):
        if f.lower().endswith((".esp", ".esm", ".esl")): loc.setdefault(f.lower(), os.path.join(p, f))
BASE = ("skyrim.esm", "update.esm", "dawnguard.esm", "hearthfires.esm", "dragonborn.esm")
for f in os.listdir(R + r"\Stock Game\Data"):
    if f.lower().endswith((".esp", ".esm", ".esl")): loc.setdefault(f.lower(), "BASE")
for b_ in BASE: loc.setdefault(b_, "BASE")
BASEFILES = {f.lower() for f in os.listdir(R + r"\Stock Game\Data") if f.lower().endswith((".esp", ".esm", ".esl"))} | set(BASE)
act = [txt(l)[1:] for l in rl(NEW + r"\plugins.txt") if l.startswith(b"*")]
def masters(p):
    d = open(p, "rb").read(); sz = struct.unpack("<I", d[4:8])[0]; body = d[24:24 + sz]; i = 0; r = []
    while i < len(body):
        t = body[i:i + 4]; l = struct.unpack("<H", body[i + 4:i + 6])[0]
        if t == b"MAST": r.append(body[i + 6:i + 6 + l].rstrip(b"\0").decode())
        i += 6 + l
    return r
active = {a.lower() for a in act if loc.get(a.lower())}
missing_file = [a for a in act if not loc.get(a.lower())]
dm = {a.lower(): masters(loc[a.lower()]) for a in act if loc.get(a.lower()) and loc[a.lower()] != "BASE"}
dropped = []; changed = True
removed = {x.lower() for x in off_plugins}
while changed:
    changed = False
    for a in list(active):
        bad = [m for m in dm.get(a, []) if m.lower() in removed]
        if bad: active.discard(a); removed.add(a); dropped.append((a, bad)); changed = True
print("active plugins now:", len(active), "| listed active but file missing (were already so):", len(missing_file))
print("DEPENDENTS DISABLED BECAUSE A MASTER IS OFF:", len(dropped))
for a, ms in dropped: print("   ", a, "needs", ms)
drop_names = {a for a, _ in dropped}
pp = NEW + r"\plugins.txt"; res = []
for ln in rl(pp):
    s = txt(ln)
    if s.startswith("*") and s[1:].lower() in drop_names: ln = mk(s[1:], end(ln))
    res.append(ln)
open(pp, "wb").write(b"".join(res))
print("DONE", NEW)
