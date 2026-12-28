"""Enable the 'Authoria - UBE Sons Reborn Paths' patch in ONE profile (modlist + plugins/loadorder/plugingroups in lockstep).
usage: python -X utf8 -I inst_ubepaths.py [--write]   (MO2 and the game must be closed)"""
import os, sys, shutil, subprocess

PROFILE = "DEEZ CS NUTZ - AZURITE E11 TEST"
PROF = os.path.join(r"C:\1. AUTHORIA\profiles", PROFILE)
MOD = "houseCARL - Authoria - UBE Sons Reborn Paths"
PLUGIN = "Authoria - UBE Sons Reborn Paths.esp"
GROUP = "Authoria - Outputs"
ANCHOR_PLUGIN = "Authoria - UBE records only Patch.esp"
ANCHOR_MOD = "Sons Of Skyrim SMP Reborn - UBE Output"
dry = "--write" not in sys.argv


def rd(fn):
    return open(os.path.join(PROF, fn), "rb").read().decode("utf-8")


def ins(text, anchor_line, new_line, after):
    nl = "\r\n" if "\r\n" in text[:2000] else "\n"
    lines = text.split("\n")
    idx = [i for i, l in enumerate(lines) if l.rstrip("\r") == anchor_line]
    assert len(idx) == 1, (anchor_line, idx)
    assert not any(l.rstrip("\r") == new_line for l in lines), "already present: " + new_line
    cr = "\r" if lines[idx[0]].endswith("\r") else ""
    lines.insert(idx[0] + (1 if after else 0), new_line + cr)
    return "\n".join(lines)


out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer" not in out and "skyrimse" not in out, "MO2 or the game is running"
new = {
    "modlist.txt": ins(rd("modlist.txt"), "+" + ANCHOR_MOD, "+" + MOD, False),
    "plugins.txt": ins(rd("plugins.txt"), "*" + ANCHOR_PLUGIN, "*" + PLUGIN, True),
    "loadorder.txt": ins(rd("loadorder.txt"), ANCHOR_PLUGIN, PLUGIN, True),
    "plugingroups.txt": ins(rd("plugingroups.txt"), ANCHOR_PLUGIN + "|" + GROUP, PLUGIN + "|" + GROUP, True),
}
for fn, t in new.items():
    print(fn, "lines:", len(rd(fn).split("\n")), "->", len(t.split("\n")))
if dry:
    sys.exit("dry run")
for fn, t in new.items():
    shutil.copyfile(os.path.join(PROF, fn), os.path.join(PROF, fn + ".bak-ubepaths-20261030"))
    open(os.path.join(PROF, fn), "wb").write(t.encode("utf-8"))
print("done")
