---
name: friend-cs-build-exports
description: "Friend CS-build export packages: v1 2026-08-13 zip, v2 2026-08-20 (_export-for-friend-cs-build-v2 + zip) - v2 supersedes v1, retint/DALC excluded, 18 new mods, guide has fresh + upgrade paths for her Codex agent"
metadata: 
  node_type: memory
  type: project
  originSessionId: a00947da-e9da-4b7d-a9fa-acd0821af9e5
  modified: 2026-08-31T09:39:03.551Z
---

The user shares the Astralite+CS visual build with a friend whose own AI agent ("her codex") applies it to her Authoria instance. Export = mods/ folder copies (primary, pre-tuned) + overwrite-seed (SettingsUser.json, KreatE UserSettings.ini) + reference/profile-snapshot (4 profile files = ordering authority) + reference-archives + INSTALL-GUIDE.md written FOR an AI agent.

**v1: 2026-08-13** — `_export-for-friend-cs-build\` + `Authoria-Astralite-CS-Build-Export.zip` (1.4 GB, 34 mods). Its guide teaches things now REVERSED: RMF Purple Retint install, DALC Warmth patch, grass SSS 0.35, AGIS night floor 0.85, boosted willow sway.

**v2: 2026-08-20** — `_export-for-friend-cs-build-v2\` + `Authoria-Astralite-CS-Build-Export-v2-20260820.zip` (50 mods, ~2.7 GB). Supersedes v1 entirely. Delta vs v1: RMF Purple Retint + DALC Warmth EXCLUDED (retired); AIO 2026-08-19 build with hue-fix/valley-map/worldspace-json patches baked; 18 new mods (Dawn Warmth, Val Serano Red Maples, Glow Coverage, Firefly Light, Dynamic Light Flags, Candle LP Coverage, Oil Lamp Traps, Blackreach Sun Dimmer, No Fireflies pair, NotWL Willow Sway, Snowier Spruce, Crystalline trio, Embers XD 3.2.6 + Candle Glow Fix, Light Placer). Guide has PATH A (fresh) and PATH B (upgrade-from-v1 with explicit removals), plus the AIO update re-apply protocol and maintenance traps. Seed edit: hdrAutoDetected pinned true IN THE PACKAGE COPY only (live file was false again - in-game Save drift).

**ORF side-package: 2026-08-21** — `_export-for-friend-orf\` + `Authoria-ORF-Export-20260821.zip` (66.8 MB, 2543 files). Standalone, NOT part of the CS-visual v-series: Outfit Recognition Framework 1.2 folder copy + `Authoria - ORF Patches` (162 KID files) + INSTALL-GUIDE.md for her agent + plan doc/coverage CSV/template as reference. Guide warns: skip all six downloadable packs, no ESL-compacting covered plugins (FormID-keyed lines die), colours read from OUR winning textures, MCM 128-cap. Details in [[orf-install-and-patch-plan]].

**RESTORE HAZARD — the overwrite-seed is a time capsule, not a current file.** v2's `overwrite-seed/SKSE/Plugins/CommunityShaders/SettingsUser.json` was packed 2026-08-20 and carries `"Disable at Boot" -> "UnifiedWater": false`. Restoring CS settings out of the v2 zip on 2026-08-27 05:41 silently re-enabled Unified Water and brought back the cell-shaped missing-water bug, which cost a fresh investigation on 08-31 ([[mirele-missing-water-cs-unified-water]]). The zip was left unedited — it is the user's share, theirs to change. **Never restore a seed file wholesale over a live settings file; diff it first, and re-check any deliberate toggles afterwards.** Same class of trap as [[cs-aio-build-update-traps]].

**Why:** two guides stacked without the reversal section would leave her build with the retint double-rotating on top of the shader fix.

**How to apply:** future visual changes worth sharing -> rebuild v3 the same way: robocopy current mod folders (never the v1/v2 folder copies), snapshot the 4 profile files, re-verify SettingsUser drift keys (hdrAutoDetected, Hair Specular, ContactShadows), update the guide's "What changed" + Path B delta. Archives not found for Embers 3.2.6 / LP 4.2.1 / CSG-Adapted / Candle Glow Fix - Nexus IDs are in the guide. Related: [[cs-aio-build-update-traps]], [[cs-flora-color-investigation]], [[astralite-dawn-dusk-tone-down]], [[val-serano-red-maples]].
