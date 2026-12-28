# Swap the shader runtime state that lives in overwrite (it is shared by every profile).
#   python cs_lane_swap.py to-bottled       before playing AZURITE / Picta / any Bottled Shaders profile
#   python cs_lane_swap.py to-openshaders   before playing LUMINA
# Moves overwrite\SKSE\Plugins\CommunityShaders and overwrite\ShaderCache into _lane-state\<lane>. MO2 + game closed.
import os, shutil, subprocess, sys
R = r"C:\1. AUTHORIA"; OW = R + r"\overwrite"; LS = R + r"\_lane-state"
PAIRS = ((os.path.join(OW, r"SKSE\Plugins\CommunityShaders"), "CommunityShaders"), (os.path.join(OW, "ShaderCache"), "ShaderCache"))
LANES = {"bottled": "bottled-20261220", "openshaders": "openshaders"}
want = sys.argv[1].replace("to-", "")
assert want in LANES
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
assert "modorganizer.exe" not in out and "skyrimse.exe" not in out, "MO2 or the game is running"
marker = os.path.join(LS, "CURRENT.txt")
cur = open(marker).read().strip() if os.path.exists(marker) else "openshaders"
if cur == want: print("already on", want); sys.exit(0)
for src, nm in PAIRS:                       # park the live state under the lane it belongs to
    dst = os.path.join(LS, LANES[cur], nm)
    if os.path.exists(src):
        assert not os.path.exists(dst), "refusing to overwrite parked state " + dst
        os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.move(src, dst); print("parked", nm, "->", dst)
for src, nm in PAIRS:                       # bring the wanted lane's state back
    back = os.path.join(LS, LANES[want], nm)
    if os.path.exists(back): shutil.move(back, src); print("restored", nm)
open(marker, "w").write(want)
print("lane now:", want)
