---
name: grass-lod-generation-project-20260926
description: "The user's chosen fix for far-grass cost (2026-09-26): keep NGIO 100000 + full density and generate Grass Optimizations LOD meshes (_LOD1 crossed planes + atlas) with the DynDOLOD TEST build; step sheet GRASS-LOD-GENERATION-20260926.md; user runs TexGen/DynDOLOD, agent installs; state and caveats"
metadata:
  node_type: memory
  type: project
  originSessionId: 44b7cfb5-b3c6-4d20-af39-2729433b285f
  modified: 2026-09-26T10:31:20.600Z
---

User's words 09-26: "i said i wanted to rerun the tools for this anyways. this should have been the first thought" -
when the user has said the LOD tools are due a rerun, the DynDOLOD route comes FIRST, before settings tweaks.

**Route:** DynDOLOD test build (DynDOLOD.x64.exe + TexGenx64.exe dated 2026-09-25 + Edit Scripts, from the
dyndolod.info Test Versions Mega folder) laid over release Alpha-211 (Nexus 68518 file 798219, 36.4 MB; installed
today Alpha-205 at `C:\1. AUTHORIA\tools\DynDOLOD`). TexGen_SSE.INI `CSGrassOptimizations=1` + HD Grass with
Direct 0 / Ambient 100 / Smoothness 0. DynDOLOD_SSE.ini `CSGrassOptimizations=1` +
`CSGrassOptimizationsBillboard=DynDOLOD_flat_2x2plain_lod.nif`, Advanced mode, "Create assets for CS Optimized
Grass" (replaces classic grass LOD; GO author says regenerate WITHOUT old grass billboards). Output: atlas texture,
updated full grass NIFs, updated _LOD0 where present, NEW _LOD1 under `meshes\LOD\Grass`. Then Grass
Optimizations EnableMeshLOD true (thresholds 8/4 px), NGIO stays 100000 / fade 0 / DynDOLOD-Grass-Mode 0.

**Facts for the run:** CORRECTION 09-26: the previous outputs were the LIST AUTHOR's Nexus 170235 uploads (generated 2026-07-20 on their machine, Alpha-205, High rules, ULTRA tree LOD, Candles/FXGlow/Windows, occlusion 3/100/-Flat +Border, seasons, large-ref workarounds; DoGrass=1 in the preset but no grass LOD pass in the log); nothing was ever generated here. The author's GUI state survives in Presets\DynDOLOD_SSE_Default.ini (carried over; includes OutputPath=D:\Dyndolod Output\ and all 63 worldspaces) so the GUI opens pre-filled. Seasons WIN/SPR/SUM/AUT (~1051-1055 files each in
`Authoria - Dyndolod Output`, 6982 files; `Authoria - TexGen Output` 9871 files; outputs at the top of
modlist.txt, `Authoria - Outputs` block rules apply); DynDOLOD half took 2 h 33 min. DynDOLOD_SSE.ini has 11
customised keys vs the 205 archive (classic grass-LOD brightness Top/Bottom RGB + ComplexGrass ones) - re-apply
after the update. TexGen_SSE.INI unmodified. Winning grass textures: 132/224 at 2048x4096, 7 at 4096x8192 ->
sheson warns TexGen HD Grass gets MUCH slower with large textures. Resources SE already Alpha-59 (current);
DLL NG Alpha-41 installed, Alpha-43 available (09-09). Companion caveats: two GO users report periodic freezes
with Mesh LOD ON (fallback = EnableMeshLOD off, meshes unused); unknown whether the CS route needs the grass
cache during generation (keep the five seasonal caches enabled) and whether seasonal grass texture swaps survive
the atlas rewrite (check a winter cell first launch).

**Status 09-26 (later):** step sheet written (`GRASS-LOD-GENERATION-20260926.md`). Alpha-211 INSTALLED over a
full tool-folder backup (`_backups\2026-09-26 - DynDOLOD 205 pre-211`, 2294 files); GUI state files
(DynDOLOD.ini, TexGen.ini) restored, the 11 grass-brightness keys re-applied (11/11), CSGrass lines added under
[DynDOLOD] and [TexGen]. `DynDOLOD_flat_2x2plain_lod.nif` exists NOWHERE (not in 211, not in Resources Alpha-59)
-> it ships in the test build's Edit Scripts. **Test build INSTALLED 09-26 06:15** (user's yes; "Test Versions.zip"
95.4 MB via the browser pane -> Downloads): DynDOLOD.x64.exe + TexGenx64.exe copied under the MO2 names
DynDOLODx64.exe / TexGenx64.exe (211 release copies kept as `.211` in the backup folder), Edit Scripts overlaid
(3 LODGen exes, 6 GLSL shaders, the 2x2plain template; NO inis, so the grass lines + 11 keys survived). Test exes
report 3.0.0.211 too. **TexGen then REFUSED: "Installation Error. DynDOLOD Standalone might have been installed
over an older version. Unpack into a new and empty directory."** - laying 211 over the 205 folder trips
DynDOLOD's own leftover check (dyndolod.info/Updating: always a new/empty folder; carry over only the last
generation's settings + custom presets + customised ini values). `mv` of the folder was REFUSED by Windows
(handle on the folder, cause unknown), and the script kept going -> double overlay + duplicated grass lines +
mixed CRLF/LF. Fixed by PRUNING in place: every file not in {211 archive, test build, carried settings} deleted
(1267 removed, 1035 kept = exactly the fresh set), old logs + Cache + Configs gone, carried over DynDOLOD.ini,
TexGen.ini and Presets\DynDOLOD_SSE_Default.ini + DynDOLOD_SSE_TexGen.ini, grass lines deduplicated and both
inis normalised to CRLF. TOOLS READY AGAIN (09-26 ~06:40) - retry TexGen. If the same error returns, the file
set is not the cause: close MO2 + any Explorer window on the folder, rename it aside and unpack fresh. LESSON:
never lay a DynDOLOD archive over an existing tool folder; unpack fresh and copy settings in.
Baseline to beat: 41-42 fps at Helgen, 25 in heavy areas, ~30 hitches / 10 min (launch 6). Pending in parallel:
the deformation-off sway test (plans staged) and NR 0.75 (asked, unanswered).

**Status 09-26 07:15 (TexGen DONE):** the user emptied both output mods in MO2 at 06:24-06:26 and unticked
Authoria - Dyndolod Output (no backup, nothing in the bin; fine, both get regenerated) - so the PBR profile
currently has NO object LOD and MO2 dropped DynDOLOD.esm / DynDOLOD.esp / Occlusion.esp from loadorder,
plugins and plugingroups (recorded slots: esm between PGPatcher.esp and Vanilla Eating Animation Fix.esp,
group Master Files - Visuals; esp after PG_2.esp, Occlusion.esp after Authoria - DynDOLOD PG Texture Fix -
PBR.esp, before FWMF for Fantasy Paper Maps.esp, group Authoria - Outputs). TexGen session 2 (06:39, 7.5 min)
completed with HD Grass Direct 0 / Ambient 100 / Smoothness 0 confirmed in the output's TexGen_SSE.ini copy;
installed into Authoria - TexGen Output (10954 files, 2.24 GB, verified). Wizard=0 set so DynDOLOD opens in
Advanced mode. Authoria - DynDOLOD PG Texture Fix - PBR.esp UNTICKED (masters gone; it re-applied PGPatcher
MODS to 48 DynDOLOD copies because the author's output pre-dated the PBR pass - expected obsolete after the
rerun, verify on the new esm). DLL NG Alpha-41 is enough for Alpha-211 output (Alpha-43 = static linking,
threading, dup-LOD-after-load fix). NEXT: user runs DynDOLOD (Advanced; the carried preset pre-fills the July
settings incl. Ultra trees and the output path; verify, then tick Create assets for CS Optimized Grass),
then I install, tick the mod, restore the three plugin slots, flip GO EnableMeshLOD.
Do NOT let the game launch before that (missing LOD, no DynDOLOD plugins).

**Status 09-26 07:30 (DynDOLOD REFUSED, Reqtificator goes first):** DynDOLOD stopped with "Found Requiem for the
Indifferent.esp. It contains DynDOLOD.esm as a master" - see [[reqtificator-before-dyndolod-authoria]]. Only two
DynDOLOD dependants in the whole enabled set (RFTI output: 12 CONT/DOOR copies; the PBR texture fix). PBR
texture-fix MOD disabled in the PBR profile (backup modlist.txt.bak-pgfixmod-20260926). NEW ORDER: user runs the
Reqtificator (reads only plugins before its output; DynDOLOD.esm absent -> no such master; estimate ~234/254
masters), then DynDOLOD as planned, then I install + restore slots. Step sheet section 4a.

**07:35:** Reqtificator rerun SUCCESS (227 masters, no DynDOLOD master); DynDOLOD window open. Chosen 4K settings on the RTX 5090 32 GB: all worldspaces, Large OFF, Upgrade NearGrid->FarGrid OFF, tiles 2048/512/2048, rest = preset (see step sheet run log).
**08:15 DynDOLOD run 1 CRASHED** (test build): after the CS grass step + Tamriel completed, an EInvalidPointer/EAccessViolation in TwbWrldCellsData.Build while gathering CELL/LAND for DLC2SolstheimWorld, then a second AV. Not memory, not a bad LAND record (scanned), no hardware event logged. Crash logs + zip + draft forum post in _backups/2026-09-26 - DynDOLOD crash 0803 logs; failed output kept at D:/Dyndolod Output - failed 0803. Run 2 = identical settings (reproducibility). If it fails the same way: try tiles 1024/256/1024, then report to the WiP thread (user decides about posting). Background risk: the 14900K instability history (BIOS still old).
**10:15 INSTALLED - FIRST LAUNCH UNTESTED:** run 2 (identical settings) completed clean; output in Authoria - Dyndolod Output (7681 files, 28.9 GB, 145 grass _lod1 + per-model atlases), plugins restored at the recorded slots in the PBR profile, GO EnableMeshLOD=true (MinDensity still 0.35, distance 100000), PG texture fix retired (all 50 records carry MODS in the new esm), output mod UNTICKED in Main/NSFW/DEEEZ/DEEZ CS NUTZ (missing masters: PGPatcher, MagpieManor, ImprovedCompanionsBoogaloo, FA01RedcapFollower, 3DNPC) - PICTA keeps it. Raw output on D:. Next: user launches; read CommunityShaders.log (Grass Optimizations LOD mesh lines, compile errors), the DynDOLOD DLL log, and the DSFG probe/hitches vs 41-42 fps / 30 hitches; watch for the reported Mesh LOD freeze (fallback EnableMeshLOD false); check a winter cell. Then consider MinDensity back toward 1.0.
Related: [[grass-dense-far-plan-20260924]], [[dtd-replaces-dynamicsnow-20260924]], [[effects11-core-swap-20260925]].

**LAUNCH 7 (09-26 13:41-14:03) RESULT:** grass LOD meshes load and HiZ cull runs, no errors; but real fps median 26 falling to a steady 22 in the open (launch 5 floor was 26). User: fps still not great, trees still not swaying, fresnel looks weird (screenshot pending). Launch 8 staged 14:20: DTD OFF (sway A/B, plan_dtd_on.json restores) + DSFG NRRenderScale 0.75. Next: F10 overlay numbers decide the GPU levers (tile sizes 2048 -> 1024, PBR LOD, ultra trees, MinDensity).

**16:45:** fps investigation done - see [[fps-budget-4k-pbr-profile-20260926]]. KEY: the test build wrote the 145 grass atlases with ONE mip level (-m 1); re-encoded in place with texconv -gpu 0 -m 0 -f BC7_UNORM -sepalpha (originals backed up). Report to sheson in the draft. DTD still OFF (sway answer never given).
