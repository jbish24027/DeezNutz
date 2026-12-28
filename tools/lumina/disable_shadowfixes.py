import os, shutil, subprocess
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer.exe" not in out and "skyrimse.exe" not in out
assert "selected_profile=@ByteArray(LUMINA)" in open(r"C:\1. AUTHORIA\ModOrganizer.ini", encoding="utf-8", errors="replace").read()
f = r"C:\1. AUTHORIA\profiles\LUMINA\modlist.txt"; raw = open(f, "rb").read()
assert raw.count(b"\n+Shadow Fixes - SKSE\r") + raw.count(b"\n+Shadow Fixes - SKSE\n") == 1
shutil.copy2(f, f + ".bak-shadowfixes-20261220"); open(f, "wb").write(raw.replace(b"\n+Shadow Fixes - SKSE", b"\n-Shadow Fixes - SKSE", 1)); print("Shadow Fixes - SKSE switched off in LUMINA")
