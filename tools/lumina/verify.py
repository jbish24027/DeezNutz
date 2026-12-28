# LUMINA verification: masters, protected blocks, record overlaps. Read-only.
import os, sys, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from esp_walk import records, summary
P = "LUMINA"; A = "DEEZ CS NUTZ - AZURITE E11 TEST"
loc = plugin_locations(P); act = active_plugins(P); lo = loadorder(P)
idx = {n.lower(): i for i, n in enumerate(lo)}
# 1 masters
nofile = [a for a in act if a.lower() not in loc]
actset = {a.lower() for a in act} | {k for k, v in loc.items() if v[1] == "<game>"}
bad = []
for a in act:
    if a.lower() in loc:
        for m in masters(loc[a.lower()][0]):
            if m.lower() not in actset: bad.append((a, m, "inactive/missing"))
            elif m.lower() in idx and a.lower() in idx and idx[m.lower()] > idx[a.lower()]: bad.append((a, m, "loads later"))
print("1. active plugins %d | active with no file %d %s | MISSING/LATE MASTERS %d" % (len(act), len(nofile), nofile[:8], len(bad)))
for b in bad[:20]: print("     ", b)
full = [a for a in act if a.lower() in loc and not (flags(loc[a.lower()][0]) & 0x200) and not a.lower().endswith(".esl")]
print("   full-slot plugins:", len(full))
# 2 protected blocks identical to source profile
ma = [txt(l) for l in rl(os.path.join(R, "profiles", A, "modlist.txt" + ".bak-lumina-20261220"))]
ml = [txt(l) for l in rl(os.path.join(R, "profiles", P, "modlist.txt"))]
print("2. modlist first 40 lines identical to AZURITE before today:", ma[:40] == ml[:40])
la = loadorder(A); i1 = la.index("Authoria - Output - Synthesis Gameplay.esp"); i2 = lo.index("Authoria - Output - Synthesis Gameplay.esp")
print("   loadorder tail from Synthesis Gameplay identical:", la[i1:] == lo[i2:], "| plugins.txt/loadorder same order:", [a for a in lo if a.lower() in actset] == act)
gp = {txt(l).split("|")[0].lower() for l in rl(os.path.join(R, "profiles", P, "plugingroups.txt")) if "|" in txt(l)}
print("   ungrouped plugins in loadorder:", [n for n in lo if n.lower() not in gp][:10])
diff_on = sorted(set(l for l in ml if l[:1] == "+") - set(l for l in ma if l[:1] == "+")); diff_off = sorted(set(l for l in ma if l[:1] == "+") - set(l for l in ml if l[:1] == "+"))
print("   newly ON vs AZURITE (%d): %s" % (len(diff_on), [d[1:] for d in diff_on]))
print("   newly OFF vs AZURITE (%d): %s" % (len(diff_off), [d[1:] for d in diff_off]))
# 3 Helios 1.01 vs 2.01 forms
def forms(path, subs=(b"EDID",)):
    r = {}
    for t, fid, fl, s in records(path, set(subs)):
        if t != "TES4": r[(t, fid & 0xFFFFFF)] = s.get(b"EDID", [b""])[0].rstrip(b"\0").decode("latin1")
    return r
h1 = forms(os.path.join(M, "Helios", "Helios.esp")); h2 = forms(loc["helios.esp"][0])
print("3. Helios.esp now from [%s]; forms v1 %d v2 %d; same ids+editor ids: %s" % (loc["helios.esp"][1], len(h1), len(h2), h1 == h2))
if h1 != h2: print("     only v1:", list(set(h1.items()) - set(h2.items()))[:8], "only v2:", list(set(h2.items()) - set(h1.items()))[:8])
# 4 who wins: resolve formids to (master name, local id)
def gforms(name):
    p = loc[name.lower()][0]; ms = masters(p) + [name]; out = {}
    for t, fid, fl, s in records(p):
        if t in ("TES4",): continue
        mi = fid >> 24
        out[(ms[mi].lower() if mi < len(ms) else name.lower(), fid & 0xFFFFFF)] = t
    return out
def overlap(a, b, typ=None):
    fa, fb = gforms(a), gforms(b); k = [x for x in fa if x in fb and (typ is None or fa[x] == typ)]
    return len(k), ("%s loads later" % (a if idx[a.lower()] > idx[b.lower()] else b))
S = "Authoria - Patch - Azurite Seasonal.esp"
for a, b, t in (("Helios_Azurite III.esp", S, "REGN"), ("Azurite III CS.esp", S, None), ("Azurite III CS.esp", "Azurite Weathers III - Enhanced.esp", "WTHR"), ("Azurite III CS.esp", "Azurite Weathers III - Enhanced.esp", "IMGS"),
                ("Azurite III CS.esp", "Azurite Weathers III - Enhanced - Azurite Sunsets patch.esp", "WTHR"), ("Azurite III CS.esp", "Azurite Weathers III - Enhanced - Mists of Tamriel patch.esp", "WTHR"), ("Helios_Azurite III.esp", "Helios_Lux.esp", None)):
    print("4. overlap %-28s x %-62s %-5s: %s" % (a, b, t or "any", overlap(a, b, t)))
# later plugins that also touch Azurite III CS's records (would beat it)
az = gforms("Azurite III CS.esp"); later = {}
for n in lo[idx["azurite iii cs.esp"] + 1:]:
    if n.lower() in actset and n.lower() in loc and loc[n.lower()][1] not in ("<game>",):
        try: ms = [m.lower() for m in masters(loc[n.lower()][0])]
        except Exception: continue
        if "azurite weathers iii.esp" in ms or "azurite iii cs.esp" in ms or n.lower().startswith(("helios", "authoria - patch - azurite")):
            c = sum(1 for x in gforms(n) if x in az)
            if c: later[n] = c
print("   plugins loading after Azurite III CS that override its records:", later)
sr = gforms(S); regn = [x for x in sr if sr[x] == "REGN"]; beat = {}
for n in lo[idx[S.lower()] + 1:]:
    if n.lower() in actset and n.lower() in loc and loc[n.lower()][1] != "<game>" and os.path.getsize(loc[n.lower()][0]) < 30_000_000:
        g = gforms(n); c = sum(1 for x in regn if x in g)
        if c: beat[n] = c
print("5. Azurite Seasonal REGN count %d | later plugins touching them: %s" % (len(regn), beat))
