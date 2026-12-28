import json, os, shutil, subprocess
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer.exe" not in out and "skyrimse.exe" not in out
M = r"C:\1. AUTHORIA\mods"; rel = r"SKSE\Plugins\CommunityShaders\Presets\Kovir OS  2.24.0\Baseline\PostProcessing.json"
src = os.path.join(M, "Kovir - Azurite III CS PP Preset 2.24.0", rel); dst = os.path.join(M, "Authoria - Open Shaders - LUMINA settings", rel)
raw = open(src, "rb").read(); print("bom", raw[:3] == b"\xef\xbb\xbf", "crlf", b"\r\n" in raw)
d = json.loads(raw.decode("utf-8-sig"))
d["COD Bloom"]["settings"]["BlendFactor"] = 0.012; d["COD Bloom"]["settings"]["Threshold"] = 0.0
d["Lens Flare"] = {"enabled": False}
os.makedirs(os.path.dirname(dst), exist_ok=True)
open(dst, "w", encoding="utf-8", newline="\r\n" if b"\r\n" in raw else "\n").write(json.dumps(d, indent=2))
f = os.path.join(M, "Authoria - Open Shaders - LUMINA settings", r"SKSE\Plugins\CommunityShaders\SettingsUser.json")
print("SettingsUser mtime", __import__("time").ctime(os.path.getmtime(f)))
shutil.copy2(f, f + ".bak-pre-bloom-20261220"); u = json.load(open(f, encoding="utf-8"))
a = u["Presets"]["baseSettingsCustomizations"]["active"]["Post Processing"]
a["COD Bloom"]["settings"].update(BlendFactor=0.012, Threshold=0.0); a["Lens Flare"] = {"enabled": False}
open(f, "w", encoding="utf-8", newline="\n").write(json.dumps(u, indent=1, ensure_ascii=False)); print("written")
