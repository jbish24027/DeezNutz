---
name: bottled-shaders-switch-20260924
description: "Bottled Shaders 1.0.0 (Nexus 192816) is the LIVE renderer on the CS profiles since 2026-09-24, replacing the 08-24 CS AIO (kept disabled as rollback); how the local edits were forwarded, what is parked, why Screen Space GI and Reverse Z are disabled at boot for the first launch, and the moved-schema blocks to re-pin after it | UPDATED 2026-09-30 to 1.0.4: volumetric-ray clamp adopted upstream (local edit retired), SnowCover edits carried, Upscaling parked again, 10 Feature ini versions bumped, settings ritual owed at launch 1"
metadata:
  node_type: memory
  type: project
  originSessionId: 44b7cfb5-b3c6-4d20-af39-2729433b285f
  modified: 2026-09-25T21:42:31.365Z
---

Bottled Shaders = the same fork the AIO dev builds came from, now a Nexus release. Full CS replacement
("don't have both installed"). Folder `[NoDelete] Bottled Shaders` (424 files, DLL 1.9.0.0), its own
`LOCAL-SHADER-EDITS.md` is the authoritative ledger. Backups `_backups\2026-09-24 - Bottled Shaders switch`.

Diff facts vs the AIO 08-24 (agent-verified by md5): 49 added / 71 removed / 136 changed. Dropped
features: Sky Gradient, Specular Antialiasing, Screen Space Reflections, NRD, Procedural Grass. Added:
Foliage Lighting, Footstep Particles, Procedural Sun, Reverse Z-Buffer, native sky scattering in the DLL
(Effects 11 gained SkyScattering.hlsli). Grass Optimizations (18 keys) and Snow Cover (4 keys) schemas
IDENTICAL to the saved blocks. Key sets MOVED for Light Limit Fix, Grass Lighting, Screen Space GI (Bottled
4-2-0 is OLDER than the AIO's 5-1-0), Volumetric Lighting, Wetness Effects, Sky Sync; Unified Water and
Water Effects saved keys have no owner. No fire melt (zero strings). The `frac(hue*2)` foliage branch is
still there but never runs: grass AND tree tint are 0 in all six worldspace configs (the AIO configs on
disk already had both at 0 - the old ledger's "grass tint 1" line was drift).

Forwarded: `Skyrim.dds` valley clamp (copy, upstream unchanged); `ApplyVolumetricRaysPS.hlsl` clamp on
its MOVED line 81 (copying the AIO file would delete the sky-scattering path the DLL binds); the six
jsons re-pinned by VALUE edits inside Bottled's 29-key files (9999999 snow line, tints 0,
`Shaders/SnowCover/default/main` textures). `Shaders\Upscaling` + `Features\Upscaling.ini` parked
(`_backups\2026-09-24 - Bottled Shaders Upscaling parked`) + JSON lock, same as 09-02.

**Settings pre-launch (the only safe edits = inside verified-identical blocks):** `Disable at Boot` =
HDRDisplay, UnifiedWater, Upscaling, **ScreenSpaceGI** (moved schema -> the saved off-block would be
rejected wholesale and SSGI would run ON = the proven exterior colour-cast cause), **ReverseZ** (first
launch only; DSFG's depth-copy shaders come from a non-reverse-Z branch - enable later as an A/B, needs a
restart and invalidates the shader cache). `SettingsDefault.json` and `overwrite\ShaderCache` moved aside.

**Launch 1 (2026-09-25) settled the settings question: NO re-pin needed.** The 1.9 loader logged "Found
older config for version 1-8-0-0; upgrading to 1-9-0-0" and MIGRATED every moved-schema block instead of
rejecting it - zero "Invalid settings for" lines; the regenerated `SettingsUser.json` keeps `EnableContactShadows`
false inside the new 1.9 Light Limit Fix key set, Grass Lighting kept its values with the 11 new keys added,
the five Disable-at-Boot entries were honoured, and Bottled wrote explicit blocks for Footstep Particles
(Enabled true, SnowIntensity 1.0, UseSnowCover true), Foliage Lighting and Procedural Sun. Screen Space GI
and Reverse Z stay disabled at boot until a deliberate A/B. The launch itself died to a GPU TDR in the
frame-gen present path (see [[dsfg-experimental-057-update-20260924]]), not to anything in Bottled: no
Bottled-compiled shader was in use yet when the GPU stalled. The disk cache was saved (3554 files) with
~3,100 permutations still to compile on launch 2.

**BLOCKER found on launch 2 (2026-09-25 16:21): Bottled cannot run this list's Effects 11 preset.** The
preset is Soul Core ENB on the Silent Horizons 2 1.10 shader core, whose four core effects (enbbloom,
enbadaptation, enbeffect, enbeffectpostpass in `[NoDelete] Silent Horizons 2 - Data\enbseries`) are
KIEFX-encrypted (file header `KIEFX`). The AIO 08-24 DLL carried ENB Extender's decryption
(`ENBExtender::InitializeKIEFXKey`, "Extracted KIEFX key from"); the Bottled Nexus DLL has ZERO KIEFX /
decrypt strings, so the D3D compiler is fed cipher text -> "error X3000: unrecognized identifier 'KIEFX'" +
"string continues past end of line", "[EFFECTS11] No preset in use" - the whole ENB-style pass (tonemap,
bloom, adaptation, postpass, the 21 Soul weather inis) is OFF under Bottled. Present on launch 1 too (same
lines at 15:02:25). Plain-text shader sets on disk: Rudy ENB (10 fx), Berserkyr (9), AMON ENB Reborn (8);
encrypted: SH2 core, Cabbage (tweaked), E L D E R. Options put to the user: (A) roll back to the AIO
(flip the two lines in the 3 CS profiles, restore `SettingsUser.json.bak-pre-bottled-20260924`, rename
`SettingsDefault.json.stale-aio0824-20260924` and `ShaderCache.stale-aio0824-20260924` back); (B) keep
Bottled and re-base Effects 11 on a plain-text core = re-tune project; (C) keep Bottled without an E11 preset
(CS Post Processing; Bottled 1.0.1 of 09-25 turns PP off by default). User's answer 09-25: NO rollback,
"just fix it"; then "i think you're wrong ... effects 11 is included in bottle build and is supposed to work
with nearly any enb effects" - re-verified 09-25 evening, the finding HELD. Facts that bound the fix: the AIO
obtained the KIEFX key by reading it OUT OF `Data\KiLoader\Plugins\KiENBExtender.dll` (strings "Extracted KIEFX
key from", "Could not extract KIEFX key from", "#error KIEFX decoding failed") = key extraction from Kitsuune's
Extender binary, NOT an API the author offers (1.4.3 exports only KiLoaderInitialize/Main/Unload +
ENBExtender_GetAutoTimeOfDayState; it imports KiLoader.dll + KiHalloc.dll and works by hooking D3DCompile inside
ENB). The Community Shaders team REMOVED this on purpose: CS Nexus sticky 2026-08-26 (SkrubbySkrubInAShrub)
"Support for ENB extender and sh2 shaders has been removed" (1.8.4 dropped every ENB reference); the official
Effects 11 page (192760, doodlum, 09-23) says "Encrypted presets: Effects 11 does not decrypt shaders ... This
includes presets built on Silent Horizons 2 - Shader Core" and "KiLoader ... must not be installed"; the old
Effects 11 page 179824 is gone from Nexus. Public source (upstream dev and InTheBottle/Bottled-Shaders dev,
ENBExtender.cpp) has zero KIEFX code - the fork's August dev builds were the last with it. A third-party "CS
1.8.4 KIEFX Decoder Patch" (Dwemer Mods 4506, RustyOldSword, 09-21: rebuilt official 1.8.4 DLL that reads the
key from the Extender file) = the removed approach, official-CS-only, useless with Bottled - never install it.
I do NOT decrypt or write plaintext copies of the encrypted shaders. Only legitimate technical lead: ENB Extender
1.6.0 (09-20) "Added compiler API to allow development of third party (developer) tools" + a 919-byte "Compiler
API Example" (new exports, undocumented - the Nexus article 5760 is the old GUI/HLSL doc); unknown whether it
works outside ENB or returns what Effects 11 needs (E11 parses PLAINTEXT for UI annotations and .fx.ini values,
not just bytecode), so a bridge is a long shot - needs the downloads (ask first). Bottled 1.0.1 (09-25) changelog
says nothing about it. Request draft rewritten to ask for the API route, not key extraction. Practical route that
works today: keep Soul Core's `enbseries.ini` + weather inis (Effects 11 applies those natively) and swap only the
four SH2 fx + their .fx.ini for a plain-text core, then re-tune the post chain. Interim symptom-hide: Disable at
Boot `Effects11: true`. No plain-text preset on disk targets Astralite (Rudy/Berserkyr/AMON are NAT lists).

**Extender 1.6.0 compiler API, read 09-25 (files in Downloads; extracted to scratchpad `x/ext160`, `x/apiex`):**
`KiENBExtender.dll` 1.6.0 exports `ENBExt_Compile(CompileFileIndex, ID3DBlob** code, ID3DBlob** errors)`,
`ENBExt_RegisterForENBCompileCallback`, `ENBExt_UnregisterFromENBCompileCallback` (example `API.hpp`: link via
GetModuleHandleW(L"KiENBExtender") + GetProcAddress "after the Extender has been loaded (e.g. in the SKSE PostLoad
callback)"; file index enum None/PreProcessing/DepthOfField/Bloom/Lens/Adaptation/MainProcessing/PostProcessing/
SunSprite/Underwater). New strings "Running standalone initialization" / "late standalone initialization" = it can
init WITHOUT ENB, i.e. built for exactly this use. It still needs KiLoader (imports KiLoader.dll + KiHalloc.dll) and
reads the game-ROOT `enbseries` folder like ENB. Bottled 1.0.1 DLL: zero `ENBExt_`/KIEFX/KiLoader strings = not
adopted. 1.0.0 -> 1.0.1 archive diff: 0 added / 0 removed / 41 changed (DLL, pdb, translations, Effects11.ini +
9 other Feature inis, ~25 shaders incl. Effects11 CopyPS/DownsamplePS, Sky, Lighting, LLF, ProceduralSun, height
fog, motion blur); NOT changed: ApplyVolumetricRaysPS.hlsl, the SnowCover worldspace jsons, Skyrim.dds = our local
edits carry over untouched. Update still needs the settings ritual (Feature ini versions bumped).

**Never** enable the standalone Effects 11 192760 or Grass Optimizations 188628 over Bottled: E11's two
volumetric-ray shaders are OLDER (no SkyLitFraction / clouds-scattering path the Bottled DLL expects,
same ini version so no warning), GO lacks the REVERSE_Z branches (inverted occlusion culling if Reverse Z
is on). Those twins + `[NoDelete] Community Shaders` 1.9.1 are the dormant official-CS fallback only.

Bottled's DLL still probes `Data/SKSE/Plugins/SkyrimUpscaler.dll` (13 literal plugin paths) and never
names DynamicShaderFrameGen.dll - the DSFG rename rule is unchanged.

Related: [[cs-aio-build-update-traps]] (the settings rules still hold), [[dsfg-experimental-057-update-20260924]],
[[grass-dense-far-plan-20260924]], [[batch-install-20260924]].


## 1.0.4 installed 2026-09-30 (archive `Bottled Shaders 192816 1.0.4 2026-09-29T15-16Z FpnkHZjR4.7z`)

Diff vs installed 1.0.0: 330 same, 74 changed, 24 added (the whole `Shaders\Upscaling\*` + `Features\Upscaling.ini` set,
lensflare, flareocclusion, sunraysps, lodshadowcapture), 0 removed. Ritual done: full 1.0.0 folder backup
`_backups\2026-09-30 - Bottled 1.0.0 pre-1.0.4`; the 7 hand-edited SnowCover files (Skyrim.dds + six worldspace jsons)
are UNCHANGED upstream (1.0.4 stock == the .bak-stock-bottled100 copies by md5) so the live edits stayed;
`ApplyVolumetricRaysPS.hlsl` 1.0.4 stock already contains the `max(0.0, ...)` clamp on line 81 = the local edit is
RETIRED and its stale stock backup removed; Upscaling parked to `_backups\2026-09-30 - Bottled 1.0.4 Upscaling parked`
(20 files); overwrite `SettingsDefault.json` and `ShaderCache` moved aside as `.stale-bottled100-20260930`;
SettingsUser.json and the Disable-at-Boot lock untouched. Feature ini versions bumped: DynamicCubemaps 2-6-0,
Effects11 1-0-1, ExponentialHeightFog 1-4-0, ExtendedMaterials 1-6-0, HDRDisplay 1-2-2, LightLimitFix 3-4-0,
ScreenSpaceGI 4-3-0, Skin 0-2-1, SnowCover 1-3-0, TerrainShadows 1-3-0 (Grass Optimizations, HairSpecular,
Skylighting, TerrainBlending, TerrainVariation, Wetness changed content, same version). Changelog 1.0.1-1.0.4:
parallax shadows option, new shader cache system, grass-optimization crash + disappearing-grass fixes, new Effects 11
UI with preset saving, sun/moon godrays, heightmap sunlight occlusion, SLF flicker fix, cheap distant LOD shadows.
FIRST LAUNCH UNTESTED: launch once, quit, then edit only inside full blocks ([[cs-aio-build-update-traps]]).
