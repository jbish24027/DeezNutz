---
name: batch-plan-20261219-open-shaders-lumina
description: 2026-12-20 LUMINA profile BUILT (Open Shaders 2.28 (updated same day) + Luma Utility 2.1.0.0 (LUMINA only) + Azurite III CS + Kovir + Helios 2.01 + Dynamic Window Shadows + small mods). Lumina itself NOT installed because Lux.esp is a master of 439 plugins. Untested in game.
metadata:
  node_type: memory
  type: project
  originSessionId: 6d2ba7a0-75dd-4899-aa4c-df2e296c89f9
  modified: 2026-12-20T12:00:00.703Z
---

Full note: `D:\1. MOD STUFF\authoria-repo\notes\visuals-and-performance\LUMINA-PROFILE-BUILD-20261220.md`. Tools: `C:\1. AUTHORIA\_tools\lumina\`.

- Profile `LUMINA` = copy of AZURITE E11 TEST; MO2 selected_profile = LUMINA. Bottled Shaders, E11 NAT, SH2, ENB Extender, ReShade off; Lux still ON.
- **Lux cannot be disabled**: Lux.esp masters 439 active plugins incl. ~100 Authoria patches, RFTI, Synthesis Worldspace, PG_1, FWMF. Only route for Lumina = keep Lux as master, Lumina after it, plus a built patch that turns off Lux's lights. Own session, user decision owed.
- **Lane state trap**: `overwrite\SKSE\Plugins\CommunityShaders` + `overwrite\ShaderCache` are shared by all profiles. Bottled copies parked in `C:\1. AUTHORIA\_lane-state\bottled-20261220`. Before the user plays AZURITE/Picta again I must run `_tools\lumina\cs_lane_swap.py to-bottled` (ask which profile they are about to play).
- Open Shaders facts: presets live in `Presets\<pack>\` (Baseline packs stack, last wins; one active scene pack); `Overrides\<Mod>_<Feature>.json` merges on top; "Disable at Boot" block in SettingsUser.json turns features off. Settings mod: `Authoria - Open Shaders - LUMINA settings`.
- User choices: Physical Sky SKIPPED (off at boot); Snow Cover on with the weather-only snow line carried from Bottled; Creature Motion spiders only ("not positive").
- Owed: first-launch check of OpenShaders.log + saved settings; user PGPatcher run; Windows and Doors NG decision; Lumina decision.
- Related: [[azurite-e11-test-profile-20261030]], [[helios-interior-weather-twins]], [[cs-aio-build-update-traps]], [[cs-snow-cover-melt]].

- **PGPatcher target trap (12-20)**: LUMINA has its own output mod `Authoria - PG Output - LUMINA`; PGPatcher 1.2.0 settings.json now points there. Before the user runs PGPatcher for AZURITE/PICTA/PBR/Astralite/Preset Studio I must run `_tools\lumina\pg_output_setup.py target pbr`. PBR output backup in `_lane-state\pg-output-pbr-backup-20261220`; after the first LUMINA run check the PBR folder still has 28,078 files, then offer to delete the backup.

**20 Dec 2026:** user: LUMINA starts and gets into the game ("Yes, it works"). My log read of OpenShaders.log / saved settings is still not done.

**20 Dec 2026 later:** log reads DONE over 3 launches. Open Shaders rejects `ShadowFixes.dll` (mod `Shadow Fixes - SKSE` off in LUMINA) and its first run RESETS hand-set `Disable at Boot` switches (re-set after launch 1 and they stick). PureDark AIO Build 20 OFF in LUMINA (user expected a clash; it caused the jitter-hook error); Open Shaders does DLAA + DLSS-G 2x frame gen itself. Bloom lowered + Lens Flare off via override `Presets\Kovir OS  2.24.0\Baseline\PostProcessing.json` in the settings mod. `DWS_Image Space.esp` placed after Helios_Azurite III. User 12-20: 'lumina looks good but open shaders is a bitch' (what annoyed them: not yet said).
