# Bruma 2.0 update: audit and plan

First audit 17 Nov 2026. **Rechecked 19 Dec 2026.** Read-only so far: nothing downloaded or installed.

Installed: Bruma 1.6.4. Latest: **2.0.1** (15 Nov; no newer release in the month since).

## Bruma itself
- **Main:** Bruma 2.0.1, Nexus 10917
- **Assets:** separate page now, Beyond Skyrim - Assets SE, Nexus 198585 (v2026.11.14)
- **DLC patch (BS_DLC_patch.esp):** must be removed. The team says it causes infinite loading on 2.0.
- **Renamed plugin:** "BSHeartland - No Custom Map Markers.esp" (slot 740) is now "BSHeartland - No Custom Interface.esp".
- **Saves:** new game needed.

## A. Ready for 2.0: download these
| What | Nexus | File to get |
|---|---|---|
| RS Children | 106529 | BS Bruma - RS Children v1.1 |
| Moonpath - Bruma | 11069 | Moonpath Synergy Patch v3.0.0 |
| Unmarked Locations Addon | 174471 | v2.0 |
| Daedric Shrines Namira | 78809 | BS Bruma - Namira v7.4 |
| Xtudo deer fix | 37971 | BS Bruma - Deer mesh and texture fix v2.0 |
| Bruma Paper Map (FWMF) | 64037 | v1.8.3 |
| Alternate Perspective Bruma starts | 145599 | re-uploaded v1.0.1 (11 Nov) |
| **SunHelm patch (new since Nov)** | 97827 | v1.1.A (plain) or v1.1.B (SPID); 15 Dec |
| **Custom LOD fixes (new since Nov)** | 143795 | "Bruma 2.x - Non-Season" v2.0.0 + "Bruma 2.x - xLODGen Resources" v1.0. **The Seasons variant is still the old 1.3.** |
| **Nature of the Wild Lands + Embers XD (new)** | 199199 | Julio005's "Bruma 2.0 Patch Updates" v1.0.2: unofficial rebuilds of those two patches (FOMOD, pick only ours). The same page has "Beyond Skyrim Missing LOD Textures". |
| **Weather (new)** | 198715 | "Bruma 2.0 Weather and Lighting Patches AIO" v1.0.1. Replaces Universal Weather Compatibility **if** its installer covers our weather mod. Unknown until downloaded. |
| Ayleid Ruins HD | 52269 | v2.20 "for PGPatcher" (we have 2.11) |

## B. Still no 2.0 version (same files as in November)
- **Edits the land:** Northern Roads BS Bruma Patch (77386), Seasonal Landscapes Unfrozen Bruma complement (91359), Seasons of Bruma + Unfrozen (101364)
- **Records:** NPC replacer (144826), CBBE 3BA/HIMBO (110888), CC Goblins (50840), Skyking Signs Bruma (112902), LOTD synergy Main/Standalone/TCC (36074), Across the Border Bruma (172895), Kaidan 2 Bruma patch, Imperial Mail - Bruma
- **Reported still fine by another patch author (not verified by us):** Bears of the North Bruma patch (48148)
- **Texture/mesh only, low risk:** HFs remodels, Draugrs, Shrub replacer, Mesh Fixes, Simple Inn Bath SPID

## C. Found by scanning masters (19 Dec): more plugins that depend on Bruma
48 active plugins list BSHeartland.esm or BSAssets.esm as a master. Beyond the ones above:
- **Third-party:** C.O.I.N. - Beyond Skyrim Patch, CoinMerchantExchange, Missives - Heartland, Water for ENB - Patch - Beyond Skyrim
- **Ours:** Authoria - Master Patch - Bruma, Master Patch FLIST Merge, Master Patch FWMF, Master Patch Music Merge, Patch Follower SMQN Merge, Patch Younglings Faces, Vorstag Headpart Races, DEEZ NUTS.esp, DBVO Fix - Beyond Skyrim Bruma
- **Generated (tools rebuild them):** Requiem for the Indifferent, Synthesis Gameplay + Worldspace, UBE Converter 3, PG_1, DynDOLOD.esm, Occlusion
- **Three plugins list BS_DLC_patch.esp as a master** and will fail to load once it is removed: AP - Missile Additional Bruma Starts (fixed by the re-upload, to confirm), Unmarked Locations Addon (fixed by v2.0, to confirm), **Authoria - Master Patch - Bruma (ours, must be rebuilt)**

## Plan
1. **User decides:** which profile (DEEEZ NUTTZZZ or AZURITE), and whether to go now or wait for Seasons/LOTD/Northern Roads authors.
2. **User downloads** Bruma 2.0.1, Assets, and everything in table A.
3. **Install (Claude, MO2 closed):** new Main + Assets, disable the DLC mod, swap the renamed plugin at slot 740, install table A over the old versions, keep the old mods as disabled backups.
4. **Check every group B and C third-party plugin against the 2.0 records** (do the forms they edit still exist?). Sort each into keep / rebuild ourselves / disable.
5. **Rebuild our own plugins** against 2.0: Master Patch - Bruma first, then the merges.
6. **Integration for the new content:** Requiem patch, UBE/HIMBO for new gear, Seasons coverage for the larger worldspace, Eleonora lines for "All The Wrong Places" and restored dialogue.
7. **User reruns:** Reqtificator, Synthesis, PGPatcher, UBE converter, xLODGen/DynDOLOD + Occlusion, grass cache.
8. **New-game test** at Pale Pass and Bruma city.

## Open risks
- **Seasons in Bruma** is the biggest gap: Seasons of Bruma, the Seasonal Landscapes complement and the Seasons LOD variant are all still pre-2.0.
- **LOTD displays** for Bruma are still pre-2.0, and 2.0 changed many items.
- Northern Roads Bruma patch edits the Pale Pass road cells that 2.0 changed.
