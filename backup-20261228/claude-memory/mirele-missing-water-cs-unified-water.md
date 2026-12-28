---
name: mirele-missing-water-cs-unified-water
description: "Cell-shaped holes in drawn water = CS Unified Water. MECHANISM FOUND 2026-08-31: its WaterMesh.nif cull box is 4096x4096x0 - zero height. Seen at Ilinalta 08-22 and Solitude docks 08-31. Fix = Disable at Boot"
metadata: 
  node_type: memory
  type: project
  originSessionId: 6ee3b2d8-54bc-47e2-981c-5bda94dbf0ea
  modified: 2026-08-31T09:38:54.546Z
---

**Signature: a cell-shaped rectangle of water SURFACE not drawn.** Straight edges on cell
boundaries, a hard corner, neighbouring cells fine. The water BODY is untouched — fish swim,
kelp stands upright, you still fall in, critter landing markers still sit at the surface
height. Only the drawn surface is gone.

**Cause: Community Shaders Unified Water (beta feature 0-2-0).** Not data. Do not re-audit
records — cell water height/type, landscape heights, placed objects, distant-water tiles,
DynDOLOD occlusion and the game inis were all checked at both sites and are correct AND
identical to neighbouring cells that render.

**MECHANISM (measured 2026-08-31 from the shipped asset, no longer a guess).**
`mods\[NoDelete] Community Shaders AIO\meshes\water\WaterMesh.nif`, 783 bytes:

- 4 verts `(-2048,-2048,0) (2048,-2048,0) (2048,2048,0) (-2048,2048,0)`, 2 tris —
  one flat 4096x4096 quad = exactly one cell.
- `BSMultiBoundAABB  Center (0,0,0)  HalfExtents (2048, 2048, 0.0)` — **Z half-extent is
  ZERO**. The cull volume is a flat sheet, not a box.

It is culled via BSMultiBoundNode against that degenerate sheet. At some camera positions one
cell's sheet fails the frustum test while its neighbours pass, so that cell's quad is never
drawn. Cell-shaped hole, world-fixed, sharp corner. Explains every observation at both sites.

**Two confirmed sites.** Lake Ilinalta between the Guardian Stones and Mirele (2026-08-22,
`MIRELE-MISSING-WATER-20260822.md`). Solitude docks, Tamriel cell (-17,22) `0092DE`
`STISolitudeIcerunnerExterior02` (2026-08-31, `SOLITUDE-DOCKS-MISSING-WATER-20260831.md`).
Renderer is CS, not ENB — `-ENB Binary Files` and `-[NoDelete] Soul Core ENB` are disabled in
the CS profiles, only the ENB *data* folder is on. Never chase ENB water settings here.

**Fix (applied twice):** `overwrite\SKSE\Plugins\CommunityShaders\SettingsUser.json` ->
`"Disable at Boot" -> "UnifiedWater": true`. Semantics are inverted and easy to misread:
**`false` = NOT disabled = feature ON.** Losing the feature costs only water SSS + PBR sun
specular; transparency is Effects 11 `[WATER] Muddiness`, unrelated
([[cs-water-transparency-muddiness]]).

**HARD TRAP — this fix has been silently reverted once already.** Applied 08-22, still true at
08-27 05:40:37, `false` again at 08-27 05:41:02. Cause:
`Authoria-Astralite-CS-Build-Export-v2-20260820.zip`, whose
`overwrite-seed/.../SettingsUser.json` was packed 08-20 — two days BEFORE the fix — and carries
`UnifiedWater: false`. Any CS-settings restore from that zip re-enables the feature. The zip
was NOT edited (it is the user's share to a friend). **Re-check this flag after any CS settings
restore or AIO update** ([[cs-aio-build-update-traps]], [[friend-cs-build-exports]]).

**Proving the feature is live without launching the game:** it rewrites
`overwrite\SKSE\Plugins\CommunityShaders\UnifiedWaterCache\*.wc` + `UWLoadOrder.hash` whenever
the load order changes. Cache mtime 08-28 14:06 proved it was running. The `.wc` format is a
32-byte `WTCH` header (gridW, gridH, minX, minY, maxX, maxY, recordCount) then 32-byte records
`<IfIiiiIf>` = (lodA, ~1.25e-4, waterTypeFormID, 0, cellX, cellY, flags, waterHeight); the
FormID's high byte is the load-order index. Parser: `_tools\mirele-water\` (see
[[save-file-forensics-for-visual-bugs]] for pairing the screenshot to the save).

**Untested alternative that KEEPS the feature:** `_staging\Authoria - Unified Water Cull Fix\`
— same mesh, one byte changed, HalfExtents.Z `0.0 -> 2048.0` (offset `0x0303`). A bigger cull
box can only over-draw, never wrongly cull. Built and documented, deliberately NOT installed.

If a hole survives with Unified Water off, the next candidates from the Ilinalta hunt are
Terrain Blending off, then Splashes of Skyrim off.

Also open at Mirele, both real but unrelated to the water: Northern Roads floods the south
shore of Mirele's island (~20 ground points under the water line, no NR x Mirele patch exists,
fix = small landscape merge patch); Nature of the Wild Lands moves 4 of Mirele's trees
1,200-1,800 units (cosmetic); two copies of Smooth Terrain both enabled, only the
higher-priority one is live.

Related: [[screenspace-gi-exterior-colour-cast]] — this setup has form for shader features
causing what look like data faults. [[never-launch-mo2-or-game]] — I cannot test, so every
write-up ends with the A/B the user runs.
