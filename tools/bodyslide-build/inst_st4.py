"""Install Magelight UI 1.6.0 and Sanguine's Trade 2.0.0 BETA 4 in ONE profile (AZURITE E11 TEST).
Sanguine's Trade FOMOD choices (same as the 1.0 install): adult notice, OStim Standalone, replacer (+ pinned skin), Vesyra + Brenna outfits.
Swap: beta 4 + Magelight enabled, the 1.0 folder disabled here; the BETA 2 folder stays disabled.
usage: python -X utf8 -I inst_st4.py [--write]   (MO2 and the game must be closed)"""
import os, sys, shutil, subprocess

SP = r"C:\Users\User\AppData\Local\Temp\claude\C--Users-User--claude-spares-spare-JUb0aT\19ec7e77-fc7c-4d19-8dfd-10b9d76764b9\scratchpad"
MODS = r"C:\1. AUTHORIA\mods"
PROF = r"C:\1. AUTHORIA\profiles\DEEZ CS NUTZ - AZURITE E11 TEST"
ST_NEW = "Sanguine's Trade - An Economy Mod 2.0.0 BETA 4 (needs Magelight UI)"
ST_B2 = "Sanguine's Trade - An Economy Mod 2.0.0 BETA 2 (needs Magelight UI)"
ST_OLD = "Sanguine's Trade - An Economy Mod"
MGL = "Magelight UI 1.6.0"
dry = "--write" not in sys.argv

# FOMOD order = folder priority order (later overwrites earlier)
PARTS = ["00 Core", "10 OStim", "20 Replacer", "25 Replacer - Pinned Skin", "30 Outfit - Vesyra", "31 Outfit - Brenna"]


def rd(fn):
    return open(os.path.join(PROF, fn), "rb").read().decode("utf-8").split("\n")


out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer" not in out and "skyrimse" not in out, "MO2 or the game is running"
assert not os.path.exists(os.path.join(MODS, ST_NEW)) and not os.path.exists(os.path.join(MODS, MGL))

ml = rd("modlist.txt")
idx = lambda name, mark: [i for i, l in enumerate(ml) if l.rstrip("\r") == mark + name]
assert len(idx(ST_B2, "-")) == 1 and len(idx(ST_OLD, "+")) == 1, "modlist anchors"
if dry:
    n = sum(len(f) for p in PARTS for _, _, f in os.walk(os.path.join(SP, "st4", p)))
    print("would copy", n, "ST files +", sum(len(f) for _, _, f in os.walk(os.path.join(SP, "mgl"))), "Magelight files")
    sys.exit("dry run")

# 1. Sanguine's Trade beta 4 folder
dest = os.path.join(MODS, ST_NEW)
for p in PARTS:
    shutil.copytree(os.path.join(SP, "st4", p), dest, dirs_exist_ok=True)
# the four ST BodySlide presets I copied into beta 2 (from 1.0) - only if beta 4 does not ship them
src_pre = os.path.join(MODS, ST_B2, "CalienteTools", "BodySlide", "SliderPresets")
dst_pre = os.path.join(dest, "CalienteTools", "BodySlide", "SliderPresets")
os.makedirs(dst_pre, exist_ok=True)
for f in os.listdir(src_pre):
    if not os.path.exists(os.path.join(dst_pre, f)):
        shutil.copyfile(os.path.join(src_pre, f), os.path.join(dst_pre, f))
open(os.path.join(dest, "authoria-install-note.txt"), "w", encoding="utf-8").write(
    "2026-10-30 Claude: Sanguine's Trade 2.0.0 BETA 4 (archive 'Sanguines Trade 185788 2.0.0-BETA-4 ... QRde31Q2X.7z'). FOMOD choices as the 1.0 install: "
    "adult notice, OStim Standalone, replacer + pinned skin, Vesyra outfit yes, Brenna outfit yes. Enabled in profile 'DEEZ CS NUTZ - AZURITE E11 TEST' only; "
    "the 1.0 folder and the BETA 2 folder are disabled there. Needs Magelight UI 1.6.0 (own mod folder) and an Aroused framework (OSL Aroused / SLO Aroused NG). "
    "NEW GAME required (no 1.0.x saves). Reqtificator must be re-run after this swap.\n")
# 2. Magelight UI
shutil.copytree(os.path.join(SP, "mgl"), os.path.join(MODS, MGL))
open(os.path.join(MODS, MGL, "authoria-install-note.txt"), "w", encoding="utf-8").write(
    "2026-10-30 Claude: Magelight UI 1.6.0 (Nexus 193303), needed by Sanguine's Trade 2.0. Enabled in profile 'DEEZ CS NUTZ - AZURITE E11 TEST' only.\n")

# 3. modlist: Magelight + beta 4 directly above beta 2; 1.0 off here
shutil.copyfile(os.path.join(PROF, "modlist.txt"), os.path.join(PROF, "modlist.txt.bak-st4-20261030"))
i = idx(ST_B2, "-")[0]
ml.insert(i, "+" + ST_NEW)
ml.insert(i, "+" + MGL)
j = idx(ST_OLD, "+")[0]
ml[j] = "-" + ST_OLD
open(os.path.join(PROF, "modlist.txt"), "wb").write("\n".join(ml).encode("utf-8"))
print("done")
