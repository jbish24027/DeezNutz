---
name: eek-wallshelf-decal-zfight
description: "EEK wall shelf underside flicker traced to the Optimized Fixed Meshes merge destroying an alpha decal shape; fixed and confirmed in game 2026-08-15"
metadata: 
  node_type: memory
  type: project
  originSessionId: 019a23c0-1410-4959-9da5-4be142f18f2d
  modified: 2026-08-15T15:13:52.530Z
---

Reported 2026-08-15: `EEK_WR_WallShelf_01` flickered on the bracket undersides in a Whiterun interior.

Cause. `EEKs Whiterun Interiors - Optimized Fixed Meshes` merges shapes across 185 meshes to cut draw calls. On this one mesh the merge was destructive. EEK's original has a third shape `RTWallShelf01:27` that is a decal overlay: NiAlphaProperty (test GREATER, threshold 63), SLSF1_Decal + SLSF1_Dynamic_Decal, and SLSF2_ZBuffer_Write cleared. The optimizer merged it into the opaque shape `:1`, dropping all of that, and re-baked `:1`'s node translation to (0,0,0) while `:12` kept (1020.1, 5188.6, -249.45). Sixteen triangles now sit exactly coplanar with the bracket L-notch faces, render opaque, write depth, and compute depth through a different transform. That is the z-fight.

Fix. Ship EEK's own original .nif as an override. No byte edits needed. Installed 2026-08-15 as mod `EEK Wall Shelf 01 - Decal Zfight Fix`, modlist line 33, directly above `Authoria - PG Output`. Backup at `profiles\DEEZ CS NUTZ\modlist.txt.bak-20260815-shelffix`. User confirmed the flicker is gone.

OPEN FOLLOW-UP: this mesh has no ParallaxGen Complex Material while the fix outranks PG Output. On the next ParallaxGen run PG reads the fix mod's mesh as input, so PG Output will then hold the corrected 3-shape mesh WITH Complex Material — drop the fix mod BELOW `Authoria - PG Output` after that run to get both.

Not checked: `Lolicept\DinnerSet01.nif` in the same optimizer mod also lost a decal-flagged shape, but kept consistent transforms so it probably does not fight. My vertex parse on it returned garbage (vertex-format heuristic `vsize >= 32 → full precision` is wrong for that mesh), so it is unconfirmed.

Diagnostic worth reusing: when a surface flickers, compare per-shape node transforms and decal/alpha/ZBuffer_Write flags between the source mesh and any optimizer's output. Exactly coincident geometry does NOT z-fight while both shapes share a transform (bit-identical depth, LEQUAL passes); it starts fighting the moment one shape's transform is re-baked. See [[stale-duplicate-output-mod-trap]] and [[tool-output-awareness]] — `Authoria - PG Output` (ParallaxGen) wins this file, so any source fix needs a PG re-run or a higher-priority placement.
