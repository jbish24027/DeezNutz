---
name: bluescreen-zero-fill-20261209
description: "Windows bugcheck 0x3b on 2026-12-09 ~11:33 during a test-game launch zero-filled 19 settings inis + Root Builder BuildData.json; what was restored, what fell back to defaults, VSS recovery owed"
metadata:
  node_type: memory
  type: project
  originSessionId: 09b4bfa8-77e1-471c-8fa9-e20d3565072e
  modified: 2026-12-09T17:27:21.335Z
---

**2026-12-09 ~11:33 (event 1001 logged 11:34:32, bugcheck 0x3b c0000005, minidump `C:\WINDOWS\Minidump\120926-12140-01.dmp`)** during an unattended test-game launch (user had said keep testing, was away; said "you crashed"). Same family as [[authoria-machine-instability-14900k]]. Files being written at that moment came back all 0x00, sizes kept.

**Symptom chain afterwards:** game never launches; MO2 log ends at "CRDW ... Waiting for all CRDW cache files to be refreshed" (red herring). Real blocker = `plugins\data\rootbuilder\C1__AUTHORIAStock_Game\1_6_1170_0\BuildData.json` all NUL. (A separate, also real, problem that day: MO2 started from a Claude shell picked up Git's `mingw64\bin\libssl-3-x64.dll` -> "Entry Point Not Found" box; runroute.ps1 now strips Git from PATH.)

**Repair done 12-09 (game + MO2 closed):** blanks copied to `C:\1. AUTHORIA\_backups\2026-12-09 - bluescreen zero-filled files\`.
- BuildData.json renamed `.CORRUPT-ALLNUL-20261209` (same as 09-01; Root Builder rebuilds).
- Restored from repo `D:\1. MOD STUFF\authoria-repo\mods` (10-22 copies, same byte size): `Authoria - MCM and INI Settings\SKSE\Plugins\` DualWieldParryingNG.ini, po3_SimpleOffenceSuppression.ini, SkyrimSoulsRE.ini, SSEDisplayTweaks.ini; `Authoria - UI Positioning\...\OxygenMeter2.ini`.
- `Moons And Stars - Sky Overhaul SKSE\...\po3_MoonMod.ini` <- same-size copy in `Rudy ENB`.
- `Skyrim Upscaler AIO Build 20 (1.20.15)\...\SkyrimUpscaler.ini` <- Build 19 Hotfix1's ini (17,245 vs lost 18,533 bytes: NOT the user's exact Build 20 settings).
- Deleted so the plugin regenerates DEFAULTS (no good copy anywhere, archives not on disk): overwrite\SKSE\Plugins\ CrashLogger.ini, DescriptionFramework.ini, PapyrusTweaks.ini, po3_ConsolePlusPlus.ini, po3_SeasonsOfSkyrim.ini, po3_Tweaks.ini; mods: Dialogue Movement Enabler, Enhanced Invisibility, Item Equip Restrictor, Main Menu Video, Parrying RPG (ParryingRPG.ini), Splashes of Skyrim inis; CRDW data_textures_.cache.

**Owed:** exact versions of those 13 files from Volume Shadow Copies ([[vss-recovery-for-unbackedup-files]]) - needs ONE UAC click by the user; shadows rotate out within days. Ask once when the user is back.

**How to apply:** after ANY reboot/crash mid-run, first run the zero-fill scan (python: files with mtime in the crash window whose bytes are all 0) over profiles, overwrite, plugins, mods, Documents\My Games\...\SKSE before launching anything. Full-mods scan takes ~2 min.

**Later 12-09:** SkyrimUpscaler.ini re-restored from SkyrimUpscaler.ini.bak-nradapter-20261113 in the same folder with mDLSSNRAdapterName blanked = exactly the lost 18,533 bytes (my inference; the Build 19 ini had turned on Dynamic MFG / HUD fix / DLSS NR and dimmed the UI, which broke the runner's console detector - lib.ps1 Test-ConsoleOpen threshold now 195, was 235). A new 'Enter Patch Mode' prompt showed at the main menu after the defaults regenerated - source not yet identified. ALWAYS check a mod folder for my own .bak-* files before falling back to another build's ini.

**Result 12-09 13:00:** game launches, hold tour clean. Regenerated inis vs lost sizes: 9 of 11 identical size (likely were defaults); only po3_ItemEquipRestrictor.ini (973 lost / 969 now) and po3_MainMenuVideo.ini (724 / 722) differ; Seasons still Season Type 5. Six mod-folder inis regenerated into `overwrite\SKSE\Plugins` instead of their mod folders. VSS recovery now matters only for those two + exact upscaler ini.

**User 12-09 on the VSS recovery of the exact pre-crash settings files: "i dont care". Do NOT ask again; nothing owed.**
