---
name: dyndolod-cs-grass-assets-break-grass-look
description: "HARD-WON 2026-10-15: the 09-26 DynDOLOD 'Create assets for CS Optimized Grass' run rewrote 142/145 full grass meshes into the DynDOLOD output (win over Witchy/DrJacopo) - each points at a 4096 atlas tile instead of its own complex-grass texture -> quarter-res, flat-shaded, 'sideways' grass plus Mesh LOD stand-in planes; PARKED 10-15 (two folders) + Mesh/Mid/Far LOD off; never re-enable without a DynDOLOD rerun without that option"
metadata:
  type: project
---

**Symptom (user, 10-15, new cache with Witchy grass everywhere):** "grass meshes look sooo wrong, like not 3D anymore",
"some of it SIDEWAYS", "a quarter of the graphic quality". The user doubted CS; they were right that it was not the shader.

**Cause:** `Authoria - Dyndolod Output\meshes\landscape\grass\*.nif` (145 files, 09-26) - DynDOLOD's "updated full grass NIFs" for
CS Grass Optimizations: 142 of them replace the diffuse (Witchy's complex-grass sheets like ComplexGrassHybridDrJ_skinny.dds /
TundraSedum_DrJ.dds, 2048x4096) with `textures\dyndolod\lod\dyndolod_grassoptimizations_<model>_<id>.dds` (one tile of a 4096
atlas) and rewrite ~90 % of the bytes (UV/geometry). Plus `meshes\LOD\Grass\*_lod1.nif` 'PassThru' stand-ins that Mesh LOD
swaps in below 8 px. The old cache hid it: its summer tundra grasses were Seasonal Landscapes models, three of six never
rewritten. Every Witchy model was.

**Ruled out with numbers:** the FasterNGIO cache (blade bases orthonormal and tilt-distributed exactly like the engine's own
bakes; heights within the half-float step), the Seasons swaps, CS Grass Lighting.

**Fix 10-15:** both folders moved to `_backups6-10-15 - DynDOLOD CS grass assets parked\`; CS Grass Optimizations
EnableMeshLOD/MidLOD/FarLOD -> false in overwrite SettingsUser.json; CRDW cache rebuild forced. Object LOD / occlusion untouched;
the 290 atlases (5 GB) stay unreferenced. Clean version = DynDOLOD rerun WITHOUT "Create assets for CS Optimized Grass".

**How to apply:** after ANY DynDOLOD rerun, check `meshes\landscape\grass` in the output; if it exists, the option was on - park
it or rerun. The [[grass-lod-generation-project-20260926]] route is RETIRED by this; far-grass cost must be bought elsewhere.
Related: [[cs-grass-optimizations-limits]], [[fasterngio-offline-grass-cache]].
