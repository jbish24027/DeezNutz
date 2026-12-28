# Local edits to Bottled Shaders 1.0.0 (Nexus 192816) - RE-APPLY AFTER EVERY UPDATE

Installed 2026-09-24 from `Bottled Shaders 192816 1.0.0 2026-09-23T14-27Z Dc5uGkmgC.7z` (file 809627),
replacing `[NoDelete] Community Shaders AIO` (the 2026-08-24 Discord dev build of this same fork, kept
DISABLED as the rollback). Bottled is a full Community Shaders replacement: never enable it together
with the AIO, `[NoDelete] Community Shaders` (1.9.1 twin), `[NoDelete] Effects 11` or
`[NoDelete] Grass Optimizations` - those three are the dormant fallback set for official CS 1.9.1 only,
and Bottled already bundles its own Effects 11 and Grass Optimizations built for its DLL (the standalone
Effects 11 1.0.0 shaders are OLDER than Bottled's and would silently break its clouds-scattering path).

The files below are HAND-PATCHED. An update overwrites all of them silently. After any update: diff
each against its `.bak-stock-bottled100` sibling and re-apply. Backups of the switch:
`_backups\2026-09-24 - Bottled Shaders switch` and `_backups\2026-09-24 - Batch install pre-state`.

## 1. `Shaders\Effects11\ApplyVolumetricRaysPS.hlsl` - negative clamp (carried from the AIO, 2026-08-11)

Line 81 (inside `[branch] if (SharedData::enbSettings.EnableVolumetricRays)`):

    stock:  ibl = lerp(dot(ibl, 1.0 / 3.0), ibl, 2.0);
    live:   ibl = max(0.0, lerp(dot(ibl, 1.0 / 3.0), ibl, 2.0));

The stock line is a 2x saturation extrapolation of the sky colour that drives channels negative. The
clamp is the only edit; it is NOT a fix for any colour cast (that was Screen Space GI - see the AIO's
ledger history). Upstream moved the line (73 -> 81) and added the SkyScattering path around it, so the
AIO's file must never be copied over this one. Effects 11 compiles this pass at every launch; no cache
clear needed for this file. Stock md5 6df8518d2a37027bf5c9864f547d717d, live 9b044ccdafcfbcf3e22a4f63f4ccefc5.

## 2. `Shaders\SnowCover\Skyrim.dds` - valley altitude clamp (carried from the AIO, 2026-08-19)

The blurred altitude map bled mountain values into the valley beside Magpie Manor. The live file is the
AIO's clamped map (md5 6b6cc8742d419007dcf0d5dcfab1bded); Bottled shipped the unclamped 08-19 map
(md5 f82aa44c6a5b798b85c956759c12f47c, kept as `.bak-stock-bottled100`). Upstream unchanged, so a
straight copy was correct.

## 3. The six `Shaders\SnowCover\*.json` worldspace configs (config, not shader)

Tamriel, MarkarthWorld, RiftenWorld, SolitudeWorld, WhiterunWorld, WindhelmWorld - values edited INSIDE
Bottled's shipped 29-key files (stock copies kept as `.bak-stock-bottled100`):

- `SummerHeightOffset` / `WinterHeightOffset` 20000 / -20000 -> **9999999** (snow only during snowfall;
  the standing choice since 2026-08-11, made so Snow Cover never paints over Unfrozen's green Dawnstar).
- `AffectGrassTint` 1 -> **0** and `AffectTreeTint` 1 -> **0** in all six (matches what the AIO configs
  actually carried on disk; with both off the `frac(hue*2)` foliage branch in `SnowCover.hlsli` line 67
  never runs, so no flora hue doubling - the shader itself is STOCK by the user's 08-24 instruction).
- `MainTexture` / `AltTexture` -> `Shaders/SnowCover/default/main` (the set Bottled ships; the shipped
  `textures/pbr/landscape/snow01` paths are not provided by this mod).

Fire melt does not exist in this build (zero fire-melt strings in the DLL and shader; removed upstream
before 08-24). `MeltingSpeed` is the seasonal melt, a different thing.

## 4. `Shaders\Upscaling\` + `Shaders\Features\Upscaling.ini` - PARKED

Moved to `_backups\2026-09-24 - Bottled Shaders Upscaling parked\`. DynamicShaderFrameGen owns the
swap-chain proxy, frame generation and DLSS 5 Neural Rendering on the PBR profile and uses the same
`Shaders/Upscaling` paths; CS's own Upscaling must not load beside it. Second lock:
`"Disable at Boot" -> "Upscaling": true` in `overwrite\SKSE\Plugins\CommunityShaders\SettingsUser.json`.
`HDRDisplay` stays disabled at boot for the same reason.

## Settings state at the switch (overwrite\SKSE\Plugins\CommunityShaders)

- `SettingsDefault.json` moved aside (`.stale-aio0824-20260924`) so Bottled regenerates it.
- `overwrite\ShaderCache` moved aside (`.stale-aio0824-20260924`) - first launch recompiles everything.
- `SettingsUser.json` (backup `.bak-pre-bottled-20260924`) pre-edited only inside blocks whose key set is
  verified identical in Bottled: `Grass Optimizations` (MinDensity 1.0, EdgeFadeStart 0.85,
  InvisibleFadeCull 0.05, MeshCostBias 0, SimpleShadingPixelSize 4, RenderDistanceOverride 100000) and
  `Disable at Boot` (+ `ScreenSpaceGI` and `ReverseZ`, - `ProceduralGrass`).
  - Screen Space GI is disabled at boot because its key schema moved (Bottled 4-2-0 is older than the
    AIO's 5-1-0): the saved off-block would be rejected wholesale and SSGI would run ON - the recorded
    cause of the exterior colour cast. Re-enable only by editing the block Bottled writes at first quit.
  - Reverse Z-Buffer is disabled at boot for the FIRST launch only: DynamicShaderFrameGen copies the
    depth buffer with shaders from a non-reverse-Z branch. Enable as a deliberate A/B once the base
    launch is proven (needs a restart; it invalidates the shader cache).
- Blocks whose key set moved and will run at compiled defaults on the first launch until re-edited from
  the freshly saved file: Light Limit Fix (contact shadows were OFF), Grass Lighting, Volumetric
  Lighting, Wetness Effects, Sky Sync. Dead blocks left in place (ignored): Sky Gradient, Specular
  Antialiasing, Screen Space Reflections, NRD, Procedural Grass. New features with no block run at
  their defaults: Foliage Lighting, Footstep Particles, Procedural Sun.
- The rule still holds: after any build update, launch once, quit, THEN edit values inside the blocks the
  build wrote. Never hand-write a short block - a partial block is rejected and the feature runs ON.

## Sky.hlsl

Stock. The AIO ledger's "Repair 18/19" sky-scattering experiment was reverted on 2026-08-27 and was never
on disk again; Bottled carries its own native sky scattering in the DLL. Do not copy any AIO Sky.hlsl
here.


## UPDATE 2026-09-30: 1.0.0 -> 1.0.4 (archive Bottled Shaders 192816 1.0.4 2026-09-29T15-16Z FpnkHZjR4.7z)

Full 1.0.0 folder backup: _backups\2026-09-30 - Bottled 1.0.0 pre-1.0.4. Diff vs installed: 74 changed, 24 added, 330 same.
Hand edits: Skyrim.dds and the six SnowCover jsons are UNCHANGED upstream (1.0.4 stock == 1.0.0 stock by md5), so the live edited copies were kept.
ApplyVolumetricRaysPS.hlsl: upstream adopted the max(0.0, ...) clamp on line 81 itself (1.0.4 stock), so the new stock file is live - no local edit any more.
Shaders\Upscaling + Features\Upscaling.ini parked again: _backups\2026-09-30 - Bottled 1.0.4 Upscaling parked (Disable at Boot lock unchanged).
overwrite: SettingsDefault.json and ShaderCache moved aside as .stale-bottled100-20260930 so 1.0.4 regenerates them. Launch once, quit, then edit only inside full blocks.


## UPDATE 2026-10-06: 1.0.4 -> 1.0.7 (archive Bottled Shaders 192816 1.0.7 2026-10-05T01-21Z cE8hkADxy.7z)

Full 1.0.4 folder backup: _backups\2026-10-06 - Bottled 1.0.4 pre-1.0.7. Package diff: 38 changed, 7 added, 0 removed, 390 same (commit b358ec80). Copied the 45 files; Shaders\Upscaling + Features\Upscaling.ini stay in the Picta-only runtime mod (20/20 identical in 1.0.7); the empty StreamlineDX12 folder is not created.
Hand edits: Skyrim.dds and the six SnowCover jsons unchanged upstream, live copies kept. No other local edits.
New features ON by default (no CORE marker): Fur Shells and Hair Backlighting disabled at boot in SettingsUser.json (user pick); Landscape Seams left ON (user pick "use the seams correction"; may double Northern Roads edge painting).
Log renamed: Documents\My Games\Skyrim Special Edition\SKSE\BottledShaders.log (CommunityShaders.log is now stale).
overwrite: SettingsDefault.json and ShaderCache moved aside as .stale-bottled104-20261006 (full recompile on first launch).
meta.ini: the version/newestVersion keys had been corrupted to "\x01=1.0.4" by an earlier script; rewritten.


## UPDATE 2026-10-12: 1.0.7 -> 1.0.11 (archive Bottled Shaders 192816 1.0.11 2026-10-11T01-45Z 587RqTpcR.7z)

Full 1.0.7 folder backup: _backups\2026-10-12 - Bottled 1.0.7 pre-1.0.11 (runtime mod: _backups\2026-10-12 - Bottled Upscaling
runtime 1.0.4 pre-1.0.11). Package diff vs installed: 98 changed, 6 added, 3 removed, 334 same.
Changelog 1.0.8-1.0.11: HiZ occlusion culling (new, beta), LOD shadows reworked (LODShadowCapture.hlsl gone), Inverse Square
Lighting feature removed, DLSS G removed (FSR frame gen stays), fur/snow-billboard/sky-scattering/grass fixes, parallax 2x
quality, E11 native night-eye fix, racemenu overlay fix.
Hand edits: Skyrim.dds and the six SnowCover jsons unchanged upstream (md5 == 1.0.0 stock), live copies kept. No other local edits.
Runtime mod 'Bottled - Upscaling runtime 1.0.4' now carries the 1.0.11 Upscaling files (Streamline 2.14.1 / DLSS 310.9.1;
7 of 20 files changed) - folder name kept, meta.ini says 1.0.11.
overwrite: SettingsDefault.json and ShaderCache moved aside as .stale-bottled107-20261012 (full recompile on first launch).
SettingsUser.json (backup .bak-pre-bottled1011-20261012): Compiler Threads 30->16, Background Compiler Threads 8->4 - the two
nvgpucomp64 crashes (10-08, 10-11) both hit during all-core compile bursts; HiZOcclusion added to Disable at Boot (A/B later).
The 'Inverse Square Lighting' block in SettingsUser.json is now dead (ignored). Launch once, quit, THEN edit inside full blocks.
