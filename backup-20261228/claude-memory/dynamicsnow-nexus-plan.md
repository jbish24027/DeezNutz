---
name: dynamicsnow-nexus-plan
description: "DynamicShader-DynamicSnow (Nexus 189713) trial LIVE in DEEZ CS NUTZ + PBR since 08-28; 09-06 PROVEN it carves dirt: class is per QUARTER CELL = highest of snow/sand/mud found in ANY paint layer, mud 0.65 / snow 1.0 depth; 2-byte patch (sand+mud -> other) APPLIED 09-06 via _tools/dynamicsnow/patch_classes.py, test pending; rollback = flip 3 modlist lines"
metadata: 
  node_type: memory
  type: project
  originSessionId: a4fcbd39-df28-4d28-bc41-a0f80540dea8
  modified: 2026-08-27T12:31:16.250Z
---

**INSTALLED 2026-08-27 (trial pending — user has not run the keep/rollback session yet).** Plan doc +
full seasonal audit: `C:\1. AUTHORIA\DYNAMICSNOW-INSTALL-PLAN.md`. Install shape: 3 mod folders
(`DynamicShader Core`, `DynamicShader-DynamicSnow`, `Authoria - Smooth Terrain - Snow Trial Profile` =
our tuned SmoothTerrain.ini with ONLY iSubdivisions 2→3 + iSmoothedQuads 3→6; the author's "My Ini"
differs from ours in exactly those 2 lines — verified — and was NOT installed) wired above
`[NoDelete] Smooth Terrain`; backups `modlist.txt.bak-snow-20260827` ×5 profiles; no plugins.
**Rollback = disable/delete the 3 folders (restore .bak).**

**SEASONAL AUDIT RESULT (the reason install was approved):** the live seasonal swap set is ONLY the
x/y/z master configs in `Authoria - Seasons Patches` (po3 ini ignores autogen WIN swaps; `Auhoria -
Seasons Empty INIs` blanks every upstream seasonal ini incl. ALL Unfrozen_*.ini — z configs ARE the
Unfrozen layer, winning by ini load order). Every swap target's winning TXST diffuse was classified
against the DLL's keyword matcher (lowercased FULL path, runtime post-swap LTEX, base+6 layers/quad):
winter targets all carve (Vanaheimr keeps vanilla-style TXST paths — the mod author's Vanaheimr warning
does NOT apply here); Unfrozen summer/autumn greens NEVER carve (zero false positives); Northern Roads
winter roads deliberately don't carve (no snow keyword — packed-road look, consistent); autumn frozen
marsh = MUD class prints, beaches = SAND class, both plausible. Weather chain irrelevant (DLL weather
API unused; refill is a fixed 1-day constant regardless of snowfall).

**NEW risk found in audit → trial protocol §5 items 5-6:** season flips apply on load doors, but the
DLL resets its 7×7-cell mesh cache only on SAVE load and re-caches only after >512 units of movement —
every door transition (and thus every season flip) leaves stale BSTriShape/rendererData pointers being
re-read per frame until re-cache (the author's own "wrote data to the wrong object" crash class). Trial
must include door loops + a forced season flip.
Five-agent source review (arch/hooks/risk/PR-compare/distribution) proved, from the actual code:

- The mod is an AI-generated port of the UNRELEASED Community Shaders snow-deformation PR #2659
  (josefplyr1, Part 1 of 4, changes-requested, frozen since 08-13). Nexus comments are moderator-locked
  over the attribution dispute; zero updates since 08-26 release.
- Ships 2 DLLs + a replacement SmoothTerrain.ini. **DynamicShader.dll ("Core") is CLOSED SOURCE (repo
  link 404) and owns the swapchain Present hook** that drives everything - unauditable next to our
  FidelityFX/Streamline FG proxy. Day-one reports are uniformly ~20 FPS loss + stutter incl. a 5090 with
  FG ("unusable"); author admits it and is "still pretty new to this".
- Page text is FALSE both ways: it DOES visibly deform (CPU-edits live landscape vertex buffers riding
  Smooth Terrain's subdivided meshes), while the ported CS "data layer" GPU map is computed every frame
  and read by NOTHING. Shipped debug build: forced GPU sync stall every ~10 s (debug BMP export to the
  author's hardcoded D:\ path), per-stamp log spam, global F9/F10 GetAsyncKeyState keys.
- Crash classes in code: game-data walks on the render thread each frame; use-after-free window vs
  Smooth Terrain quad rebuilds (SEH-swallowed AVs as the "fix"); unguarded reset race on save load.
- **Save-safe though**: no ESP, no MCM, no co-save, footprints wiped on every load. Rollback = disable
  mod folders. Zero plugin slots, zero Wheeler rawID impact.
- Snow detection = LTEX diffuse FILENAME substrings only (snow01/snow02/snowpath/grasssnow/snowrocks/
  snowstone/snowslope). CS Snow Cover painted snow NEVER carves. Our Vanaheimr landscape AIO serves snow
  at VANILLA paths so wilderness snow should detect; Northern Roads custom surfaces likely not.
- Pre-flight done: CS AIO 08-24 build has NO snow-deformation feature (no double-deform risk today);
  our controlmap has Quickload on F2 so the mod's F9 debug key is harmless; Smooth Terrain 0.4.0 is
  CURRENT (meta.ini says 0.4.0; the DLL version resource lies "0.1.0" like Outfit Wheeler's).
- Plan shape: never install the mod's SmoothTerrain.ini; instead a one-toggle
  "Authoria - Smooth Terrain - Snow Trial Profile" mod (iSubdivisions 3, iSmoothedQuads 6 over our tuned
  2/3). Time-boxed trial with keep/rollback gate; test archery (raw projectile vtable patch under
  APC/Accuracy/Ricochet) and save-load loops specifically.
- **STANDING RULE: if a future CS AIO build adds Snow Deformation, uninstall this mod first.**

**ADDENDUM (same day): the "more official CS build" exists IN HAND** —
`C:\Users\User\Downloads\Community Shaders - Snow Deformation (Alpha Test 1)(2).rar` (70.5 MB, 443 files)
is a FULL CS build from the feature author with the COMPLETE deformation stack (3D snow shells, shading,
shadows, berm/exclusion fields — all 4 parts, unlike the data-only public PR Part 1). It has Effects 11
but NO Snow Cover / Procedural Grass / PostProcessing (Bottled-Shaders-only). Installing it = replacing
the AIO renderer = full cs-aio-build-update-traps migration, own session. Comparison + details in plan
doc section 7. User has not chosen between Nexus bolt-on trial and Alpha migration yet.

**Why:** the next session must not re-research this or trust the mod page's self-description.
**How to apply:** execute or revisit via the plan doc; downloads are manager-only and need a working
Nexus MCP login. Related: [[smooth-terrain-nexus-current]], [[cs-snow-cover-melt]],
[[cs-aio-build-update-traps]], [[never-launch-mo2-or-game]].

**2026-09-06 - USER REPORT "snow deformation is happening on dirt" - CONFIRMED, mechanism proven by
disassembly (capstone, no source: repo 404, the 08-27 review scratchpad is empty).** Full write-up:
`C:/1. AUTHORIA/DYNAMICSNOW-DIRT-CARVING-20260906.md`. Trial is LIVE (enabled 08-28) in `DEEZ CS NUTZ`
and `DEEZ CS NUTZ - PBR` (3 folders each: Snow Trial Profile, DynamicSnow, DynamicShader Core), off elsewhere.
- Class is per landscape QUAD (quarter cell, 2048 units) = MAX of classifier(base) and classifier(6 layers);
  0 other < 1 snow < 2 sand < 3 mud. One river-mud strip rates the whole quarter cell mud.
- UpdateLandscape skips class-0 quads (0x33c0c) and sinks EVERY vertex of any other quad: factor
  snow 1.0 / sand 0.4 / mud 0.65 x 18 units. So dirt/rock/forest floor carve wherever their quarter cell
  also holds mud/marsh/snow. Log proof: `v449-dbg` quads rated 3 with def=Rocks01 layer0=PineForest02 etc.
- `player-cell quads=[..]` has TWO senders: v206 (S/A/M/- classes) and v140 (Q/m/l/- mesh res). Do not
  read `[--ll]` as classes.
- Fix routes: (A) flip the 3 modlist lines to `-` in both CS profiles - NEVER restore
  modlist.txt.bak-snow-20260827 (stale). (B) `_tools/dynamicsnow/patch_classes.py --apply`: file offsets
  0x27557 02->00, 0x27562 03->00 (classifier `mov ebx,2/3` -> 0) so only snow-textured quads carve;
  dirt inside a snow-rated quarter cell still carves. Original sha256 5b70248b...b7b56a. APPLIED 09-06 10:13 at the user's request; patched sha256 4f490a6a...63c0bd5f; backup DynamicSnow.dll.bak-pre-classpatch-20260906 beside the DLL. Re-run `--check` after ANY update of the mod (a new DLL = original bytes gone = patch silently lost). In-game test pending.
- Nexus 09-06: files 796201/796202 still current, no newer build; housecarl_nexus_mod says "not found"
  (page hidden?) while check_updates still resolves the files.

**RETIRED 2026-09-24:** the trial trio (DynamicSnow, Core, Snow Trial Profile) was flipped OFF in PBR and DEEZ CS NUTZ and replaced by Dynamic Terrain Deformation SKSE - see [[dtd-replaces-dynamicsnow-20260924]]. Folders kept; the class patch and `--check` are moot while it is off.
