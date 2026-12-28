---
name: save-file-forensics-for-visual-bugs
description: A screenshot plus the .ess save pins the exact camera; use it to tell a camera-fixed rendering fault from a world-fixed data fault
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 6ee3b2d8-54bc-47e2-981c-5bda94dbf0ea
  modified: 2026-08-22T17:24:20.105Z
---

For any "something looks wrong at location X" report, the save file is evidence, not just a
game state. `profiles\<profile>\saves\` holds them; the newest one is usually seconds from the
screenshot, and its embedded thumbnail confirms it is the same frame.

Parser: `_tools\mirele-water\savepos.py` + `changeforms.py`. Two traps cost real time:
- The offsets in the save's file-location table are absolute offsets into the UNCOMPRESSED
  file layout. Subtract header + thumbnail bytes or every table lands in garbage.
- Player position is global-data type **1**, not type 3. Camera heading is `rotZ` in the
  ChangeForm for form 0x14.

**HARD TRAP: the save's rotZ is the CHARACTER's heading, not the camera's.** True Directional
Movement (installed here) decouples them, and SmoothCam offsets the camera as well. I used
rotZ as the camera heading, ran a slope test on the offending edge, concluded "too flat to be
a cell boundary, therefore camera-locked", and wrote that up as the answer. It was wrong. At
the real camera heading the cell boundary projects at exactly the measured slope. A nearly
flat screen edge just means the boundary is nearly perpendicular to the view — which is what a
north-south cell boundary looks like when you face west.

**Do this instead:** project the candidate cell boundaries onto the screenshot and see which
one lands on the edge. That needs no precise heading and it is checkable by eye. Only use a
slope test if the camera heading is independently known.

Second lesson: **objects placed at a known height are free survey markers.** Water lilies sit
at exactly the water surface. Lilies standing on dry ground with stems exposed prove the
water surface is not drawn, and the height gap measures how deep it should have been. The
game's own runtime critter-landing markers do the same job and prove the water body still
exists at runtime.

See [[mirele-missing-water-cs-unified-water]] and [[never-launch-mo2-or-game]] — I cannot test
in game, so the write-up must end with the A/B the user runs.

## 2026-09-05 - tool: read GlobalVariable values out of a save
`_tools\save-forensics\save_globals.py <save.ess> "<Plugin.esp>" 0x853 ...` decompresses the LZ4 body, resolves the
plugin's index from the save's OWN full/light arrays, and reads the Global Variables table (globalData type 3). Trap fixed
on the way: file-location-table offsets count from the start of a virtual uncompressed file, so subtract the header +
screenshot length (the script probes base / base+8 / 0 and picks the one whose formID-array count is sane). Used to prove
Dirty_WashingAutomaticClothes == 1 in Enora's and Luna's saves alike (MCM settings are per-save; this beats guessing what a
new character inherited). See [[dirt-and-blood-bath-strips-player]].
