---
name: fair-braziers-snow-ssbg-20261025
description: Wanderer's Fair braziers show snow because they are vanilla Windhelm WHfirebrazier01 and Stretched Snow Begone.esp gives that STAT a projected-snow material; Seasons only strips it in spring/summer and never inside SkyrimFairWorld (not on the Seasons worldspace list). Diagnosed 2026-10-25; BOS [References] fix WRITTEN same day into Authoria - Base Object Swapper Patches (all 9 profiles), in-game check owed.
metadata:
  type: project
---

**Verified 2026-10-25 (PICTA order):** SkyrimFair.esp places 21 x `WHfirebrazier01` (093A89:Skyrim.esm):
14 in the Fair's own worldspace `SkyrimFairWorld`, 7 in Tamriel. Vanilla record has NO Material; the
mesh (Mesh Improvement Compilation winner) has no snow either. `Stretched Snow Begone.esp` overrides the
STAT and sets Material = `SnowMaterialBlacklight` (HasSnow = True) -> projected snow on every copy.
Seasons swaps it to `WHfirebrazier01_SUM` (00091C:Seasons of Stretched Snow Begone Unfrozen.esp, same
mesh, Material null) in SPR + SUM only, and `SkyrimFairWorld` is NOT in the Seasons `Worldspaces` list
(overwrite\SKSE\Plugins\po3_SeasonsOfSkyrim.ini), so inside the Fair the snow is year-round.
The other 28 snow-material statics the Fair places are deliberate snowy mountain backdrops (_HeavySN).

**Fix APPLIED 2026-10-25 (user approved):** `mods\Authoria - Base Object Swapper Patches\zWanderersFair_Braziers_NoSnow_SWAP.ini`, 21 `[References]` lines
`0x<refid>~SkyrimFair.esp|0x091C~Seasons of Stretched Snow Begone Unfrozen.esp` (REFR ids in the
2026-10-25 session scratchpad `fair-snowmat-refrs.jsonl`). No plugin, no load-order edit; that folder is enabled in all 9 profiles, as are SkyrimFair.esp and the Unfrozen plugin. Revert = delete the file. In-game check owed (old save: refs may need a cell reload; BOS log in Documents\My Games\Skyrim Special Edition\SKSE\po3_BaseObjectSwapper.log). Rejected alternative:
ESL-flagged patch with a snow-free STAT copy + 21 REFR overrides, slotted beside the other Fair patches.

Related: [[holidays-wanderers-fair-install]], [[seasons-last-line-wins-ww-vs-seasonal-landscapes]],
[[authoria-full-plugin-cap]], [[nothing-below-flat-maps-and-outputs]].

**In-game check 2026-11-30 (AZURITE E11 TEST, AutoTestStartB save, route `braziers`, results `_tools\game-test-driver\results\20261130-0804-braziers`, sheet `braziers-sheet.jpg`):** all 14 SkyrimFairWorld braziers visited at 09:00. 11 in view, none with snow; refs 000BFF, 000C03 (camera inside the log stage wall) and 0012C2 not in view. Console info on ref 7B00119B shows base `WHfirebrazier01_SUM` (Seasons of Stretched Snow Begone Unfrozen.esp) = the BOS swap is applied. The 7 Tamriel-side braziers not visited. User's own look still welcome but the check owed is effectively done.
