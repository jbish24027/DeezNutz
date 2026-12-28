# Batch plan 2026-12-19: Open Shaders / Lumina / small add-ons (PLAN ONLY)

Status: looked inside all 24 archives, checked Nexus pages and the AZURITE E11 TEST profile. Nothing installed.
Archive listings were saved to a scratchpad only; re-list with 7z if needed.

## What the profile has today (AZURITE E11 TEST)
- Shaders: Bottled Shaders (CS 1.9.0 base) + Effects 11 NAT + ReShade Picta preset. Game 1.6.1170.
- Lighting: Lux family, 60 enabled mods with "Lux" in the name, including `Lux (main) - Portal Strict`. ISL Helper on.
- Helios 1.01 (July). Responsive Grounds 3. MMSF, Luma Utility, XEMI Util, Light Placer, SKSE Menu Framework, Particle Patch, Embers XD all present.
- Not found by name: Dynamic Cubemaps Complete Addon main file (168378), Window Shadows Ultimate, any 4thUnknown mod.

## Step 1: small, low-risk (can go on AZURITE as-is)
| Download | Type | Notes |
|---|---|---|
| Responsive Grounds 4.0 | update 3 -> 4.0, FOMOD (Core / Riften Leaves / Green Leaves / Leaf Brightness) | DLL only, no plugin |
| HQ Textures for Responsive Grounds PBR Default | overwrite above Responsive Grounds | 1 mesh + PBR textures |
| Responsive Foliage 2.1 | new, DLL + hkx + sounds | needs SKSE Menu Framework (have) |
| STB Floating Damage 1.2 | new, DLL + interface | check for another floating-damage mod first |
| MMSF 2.1.0.0 | update (MMSF.esp + 00_MMSF.dll + scripts) | check which mods depend on MMSF before swapping |
| Dynamic Wind for Diverse Windmill Sails | config only | base installed |
| Dynamic Wind for Aspens Ablaze Anim Seasons 2x | config only | confirm installed Aspens variant is the Seasons 2x one |
| Diverse Dark Elf Lanterns PBR | PBRNifPatcher jsons + textures | user reruns PGPatcher after |
| Caenarvon Patch (cubemaps) | textures | Caenarvon cosplay installed; odd folder name `cubemap - __` to check |
| 4thUnknown Patch (cubemaps) | textures | no 4thUnknown mod found by name; check texture folders, likely skip |

## Step 2: lane switch (NEW profile copied from AZURITE E11 TEST)
- Open Shaders 2.27.0: full replacement for Community Shaders / Bottled Shaders. Already contains Post Processing, Physical Sky, Exponential Height Fog, Effects 11, Sky Sync, Skylighting, Cloud Shadows, Terrain Helper.
- So the three standalone downloads (Post Processing 1.0.1, Physical Sky 0.2.1, Height Fog 2.0.0) are for plain CS and should NOT be stacked on Open Shaders. Keep archived.
- Azurite III CS 1.2.3 (FOMOD; Azurite III CS.esp, optional Darker Nights / Reduced Bloom): its requirements are all inside Open Shaders. Check WTHR overlap with Azurite Enhanced + Alluring Sunsets; Azurite Seasonal patch (REGN only) should survive but must be re-read.
- Kovir preset: made for Open Shaders 2.24; ships SettingsUser.json + EditorSettings.json that would overwrite personal settings (upscaling!). Merge, do not blind-copy.
- Helios 1.01 -> 2.01: now has DLLs + `Helios_Azurite III.esp` weather patch. Azurite Seasonal patch reuses 34 Helios interior lists -> re-verify/rebuild.
- Lumina 1.0.4 + Lumina Patches 1.0.1: REPLACES Lux. Page lists Lux and Portal Strict as not compatible, ISL Helper as semi. Means turning off the Lux family (60 mods) and scanning every plugin that has a Lux master (e.g. Requiem - Lux Patch, Authoria patches). Lumina.esp goes late: after weathers, above the Authoria - Outputs block. Patch FOMOD: pick only for installed mods (JK's, Capitals and Towns, CC homes, etc.).
- Dynamic Window Shadows 1.0.3: needs Open Shaders + Helios 2. FOMOD: light intensity 0.15 / 0.5 / 1.0, optional Cinematic Sun Positioning. Check against `Authoria - CS Light - Interior Windows`.
- Interior DALC Fix 1.0.1: DLL. Recommended by Lumina. A disabled `DALC Fix Preset` exists; check it is not doubled.
- Turn off in that profile: Bottled Shaders + its upscaling runtime, E11 NAT mods, ReShade Picta preset (if Kovir look is wanted clean).
- User-run afterwards: PGPatcher, Reqtificator (Lumina edits cells/lights), DynDOLOD only if exterior lights changed.

## Step 3: Windows and Doors NG (separate trial, last)
- Install only `Live 1.0.20` (SeamlessSkyrim.dll, no plugin). `Source` and `Patcher Kit` are for patch authors, not for installing.
- Author: use a separate profile and a new save; city overhauls and replaced building meshes can break the view. This list has heavy city overhauls, so expect gaps. Game 1.6.1170 is inside the supported range.

## Required-integration check (AGENTS.md)
- Eleonora voice, HIMBO/UBE: not applicable (no dialogue, no armor).
- Requiem: only Lumina matters (replaces what `Requiem - Lux Patch` covered). Check during step 2.
- Seasons: Aspens config variant; Azurite Seasonal patch re-check after Azurite III CS + Helios 2.

## User decisions
- 2026-12-20: SKIP Physical Sky ("basically its own weather mod"). Do not install the standalone, and keep the Physical Sky feature inside Open Shaders turned OFF (also check the Kovir preset does not switch it on). Azurite stays the weather.

- 2026-12-20: step 2 goes on a NEW profile named exactly `LUMINA` (copy of DEEZ CS NUTZ - AZURITE E11 TEST). AZURITE stays untouched as the fallback.

## Open decisions
1. New test profile for step 2 (recommended) or change AZURITE in place.
2. OK to drop Lux for Lumina in that profile.
3. Try Windows and Doors NG at all, given the city overhauls.
