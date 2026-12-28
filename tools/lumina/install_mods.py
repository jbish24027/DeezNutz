# LUMINA profile build, step 1: create the new mod folders from the staged archives.
# 2026-12-20. Run with MO2 + game closed. Never overwrites an existing mod folder.
import os, shutil, subprocess, sys, json
R = r"C:\1. AUTHORIA"; M = R + r"\mods"
ST = sys.argv[1]           # staging root holding the extracted archives
DL = r"C:\Users\User\Downloads"
MASKS = ["WSU - Praedy's College of Winterhold", "WSU - Riton Farmhouse parallax III", "WSU - Riton Solitude", "WSU - Riton Whiterun II"]

def closed():
    out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
    assert "modorganizer.exe" not in out and "skyrimse.exe" not in out, "MO2 or the game is running"

def cp(src, dst, skip=()):
    n = 0
    if os.path.isfile(src):
        os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst); return 1
    for root, dirs, files in os.walk(src):
        rel = os.path.relpath(root, src)
        for f in files:
            if f.lower() in skip: continue
            d = os.path.join(dst, rel) if rel != "." else dst
            os.makedirs(d, exist_ok=True); shutil.copy2(os.path.join(root, f), os.path.join(d, f)); n += 1
    return n

def meta(name, modid, ver, archive, note=""):
    arch = [f for f in os.listdir(DL) if f.startswith(archive)]
    s = "[General]\ngameName=SkyrimSE\nmodid=%s\nversion=%s\nnewestVersion=\ncategory=\"\"\nnexusFileStatus=1\ninstallationFile=%s\nrepository=Nexus\ncomments=%s\nnotes=\n\n[installedFiles]\nsize=0\n" % (modid, ver, arch[0] if arch else archive, note)
    open(os.path.join(M, name, "meta.ini"), "w", encoding="utf-8", newline="\r\n").write(s)

def mod(name, parts, modid, ver, archive, note="", skip=("meta.ini",)):
    dst = os.path.join(M, name)
    if os.path.exists(dst): print("skip (exists): " + name); return
    n = 0
    for src, sub in parts:
        s = os.path.join(ST, src)
        assert os.path.exists(s), "missing source " + s
        n += cp(s, os.path.join(dst, sub) if sub else dst, skip)
    meta(name, modid, ver, archive, note)
    print("%-58s %5d files" % (name, n))

closed()
CS = r"SKSE\Plugins\CommunityShaders"
mod("Open Shaders 2.27.0", [(r"os\Core", ""), (r"os\DefaultBuild\SKSE", "SKSE"), (r"os\ShaderCache-SE-AE\ShaderCache", CS + r"\PrecompiledShaderCache")], 180419, "2.27.0", "Open Shaders 180419", "FOMOD: Default build + SE/AE shader cache")
mod("Azurite III CS 1.2.3", [(r"az3cs\Azurite III CS\MAIN", "")], 162153, "1.2.3", "Azurite III CS 162153", "FOMOD: main only, no Darker Nights / Reduced Bloom")
mod("Kovir - Azurite III CS PP Preset 2.24.0", [(r"kovir\SKSE\Plugins\CommunityShaders\Presets", CS + r"\Presets"), (r"kovir\SKSE\Plugins\CommunityShaders\SceneSettings", CS + r"\SceneSettings"), (r"kovir\SKSE\Plugins\CommunityShaders\EditorSettings.json", CS + r"\EditorSettings.json")], 196450, "2.24.0", "Kovir - Azurite III CS PP Preset", "SettingsUser.json NOT installed from the archive; merged copy lives in Authoria - Open Shaders - LUMINA settings")
mod("Helios 2.01", [(r"helios\Helios\MAIN", ""), (r"helios\Helios\Weather Patches\Helios_Azurite III.esp", "Helios_Azurite III.esp")], 181533, "2.01", "Helios 181533", "FOMOD: Azurite III weather patch, brightness/compression/moonlight Default, no True Storms")
mod("Dynamic Window Shadows 1.0.3", [(r"dws\Dynamic Window Shadows\MAIN", ""), (r"dws\Dynamic Window Shadows\Directional Light Intensity\0.5", ""), (r"dws\Dynamic Window Shadows\Window Glow Intensity\2.5", ""), (r"dws\Dynamic Window Shadows\Cinematic Sun Positioning", "")] + [(r"dws\Dynamic Window Shadows\WS_Patches" + "\\" + p, "") for p in MASKS], 202897, "1.0.3", "Dynamic Window Shadows 202897", "FOMOD: Normal 0.5, glow 2.5x, Cinematic sun, masks: " + ", ".join(MASKS))
mod("Interior DALC Fix 1.0.1", [("dalc", "")], 187914, "1.0.1", "Interior DALC Fix 187914")
mod("Responsive Grounds 4.0", [(r"rg\00 Core", ""), (r"rg\10 Riften Leaves\Orange", ""), (r"rg\20 Green Leaves\Broad", ""), (r"rg\30 Leaf Brightness\Normal", "")], 197435, "4.0", "Responsive Grounds 197435", "FOMOD: Orange / Broad / Normal (all recommended)")
mod("HQ Textures for Responsive Grounds - PBR Default", [(r"rghq\HQ textures for Responsive Grounds - PBR-default", "")], 203480, "1", "HQ Textures For Responsive Grounds")
mod("Responsive Foliage 2.1", [("rf", "")], 202918, "2.1", "Responsive Foliage 202918")
mod("STB Floating Damage 1.2", [("stbfd", "")], 201782, "1.2", "STB Floating Damage 201782")
mod("MMSF 2.1.0.0", [("mmsf", "")], 183073, "2.1.0.0", "MMSF 183073")
mod("Dynamic Wind - Diverse Windmill Sails", [(r"dwsails\Dynamic Wind for Diverse Windmill sails", "")], 189483, "1", "Dynamic Wind For Diverse Windmill Sails")
mod("Dynamic Wind - Aspens Ablaze Anim Seasons 2x", [(r"dwaspen\Dynamic Wind for Aspens Ablaze Anim Seasons 2x", "")], 189483, "1", "Dynamic Wind For Aspens Ablaze")
mod("Diverse Dark Elf Lanterns - PBR", [(r"ddel\Diverse Dark Elf Lanterns - PBR", "")], 174333, "1.0", "Diverse Dark Elf Lanterns - PBR", "PBRNifPatcher jsons: needs a PGPatcher run")
mod("CS Dynamic Cubemaps - Caenarvon Patch", [(r"caen\Textures\Caenarvon\cubemap", r"textures\Caenarvon\cubemap")], 168378, "1", "Caenarvon Patch 168378", "only the cubemap folder; the duplicate 'copy' folder in the archive was left out")

# Helios_Lux patches carried from Helios 1.01 (not shipped in 2.01); Lux is still loaded in LUMINA
name = "Authoria - Helios Lux patches (from Helios 1.01)"
dst = os.path.join(M, name); os.makedirs(dst, exist_ok=True); n = 0
for f in os.listdir(os.path.join(M, "Helios")):
    if f.startswith("Helios_Lux") and f.lower().endswith(".esp"):
        shutil.copy2(os.path.join(M, "Helios", f), os.path.join(dst, f)); n += 1
open(os.path.join(dst, "meta.ini"), "w", encoding="utf-8", newline="\r\n").write("[General]\ngameName=SkyrimSE\nmodid=0\nversion=1.01\ncomments=Copies of the Helios_Lux*.esp plugins from the Helios 1.01 folder, for profiles that run Helios 2.01 with Lux\n\n[installedFiles]\nsize=0\n")
print("%-58s %5d files" % (name, n))
print("DONE")
