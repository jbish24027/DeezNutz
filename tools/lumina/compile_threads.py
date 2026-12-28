import json, os, re, shutil, subprocess
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer.exe" not in out and "skyrimse.exe" not in out, "MO2 or game is open"
assert re.search(r"selected_profile=@ByteArray\(LUMINA\)", open(r"C:\1. AUTHORIA\ModOrganizer.ini", encoding="utf-8", errors="replace").read())
f = r"C:\1. AUTHORIA\mods\Authoria - Open Shaders - LUMINA settings\SKSE\Plugins\CommunityShaders\SettingsUser.json"
u = json.load(open(f, encoding="utf-8"))
a = u["Presets"]["baseSettingsCustomizations"]["active"]["Post Processing"]
print("kept:", a["COD Bloom"]["settings"]["BlendFactor"], u["Menu"]["BackgroundShaderCompilationOnBoot"], u["Disable at Boot"]["PhysicalSky"], u["Disable at Boot"]["SnowDeformation"])
print("threads before:", u["Advanced"]["Compiler Threads"], u["Advanced"]["Background Compiler Threads"])
shutil.copy2(f, f + ".bak-pre-threads-20261220")
u["Advanced"]["Compiler Threads"] = 8
open(f, "w", encoding="utf-8", newline="\n").write(json.dumps(u, indent=1, ensure_ascii=False))
print("threads after:", json.load(open(f, encoding="utf-8"))["Advanced"]["Compiler Threads"])
