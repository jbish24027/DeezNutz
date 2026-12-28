# Fallen World FO4 — 2026-11 State (what the instance is now, what is owed)

**Class:** ARCHIVE field note. Snapshot of `D:\Fallen World` as of 2026-11-07, after the 2026-10-30 Wabbajack reinstall and a week of install sessions (2026-10-31 .. 2026-11-07). Transferable mechanisms are in the topic notes; this file is state and open items only. Older archive: [FALLEN_WORLD_2026_07_02_SESSION_LOG.md](FALLEN_WORLD_2026_07_02_SESSION_LOG.md). Topic notes: [FALLEN_WORLD_FO4_PROFILE_OPERATIONS.md](FALLEN_WORLD_FO4_PROFILE_OPERATIONS.md), [FALLOUT4_2K_FACE_STACK_GUIDE.md](FALLOUT4_2K_FACE_STACK_GUIDE.md), [FALLOUT4_BODIES_HAIR_AND_PHYSICS.md](FALLOUT4_BODIES_HAIR_AND_PHYSICS.md), [FALLOUT4_SETTLEMENTS_AND_WORKSHOP.md](FALLOUT4_SETTLEMENTS_AND_WORKSHOP.md), [FALLEN_WORLD_REBUILD_PREVIS_ARCHITECTURE.md](FALLEN_WORLD_REBUILD_PREVIS_ARCHITECTURE.md).

## What the instance is (2026-11-07)

- MO2 2.5.2 portable, profile `Fallen World`, game `Fallout4.exe` 1.10.163, ~938 active plugins, 241/254 full slots, ~668 modlist lines before the additions. Pillar: Fallout Anomaly (FaceGen Output Fallout Anomaly mod routed via profile `custom_overwrites`). Body: CBBE (BodySlide preset KillerCurves_Alice_CBBE, output mod `FallenWorldBodyslide`), Legs For Days skeleton, OCBP Physics 2.2.5 (OG) with the MTM preset, FSMP for hair/cloth. Survival difficulty (`iDifficulty=6`).
- July work (profile DEEEEZNUTZ, Fusion Girl, X-SENSUOUS, RFF, CoTaP patches, SS2 patches, OCBP fixes) was wiped on 2026-10-30; the post-reinstall equivalents were rebuilt.
- The user plays; Claude never launches the game. Nothing below the "installed" line has been seen running except where stated.

## Installed since the reinstall, by date

- **2026-10-31:** Halffaces (53 standalone HF mods above the merged pack) + Vtaw wardrobes with 21 balance/crafting ESLs (`FW Vtaw ...`); CoTaP cds74 2K face stack and `FW CoTaP Race Patch`; batch of 34 (FSMP framework, Community Shaders 0.4.1, Dynamic Cubemap F4, Runtime Database, Dear Modding UI, hair packs, Asian Face + HPF REDUX patch, TeoB eyes, Casdin outfit + `FW Casdin Heather Outfit Patch.esp`); NGE + VELDT patch; first launches at 14:07 and 18:28.
- **2026-11-01:** batch of 17 (13 F4SE DLL mods, Explosion VFX Pack, carpets, boulder, Furout Border Collie files); Precombine And Previs Guardian - RD; prewar floor fall-through chase (solved 2026-11-02, Uneducated Shooter height fix).
- **2026-11-02:** 3BBB + Legs For Days (3BBB retired 2026-11-05); armor/body physics audit; FW SMP Cloth Armor v1; MTM OCBPC preset; OCBP 2.2.5 OG.
- **2026-11-05:** FW SMP Hair working stack merged (12:03); cloth armor v2; Open Animation Replacer F4 + animation batch; MOFAM-style building texture stack + ENB complex parallax; SS2 3.8.1a + ~54 add-ons + compat patches; PaTRaN face patches; True Third Person; Fens; extras (Immersive Waiting, Upscaling Custom, Cobalt SSR, DCR, Gunslicer movement, HD Letterbox).
- **2026-11-06:** VEFS missing-only facegen run (736 NPCs).
- **2026-11-07:** settlement batch + `FW Universal Workshop Menus.esp`; RadiationOverhaul 1.2.1; PrismaCrafting 1.3.0; Survival Mode Overhaul 1.11; `FW Armor DT Keywords.esp` (fixes the data-load stall); Flutter Flicker Fixer For Foliage - PRP; vanilla main-menu theme restored.

## Open items and decisions owed

1. **Verify in game (none confirmed as of 2026-11-07):** the 2K face stack and PaTRaN runtime faces; VEFS output on Fens/3DNPC female faces (watch for brownface); FSMP after the merge (hair), cloth armor v2; OCBP jiggle; OAR + animation batch (double Pip-Boy light); building textures with ENB complex parallax; universal menus and PrismaCrafting (gamepad); armor-DT keyword plugin and the loading time without the RobCo ini; Survival Mode Overhaul.
2. **Launch failure risk:** the never-launched 20 DLL mods from batches 17/34 failed to launch together on 2026-11-01 (suspect Community Shaders + ENB). The user asked on 2026-11-02 to restore everything. If a launch fails again, disable Community Shaders first. CS vs ENB: CS is inactive under ENB; whether to pursue an alternative is undecided; CS 0.5.1 is staged, not installed.
3. **Hair SMP:** 78 mains / 36 meshes not covered; generator must never rename bones or insert the chain; collisions still clip through the face in places; hair in chargen restructure unverified after the merge.
4. **Cloth armor:** capsule axes unverified; rerun `build_cloth2.py` after any BodySlide rebuild (a 2026-11-05 batch already overwrote 162 NIFs with plain output).
5. **Body:** 12 BodySlide outputs still weighted to 3BBB bones (Casdin Caravan ×5, Remnant 2 Gunslinger ×7); rebuild them non-3BBB. Move any new `.tri` from `overwrite` into the output mod.
6. **Blocked on user downloads:** OCBPC DLL (LoversLab; collisions), Scrappy Signs (SettlementKeywords.esm), Fens/VEFS pieces are done; Sierra Madre add-on skipped (no preference). CKPE stays DISABLED except for a bake.
7. **Rebuild-on-change generators (rerun when their inputs change):** `FW Universal Workshop Menus.esp` (any workshop mod), `FW Armor DT Keywords.esp` (any armor mod/winner), `FW PaTRaN Face Patches` (any face winner), `FW CoTaP Race Patch` (Frozen_Fixes/CoTaP/LMCC updates), `FW SS2 Compatibility Patches`, `FW Casdin Heather Outfit Patch`, FW SMP Cloth Armor, FW Vtaw patches.
8. **Diagnostic leftovers:** FW Floor Probe mod (disabled), `Fallen World - Floor Test` profile, ~5 GB of archived hair diagnostics under `__claude_stage\backups\fwsmp-diagnostics-20261105-*` (deletable), mulch-mound ESL (kept: real fix), Precombine Guardian (kept).
9. **Left as-is by choice:** Sanctuary lawn grass clipping (NGE does not cover it; user wants dense grass); Pulowski Protocol (re-enabled by the reinstall); Appletree orchard sacrificed in July (not reinstalled).
10. **Version drift:** Rebuild AIO 1.3 vs 1.4.1; FSMP "For IB" build off; Floating Subtitles NG-only (off).

## Useful locations

- Profile backups: `profiles\__claude_backups\` (`{modlist,plugins,loadorder}.txt.before-<batch>-<date>`), per-file `.bak-<tag>` in `profiles\Fallen World\`.
- Generators and staging: `D:\Fallen World\__claude_stage\tools\` (vtaw_patch.py, hf_compat.py, wsmenu\, armordt\, fwsmphair\, fwsmpcloth\, patran_patch.py, ss2_compat_patch.py, fens_forward.py, race_merge.py, casdin_heather_patch.py); BodySlide staged copies `__claude_stage\bodyslide`, `bodyslide_ss2`.
- Reports: `__claude_stage\vtaw_balance_report.csv`; Codex notes `D:\FALLEN WORLD\Codex Notes\` (floor diagnosis, SS2 plan `ss2-plan-20261102\PLAN.md`, smp-review `HANDOFF.md`); SS2 guide zip in Downloads (`SS2 Guide`).
- Save position reader: global data type 1 in the save header (script in the session scratchpad, not kept).
- Another agent (Codex or a second Claude session) usually works the same profile; re-read before writing.
