import json, os, re, shutil, subprocess
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer.exe" not in out and "skyrimse.exe" not in out, "MO2 or game is open"
ini = open(r"C:\1. AUTHORIA\ModOrganizer.ini", encoding="utf-8", errors="replace").read()
assert re.search(r"selected_profile=@ByteArray\(LUMINA\)", ini), "selected profile is not LUMINA"
BLEND = 0.008
B = r"C:\1. AUTHORIA\mods\Authoria - Open Shaders - LUMINA settings\SKSE\Plugins\CommunityShaders"
p = os.path.join(B, r"Presets\Kovir OS  2.24.0\Baseline\PostProcessing.json")
raw = open(p, "rb").read(); d = json.loads(raw.decode("utf-8-sig"))
print("preset before:", d["COD Bloom"]["settings"]["BlendFactor"], d["COD Bloom"]["settings"]["Threshold"], d.get("Lens Flare"))
d["COD Bloom"]["settings"]["BlendFactor"] = BLEND
open(p, "w", encoding="utf-8", newline="\r\n" if b"\r\n" in raw else "\n").write(json.dumps(d, indent=2))
f = os.path.join(B, "SettingsUser.json")
shutil.copy2(f, f + ".bak-pre-bloom2-20261220"); u = json.load(open(f, encoding="utf-8"))
a = u["Presets"]["baseSettingsCustomizations"]["active"]["Post Processing"]
print("user before:", a["COD Bloom"]["settings"].get("BlendFactor"), a["COD Bloom"]["settings"].get("Threshold"), a.get("Lens Flare"))
print("boot before:", u["Disable at Boot"])
print("bg compile before:", u["Menu"]["BackgroundShaderCompilationOnBoot"])
a["COD Bloom"]["settings"]["BlendFactor"] = BLEND
u["Menu"]["BackgroundShaderCompilationOnBoot"] = False
open(f, "w", encoding="utf-8", newline="\n").write(json.dumps(u, indent=1, ensure_ascii=False))
v = json.load(open(f, encoding="utf-8"))
print("after:", v["Presets"]["baseSettingsCustomizations"]["active"]["Post Processing"]["COD Bloom"]["settings"]["BlendFactor"], v["Menu"]["BackgroundShaderCompilationOnBoot"])
