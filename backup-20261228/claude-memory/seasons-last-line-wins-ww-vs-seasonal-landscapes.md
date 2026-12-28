---
name: seasons-last-line-wins-ww-vs-seasonal-landscapes
description: "HARD-WON 2026-10-15: Seasons of Skyrim keeps the LAST swap line for a base form (insert_or_assign; inis alphabetical, zzz beats aaa; lines in file order). Authoria's x*MasterConfig_SUM/SPR/AUT.ini listed Witchy Wilderness swaps first and Seasonal Landscapes' full hex list after, so 24/24/19 textures (tundra, field grass, pine/Rift forest floors, Reach meadows, frozen marsh, hot springs) showed Seasonal Landscapes grass in spring/summer/autumn since July - THE 'not witchy wilderness' complaint. Fixed by commenting 72 lines; rebake owed"
metadata:
  type: project
---

**Mechanism (verified in powerof3's FormSwapMap.cpp):** `map.insert_or_assign(formID, swapFormID)`; keys within one ini are
applied in file order; ini files alphabetically. So for the same base land texture the later line wins, within a file and across
files. FasterNGIO reproduces this exactly (its tundra .SUM showed Seasonal Landscapes grass while the plain file showed Witchy).

**What was wrong in Authoria:** `mods/Authoria - Seasons Patches/Seasons/xAuthoria{Summer,Spring,Autumn}MasterConfig_*.ini`
carry Witchy's editor-ID swaps (e.g. LTundra01|WWLTundra01SUM) near the top and Seasonal Landscapes' hex swaps
(0x24E30~Skyrim.esm|0x853~Seasonal Landscapes.esp) further down → Seasonal Landscapes' seasonal textures (and their grass
lists, SL plugin light index FE48F) won on 24 summer / 24 spring / 19 autumn textures. The July cache (summer state) and the
August Morskom bakes prove the game did the same. Winter and the plain landscape were pure Witchy.

**Fix applied 2026-10-15 (user pick: stricter):** 72 lines commented with prefix `;AUTHORIA-WW-WINS 2026-10-15: ` (24 SUM,
24 SPR, 24 AUT = 19 duplicates + the 5 autumn tundra/field-grass SL lines, so autumn shows Witchy's base grass). Kept: SL swaps
where Witchy has no texture at all (Solstheim ash, Unfrozen snow grass, coast). Backups in
`_backups/2026-10-15 - Seasons master config WW wins/` (md5 a97a404a SUM, e035f408 SPR, d7eeb51c AUT).
Tools: scratchpad `dup_swaps.py` (finder), `fix_swaps.py` (editor, byte-preserving CRLF, no BOM), `cgid_types.py` (cache reader).

**How to apply:** any new seasonal ini that names a Witchy-swapped texture must sort BEFORE the x master configs or target a WWL
texture; after any Seasons ini change, rebake grass (FasterNGIO) - the cache stores the resolved swap. Related:
[[fasterngio-offline-grass-cache]], [[grass-cache-july-stale-regen-needed]].

**2026-10-24 CONSEQUENCE + FIX:** the 10-15 "WW wins" edit left every area painted `LFieldGrass01NoGrass` (Whiterun
surroundings, Reach/Falkreath spots; ~50 Tamriel cells) BARE in all seasons - Witchy swaps it to its own NoGrass variant (0
grass) and the SL swap that used to grass it was the commented line. User chose Witchy grass there: SUM/SPR line changed to
`LFieldGrass01NoGrass|WWLFieldGrass01SUM/SPR` (4 grass types), AUT (no WW tundra block) got `LFieldGrass01NoGrass|LFieldGrass01`
under `;Tundra`. Backups `_backups/2026-10-24 - Seasons NoGrass tundra Witchy grass/`. Diagnostic that found it: LAND layer
census of the empty cells (every one was NoGrass-painted). Rebake owed/then done per plan note.


**2026-10-24 RESULT:** bake 4 (after the NoGrass->Witchy swap) confirmed in game by the user: grass looked great.
