---
name: update-sweep-20260827
description: "2026-08-27 live update sweep of ~80 post-hotfix user-managed mods: 3 updates staged (Canidae 2.24, Wheeler 2.8 ESL-flip, Embers 3.2.7) blocked ONLY on a stale Nexus MCP download session; holds ledger; Wheeler 2.8 ESLifies the ESP = author's own chest fix + frees a full slot but kills all rawIDs"
metadata: 
  node_type: memory
  type: project
  originSessionId: a4fcbd39-df28-4d28-bc41-a0f80540dea8
  modified: 2026-08-27T11:12:12.546Z
---

Sweep method that worked: MO2's update cache is 902-row NOISE for this Wabbajack list (list-managed mods
update via hotfixes, never piecemeal). The real set = mod folders CREATED after the 07-27 hotfix rebuild
(meta.ini modid/fileid harvest) -> one housecarl_nexus_check_updates batch (~80 mods). 9 file-level
current, rest version-current; only 4 true deltas + holds.

**THE USER'S ARCHIVES LIVE IN `C:\Users\User\Downloads`** (browser downloads, NOT MO2's downloads
folder) - ALWAYS scan there (no name filter!) before claiming an archive is missing or reaching for the
Nexus MCP downloader. The 08-24..08-27 batch there also held ~12 NEW mods to add (Publican's Perch,
Samples of Stools, Witcher/Kopis/Vibrant weapon set, Aspens Ablaze Anim + DW patches, DiegeticTravel,
Furnitures Height Fix) plus the FULL OFFICIAL CS Snow-Deformation Alpha Test build - see
[[dynamicsnow-nexus-plan]].

1. **Canidae 2.23 -> 2.24 - DONE 2026-08-27.** Only delta: pelt ESP 6->2 records (upstream DELETED its
   WolfRedPelt MISC + DeathItemWolfRed LVLI + EncWolfRed/EncWolfIce NPC overrides - that WAS the compat
   fix) + redwolfpelt.nif removed. Our patch adapted via houseCARL: dropped the dead WolfRedPelt
   override, EncWolfRed DeathItem repointed to vanilla DeathItemWolf; Canidae master auto-pruned so the
   patch now masters only Skyrim+Update (future-proof). check_errors clean; red wolves drop vanilla
   wolf pelts (upstream design). Backup `_backups\2026-08-27 - Canidae 2.23 pre-2.24`.
   Save note: WolfRedPelt items in saves resolve away silently (upstream's deletion, not ours).
1b. **BackPocket 0.1.0 -> 0.2.0 - DONE 2026-08-27** (new inventory-button/controller/menu-guard build;
   INI had no custom values; backup `_backups\2026-08-27 - BackPocket 0.1.0 pre-0.2.0`).
2. **Outfit Wheeler 2.7 -> 2.8** (fileid 791795): **the ESP is now ESL-flagged** - the author's own fix
   for the chest bug we byte-patched (DLL always expected ESL-range 0x800), and it FREES A FULL SLOT
   (253->252 on the 254 cap). File notes say "empty Cloud Storage first" - already satisfied (chest
   proven empty in all 45 saves). Costs: every stored outfit rawID dies (wheeler-rawids trap) ->
   reindex `_tools\outfit-wheeler\add_keepers.py --calibrate` before launch; our chest byte-fix and the
   Angarvunde dirty CELL should be re-checked in the new ESP; verify the new local chest FormID matches
   the DLL (0x800/0x801). JSON snapshotted: `_backups\2026-08-27 - Wheeler json pre-2.8`.
3. **Embers XD 3.2.6 -> 3.2.7** (+ NEW optional "Light Placer Add-On v1.0.0"): fixes Rest By Campfire
   under CS (we run Campfire/Frostfall) + candle glow (already covered by our separate Candle Glow Fix
   mod, now archived upstream). **3.2.7 REMOVED the bundled LP configs our build uses** (08-14 FOMOD
   choice: LP lighting, Embers fires only, 100%) -> must install the LP Add-On optional or fires lose
   lights. Redo FOMOD with the exact choices in [[embers-xd-326-cs-migration]]; re-apply the torch-atlas
   copy fix; expect the LP ESL to move/change -> batch its plugin change into the SAME Wheeler reindex
   window; PG Output still carries stale 3.2.6 mesh copies until the user reruns ParallaxGen.

**HOLDS (decided, with reasons):**
- Silent Horizons 2 core 1.10 -> 1.15: HARD NO, permanent - [[sh2-115-grafting-breaks-effects11]].
- Animated Ships Bobbing 1.0.0 -> 1.1.2: no benefit (Vortex packaging + patches for Detailed Landscapes
  Ships Replacer / Realistic Nord Ships, neither installed). Skip until that changes.
- Minotaur's Fury (Flint) 1.0 -> 1.2 + Underwear Fix: USER CALL - no changelog, sits under the TNG patch
  + Reqtificated layering.
- Wounds Legs Addon 2.0 -> 3.0: USER CALL - 2.0 was chosen during the bespoke [[wounds-rejoined-build]].
- HAYF, Soul Core, Smooth Terrain, OAR, RaySense, Ricochet, Accuracy, APC, Light Placer, Vel'dun, ORF,
  Rite of Arcana etc.: all CURRENT (multi-main pages resolved by files-list, not version compare).

**Why:** re-running this sweep from scratch costs an hour; the staged steps carry trap knowledge
(ESL flip, LP removal) that a naive update would miss.
**How to apply:** after the user refreshes the Nexus login, execute 1-3 with folder backups, archive
diffs per [[fomod-install-diff-check]], MO2 closed, then the single rawID reindex + snapshot. Related:
[[outfit-wheeler-keep-items]], [[wheeler-rawids-die-on-esl-change]], [[plugin-census-wrong-while-mo2-open]].
