"""2026-10-24: Gore - SMP Hair (Nexus 192023) + its requirements, with the user's choices:
  * Hairstyle Distribution Framework (188841): Core only - the 123 hair-physics XMLs that would override hairs already installed
    (Dint999 BDOR / HairPack02, Fuse00, Valkyr, CK wig) are LEFT OUT (user: "i really prefer dint physics"); no BodySlide
    folders (nothing left needs the collision bodies), no UBE patch (Gore and his people are not UBE).
  * Vanilla Hair Remake Wigs Unlocked (187429), Hair Suppression Fix 1.3.0 (179400) 'No Beard Mask Fix' DLL; the old
    'Beard Mask Fix - Beards Use Slot 44 SKSE Plugin' is unticked (the two are incompatible per HSF's author).
  * Gore - SMP Hair: main VHR Half-up Pony, camp VHR Straight Long Braid, braided = Straight Long Braid (patched wig plugin),
    bun Modular SMP I-M2.
Profiles: PICTA + HPH. MO2 + game must be closed. Backups: *.bak-gorehair-20261024 next to each profile file. Idempotent.
usage: install_gore_hair_20261024.py <scratchpad dl folder> <staged Gore hair mod folder> [--apply]"""
import os, sys, shutil, subprocess, hashlib
ROOT = r"C:\1. AUTHORIA"; MODS = os.path.join(ROOT, "mods")
DL, GORESTAGE = sys.argv[1], sys.argv[2]; APPLY = '--apply' in sys.argv
PROFILES = ["DEEZ CS NUTZ - PICTA", "Authoria - Preset Studio - HPH"]
SFX = ".bak-gorehair-20261024"
tl = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
if "modorganizer.exe" in tl or "skyrimse.exe" in tl: sys.exit("MO2 or the game is running - nothing written")

def files(base):
    return {os.path.relpath(os.path.join(d, f), base).replace('\\', '/'): os.path.join(d, f) for d, _, fs in os.walk(base) for f in fs}

# ---- the mod folders: name -> {rel path: source}, meta
enabled = [l[1:] for l in open(os.path.join(ROOT, "profiles", PROFILES[0], "modlist.txt"), encoding="utf-8").read().splitlines() if l.startswith("+")]
core = files(os.path.join(DL, "hdf", "Core"))
skip = {r for r in core if r.lower().startswith("meshes/") and any(os.path.exists(os.path.join(MODS, m, r)) for m in enabled)}
MODSET = {
    "Hairstyle Distribution Framework": ({r: s for r, s in core.items() if r not in skip}, 188841, "1.0", "Hairstyle Distribution Framework 188841 1 2026-09-22T12-15Z izKcFpvKh.7z"),
    "Vanilla Hair Remake Wigs Unlocked": (files(os.path.join(DL, "vhrwigs")), 187429, "1.0", "Vanilla Hair Remake Wigs Unlocked 187429 1 2026-08-14T14-35Z oPpNfUa24.7z"),
    "Hair Suppression Fix": (files(os.path.join(DL, "hsf", "NoBeardMaskFix")), 179400, "1.3.0", "Hair Suppression Fix 179400 1.3.0 2026-08-25T14-08Z pQ0AZ3BSQ.7z"),
    "Gore - SMP Hair": (files(GORESTAGE), 192023, "1.0", "Gore - SMP Hair 192023 1 2026-09-22T17-52Z Dc5uGkmAO.7z"),
}
print(f"HDF Core: {len(core)} files, {len(skip)} left out (they would override installed hair XMLs)")
for name, (fs, mid, ver, inst) in MODSET.items():
    print(f"  mod {name!r}: {len(fs)} files")
    if not APPLY: continue
    dst = os.path.join(MODS, name)
    if os.path.exists(dst) and set(files(dst)) - set(fs) - {"meta.ini"}: sys.exit(f"{dst} exists with other files - stop")
    for r, s in fs.items():
        o = os.path.join(dst, r); os.makedirs(os.path.dirname(o), exist_ok=True); shutil.copy2(s, o)
    if not os.path.exists(os.path.join(dst, "meta.ini")):
        open(os.path.join(dst, "meta.ini"), "w", encoding="utf-8", newline="\r\n").write(
            f"[General]\ngameName=SkyrimSE\nmodid={mid}\nversion={ver}\ninstallationFile={inst}\nrepository=Nexus\n")
    h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
    bad = [r for r, s in fs.items() if h(s) != h(os.path.join(dst, r))]
    print(f"    copied, hash mismatches {len(bad)}")

# ---- profile files
MOD_AFTER = {"Hairstyle Distribution Framework": "Vanilla hair remake SMP", "Vanilla Hair Remake Wigs Unlocked": "Vanilla hair remake SMP",
             "Hair Suppression Fix": "Vanilla hair remake SMP", "Gore - SMP Hair": "Gore"}     # inserted directly ABOVE (= outranks) these
DISABLE = "Beard Mask Fix - Beards Use Slot 44 SKSE Plugin"
PLUG = [("Uvi_VHR_Wigs_Unlocked.esp", "Vanilla hair remake_Unlocked.esp"),
        ("UviHairDistribution.esp", "chooeymodularSMPhairedit.esp"),
        ("GORE_Uvi_SMPhair.esp", "UviHairDistribution.esp")]          # (new plugin, the plugin it goes directly after)

def rw(path):
    raw = open(path, "rb").read(); nl = b"\r\n" if b"\r\n" in raw else b"\n"
    return raw, nl, raw.decode("utf-8").split(nl.decode())
def save(path, raw, nl, lines):
    data = nl.decode().join(lines).encode("utf-8")      # built BEFORE the file is opened: a failure must never truncate it
    if data == raw: return
    if not os.path.exists(path + SFX): open(path + SFX, "wb").write(raw)
    open(path, "wb").write(data)

for prof in PROFILES:
    P = os.path.join(ROOT, "profiles", prof); log = []
    p = os.path.join(P, "modlist.txt"); raw, nl, L = rw(p)
    names = [l[1:] for l in L if l[:1] in "+-"]
    for m, anchor in MOD_AFTER.items():
        if m in names: continue
        i = next(k for k, l in enumerate(L) if l[:1] in "+-" and l[1:] == anchor); L.insert(i, "+" + m); log.append(f"modlist +{m} above {anchor}")
    for k, l in enumerate(L):
        if l == "+" + DISABLE: L[k] = "-" + DISABLE; log.append(f"modlist unticked {DISABLE}")
    if APPLY: save(p, raw, nl, L)
    for fn, mark in (("plugins.txt", "*"), ("loadorder.txt", "")):
        p = os.path.join(P, fn); raw, nl, L = rw(p)
        for new, after in PLUG:
            if any(l.lstrip("*") == new for l in L): continue
            i = next(k for k, l in enumerate(L) if l.lstrip("*") == after); L.insert(i + 1, mark + new); log.append(f"{fn} {new} at line {i + 2}")
        if APPLY: save(p, raw, nl, L)
    p = os.path.join(P, "plugingroups.txt"); raw, nl, L = rw(p)
    grp = {l.split("|")[0]: l.split("|", 1)[1] for l in L if "|" in l}
    for new, after in PLUG:
        if new in grp: continue
        g = grp[after]; grp[new] = g
        body = [l for l in L if "|" in l]; head = [l for l in L if "|" not in l and l]
        k = next((j for j, l in enumerate(L) if "|" in l and l.split("|")[0].lower() > new.lower()), len(L))
        L.insert(k, f"{new}|{g}"); log.append(f"plugingroups {new}|{g}")
    if APPLY: save(p, raw, nl, L)
    print(prof + ":\n   " + "\n   ".join(log or ["nothing to do"]))
print("APPLIED" if APPLY else "dry run - nothing written")
