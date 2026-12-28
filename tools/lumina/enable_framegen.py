import json, shutil, subprocess
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer.exe" not in out and "skyrimse.exe" not in out
f = r"C:\1. AUTHORIA\mods\Authoria - Open Shaders - LUMINA settings\SKSE\Plugins\CommunityShaders\SettingsUser.json"
shutil.copy2(f, f + ".bak-pre-framegen-20261220"); b = json.load(open(f, encoding="utf-8"))
u = b["Upscaling"]; u["frameGenerationMode"] = 1; u["enableDLSSFrameGen"] = True; u["dlssgFramesToGenerate"] = 1
open(f, "w", encoding="utf-8", newline="\n").write(json.dumps(b, indent=1, ensure_ascii=False))
b = json.load(open(f, encoding="utf-8")); print(b["Upscaling"], b["Disable at Boot"])
