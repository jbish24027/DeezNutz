import os, shutil, subprocess
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer.exe" not in out and "skyrimse.exe" not in out, "MO2 or the game is running"
ini = open(r"C:\1. AUTHORIA\ModOrganizer.ini", encoding="utf-8", errors="replace").read(); assert "selected_profile=@ByteArray(LUMINA)" in ini
P = r"C:\1. AUTHORIA\profiles\LUMINA"; A = r"C:\1. AUTHORIA\profiles\DEEZ CS NUTZ - AZURITE E11 TEST"; N = b"DWS_Image Space.esp"
def rd(d, f): return open(os.path.join(d, f), "rb").read().split(b"\n")
def body(l): return l.rstrip(b"\r")
for f, pre, anchor in (("plugins.txt", b"*", b"*Helios_Azurite III.esp"), ("loadorder.txt", b"", b"Helios_Azurite III.esp")):
    ls = rd(P, f); eol = ls[5][len(body(ls[5])):]
    was = [l for l in ls if body(l).lstrip(b"*") == N]
    ls = [l for l in ls if body(l).lstrip(b"*") != N]
    i = [k for k, l in enumerate(ls) if body(l) == anchor]; assert len(i) == 1
    ls.insert(i[0] + 1, pre + N + eol)
    shutil.copy2(os.path.join(P, f), os.path.join(P, f + ".bak-dws-20261220")); open(os.path.join(P, f), "wb").write(b"\n".join(ls))
    # order check against AZURITE: LUMINA minus the 3 new plugins must equal AZURITE
    new = {b"azurite iii cs.esp", b"helios_azurite iii.esp", N.lower()}
    a = [body(l) for l in rd(A, f) if body(l)]; b = [body(l) for l in ls if body(l) and body(l).lstrip(b"*").lower() not in new]
    diff = [(x, y) for x, y in zip(a, b) if x != y]
    print(f, "MO2 had it as", was, "| lines", len(a), len(b), "| same as AZURITE:", a == b, diff[:6])
f = "plugingroups.txt"; ls = rd(P, f)
if not any(body(l).startswith(N + b"|") for l in ls):
    k = [i for i, l in enumerate(ls) if body(l).startswith(b"Helios_Azurite III.esp|")][0]; eol = ls[k][len(body(ls[k])):]
    shutil.copy2(os.path.join(P, f), os.path.join(P, f + ".bak-dws-20261220")); ls.insert(k + 1, N + b"|Visuals - Seasons and Landscape" + eol); open(os.path.join(P, f), "wb").write(b"\n".join(ls)); print("group added")
