"""Byte-copy the 12 Astralite/Soul Core mist files into the baby-only mod 'Authoria - Picta x Astralite - Mist assets'."""
import hashlib, os, shutil, subprocess, sys

ROOT = r"C:\1. AUTHORIA\mods"
SRC = os.path.join(ROOT, "[NoDelete] Soul Core Plugin and Assets")
DST = os.path.join(ROOT, "Authoria - Picta x Astralite - Mist assets")
FILES = [
    r"meshes\effects\distant_mounts_lite.nif", r"meshes\effects\distant_mounts_heavy.nif", r"meshes\effects\distant_mounts_rain.nif",
    r"Textures\effects\Distant_Fogs_Lite.dds", r"Textures\effects\Distant_Fogs_Heavy.dds", r"Textures\effects\Distant_Fogs_Rain.dds",
    r"meshes\MistsVolumetric\SkyrimVolMistBalanced.nif", r"meshes\MistsVolumetric\SkyrimVolMistDense.nif",
    r"meshes\MistsVolumetric\SkyrimVolMistSubtle.nif", r"meshes\MistsVolumetric\SolstheimVolMistA.nif",
    r"meshes\MistsVolumetric\SolstheimVolMistB.nif", r"Textures\volmist\mist1.dds",
]


def md5(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()


out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
running = [n for n in ("modorganizer", "skyrimse", "skse64", "usvfs") if n in out]
if running:
    sys.exit(f"STOP: running {running}")
if os.path.exists(DST):
    sys.exit("STOP: target mod exists")
for rel in FILES:
    s, d = os.path.join(SRC, rel), os.path.join(DST, rel)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    shutil.copy2(s, d)
    assert md5(s) == md5(d), rel
    print("copied", rel, md5(d))
open(os.path.join(DST, "meta.ini"), "w", encoding="utf-8", newline="\r\n").write(
    "[General]\ngameName=SkyrimSE\nmodid=0\nversion=1.0\ncomments=Picta x Astralite baby: Soul Core distant mist rings + "
    "Astralite's Mists of Tamriel volumetric re-skin, byte copies from [NoDelete] Soul Core Plugin and Assets. Enabled only in "
    "DEEZ CS NUTZ - PICTA x ASTRALITE, above [NoDelete] Mists of Tamriel.\nnotes=\ncategory=\"-1,\"\n")
print("done", len(FILES), "files")
