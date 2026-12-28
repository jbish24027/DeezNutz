import os, shutil, subprocess, json, glob
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer.exe" not in out and "skyrimse.exe" not in out, "MO2 or the game is running"
assert "selected_profile=@ByteArray(LUMINA)" in open(r"C:\1. AUTHORIA\ModOrganizer.ini", encoding="utf-8", errors="replace").read()
P = r"C:\1. AUTHORIA\profiles\LUMINA"; A = r"C:\1. AUTHORIA\profiles\DEEZ CS NUTZ - AZURITE E11 TEST"
OUT = [b"PGPatcher.esp", b"PG_1.esp", b"PG_2.esp"]
def rd(d, f): return open(os.path.join(d, f), "rb").read().split(b"\n")
def nm(l): return l.rstrip(b"\r").lstrip(b"*")
for f, pre in (("plugins.txt", b"*"), ("loadorder.txt", b"")):
    ls = rd(P, f); a = [nm(l) for l in rd(A, f)]; eol = ls[5][len(ls[5].rstrip(b"\r")):]
    shutil.copy2(os.path.join(P, f), os.path.join(P, f + ".bak-pgrestore-20261220"))
    for o in OUT:
        if any(nm(l) == o for l in ls): print(f, o, "already present"); continue
        prev = a[a.index(o) - 1]; k = [i for i, l in enumerate(ls) if nm(l) == prev]; assert len(k) == 1, (o, prev)
        ls.insert(k[0] + 1, pre + o + eol); print(f, o.decode(), "after", prev.decode(), "-> line", k[0] + 2)
    open(os.path.join(P, f), "wb").write(b"\n".join(ls))
    new = {b"azurite iii cs.esp", b"helios_azurite iii.esp", b"dws_image space.esp"}
    b = [l.rstrip(b"\r") for l in ls if l.strip() and nm(l).lower() not in new]; sb = set(b)
    aa = [l.rstrip(b"\r") for l in rd(A, f) if l.strip()]
    print("  order matches AZURITE:", [x for x in aa if x in sb] == b, "| missing vs AZURITE:", len(set(aa) - sb))
g = {l.split(b"|")[0] for l in rd(P, "plugingroups.txt")}; print("groups present:", [o in g for o in OUT])
f = os.path.join(P, "modlist.txt"); ls = rd(P, "modlist.txt"); shutil.copy2(f, f + ".bak-pgrestore-20261220")
ls = [(b"+" + l[1:]) if l.rstrip(b"\r") == b"-Authoria - PG Output - LUMINA" else l for l in ls]; open(f, "wb").write(b"\n".join(ls)); print("output mod ticked")
# lantern check
M = r"C:\1. AUTHORIA\mods"; src = os.path.join(M, "Diverse Dark Elf Lanterns - PBR")
js = glob.glob(src + r"\**\*.json", recursive=True); print("lantern jsons", len(js))
names = set()
for j in js:
    try:
        for e in json.load(open(j, encoding="utf-8-sig")): names.add((e.get("texture") or e.get("match_diffuse") or "").lower())
    except Exception as ex: print("json?", j, ex)
names.discard(""); print(sorted(names)[:6])
diff = open(os.path.join(M, "Authoria - PG Output - LUMINA", "ParallaxGen_Diff.json"), encoding="utf-8").read().lower()
old = open(os.path.join(M, "Authoria - PG Output - PBR", "ParallaxGen_Diff.json"), encoding="utf-8").read().lower()
print("output meshes: LUMINA", diff.count(".nif"), "PBR", old.count(".nif"))
hit = 0
for root, d, fs in os.walk(os.path.join(M, "Authoria - PG Output - LUMINA", "meshes")):
    for x in fs:
        p = os.path.join(root, x)
        if os.path.getmtime(p) > 1e9 and ("lantern" in x.lower() or "lantern" in root.lower()):
            data = open(p, "rb").read().lower()
            if any(n.split("\\")[-1].encode() in data and b"textures\\pbr" in data for n in names): hit += 1
print("lantern meshes in output using the new PBR textures:", hit)
