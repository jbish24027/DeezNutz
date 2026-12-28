# LUMINA update 2026-12-20 (b): Open Shaders 2.27.0 -> 2.28.0, Dynamic Window Shadows 1.0.3 -> 1.0.4, Luma Utility 2.1.0.0 (new folder, LUMINA only).
import os, shutil, subprocess, sys, json, glob
R = r"C:\1. AUTHORIA"; M = R + r"\mods"; P = R + r"\profiles"; ST = sys.argv[1]; DL = r"C:\Users\User\Downloads"
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer.exe" not in out and "skyrimse.exe" not in out, "MO2 or the game is running"
def cp(src, dst):
    n = 0
    for root, dirs, files in os.walk(src):
        rel = os.path.relpath(root, src); d = dst if rel == "." else os.path.join(dst, rel); os.makedirs(d, exist_ok=True)
        for f in files:
            if f.lower() == "meta.ini": continue
            shutil.copy2(os.path.join(root, f), os.path.join(d, f)); n += 1
    return n
def meta(name, modid, ver, prefix, note):
    a = [f for f in os.listdir(DL) if f.startswith(prefix)]
    open(os.path.join(M, name, "meta.ini"), "w", encoding="utf-8", newline="\r\n").write("[General]\ngameName=SkyrimSE\nmodid=%s\nversion=%s\nnewestVersion=\ncategory=\"\"\nnexusFileStatus=1\ninstallationFile=%s\nrepository=Nexus\ncomments=%s\nnotes=\n\n[installedFiles]\nsize=0\n" % (modid, ver, a[0], note))
CS = r"SKSE\Plugins\CommunityShaders"
# 1 Open Shaders 2.28.0
new = os.path.join(M, "Open Shaders 2.28.0"); assert not os.path.exists(new)
n = cp(ST + r"\os228\Core", new) + cp(ST + r"\os228\DefaultBuild\SKSE", new + r"\SKSE") + cp(ST + r"\os228\ShaderCache-SE-AE\ShaderCache", os.path.join(new, CS, "PrecompiledShaderCache"))
meta("Open Shaders 2.28.0", 180419, "2.28.0", "Open Shaders 180419 2.28.0", "FOMOD: Default build + SE/AE shader cache")
print("Open Shaders 2.28.0", n, "files")
# 2 Luma Utility 2.1.0.0
new = os.path.join(M, "Luma Utility 2.1.0.0"); assert not os.path.exists(new)
print("Luma Utility 2.1.0.0", cp(ST + r"\luma21", new), "files"); meta("Luma Utility 2.1.0.0", 177961, "2.1.0.0", "Luma Utility 177961 2.1.0.0", "Needs MMSF 2.1+. LUMINA only; other profiles keep Luma Utility 1.7.0 with MMSF 1.1")
# 3 Dynamic Window Shadows: 1.0.4 only adds a Skyking Farmhouses mask + images; installed files are identical. Rename folder.
old = os.path.join(M, "Dynamic Window Shadows 1.0.3"); new = os.path.join(M, "Dynamic Window Shadows 1.0.4"); assert not os.path.exists(new)
os.rename(old, new); t = open(new + r"\meta.ini", encoding="utf-8").read()
a = [f for f in os.listdir(DL) if f.startswith("Dynamic Window Shadows 202897 1.0.4")][0]
t = "\n".join(("version=1.0.4" if l.startswith("version=") else "installationFile=" + a if l.startswith("installationFile=") else l) for l in t.split("\n"))
open(new + r"\meta.ini", "w", encoding="utf-8", newline="").write(t); print("renamed Dynamic Window Shadows -> 1.0.4")
# 4 modlists
REN = {b"Open Shaders 2.27.0": b"Open Shaders 2.28.0", b"Dynamic Window Shadows 1.0.3": b"Dynamic Window Shadows 1.0.4"}
for prof in sorted(os.listdir(P)):
    f = os.path.join(P, prof, "modlist.txt")
    if not os.path.isfile(f): continue
    raw = open(f, "rb").read(); lines = raw.split(b"\n"); res = []; ren = 0; luma = False
    for l in lines:
        body = l.rstrip(b"\r"); eol = l[len(body):]
        if body[1:] in REN: l = body[:1] + REN[body[1:]] + eol; ren += 1
        if body[1:] == b"Luma Utility":
            res.append((b"+" if prof == "LUMINA" else b"-") + b"Luma Utility 2.1.0.0" + eol); luma = True
            if prof == "LUMINA": l = b"-Luma Utility" + eol
        res.append(l)
    assert luma and ren == 2, (prof, luma, ren)
    shutil.copy2(f, f + ".bak-lumina-20261220b"); open(f, "wb").write(b"\n".join(res)); print("modlist", prof, "ok")
# 5 remove the replaced Open Shaders folder (rebuildable from the 2.27.0 archive in Downloads)
shutil.rmtree(os.path.join(M, "Open Shaders 2.27.0")); print("removed Open Shaders 2.27.0 folder")
# 6 snow cover key check vs 2.28
sm = os.path.join(M, "Authoria - Open Shaders - LUMINA settings", "Shaders", "SnowCover")
for f in sorted(os.listdir(sm)):
    o = os.path.join(M, "Open Shaders 2.28.0", "Shaders", "SnowCover", f)
    a = set(json.load(open(os.path.join(sm, f)))); b = set(json.load(open(o))) if os.path.exists(o) else None
    print("snow", f, "same keys" if a == b else ("DIFF", sorted(a ^ b) if b is not None else "not shipped"))
print("DONE")
