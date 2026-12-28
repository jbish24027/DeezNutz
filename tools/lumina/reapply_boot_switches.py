import json, shutil, subprocess
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer.exe" not in out and "skyrimse.exe" not in out
f = r"C:\1. AUTHORIA\mods\Authoria - Open Shaders - LUMINA settings\SKSE\Plugins\CommunityShaders\SettingsUser.json"
raw = open(f, "rb").read(); print("bom", raw[:3] == b"\xef\xbb\xbf", "crlf", b"\r\n" in raw, "indent sample", raw[:40])
shutil.copy2(f, f + ".after-launch2-20261220")
b = json.loads(raw.decode("utf-8-sig"))
b["Disable at Boot"]["SnowDeformation"] = True; b["Disable at Boot"]["PhysicalSky"] = True
open(f, "w", encoding="utf-8", newline="\n").write(json.dumps(b, indent=4, ensure_ascii=False))
print(json.load(open(f, encoding="utf-8"))["Disable at Boot"])
