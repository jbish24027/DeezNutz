---
name: riften-road-plaza-brick-flicker-fix
description: Painted-road flicker = Northern Roads LTEX using architecture/dungeon textures; Riften brick (10-24) + Helgen mud, Dwemer road, Solitude road (10-25) all repointed in one ESL patch
metadata:
  node_type: memory
  type: project
  originSessionId: 8fff9e3c-26b0-424a-b52a-68f8899f9a95
  modified: 2026-10-24T15:45:31.717Z
---

Flicker on the brick-painted road outside Riften's gates (cells 41,-25 41,-26 42,-23 42,-25 43,-25) came from Northern Roads LTEX COTN_LRTStone 48E3C8:Northern Roads.esp, whose TXST uses architecture\riften\riftenplazabrick02.dds (PBR plaza retextures make it flicker as terrain).

Fix 2026-10-24: ESL `Authoria - Patch - Riften Road No Plaza Brick.esp` (mod `houseCARL - Authoria - Patch - Riften Road No Plaza Brick`) repoints the LTEX TextureSet to 005901 COTN_LandscapeRoadDirt01 + MaterialDirt. Slot: right after `Northern Roads - Ivarstead Tweak.esp`. No LAND edits, so no Synthesis rerun. Winter already handled by xAuthoriaWinterMasterConfig_WIN.ini (LRTStone -> LDirtSnowPath01). Terrain LOD may still show brick until the next LOD rebuild. In-game check owed.

**Why:** Synthesis Worldspace output wins all LAND ([[synthesis-worldspace-overrides-all-land]]), so repainting LAND is the wrong lever; swapping the LTEX's texture is.
**How to apply:** for any "wrong painted ground texture" issue, fix the LTEX/TXST, not the LAND layers.

Note: this profile's plugins.txt/loadorder.txt/plugingroups.txt/modlist.txt were LF, not CRLF, on 10-24 ([[mo2-files-are-crlf-sed-flattens-them]] does not hold for them); detect the line ending per file.

Update 2026-10-25 (user: "remove ALL the custom painted road like Riften"): Helgen flicker = COTN_LHelgenMud 344D40 whose TXST was
dungeons
iften\RatwayBWall01.dds. Same patch extended (597 bytes, 4 LTEX): HelgenMud -> COTN_LandscapeRoadMud01 04C804 + MaterialMud;
COTN_LRoadDwemer 479F5B (was DweStoneFloor02) -> COTN_LandscapeRoadStone01 0425FF; COTN_LRoadStone01_WS 000800:Northern Roads - Grand
Solitude patch.esp (was architecture\solitude\sstonefloor01) -> 0425FF. New master Grand Solitude patch, so the patch moved to directly
BELOW `Northern Roads - Grand Solitude patch.esp` in PICTA plugins.txt + loadorder.txt (plugingroups unchanged, same group). The patch exists
ONLY in profile DEEZ CS NUTZ - PICTA. Later same day user said do Bruma + Glenmoril too: patch now 1341 bytes, 11 LTEX, masters + BSHeartland.esm + Glenmoril.esm. Skingrad/Anvil/Chorrol roads + Kvatch stone floor -> vanilla LandscapeDirtPath01 0B424B:Skyrim.esm + MaterialDirt; ColovianHighlands WRBaseDirt -> BSLandscapeColovianDirt01 0026F7; Bruma road -> LandscapeDirtSnowPath01 01B081 + Dirt; Glenmoril zzzGHWHMud -> COTN_LandscapeRoadMud01 04C804. Avoided BSLandscapeColovianDirtPath01 0026F3: its normal map is an architecture\whiterun file, same trap. First write hit 'Unable to remove the file to be replaced' with MO2 closed; plain retry worked.
In-game check owed for Helgen.

**2026-11-12 USER CHOICE: went back to the OLD roads in AZURITE E11 TEST only.** User said they miss the old road textures and picked "both": mods `TomatoRim PBR - Northern Roads` and `houseCARL - Authoria - Patch - Riften Road No Plaza Brick` UNTICKED, both plugins removed from plugins.txt + loadorder.txt (were directly after `Vanaheimr - Northern Roads Patch.esp` and `Northern Roads - Grand Solitude patch.esp`); plugingroups entries left in place. Backups `*.bak-oldroads-20261112`. No dependents (incl. generated outputs). Vanaheimr Complex Material roads win again; painted roads (Riften brick etc.) are back, flicker may return - user was warned, do not re-add the patch without asking. PGPatcher run + new-game look check owed.
