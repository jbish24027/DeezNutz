---
name: batch-add-update-20260903
description: "2026-09-03 batch: MFO 1.1.4 + Sonders 1.1 updated; hearth/Mists+Lux patch/Grassreach/Zodd steps/Yuki-ra preset/Padborn added to all 6 profiles; Grassreach is DORMANT (Synthesis Worldspace buries its LAND paint, cache-only grass); hearth needed 3 generator copies removed; Padborn on LAYOUT 402"
metadata: 
  node_type: memory
  type: project
  originSessionId: 7374e35a-cd61-494e-b240-44c5cbc22b4b
  modified: 2026-09-03T08:54:12.842Z
---

Full write-up: `C:\1. AUTHORIA\MODS-ADDED-20260903-BLACKREACH-HEARTH-PADBORN.md`. Backups in
`_backups\2026-09-03 - batch add-update\`, profile files `*.bak-batch-20260903`.

Non-obvious facts worth keeping:

- **Grassreach (179420) does nothing in this build until the worldspace pipeline is regenerated.** Its grass
  exists only where 3 NEW land textures are painted via 78 LAND overrides; `Authoria - Output - Synthesis
  Worldspace.esp` buries 50, Northern Roads 10 (with real height deltas up to 136 units - needs a merged LAND,
  Synthesis cannot merge), 18 vanilla. Plus `Only-load-from-cache=true` means a Blackreach cache bake is needed
  after that. Installed enabled; now at the end of "Visuals - Misc Worldspace" (after `Ash Nomad - Campfire Addon.esp`,
  moved there the same day - the first placement next to `Natural Waterfalls - Blackreach.esp` was inside the master
  block and MO2 relocated it, see [[mo2-plugingroups-must-be-updated]]); it cannot revert any cell (all 78 CELL
  winners load later). Do NOT report it as broken; it is dormant by
  construction, and the generator runs are the user's to raise.
- **A mesh replacer for a mesh that ParallaxGen has processed is invisible until the PG copy goes.** The hearth
  (190237) lost to `Authoria - PG Output`, `- PBR` and `Authoria - Embers XD PBR Revert` copies in the head
  block; fix = delete those copies (backed up), never place the mod above the outputs block. Two firepits placed
  by COTN Dawnstar / Kynesgrove Embers patches use Embers' separate `farmintlhfirepit03base.nif` and keep the
  old look.
- **Mists of Blackreach (179487)**: plugin right after FS_BlackreachGrass.esp in "Visuals - Misc Worldspace"; Lux -
  Master plugin.esm owns the 20 steam refs; the optional Lux patch after `Lux - No grass in caves patch.esp` is the
  final winner everywhere. Imperial Mail x3 moved the same day to the end of "Quests and Newlands - Misc". Ships a DynDOLOD exclusion ini (inert).
- **Padborn 3.0.0** (user-authored, `Authoria - Padborn`, above `Authoria - Controller Configs`, disabled in the
  two Requiem Reforged profiles): installed on LAYOUT 402 (hold-B sprint) + sprint rescue off, F2 quickload row
  merged into its controlmap. Its shipped `MCM\Settings\TKDodgeAddon.ini` used `true/false` bools - rewritten to
  `1/0` (every MCM Helper ini here uses 1/0; word spelling read false per its own README). DLL banner says 2.0.0.
- **SkyParkour v3.5.4 plays its own `SkyParkour_Step*.hkx`**; JellyFishInLoop's `_variants_mt_leverfloorpull`
  OAR entries are the v2 mechanism and are dormant. Zodd's steps (190374) are plain file replacements, 3rd person
  only, no behaviour regen.
- **Yuki-ra preset (190042)** references ZhizhenBrows UBE.esp and Tullius Eyes UBE.esp, neither installed;
  loads anyway (Anita precedent).
- ESL adds shift light indices: wheeler reindex done (75 rewritten, 77/0). Census unchanged 199/208/232/240/242/243.

**Why:** the dormant-Grassreach and PG-copy facts will read as "the mod is broken" months from now.
**How to apply:** re-read the MODS-ADDED doc before touching any of these mods. Related:
[[mfo-follower-overhaul-install]], [[batch-add-update-20260828]], [[nothing-below-flat-maps-and-outputs]],
[[synthesis-worldspace-overrides-all-land]], [[grass-cache-partial-regen-method]], [[mo2-hosted-tools-are-theirs-to-run]].

- **UPDATE later the same day:** the user re-ran the Synthesis worldspace group themselves and then did the
  Blackreach grass bake. Grassreach is now LIVE in 34 of its 68 painted cells; the other 34 are held by Northern
  Roads, which re-sculpts and re-paints Blackreach terrain there (heights, normals AND textures differ from vanilla
  in all 34; 10 NR-won directly, 24 via the Synthesis copies of NR's version). Full coverage would need a 3-way
  LAND merge patch (NR terrain + Grassreach layers), another worldspace run, and a re-bake - not done, user
  informed. Cache: 37 Blackreach cells in all five mods, validated.

- **Batch 2 same day** (doc section "Batch 2"): Canidae 2.25 and Cisterns 1.4.11 were byte-identical for the
  installed options (meta bumped only); Ash Nomad Tents 2.7 and Publican's Perch 1.0.9 changed only their BOS swap
  inis (Publican now leaves the Grey Quarter shops vanilla; the 2k fallback folder got the same ini); NEW
  "Samples of Stools - HFs Buttocks Rest patch" is INERT here because it references WoodenBarStool_HFs_V1..V3, which
  only the BOS edition of HFs - Buttocks rest (146910, files "HFs - Buttocks rest (BOS) - 1K/2K/4K") defines - the
  installed HFs is the standalone Version 2 replacer; NEW "Bedroll Alternative - Alt - Quilted Blankets" 1.1 above
  the UTB patch (4K textures, only the vanilla-path mesh + textures are live). Pre-existing oddities noted, not
  touched: Publican BOS + Samples of Stools listed disabled at the modlist tail in Main/NSFW/DEEEZ/PICTA; Canidae
  and its Requiem patch absent from the Main/NSFW/DEEEZ modlists.
- **HFs - Buttocks rest (BOS) - 4K installed later the same day** (mod above the standalone, ESL plugin after the
  Samples/Publican plugin) - the Samples HFs patch is now live. BOS precedence PROVEN from source (Manager.cpp):
  reference swaps -> location-filtered [Forms|...] swaps -> plain [Forms] swaps, first hit wins; within one container
  the last-loaded definition wins unless the line is randomised. So a hold-filtered ini beats a global ini for the
  same base object, and two mods' inis can coexist by design.

**Update later on 2026-09-03:** Blackreach was baked (37 cells, 33,837 grass instances, all five cache mods). The
landmark cells (Silent City, all three lifts, Towers, Fungus Field, Pump Station, Arena, Sinderion's shack) still have
no grass by construction: Northern Roads sculpts those 34 cells and paints vanilla LCaveDirt, which carries no grass.
Details, test command and the fix path in [[blackreach-grass-northern-roads-cells]]; the light-index shift caused by
Rovan's Market Stall is NOT what hides grass, see [[grass-cache-light-index-and-save-order]].
