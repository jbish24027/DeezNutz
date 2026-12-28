# LUMINA profile build, 2026-12-20

Status: BUILT, untested in game. MO2 selected profile = `LUMINA`. AZURITE E11 TEST is unchanged apart from 18 new DISABLED mod lines.
Tools: `C:\1. AUTHORIA\_tools\lumina\` (install_mods.py, setup_state.py, build_profile.py, verify.py, cs_lane_swap.py).

## What LUMINA is
Copy of `DEEZ CS NUTZ - AZURITE E11 TEST` (no saves) with the shader lane switched from Bottled Shaders + Effects 11 to Open Shaders.
**Lumina itself is NOT installed.** Lux is still on. See "Lumina blocker".

## New mods ON in LUMINA (18 + Creature Motion)
Open Shaders 2.27.0 (default build, SE/AE shader cache) · Authoria - Open Shaders - LUMINA settings · Kovir - Azurite III CS PP Preset 2.24.0 ·
Azurite III CS 1.2.3 · Helios 2.01 (+ Helios_Azurite III.esp) · Authoria - Helios Lux patches (from Helios 1.01) · Dynamic Window Shadows 1.0.3
(Normal 0.5, glow 2.5x, Cinematic sun; masks Praedy CoW, Riton Farmhouse III, Riton Solitude, Riton Whiterun II) · Interior DALC Fix 1.0.1 ·
Responsive Grounds 4.0 (Orange/Broad/Normal) · HQ Textures for Responsive Grounds · Responsive Foliage 2.1 · STB Floating Damage 1.2 ·
MMSF 2.1.0.0 · Dynamic Wind configs (Windmill Sails, Aspens Ablaze Seasons 2x) · Diverse Dark Elf Lanterns - PBR ·
CS Dynamic Cubemaps - Caenarvon Patch · Creature Motion 1.6.3 (ini: only FrostbiteSpider + DwarvenSpider on).

## Turned OFF in LUMINA (13)
[NoDelete] Bottled Shaders · the three E11 NAT mods · Silent Horizons 2 Data + Shader Core · ENB Extender (KiENBExtender) ·
ReShade DLL + Picta lane preset + Northman II preset · old Helios · old Responsive Grounds · old MMSF.
Kept ON on purpose: Skyrim Upscaler AIO Build 20 and [NoDelete] Terrain Helper (same arrangement they had beside Bottled), all Lux, all Seasons mods, DTD.

## Plugins
`Azurite III CS.esp` then `Helios_Azurite III.esp`, directly after `Azurite Weathers III - Enhanced - Azurite Sunsets patch.esp`, group Visuals - Seasons and Landscape.
Azurite III CS wins 64 WTHR + 9 IMGS over Azurite Enhanced (intended: the Kovir preset is tuned for III CS). Full-slot count stays 234.

## Settings (Open Shaders)
`mods\Authoria - Open Shaders - LUMINA settings\SKSE\Plugins\CommunityShaders\SettingsUser.json` = Kovir's file plus:
Disable at Boot: PhysicalSky, SnowDeformation (DTD owns deformation), FurShells, HDRDisplay, ReverseZ. Upscaling qualityMode 0, DLSS frame gen off.
Screenshot key unbound. Baseline packs: Azurite III CS, Dynamic Window Shadows, Kovir (last wins). Active scene pack: Kovir.
Snow Cover: enabled; the six tuned worldspace JSONs from Bottled carried over (snow line 9999999 both seasons = snow builds only while it
snows, then melts; grass/tree tint off). Snow Cover block AffectFloraTint 0 / AffectHavok 0 / ExpensiveFoliage 1 carried.
UNVERIFIED until first launch: whether OS accepts each hand-set key. After launch 1, read OpenShaders.log + the saved SettingsUser.json.

## Lane state (IMPORTANT)
`overwrite\SKSE\Plugins\CommunityShaders` and `overwrite\ShaderCache` are shared by all profiles. The Bottled-lane copies were moved to
`C:\1. AUTHORIA\_lane-state\bottled-20261220\`. Before playing AZURITE / Picta again run `cs_lane_swap.py to-bottled` (and `to-openshaders` to come back).

## Seasons / snow checks done
- Helios.esp 2.01 has the same 151 forms + editor IDs as 1.01, so the 34 Helios interior lists in Azurite Seasonal stay valid.
- Azurite Seasonal still wins all 81 REGN; nothing later touches them. Helios_Azurite III's 1 REGN does not overlap.
- No new missing masters versus AZURITE (header parse of all 4228 active plugins).
- First 40 modlist lines and the loadorder tail from Synthesis Gameplay are byte-identical to AZURITE; 0 ungrouped plugins.

## Lumina blocker (found 2026-12-20)
`Lux.esp` (full plugin, 53,964 records, 27,609 new) is a master of 439 active plugins: ~100 are not Lux patches (Authoria Reqtificated
patches, xEdit Output patches, Landscape patches, Lewis Fixes, NPC Appearances chain) plus Requiem for the Indifferent.esp, Synthesis
Worldspace, PG_1, both FWMF master patches. Lux Orbis: 121 dependents. Lux Via: 39. Lux cannot be disabled.
Lumina.esp is a full plugin (36,473 records: 35,351 REFR, 13,260 new) + Lumina-Resources.esp (ESL) + 2,359 Luma JSON files; 20 full slots are free.
Realistic route: keep Lux loaded as a master, load Lumina after it, and build a patch that switches off Lux's own added lights and
reverts Lux's edits to vanilla lights that Lumina does not handle. Big job, needs its own session and test rounds. Not started.

## Not installed
Lumina 1.0.4, Lumina Patches 1.0.1 (blocked, above) · Windows and Doors NG (decision owed; Source + Patcher Kit are author files) ·
Physical Sky / Post Processing / Height Fog standalone (already inside Open Shaders; Physical Sky skipped by user) · 4thUnknown cubemap patch (no 4thUnknown mod here).

## Owed
- User: PGPatcher run (Dark Elf Lanterns PBR). Reqtificator NOT needed (no gameplay records added).
- Download owed: Luma Utility 2.1.0.0 (Nexus 177961); installed is 1.7.0 from July, Helios 2.01 + MMSF 2.1 are November builds. XEMI Util is 1.6.0, check for newer (159084).
- First launch check list: shaders compile, look, Snow Cover in a snowstorm, interior windows (Dynamic Window Shadows vs Authoria - CS Light - Interior Windows doubling),
  tree sway (Open Shaders Tree Wind / Wind vs Dynamic Wind Framework), upscaler (PureDark B20 beside Open Shaders), spiders on walls.
- Integration rules: no dialogue (no Eleonora lines), no armor (no HIMBO/UBE), no Requiem records. Seasons: covered above.

## Update later on 2026-12-20
- Open Shaders 2.27.0 -> **2.28.0** (same FOMOD choices; old folder removed, archive still in Downloads). New beta features in 2.28: Physical Snow, Screen Space Physical Particles (leaves, blood), Extended Horizon (replaces Horizon Fix). Left at their defaults; watch them on first launch.
- Dynamic Window Shadows 1.0.3 -> **1.0.4**: only adds a Skyking Farmhouses mask (mod not installed here), installed files identical, folder renamed.
- **Luma Utility 2.1.0.0** in its own folder, ON in LUMINA only (needs MMSF 2.1+); old Luma Utility 1.7.0 stays for the other profiles.
- Open Shaders changelog links are all GitHub issues, no extra downloads. XEMI Util 1.7.0.0 exists (installed 1.6.0.0), optional.
- Script: _tools\lumina\update_20261220b.py. Backups: modlist.txt.bak-lumina-20261220b in every profile.


## PGPatcher output + stray plugin (2026-12-20, later)
- `DWS_Image Space.esp` (ESL, 1 IMGS + 3 VOLI overrides of Helios.esp) was missed in the build; MO2 parked it below Outputs. Now active directly after Helios_Azurite III.esp, group Visuals - Seasons and Landscape.
- LUMINA has its OWN PGPatcher output: mod `Authoria - PG Output - LUMINA` (seeded with a copy of the PBR output so PGPatcher.esp / PG_1 / PG_2 keep their slots), directly above `Authoria - PG Output - PBR` (off in LUMINA). Added switched off in all other profiles.
- PGPatcher 1.2.0 `cfg\settings.json` output dir now = the LUMINA folder. **Before a PGPatcher run for any other PBR profile run `_tools\lumina\pg_output_setup.py target pbr`** (and `target lumina` to come back).
- Backup of the shared PBR output (28,078 files, 6.5 GB): `C:\1. AUTHORIA\_lane-state\pg-output-pbr-backup-20261220`. Delete once the PBR folder is confirmed intact after the first LUMINA run.


## First LUMINA PGPatcher run, 2026-12-20 10:50
- Ran clean into `Authoria - PG Output - LUMINA` (28,136 files, 24,227 meshes); shared PBR output untouched (28,078 files). 52 dark elf lantern meshes now use the new PBR textures.
- 6 log errors (Ophelia ring mesh, 2 Inigo _m textures, 3 weight-variant mismatches: Val Serano x2, Gore amulet), none from today's mods.
- Output mod had been unticked for the run, so MO2 pruned PGPatcher.esp / PG_1 / PG_2 from plugins, loadorder and plugingroups. Restored at AZURITE's slots with `_tools\lumina\pg_restore_slots.py`; mod re-ticked. Backups `*.bak-pgrestore-20261220`.


## First launch 2026-12-20 10:53: Open Shaders refused to load
- OpenShaders.log: `Incompatible DLL Data/SKSE/Plugins/ShadowFixes.dll detected (superseded by the built-in shadow engine fixes)`. Mod `Shadow Fixes - SKSE` switched OFF in LUMINA only (backup modlist.txt.bak-shadowfixes-20261220).
- Open Shaders 2.28 reject list (from the DLL): AELAS, DripSim, DripSimRain, DynamicWetness, EVLaS, HorizonFix, MARA, NVIDIA_Reflex, NativeMeshLightFlickerFix, NativeWaterLightStabilizer, SSEReShadeHelper, SSEShaderTools, ShaderTools, ShadowFixes, SkyrimDiag, SkyrimUpscaler, TAASharpen, intellightent-ng, SexLabUtil, skyrim-runtime-extender\reversed_z. Only ShadowFixes was present in LUMINA.
- PureDark AIO Build 20 ships `SkyrimUpscalerNew.dll` (not the listed name), so it is not rejected by name; whether it works beside Open Shaders is still untested.
- Presets were read fine (6 packs, active Kovir; Azurite III CS + Dynamic Window Shadows + Kovir baselines loaded). Settings acceptance still unverified: needs a second launch.
- MMSF, LumaUtil, XEMIUtil, Heliosphan, Interior DALC Fix, Creature Motion, STB Floating Damage logs: no warnings or errors.


## Second launch 2026-12-20 11:02: Open Shaders loaded
- 2 errors: Effects 11 has no preset (expected, E11 unused) and `Legacy jitter/SetCameraData functions do not match the verified binaries; camera-projection adapters not installed` (likely PureDark's hooks; effect unknown).
- Presets applied (pipeline PostProcessing, active Kovir). Snow Cover loaded, my Snow Cover block and the six worldspace files survived. Upscaling qualityMode 0 kept. HDR output stayed SDR (sRGB). Shader cache used precompiled shaders, 0 failed.
- Open Shaders REWROTE SettingsUser.json in the settings mod (bootPreferencesVersion 1) and reset my five Disable at Boot switches to false: Physical Sky, Snow Deformation, Fur Shells, HDR Display, Reverse Z all loaded. Re-set SnowDeformation + PhysicalSky to true after the launch (`_tools\lumina\reapply_boot_switches.py`); whether it sticks is unverified. If not, toggle them in the in-game menu.
- Unified Water is on (Kovir) and built 130+ worldspace caches into overwrite. Terrain Blending auto-disabled because DTD (NMN_DeformableTerrain.dll) is present.
- PureDark Build 20 ran beside Open Shaders' own Upscaling (both loaded DLSS; PureDark: native 3840x2160, frame generation on). Two upscalers at once is unproven; user look check owed.


- 12-20: user expects PureDark to clash with Open Shaders' upscaler as it did with CS. `Skyrim Upscaler AIO Build 20 (1.20.15)` switched OFF in LUMINA only (backup modlist.txt.bak-puredark-off-20261220). Open Shaders now does DLAA alone (qualityMode 0). Its frame generation is OFF (enableDLSSFrameGen false); PureDark had frame generation on, so fps may drop until that is decided.

- 12-20: user asked for Open Shaders frame generation ON: Upscaling frameGenerationMode 1, enableDLSSFrameGen true, dlssgFramesToGenerate 1 (2x; Kovir shipped 2). Backup SettingsUser.json.bak-pre-framegen-20261220. Unverified until next launch (look for 'Reflex is running via DX12' / fg status in the log).


## Third launch 11:16-11:26 (PureDark off, OS frame gen on)
- Jitter/SetCameraData error GONE (so PureDark was the cause). Only error left: Effects 11 has no preset (expected).
- Disable at Boot for SnowDeformation + PhysicalSky STUCK this time. DLSS-G frame generation created and generating (repeated eFailReflexNotDetectedAtRuntime warnings that recover to eOk).
- User feedback: bloom on lights far too strong; a beam/ray from sun and lights toward the character's eye. Cause: Kovir 2.24 bloom values (BlendFactor 0.03, Threshold -4.18) and Open Shaders' default Lens Flare (on, ghosts; Kovir does not turn it off).
- Fix (untested): override file in the settings mod, `Presets\Kovir OS  2.24.0\Baseline\PostProcessing.json`: COD Bloom BlendFactor 0.012, Threshold 0.0; Lens Flare enabled false. Same values mirrored into SettingsUser.json active customizations (backup .bak-pre-bloom-20261220). Script `_tools\lumina\bloom_flare_tune.py`.


## Launch 4 (11:29-11:35): black / missing objects, bloom still strong

- User: bloom still a little strong; shaders constantly reloading, things black or missing.
- Log: 6 shader compile batches during ~90 s of play (135 to 313 tasks, one took 34 s), 0 failed. Disk cache used and kept between launches.
- Cause: `Menu.BackgroundShaderCompilationOnBoot` was `true` in SettingsUser.json (Open Shaders default is `false`). It skips the up-front compile and builds each shader when first drawn. It had been `true` since the first loaded launch, so it came from the settings file I built.
- Fix (`_tools\lumina\bloom2_precompile.py`): set it `false`; COD Bloom BlendFactor 0.012 -> 0.008 in both the override preset and SettingsUser. Backup `SettingsUser.json.bak-pre-bloom2-20261220`.
- Expect: one long shader compile at the main menu on next launch. Check owed.

## Launch 5 (18:13-18:19): crash during the up-front shader build

- Crash log `crash-2026-12-20-18-19-55.log`: EXCEPTION_BREAKPOINT in `nvgpucomp64.dll` (NVIDIA driver shader compiler), whole stack is driver code, no game or mod frames. 6m36s uptime, still at the main-menu build.
- Open Shaders log: build of ~3160 shaders started 18:15:22, about 475 left at the crash; many Water pixel shaders took 8-32 s each. No Open Shaders errors (only the expected E11 one).
- Cache kept the progress: ShaderCache went from ~300 to 2,704 files.
- Same driver module as the two Oct-2026 crashes in the 14900K memory note. Cause not proven; heavy all-core load is my guess.
- Change (`_tools\lumina\compile_threads.py`): `Advanced.Compiler Threads` 14 -> 8. Backup `.bak-pre-threads-20261220`. Bloom 0.008 and background compile off confirmed still set.
