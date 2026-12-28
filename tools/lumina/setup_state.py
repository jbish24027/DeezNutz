# LUMINA build, step 2: settings mod, Creature Motion mod, and the shader "lane state" swap.
# 2026-12-20. MO2 + game closed.
import os, shutil, subprocess, sys, json, re
R = r"C:\1. AUTHORIA"; M = R + r"\mods"; OW = R + r"\overwrite"
ST = sys.argv[1]
CS = r"SKSE\Plugins\CommunityShaders"
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer.exe" not in out and "skyrimse.exe" not in out, "MO2 or the game is running"

# ---------- Creature Motion: spiders only
name = "Creature Motion 1.6.3"; dst = os.path.join(M, name)
if not os.path.exists(dst):
    shutil.copytree(os.path.join(ST, "cm"), dst)
    ini = os.path.join(dst, r"SKSE\Plugins\CreatureMotion.ini")
    shutil.copy2(ini, os.path.join(R, r"_tools\lumina\CreatureMotion.ini.shipped-1.6.3"))
    KEEP = {"FrostbiteSpider", "DwarvenSpider"}
    TOG = ("bFlight", "bBurrow", "bCrawl", "bLegs", "bSwim", "bBody", "bLeap", "bWallJump")
    GLOBAL = {"Follow", "Flight", "Burrow", "Crawl", "Leap", "Swim", "Prowl", "FlightCreatures", "BurrowCreatures", "CrawlCreatures", "LeapCreatures", "SwimCreatures", "ProwlCreatures"}
    sec = None; res = []; off = []
    for ln in open(ini, encoding="utf-8").read().splitlines():
        m = re.match(r"\[(.+)\]", ln.strip())
        if m: sec = m.group(1)
        elif sec and sec not in GLOBAL and sec not in KEEP:
            k = ln.split("=")[0].strip()
            if k in TOG and ln.split("=")[1].strip().lower() == "true":
                ln = k + " = false"; off.append(sec + "." + k)
        res.append(ln)
    open(ini, "w", encoding="utf-8", newline="\r\n").write("\n".join(res) + "\n")
    open(os.path.join(dst, "meta.ini"), "w", encoding="utf-8", newline="\r\n").write("[General]\ngameName=SkyrimSE\nmodid=200397\nversion=1.6.3\ninstallationFile=Creature Motion 200397 1.6.3 2026-12-09T05-36Z izKcFkYfy.7z\nrepository=Nexus\ncomments=ini edited 2026-12-20: only FrostbiteSpider + DwarvenSpider left on (user: spiders only, not positive). Shipped ini kept in _tools\\lumina\n\n[installedFiles]\nsize=0\n")
    print("Creature Motion: switched off", len(off), "toggles:", ", ".join(off))

# ---------- settings mod
name = "Authoria - Open Shaders - LUMINA settings"; dst = os.path.join(M, name)
os.makedirs(os.path.join(dst, CS), exist_ok=True)
s = json.load(open(os.path.join(ST, "kovir", CS, "SettingsUser.json"), encoding="utf-8-sig"))
b = json.load(open(os.path.join(OW, CS, "SettingsUser.json"), encoding="utf-8-sig")) if os.path.exists(os.path.join(OW, CS, "SettingsUser.json")) else json.load(open(os.path.join(R, r"_lane-state\bottled-20261220", "CommunityShaders", "SettingsUser.json"), encoding="utf-8-sig"))
s["Disable at Boot"].update({"SnowDeformation": True, "PhysicalSky": True, "FurShells": True, "HDRDisplay": True, "ReverseZ": True, "SnowCover": False})
s["Menu"]["ScreenshotKey"] = 0
s["Upscaling"].update({"qualityMode": 0, "enableDLSSFrameGen": False})
s["Snow Cover"] = dict(b.get("Snow Cover", {}))
packs = ["Azurite III CS", "Dynamic Window Shadows", "Kovir OS  2.24.0"]
p = s["Presets"]
p["baselinePackIds"] = list(packs); p["baselinePackOrder"] = list(packs); p["lastSharedBaselinePackIds"] = list(packs)
json.dump(s, open(os.path.join(dst, CS, "SettingsUser.json"), "w", encoding="utf-8"), indent=2)
# user's tuned Snow Cover worldspace files (weather-only snow line, flora tint off)
sc_src = os.path.join(M, "[NoDelete] Bottled Shaders", r"Shaders\SnowCover"); sc_dst = os.path.join(dst, r"Shaders\SnowCover"); os.makedirs(sc_dst, exist_ok=True)
os_sc = os.path.join(M, "Open Shaders 2.27.0", r"Shaders\SnowCover")
for f in os.listdir(os_sc):
    if f.lower().endswith(".json"):
        new = json.load(open(os.path.join(os_sc, f))); old = json.load(open(os.path.join(sc_src, f)))
        extra = set(new) - set(old); gone = set(old) - set(new)
        merged = dict(new); merged.update({k: v for k, v in old.items() if k in new})
        json.dump(merged, open(os.path.join(sc_dst, f), "w"), indent=4)
        print("SnowCover", f, "| keys new in OS:", sorted(extra), "| dropped (not in OS):", sorted(gone), "| Summer/Winter offset:", merged.get("SummerHeightOffset"), merged.get("WinterHeightOffset"))
open(os.path.join(dst, "meta.ini"), "w", encoding="utf-8", newline="\r\n").write("[General]\ngameName=SkyrimSE\nmodid=0\nversion=2026.12.20\ncomments=LUMINA profile only. SettingsUser.json = Kovir 2.24 settings + Authoria choices (Physical Sky / Snow Deformation / HDR / Reverse Z / Fur Shells off at boot, DLAA, no frame gen, screenshot key unbound, baselines Azurite III CS + Dynamic Window Shadows + Kovir). Shaders\\SnowCover = the six tuned worldspace files carried from Bottled.\n\n[installedFiles]\nsize=0\n")
print("settings mod written; Disable at Boot =", s["Disable at Boot"])

# ---------- lane state: park the Bottled-lane runtime state that sits in overwrite
park = os.path.join(R, r"_lane-state\bottled-20261220")
os.makedirs(park, exist_ok=True)
for src, nm in ((os.path.join(OW, CS), "CommunityShaders"), (os.path.join(OW, "ShaderCache"), "ShaderCache")):
    if os.path.exists(src) and not os.path.exists(os.path.join(park, nm)):
        shutil.move(src, os.path.join(park, nm)); print("parked", src, "->", os.path.join(park, nm))
    else: print("not moved:", src, "(missing or already parked)")
print("DONE")
