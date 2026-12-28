---
name: pbr-everything-skyking-batch-20261024
description: "2026-10-24 'PBR everything': census CSV of non-PBR world-texture mods in PICTA, 4 official PBR versions installed (Tomato Riften PBR 4K, Snazzy Resources PBR, GDOS PBR 4.0, Rudy Silverware PBR), 45 mods converted with Skyking Toolkit 2.3 into '<mod> - PBR (Skyking)' folders directly above their originals (4 PBR profiles), AutoBlend.esp had to be ESM-flagged to load before PGPatcher.esp; in-game look check + PGPatcher run owed"
metadata:
  node_type: memory
  type: project
  originSessionId: 5f81a93c-0b06-444c-ae6e-41636a438318
  modified: 2026-10-24T10:12:25.083Z
---

As-built record: `D:\1. MOD STUFF\authoria-repo\notes\installs-and-updates\PLAN-20261023-TOMATO-PBR-LORWYN-SKYTIMBER.md`
section "PBR EVERYTHING". Census: `notes\visuals-and-performance\PBR-CONVERSION-CENSUS-20261024.csv`.
Tool: `_tools\SkykingToolkit` (runtime folder appears only after the GUI is started once; CLI = run the
`tools\<x>\*.py` scripts with `runtime\python-embed\python.exe` from the toolkit root, NOT `-m`). Driver + placement
scripts: `_staging\skyking-pbr-20261024\run_batch.py` / `place_outputs.py` (resumable, filtered staging, DONE markers).

**Rules learned:**
- Skyking's CM->PBR preflight BLOCKS the whole mod on one diffuse with no normal map; stage a filtered source and skip
  that file (SKIPFILES) rather than dropping the mod. Nested `actors` folders (creationclub\...\actors) must be excluded too.
- Conversion speed on this machine: ~9 GB / 46 mods in ~40 min; the 4K farmhouse set (1.3 GB) ~8 min.
- Nexus MCP (`mcp__nexusmods__download_file`) downloads with the user's session for most files, but some newer files
  return "CDN URL alinamadi" -> ask the user to download those by hand.
- MO2 appends a newly discovered output plugin at the END of the order and prunes plugins of unticked output mods
  (PGPatcher.esp, DynDOLOD.esm/esp, PG_1/2, Occlusion.esp) from plugins/loadorder; after any tool run with outputs
  unticked, re-insert them at their slots (DynDOLOD.esm AFTER PGPatcher.esp) and re-tick the mods.
- `PGPatcher.esp` is ESM-flagged (0x201). A plugin that must load BEFORE it (AutoBlend.esp) must be ESM-flagged too,
  or the game loads it after every ESM regardless of plugins.txt.
- Foliage/grass, terrain LOD, actors, armour, clothes, Lux and Seasonal Landscapes were kept OUT of the conversion scope.

**Owed:** PGPatcher run (then grass regen, TreeLODGen, TexGen, DynDOLOD per the plan note), in-game look check per
converted set (too glossy -> untick that one "- PBR (Skyking)" mod, re-run PGPatcher), and the alternatives the user
may prefer later: Tomato's Whiterun Remake / Windhelm / Solitude Remastered PBR (different looks than Riton's).
Related: [[batch-install-20261023-tomato-wct-skytimber-towers]], [[pgpatcher-wipes-previous-output]],
[[nothing-below-flat-maps-and-outputs]], [[pgpatcher-set-mods-dialog]].

**2026-10-24 LESSON (cost a jumbled order):** never ESM-flag a plugin whose masters are ordinary ESPs. AutoBlend.esp (56 late ESP masters incl. Lux.esp and the Authoria - Seasons patches) was flagged so it could precede the ESM-flagged PGPatcher.esp; on the next MO2 start MO2 hoisted all 40 ESP masters into the master block. Fixed by restoring the flag and rebuilding the order from the 10-23 backup. With PGPatcher.esp ESM-flagged (DynDOLOD.esm masters it), AutoBlend.esp can only load AFTER it: check the STAT overlap after each PG run instead.

**2026-10-24 SECOND SCRAMBLE, ROOT CAUSE FOUND:** the four Green Den ESPs (light, NOT ESM-flagged) had been anchored after
`JKs The Drunken Huntsman.esp`, which is ESM-flagged (0x201) and sits INSIDE the master block (idx 181). Non-masters inside the
master block make MO2 reshuffle the whole tail of the master block (idx 182..207: Lux Via, Natural Waterfalls, Water for ENB,
Snazzy, Embers, DynDOLOD.esm...) the moment the plugin list changes at runtime (ticking/unticking an output mod). RULE: before
anchoring a plugin, read the anchor's header flag; a non-master plugin never goes after an ESM-flagged anchor in the master
block - put it at the start of the ESP block (after `Picta - Weathers of Aurbis.esm`) or a later ESP anchor. Green Den now sits
at idx 208 (first ESPs). Restored the 25 masters to exact 10-23 order with MO2 closed; verified; 0 missing masters.
PG run 2 (06:40) verified: PGPatcher.esp 398 TXST, PG_1 8657 overrides mastering AutoBlend.esp (725 shared STATs forwarded).
PG dup check: PG_1 redirects 436 AutoBlend alt-texture STATs to `_pgpatcher_dups\1\...` copies; 126/164 of those copies
carry PBR paths, but 10 are byte-identical to AutoBlend's unpatched mesh (incl. the common `mountaincliffslope.nif`) - in-game
look at cliff slopes owed; if they look non-PBR, that is a PGPatcher x AutoBlend alt-texture gap to report upstream.

**2026-10-25 USER CHOICE (HARD): BH Rustic Farmhouse = WALLS ONLY, roofs stay Riton.** BH Thatch01/02/03 + ThatchInterior01 hidden (.mohidden) in BH and BH - PBR (Skyking); 4 thatch entries removed from BH PBR json (backup in that mod's _backup-20261025). PGPatcher re-run owed. Never re-enable BH roofs.

**10-29:** user ran PGPatcher 10:14 (roofs = Riton confirmed in output, 0 PBR thatch meshes, 292 BH wall meshes). PG Output - PBR was unticked again and MO2 pruned PGPatcher.esp + PG_1.esp; RESTORED 10-29 with user OK using the recipe in `_tools\start-room-lighting-investigation.md` (no master reshuffle this time). Backups `*.bak-pgrestore-20261029` in PICTA. In-game farmhouse look owed.
