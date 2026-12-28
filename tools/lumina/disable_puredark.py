import shutil, subprocess
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer.exe" not in out and "skyrimse.exe" not in out
assert "selected_profile=@ByteArray(LUMINA)" in open(r"C:\1. AUTHORIA\ModOrganizer.ini", encoding="utf-8", errors="replace").read()
f = r"C:\1. AUTHORIA\profiles\LUMINA\modlist.txt"; raw = open(f, "rb").read(); k = b"\n+Skyrim Upscaler AIO Build 20 (1.20.15)"
assert raw.count(k) == 1
shutil.copy2(f, f + ".bak-puredark-off-20261220"); open(f, "wb").write(raw.replace(k, b"\n-" + k[2:], 1)); print("PureDark upscaler switched off in LUMINA")
