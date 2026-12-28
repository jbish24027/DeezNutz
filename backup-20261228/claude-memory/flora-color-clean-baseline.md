---
name: flora-color-clean-baseline
description: "2026-08-17 the user pulled ALL flora colour fixes to get a clean investigation spot; what was disabled/reverted, verified authored-state winners, and exactly how to restore each piece"
metadata: 
  node_type: memory
  type: project
  originSessionId: 00fc459b-2e84-4971-ae41-9a71847c60f7
  modified: 2026-08-17T15:05:10.827Z
---

**2026-08-17: user reset flora colour to a clean baseline** ("it keeps shifting all over the place, i want a clean testing/investigation spot"). Chose the FULLEST reset (repaints + mesh hacks + lighting tweaks). MO2 + game were closed; all edits reversible. Profile: DEEZ CS NUTZ.

**What was turned off / reverted (verified authored-state winners after):**
1. `Authoria - RMF Purple Retint` mod — DISABLED in modlist.txt (line 2728, `+`→`-`). All flora textures now win from their base mods. Verified: `textures/flowers/blue_lupin01.dds` → Reimagined Mountain Flowers (true blue H239, unretinted).
2. `Authoria - Blue Flower Soft Light Fix` mod — DISABLED (modlist line 35). Meshes now win from `Authoria - PG Output` (Soft_Lighting ON, specStr 0.3 = authored). Verified `floramountainflower02blue.nif` → PG Output.
3. `houseCARL - Authoria - Patch - Astralite DALC Warmth` mod — DISABLED (modlist line 3129) AND its plugin `Authoria - Patch - Astralite DALC Warmth.esp` removed from plugins.txt / loadorder.txt / plugingroups.txt (all 3, 0 refs left). Verified SkyrimClear weather winner is back to `Astralite ENB.esp` (5 plugins touch it, patch gone).
4. Grass subsurface: `[NoDelete] Astralite Weathers\SKSE\Plugins\CommunityShaders\Overrides\Astralite_GrassLighting.json` SubsurfaceScatteringAmount 0.35 → **1.0** (restored from its own `.bak-pre-sss-test-20260811`, = Astralite shipped value).
5. ENB night-saturation floor: `[NoDelete] Soul Core ENB - Data\enbseries\enbeffect.fx.ini` `CG.AGIS.|- Night - Min Saturation` 0.85 → **0.0** (preset default).

**Backups (this session):** profile files `*.bak-flora-pullback-20260817` (modlist/plugins/loadorder/plugingroups); config `Astralite_GrassLighting.json.bak-flora-pullback-20260817`, `enbeffect.fx.ini.bak-flora-pullback-20260817`. The three disabled mods still exist on disk (re-enable = flip `-`→`+` in modlist; DALC also needs its plugin re-added to plugins/loadorder/plugingroups — see `.bak-dalc-patch` backups).

**EXPECT AT THIS BASELINE:** the RAW pipeline behaviour returns — blue/purple flora renders teal/green/washed under direct sun (the ~-85° [[cs-flora-color-investigation]] rotation), summer lavender teal, grass may look teal again (SSS 1.0). That is intentional: no fix is masking anything, so single-variable investigation is clean. The retint's LOCKED user-approved values (blue lupine H288, lavender H272, etc.) are preserved in the disabled mod for when a real root-cause fix (kill the direct-light hue rotation) is found — do NOT re-derive them.

**Investigation goal from here:** find and disable the direct-light-gated ~-85° hue rotation in the E11/Soul Core pipeline (per-channel Kitsuune tonemap `Tonemapping Method=0` is the leading untested lever). If killed, paint everything true-blue and retire the retint. Related: [[cs-flora-color-investigation]], [[effects11-menu-layout]].
