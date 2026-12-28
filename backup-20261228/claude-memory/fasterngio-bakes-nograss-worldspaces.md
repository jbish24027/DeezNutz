---
name: fasterngio-bakes-nograss-worldspaces
description: "2026-10-25 floating grass in Whiterun city = FasterNGIO baked worldspaces flagged NoGrass (WRLD Flags) and ignored GrassControl.ini only/skip lists; 16,310 cache files of 21 such worldspaces moved to _backups; repeat after every bake"
metadata:
  node_type: memory
  type: project
  originSessionId: 95d2678a-0c7c-4cb2-8050-6b4c84e4c7d6
  modified: 2026-10-25T09:22:40.183Z
---

User report 10-25: floating grass in Whiterun, heading left out of the Bannered Mare (WhiterunWorld cell 6,-2).
Cause (verified): WhiterunWorld's WRLD Flags include NoGrass (vanilla); the July caches had 0 WhiterunWorld files, the 10-24
FasterNGIO bake wrote 50. FasterNGIO ignores the NoGrass flag AND GrassControl.ini's Only-/Skip-pregenerate lists (it baked
DLC2ApocryphaWorld, which is on the skip list). City ground is meshes over hidden LAND, so the blades float.
Fix 10-25 (user: all 21): moved every cache file of the 21 NoGrass worldspaces that had files — WhiterunWorld, WindhelmWorld,
RiftenWorld, DLC2ApocryphaWorld, 3DNPCGabaniasWorld, Glenmoril zGH* (6), Vigilant zCO/zCH* (4), Unslaad zzzCrb* (6),
zDcdDwemereth — out of `mods/Authoria - Grass Cache - Smooth 2026-10-24/grass` (16,310 files; 401,840 left) into
`_backups/2026-10-25 - Grass cache no-grass worldspaces removed/` (list in moved-files.txt). Not yet confirmed in game.
**How to apply:** after EVERY FasterNGIO bake, untick these in its worldspace picker or move them out again (query WRLD
`Flags has NoGrass` for the current list). Regex trap: cache names are like `WhiterunWorldx0004y-001` — use `x-?\d+y-?\d+`,
not `\d{4}` (negative coords have 3 digits). Related: [[fasterngio-offline-grass-cache]], [[nograss-ltex-given-grass-20261024]]
(its rebake is still owed — do this cleanup after it).

**Rebake 2026-10-25 (Rebuild ticked, run from MO2):** FasterNGIO rewrote all 401,840 existing files IN PLACE inside
`Authoria - Grass Cache - Smooth 2026-10-24` (MO2 VFS writes to the existing file) and wrote only the NEW files (exactly the
16,310 no-grass-world files) to `overwrite/Grass`. Cleanup = move `overwrite/Grass` to `_backups/2026-10-25 - Grass cache
no-grass worldspaces removed (rebake)/`. Done. Same 21 worlds.
