# LUMINA build, step 3: create the profile and place mods + plugins. 2026-12-20. MO2 + game closed.
import os, shutil, subprocess, sys
R = r"C:\1. AUTHORIA"; M = R + r"\mods"; PR = R + r"\profiles"
SRC_NAME = "DEEZ CS NUTZ - AZURITE E11 TEST"; NAME = "LUMINA"
SRC = os.path.join(PR, SRC_NAME); NEW = os.path.join(PR, NAME)
TAG = ".bak-lumina-20261220"
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer.exe" not in out and "skyrimse.exe" not in out, "MO2 or the game is running"
assert not os.path.exists(NEW), "LUMINA already exists"

def rl(fn): return open(fn, "rb").read().splitlines(keepends=True)
def txt(l): return l.rstrip(b"\r\n").decode("utf-8", "replace")
def end(l): return l[len(l.rstrip(b"\r\n")):] or b"\r\n"
def mk(t, e): return t.encode("utf-8") + e

OFF = ["[NoDelete] Bottled Shaders", "Authoria - NAT III E11 True Light Edit 4.0 (test)", "Authoria - NAT E11 Preset 7 (test)",
       "Authoria - Effects 11 Core - NAT (plain)", "[NoDelete] Silent Horizons 2 - Data", "Silent Horizons 2 - Shader Core",
       "Authoria - ENB Extender 1.6.0 - KiENBExtender only", "Authoria - ReShade - Picta lane preset", "Northman II - Reshade Preset",
       "Reshade - DLL", "Helios", "Responsive Grounds", "MMSF"] + sys.argv[1:]
# anchor -> new mods placed directly ABOVE it in the file (= higher priority), listed top-down
INS = [
 ("[NoDelete] Bottled Shaders", ["Authoria - Open Shaders - LUMINA settings", "Kovir - Azurite III CS PP Preset 2.24.0", "Dynamic Window Shadows 1.0.3", "Interior DALC Fix 1.0.1", "Open Shaders 2.27.0"]),
 ("[NoDelete] Dynamic Wind - Skyrim", ["Dynamic Wind - Aspens Ablaze Anim Seasons 2x", "Dynamic Wind - Diverse Windmill Sails"]),
 ("Helios", ["Authoria - Helios Lux patches (from Helios 1.01)", "Helios 2.01"]),
 ("SkyTimber", ["Creature Motion 1.6.3", "STB Floating Damage 1.2"]),
 ("Responsive Grounds", ["Responsive Foliage 2.1", "HQ Textures for Responsive Grounds - PBR Default", "Responsive Grounds 4.0"]),
 ("Caenarvon's Cosplay Pack - UBE", ["CS Dynamic Cubemaps - Caenarvon Patch"]),
 ("Dovahnique's Diverse Dark Elf Lanterns (BOS - ENB Lights - High Poly)", ["Diverse Dark Elf Lanterns - PBR"]),
 ("[NoDelete] Azurite Weathers III", ["Azurite III CS 1.2.3"]),
 ("MMSF", ["MMSF 2.1.0.0"]),
]
ALLNEW = [n for _, ns in INS for n in ns]
for n in ALLNEW: assert os.path.isdir(os.path.join(M, n)), "mod folder missing: " + n

def patch_modlist(fn, enable, off):
    lines = rl(fn); names = {txt(l)[1:] for l in lines if txt(l)[:1] in "+-"}
    res = []; placed = []; missing_anchor = []
    amap = dict(INS)
    for ln in lines:
        s = txt(ln)
        if s[:1] in "+-":
            nm = s[1:]
            if nm in amap:
                for n in amap[nm]:
                    if n not in names: res.append(mk(("+" if enable else "-") + n, end(ln))); placed.append(n)
            if off and s[0] == "+" and nm in OFF: ln = mk("-" + nm, end(ln))
        res.append(ln)
    for a, ns in INS:
        if a not in names: missing_anchor += [n for n in ns if n not in names]
    if missing_anchor:   # no anchor in this profile: park disabled at the very end (lowest priority)
        e = end(res[-1]) if res else b"\r\n"
        if not res[-1].endswith((b"\n",)): res[-1] += e
        for n in missing_anchor: res.append(mk("-" + n, e)); placed.append(n)
    open(fn, "wb").write(b"".join(res))
    return len(placed), len(missing_anchor)

# ---- 1. copy the profile (no saves, no CRDW cache, no old .bak files)
def ign(d, names):
    rel = os.path.relpath(d, SRC)
    if rel == ".": return [x for x in names if x.lower() == "saves" or ".bak" in x.lower()]
    if rel.lower().startswith("crdw automatic mode"): return [x for x in names if x.lower() == "cache"]
    return []
shutil.copytree(SRC, NEW, ignore=ign)
os.makedirs(NEW + r"\saves", exist_ok=True)
print("profile copied ->", NEW)

# ---- 2. modlist
print("LUMINA modlist: placed/unanchored", patch_modlist(NEW + r"\modlist.txt", True, True))
still_on = [txt(l) for l in rl(NEW + r"\modlist.txt") if txt(l)[:1] == "+" and txt(l)[1:] in OFF]
assert not still_on, still_on

# ---- 3. plugins / loadorder / plugingroups
ANCH = "Azurite Weathers III - Enhanced - Azurite Sunsets patch.esp"
NEWP = ["Azurite III CS.esp", "Helios_Azurite III.esp"]
def edit(fn, star):
    res = []; done = False; have = {txt(l).lstrip("*") for l in rl(fn)}
    for ln in rl(fn):
        res.append(ln)
        if not done and txt(ln).lstrip("*") == ANCH:
            for p in NEWP:
                if p not in have: res.append(mk(("*" if star else "") + p, end(ln)))
            done = True
    assert done, fn
    open(fn, "wb").write(b"".join(res))
edit(NEW + r"\plugins.txt", True); edit(NEW + r"\loadorder.txt", False)
gp = NEW + r"\plugingroups.txt"; L = rl(gp); head = [l for l in L if txt(l).startswith("#") or not txt(l).strip()]; body = [l for l in L if not (txt(l).startswith("#") or not txt(l).strip())]
e = end(body[0]); have = {txt(l).split("|")[0].lower() for l in body}
for p in NEWP:
    if p.lower() not in have: body.append(mk(p + "|Visuals - Seasons and Landscape", e))
srt = sorted(body, key=lambda l: txt(l).split("|")[0].lower())
was_sorted = [txt(l) for l in body[:-len(NEWP)]] == [txt(l) for l in sorted(body[:-len(NEWP)], key=lambda l: txt(l).split("|")[0].lower())]
if was_sorted: open(gp, "wb").write(b"".join(head + srt))
else:
    # keep the file's own order, insert each new line before the first larger name
    for p in NEWP:
        ln = mk(p + "|Visuals - Seasons and Landscape", e); body = [l for l in body if txt(l).split("|")[0] != p]
        i = next((k for k, l in enumerate(body) if txt(l).split("|")[0].lower() > p.lower()), len(body)); body.insert(i, ln)
    open(gp, "wb").write(b"".join(head + body))
print("plugins placed after:", ANCH, "| plugingroups alphabetical file:", was_sorted)

# ---- 4. other profiles: add the new folders DISABLED at the same anchors so MO2 never appends them itself
for prof in sorted(os.listdir(PR)):
    if prof in (NAME,) or not os.path.isfile(os.path.join(PR, prof, "modlist.txt")): continue
    fn = os.path.join(PR, prof, "modlist.txt"); shutil.copy2(fn, fn + TAG)
    print("  %-45s disabled lines added / parked at end: %s" % (prof, patch_modlist(fn, False, False)))

# ---- 5. make LUMINA the selected profile
ini = R + r"\ModOrganizer.ini"; shutil.copy2(ini, ini + TAG)
L = rl(ini); n = 0
for i, ln in enumerate(L):
    if txt(ln).startswith("selected_profile="): L[i] = mk("selected_profile=@ByteArray(LUMINA)", end(ln)); n += 1
assert n == 1
open(ini, "wb").write(b"".join(L))
print("selected_profile -> LUMINA. DONE")
