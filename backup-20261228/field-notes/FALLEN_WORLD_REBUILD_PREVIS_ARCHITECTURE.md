# Fallen World FO4 — Rebuild Series, Previs & LOD Architecture

**Class:** REFERENCE field note. How the Fallen World lists integrate The Rebuild Collection and keep previs/precombines healthy, how to rebuild previs with PJM, and how FO4 LOD works. Part A is the June–July 2026 profile (828 plugins, audited 2026-07-05); Part B is what changed after the 2026-10-30 reinstall; Part C is the earlier `D:\fo4` SICKnasty list (April–May 2026) and the PJM/CK rebuild workflow. Coverage through 2026-11-07. Operations: [FALLEN_WORLD_FO4_PROFILE_OPERATIONS.md](FALLEN_WORLD_FO4_PROFILE_OPERATIONS.md).

## A. The pieces (July profile, still the mechanism)

| Mod | Nexus | Version | Payload |
|---|---|---|---|
| The Rebuild Collection - Shared Resources | 80606 | 2.7 | `Rebuild_SharedResources.esm` + Main/Textures BA2s |
| The Rebuild Collection - AIO | 79618 | 1.3 installed (1.4.1 on Nexus; as-is, unsupported) | `Rebuild_Settlements.esp` (29 rebuilt settlements) + its own previs: `Rebuild_Settlements_Previs.esp` + `- Main.ba2` + `.csg` + `.cdx` |
| Extended Fake Interior | 82222 | 1.8 | `FakeInterior_RebuildPatch.esp` (masters: fakeInt trio + both Rebuild plugins) |

The AIO's previs is prebuilt by the author, "for use with or without PRP". Nobody regenerated previs locally in the Fallen World lists: the architecture is load-order discipline.

July order (plugins.txt positions, 828 active): SS2.esm 11; `Rebuild_SharedResources.esm` 48; fakeInt 52; ppf.esm 59; ppf-ss2-cr.esm 60; `Rebuild_Settlements.esp` 540; `FakeInterior_RebuildPatch.esp` 700; SS2Extended 787; late settlement mods 820–822; BetterLooksMenuExperience 823 (last regular plugin); **tail:** `FallenWorld - Before Generation.esp` 824, `Better Landscape Grass.esp`, `FW_RoadAsphalt_NoGrass.esp` (local, grass-only), `prp.esp` (PRP 1.11.191), `Rebuild_Settlements_Previs.esp` dead last 828.

### Why it works

1. **`FallenWorld - Before Generation.esp` is the keystone.** 7.7 MB, 19 masters (both Rebuild plugins, UFO4P, AmericaRising2, ppf.esm, 3DNPC + eXoPatch, A Forest, INE Misery/Boon Island, Lima Outpost, Better Drumlin Diner, wepeoplecanlivein, SPH01, QuazHighTechLoft). It is the list's world-conflict-resolution plugin: it reconciles Rebuild's settlement edits with every other world mod BEFORE the previs winners load.
2. **PRP handles the world, Rebuild handles its 29 settlements.** `prp.esp` loads second to last and wins previs repair everywhere; `Rebuild_Settlements_Previs.esp` loads last so its previs wins only in cells Rebuild rebuilt (its masters are only vanilla+DLC+the two Rebuild plugins, so it cannot fight anything else).
3. **Data plumbing:** `.csg`/`.cdx` sit beside the previs plugin (the engine finds them by plugin name); the previs `- Main.ba2` and both SharedResources BA2s are in archives.txt (explicitly managed: a missing line means the previs meshes never load).
4. **Everyone else respects the tail.** The SS2 integration audit scanned 349,046 conflict keys: the only post-SS2 winners were prp.esp (279) and Rebuild previs (25), all world/location/reference records, zero quest/dialogue/scene clobbers.

### Previs discipline (refuse hostile content instead of regenerating)

- Appletree Bakery: installed with the **No World Edits** replacer plugin (its main plugin's Diamond City greenhouse + orchard edits are previs-flicker bait under PRP). Re-enable the main plugin to get the orchard back, accepting flicker.
- SS2 Previsibines Expansion Pack: only `ppf-ss2-cr.esm` installed; the precombine package skipped (its page calls it unsupported/crashing).
- Cozy Scavver Backported: its NAVI top group (1 NULL NVMI + 30 stale vanilla navmesh entries that fight prp.esp) deleted at the binary level, 2026-07-03. Settlement Objects Combined: orphan CK-artifact SCOL `01000A46` deleted. Workshop Decorations Pack/Capital Wasteland Workshop GLOB/NPC_ fixes in [FALLOUT4_SETTLEMENTS_AND_WORKSHOP.md](FALLOUT4_SETTLEMENTS_AND_WORKSHOP.md).
- NAVI overrides are common in the 2026-11 list (~60 plugins) and FO4 merges NAVI per plugin, so a stale NAVI override is judged harmless unless it carries stale vanilla navmesh entries against a navmesh-changing plugin.
- Rebuild page rule for existing saves: install/update only while far from rebuilt locations. Optional AIO file "Sanctuary - Scrap Ruined Houses" exists for SS2 city-plan users (not installed).

## B. After the 2026-10-30 reinstall

- The "nothing after the tail" rule was the July setup. The reinstalled list ends `Before Generation → Better Landscape Grass → prp → Rebuild_Settlements_Previs` followed by FIVE list-author plugins (RadiationOverhaul, RadOverhaul_GearPatch, RadSurvival, Gasmask Overhaul, Gasmask Overhaul - GlassFX). `FW_RoadAsphalt_NoGrass.esp` is gone. Even in July the tail had grown to ~9 plugins between RoadAsphalt and Before Generation. **The hard rule that survives: nothing that edits CELL/WRLD/previs data may load after the previs winners.** Record-only patches (menus, armor keywords, loot, face patches, `FW Universal Workshop Menus.esp`) may be last; check any plugin that is not obviously record-only for world edits first.
- NGE + VELDT patch, SpringGrass and other grass plugins sit between the A Forest/INE block and `prp.esp` (NGE right after BLG). New plugins go directly before `Before Generation` so PRP still wins exterior cells (example: Casdin exterior CELL `0xDE15`).
- The 2026-11-01 Guardian log showed the prewar player home XCRI mismatch caused by ppf.esm disabling `0017FDDF` (details in the operations note). SpeedStart's and IntroTweaks' CELLs carry the vanilla 760-ref XCRI; only prp.esp (758 refs) drops it.
- SS2 overrides refs in 28 vanilla cells; only 3 refs (Waterfront12 `09F0A2`, persistent flag only) are in PRP precombines. Fens Sheriff's Dept: only DmndSecurity01 (`001E66`) has Fens-disabled refs inside precombines and Fens' own XCRI lists the same refs, so no PRP regression.

## C. Precombine and previs mechanics (learned on `D:\fo4`, May 2026)

- **XCRI** = the precombined refs of a cell, **XPRI** = non-precombined furniture/containers/books whose collision is merged into the `_Physics.NIF`. A precombined ref has no enable parent and no disable flag; disabling it from another plugin while XCRI still lists it invalidates the cell.
- **PCMB is documented as a 4-byte timestamp, but community patches use a 2-byte sentinel** (`28 34` = "(4", `38 30` = "80"). CK `GeneratePrecombined` SKIPS cells carrying it (pilot 1: 9 of 12 cells inherited sentinels, only 3 got new NIFs). The runtime engine LOADS the precombine anyway when the cell has XCRI and a matching NIF exists in a loaded BA2. `Batch_FO4MergePrevisandCleanRefr.pas` (phase 7) writes the 2-byte sentinel into the output. **`PCMB (size 2)` in a finished previs plugin is not a bug**; check that the BA2 has the NIFs for the XCRI cells. A seed for CK must have PCMB absent (not sentinel, not timestamp), XCRI absent, VISI present.
- **Engine precombine problems come from stale data, not from missing data:** Rebuild's shipped precombines were baked WITHOUT A Forest, so they held vanilla tree geometry that fought A Forest's runtime tree replacements (roads/plants/power lines flicker at every settlement). Orphan-cell removal and manual XCRI edits fixed symptoms; only a CK rebuild with A Forest enabled fixed the cause.
- **Underbaked previs BA2s render invisible/flickering geometry** while the plugin says "render N refs precombined": Camora1's "Rebuild Settlements PRP Rebuilt" (Nexus 85104) shipped 68 MB against Aurie's 137 MB (cause named on the mod page: "Generate Precombines for Loaded Area" instead of cell-by-cell). Its CELL/XCRI bytes matched Aurie's, so a plugin diff will not show it. Keep it disabled; a reinstalled Wabbajack list brings it back enabled, so re-disable. Compare BA2 sizes before trusting a rebuilt-previs mod.
- **Rebuild Collection AIO Previs Update (Nexus 101975 v1.0.0, ESL)**: 468 cells (drops 36 Concord, Red Rocket approach and Far Harbor boundary cells that dropped through to MDprevis's complete precombines); 64 MB BA2, quality unverified. Same plugin filename as Aurie's, placed above the AIO so it wins the VFS. If Sanctuary interiors flicker, toggle it off to fall back to Aurie's 137 MB BA2.
- **MDprevis [PRP]-[A Forest] (Nexus 91395, ESL)** fixes pop-in of A Forest flora (not in sicknastyprevis; A Forest ships no precombines). Placed BELOW Rebuild in modlist and BEFORE `Rebuild_Settlements_Previs.esp` in plugins.txt, so Rebuild wins its 504 cells: placed above, the baked vanilla+A Forest precombine rendered refs Rebuild had disabled and Sanctuary roads flickered. The user chose pop-in over flicker. It was built for PRP 74.22 and ran on PRP 81.5.
- **`sicknastydisaster.esp` (Nexus 88357)** is a WTHR/CELL/WRLD conflict-patch ESL (35+ masters, Commonwealth exterior overrides), not LOD or previs, and is not DynDOLOD output. New settlement-previs plugins must load AFTER it (it sat at 1812 over the previs plugins at 1809–1811 and won the Commonwealth CELLs). Toggling SICKnasty PreVis/LOD/TexGen does not require toggling it.
- **`sicknastyprevis.esp` has `sicknastylod.esp` as a master** (and ~215 masters over ~50 KB of header). Disable `sicknastylod.esp` + `sicknastyprevis.esp` (+ `sicknastytexgen.esp` for TexGen) as a bundle and re-enable together, or xEdit refuses to load.

### PJM (Previsibines) rebuild workflow

REBUILDprevis, built 2026-05-21 on `D:\fo4`: 577-cell scoped rebuild (279 from `Rebuild_Settlements.esp` + 195 cluster siblings), output 636 KB plugin + 173 MB Main.ba2 (10,842 NIFs over 344 cells + 51 visibility UVDs) + 80 MB `.csg` + 3.2 MB `.cdx`; load after sicknastyprevis, MDprevis, the Rebuild previs and the Demo Finch/Zimonja previs. Pilot (9-cell Red Rocket) removed the flicker on roads/trees/power lines. CK ran with the real modlist (Rebuild + Demo + sicknasty + A Forest + UFO4P + SS2/PRP enabled): that is what the shipped precombines could not know.

1. **Seed script `FO4Check_PreVisbines.pas`: pick option 3 "Build new Precomb/Previs always", NOT option 1.** Option 1 makes a conflict-resolution patch that copies the winner's PCMB sentinels, so CK skips those cells. Option 3 leaves PCMB absent and honours PRP/vanilla coverage.
2. **"Check cells touched by" = "Only what you highlighted"**, with the SETTLEMENT plugin (not `_Previs.esp`) left-clicked (single click on the plugin name) before Apply Script. "Everything (All Plugins)" produced a 1230+ cell seed and broken settlements. Third picker default, seed name blank (`xPrevisPatch.esp`). Then Clean Masters on the seed (~230 → ~30 masters; CK loads much faster). Spot-check 3–5 CELLs for the absent-PCMB state.
3. **Pilot first.** A full run is 3–4 hours of CK + xEdit that cannot be rolled back. Trim the seed to ~10 cells (Red Rocket `0000DD9F`/`DDA0` + a 3x3 cluster) with `TrimSeedCells.pas` + `keep_cells.txt` (one 8-hex FormID per line to KEEP) and Clean Masters again. The pilot takes 30–45 min and checks the whole chain: workflow completes, seed is usable, the symptom is fixed in game, the engine loads the new BA2. Keep the pilot's plugin/BA2/CSG/CDX in a `.pilot-backup` folder before the full run.
4. **`GeneratePrevisibines.bat` V2.94 always fails at phases 2 and 7** under MO2: `START /B` does not pass usvfs hooks to the xEdit child, so xEdit cannot see the bat's `%TEMP%\Plugins.txt` and logs `Missing [x.esp] or [combinedobjects.esp] modules`. CK phases (1, 4, 5, 6) use `START /wait` and are fine. Bypass: run xEdit directly as MO2 executables. Binary `...\FO4Edit 4.1.5f\Optional\FO4Edit64.exe`, Start in the Stock Game folder, Overwrite Steam AppID 1946160, Force load libraries. Phase 2 args: `-FO4 -PseudoESL -IKnowWhatImDoing -P:"<literal temp path>\Plugins.txt" -script:Batch_FO4MergeCombinedObjectsAndCheck.pas -mod:<target>.esp -log:"<literal temp path>\Phase2Merge.log"`; phase 7 the same with `Batch_FO4MergePrevisandCleanRefr.pas`. Use literal expanded paths (no `%TEMP%`). Sequence: on the bat error press a key (artifacts are safe), run the bypass executable, Module Selection OK (30–60 s load), script runs 3–5 min (`Completed: N Cells merged. 0 Missing Precombine Meshes` / `N Cell (VISI) copied and N REFRs removed`), **Ctrl+S → Yes**, close xEdit, relaunch the bat, choose `C` (rerun from failed step) and resume at step 3 (after phase 2) or 8 (after phase 7). The merge scripts must exist in BOTH `Edit Scripts\` and `Optional\Edit Scripts\`.
5. Output routing: CK wrote into `mods\myprevis\` because that mod had higher MO2 priority and already owned `Meshes\Precombined\`. The pre-made empty mod folder stayed unused. Harmless, but name and place the output mod deliberately. The bat copies `xPrevisPatch.esp` rather than renaming it: disable the leftover seed plugin.

## D. LOD pipeline (FO4 has no DynDOLOD)

- FO4 LOD = **FOLIP** (resource mod; `FOLIP - New LODs.esp` stays enabled, `FOLIP - Before Generation.esp` / `After Generation.esp` are produced by its xEdit scripts) + **TexGen** + **xLODGen**. `TexGenx64.exe` inside a `DynDOLOD` folder is run with `-FO4`; the folder name does not mean DynDOLOD output exists for FO4. xLODGen for FO4 is `LODGenx64.exe` from the xEdit `Edit Scripts\` folder, run with `-fo4`. Calling SICKnasty DISASTER "DynDOLOD output" sent triage the wrong way once.
- Regenerable outputs: PreVis (PRP), LOD (xLODGen), TexGen. FOLIP failure fallback: the "Pregenerated Object LOD" option (operations note).
- The Fallen World list keeps its LOD plugin parked (`FallenWorld Lods.esp.bak` in FallenWorld Resources). HD LOD Textures/FOLIP/FallenWorld Resources already cover LOD textures, so the HD Overhaul "LOD Textures" file was added disabled (100% overlap). If LODs are regenerated, mind the tail rule.

## E. Rules for future work

1. Insert new plugins BEFORE `FallenWorld - Before Generation.esp`; record-only patches may sit after. Never put a cell/worldspace/previs-touching plugin after the previs winners.
2. Check settlement CELL/WRLD/previs edits against the winners of the tail before enabling; tail winners must never win quest/dialogue/scene records.
3. New BA2s go into archives.txt.
4. For a settlement mod: prefer no-world-edit variants, strip stale NAVI/SCOL at the binary level, load it before the tail. Never ship a WRLD override without MNAM (operations note).
5. AIO update: update Shared Resources with it, re-verify the tail, stay far from rebuilt settlements in the save. A successor by Tenhats & Aurie was announced on a future page.
6. `FakeInterior_RebuildPatch.esp` loads after both groups of its masters.
