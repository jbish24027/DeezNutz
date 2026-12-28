---
name: batch-install-20260924
description: "Batch of 2026-09-24: Bottled Shaders 1.0.0 replaces the CS AIO (live renderer), DSFG updated to the 0.57 experimental branch, NGIO grass to 100000/0, Dynamic Terrain Deformation replaces the DynamicSnow trial, plus OII patch collection, QuickLoot Redesigned (Reforged profiles only), Use Special Markers, HSF cross-legged, Animated Bound Weapons, Bloodpool for DF, two BH retextures - FIRST LAUNCH UNTESTED"
metadata:
  node_type: memory
  type: project
  originSessionId: 44b7cfb5-b3c6-4d20-af39-2729433b285f
  modified: 2026-09-25T15:31:50.157Z
---

Ledger: `C:\1. AUTHORIA\MODS-ADDED-20260924-BATCH-BOTTLED-DSFG-GRASS-DTD.md`. Pre-state backup of all six
profiles + settings: `_backups\2026-09-24 - Batch install pre-state\`; per-file `*.bak-batch-20260924`.
Placement tool + plan live in the session scratchpad (`place.py`, `plan_batch.json`); the method is
byte-exact per-file line-ending detection, insert-above-anchor, four files per profile, verify.

What changed, by weight:
- Renderer: `[NoDelete] Bottled Shaders` live in the 3 CS profiles, AIO disabled as rollback -> [[bottled-shaders-switch-20260924]]
- Frame gen / NR: DSFG 0.57 experimental live on PBR, 0.48 parked -> [[dsfg-experimental-057-update-20260924]]
- Grass: NGIO 100000 / fade 0 + CS Grass Optimizations thinning off -> [[grass-dense-far-plan-20260924]]
- Terrain: Dynamic Terrain Deformation SKSE live in PBR + DEEZ CS NUTZ; DynamicSnow trio off -> [[dtd-replaces-dynamicsnow-20260924]]
- QuickLoot Redesigned enabled ONLY in the two Reforged profiles -> [[quickloot-redesigned-4x-lineage]]
- Animated Bound Weapons works on the installed SKSE Menu Framework 3.8 despite the page's 3.17 claim -> [[skse-plugin-export-check-beats-version-claims]]
- Small adds, all six profiles: OII Patch Collection (30 matched options, additive, above OII);
  Use Special Markers (light esp after Unique Jarl Throne Sitting Animation.esp, group -- Animations --;
  before Lux so its Breezehome CELL override is harmless); HSF Female Cross Legged (OAR, wins for
  females); Bloodpool for DF (2 light esps after the DF Xtudo packs; both DF asset packs are active);
  BH farmhouse 4K directly above Riton (below Nordic Stonewalls; the parallax-typed farmhouse meshes
  keep Riton's heightmaps under BH's albedo - possible seams); BH windmills PARKED DISABLED (its
  textures are only referenced by its own meshes, which lose to the generator's Skyrim 3D Windmill copies
  in every profile).
- Staged DISABLED everywhere: `DynamicShaderFrameGen - MFG Game Root File` (DLSSG-Transfusion, would
  replace the game root's dinput8.dll proxy from xSHADOWMANx DLL Loader; dead on FSR3; 6x at 4K smears).
- Dormant fallback twins refreshed, disabled everywhere: CS 1.9.1, Effects 11 192760, Grass Optimizations
  188628 (never over Bottled - the standalone E11 shaders are older than Bottled's).
- Full-plugin census unchanged (every new plugin is light). CRDW `data_textures_.cache` deleted from the PBR
  profile (the only one that had it) so the walk rebuilds. Post-placement check: 0 duplicated group
  headers, 0 ungrouped plugins, plugins/loadorder in lockstep in all six.

**Why:** the user asked for all fifteen (then seventeen) archives in one go with Bottled as the priority.

**How to apply:** first launch is owed and untested. Read the logs BEFORE any relaunch (they are
overwritten): CommunityShaders.log, DynamicShaderFrameGen.log (+ watchdog / NGX logs), NGIO-NG.log,
NMN_DeformableTerrain.log, skse64.log. Then re-pin the moved settings blocks (see the Bottled memory) and treat
Reverse Z as an A/B.

**Pre-launch re-check 2026-09-25 (user asked; direct checks + skeptic agents, everything held):** grass chain,
deformation and renderer verified (details in [[grass-dense-far-plan-20260924]],
[[dtd-replaces-dynamicsnow-20260924]], [[bottled-shaders-switch-20260924]]). NEW watch items: (1) `Reshade - DLL`
(dxgi.dll proxy, Northman II preset, 13 depth-dependent effects) is ENABLED in the PBR profile - it was on
before the batch and PureDark's upscaler logged "ReShade detected." on 09-16, but DynamicShaderFrameGen has no
ReShade handling string and has never run with it; if the first launch dies at the swap chain, A/B with
`Reshade - DLL` + `Northman II - Reshade Preset` unticked; if Reverse Z is ever enabled, ReShade.ini needs
RESHADE_DEPTH_INPUT_IS_REVERSED=1. (2) CKPE's Root/winhttp.dll reaches the game root (pre-existing, launched
fine on 09-16). (3) Expected "Invalid settings for Grass Lighting / Light Limit Fix, using default." on launch 1
(moved schemas) - re-pin after. (4) DTD SnowSparkle + Bottled Footstep Particles both run.
