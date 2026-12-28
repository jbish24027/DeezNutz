---
name: fps-budget-4k-pbr-profile-20260926
description: "Measured frame budget of the PBR profile at native 4K (2026-09-26, 10-agent investigation): GPU/render-bound and location-bound, no leak, no periodic hitch; main menu alone 40-44 real fps once the DSFG frame-gen + neural-rendering path is chained (>= 8 ms per frame); render thread in the fence poll 80-95 percent; the new DynDOLOD LOD cost only ~1.2 ms; the test build's grass atlases had no mipmaps (fixed in place); ReShade Northman II runs SSDO + screen-space GI + bokeh DoF on top of CS (est. 4-7 ms); NR itself est. 8-15 ms"
metadata:
  node_type: memory
  type: project
  originSessionId: 44b7cfb5-b3c6-4d20-af39-2729433b285f
---

Sessions (real fps from the DSFG probe, positions from its [CAM] lines): launch 5 (old LOD) median 34.6, floor 26; launch 7
(new LOD + grass mesh LOD) median 26.4, floor 22; launch 8 (NRRenderScale 0.75 + DTD off) floor 15-18 - the 0.75 path cost
+13.8 ms at the identical camera and is reverted. Every plateau is flat for minutes at a fixed position: LOCATION, not time.
Watchdog: render thread in "d3d11 Wait" (the FenceWaitBusy=1 CPU poll) 80-95 percent of rows; loads/teleports are the only
stalls. Main menu: 60 fps until the NR+FG chain attaches, then 40-44 -> the DSFG present path is >= 8 ms per frame at 4K.

Applied 2026-09-26 (backups .bak-perf-20260926): grass atlases re-encoded with full mip chains (originals in
_backups6-09-26 - grass atlases no-mip originals); Skylighting OcclusionUpdateInterval 66 / OcclusionDistanceCulling 0.5;
DSFG FenceWaitBusy 0 (queue wait; author documents 8.4-9.9 ms at 2K; if a loading screen freezes again, back to 1);
ReShade PerformanceMode 1; Northman II GloomAO SSDO_MipSampling 4. Untested in game (user refused test launches).

Open levers, user's call, with the investigation's numbers: NeuralRenderingEnabled=0 (author: about half the render rate;
est. 8-15 ms of ~40); drop SSDO_Plus / PCGI_One / MagicDOF from the Northman II Techniques= (est. 4-7 ms); uLargeRefLODGridSize
11 -> 9 (0.3-1 ms); Grass Optimizations FarLODPixelSize 4 -> 6/8 (0.5-1.5 ms); SimpleShadingPixelSize 6 -> 8 (< 0.5 ms).
Rejected: MinDensity / MinPixelSize / FullDetailPixelSize (contradict dense far grass), volumetric grid, Light Limit Fix cuts,
water SSR, particle cap, any fBlockLevel edit in SkyrimPrefs ([[lod-distance-keys-owned-by-runtime-writers]]).
Astralite_*.json overrides pin CloudShadows/GrassLighting/Skylighting(MaxZenith,MinVisibility)/SkySync/Wetness keys - edits
to those in SettingsUser.json do not land. Related: [[grass-lod-generation-project-20260926]], [[dsfg-experimental-057-update-20260924]].

**USER DECISION 09-26 16:55: DLSS Neural Rendering STAYS ON - the user said it is the main thing they want.** Never propose NeuralRenderingEnabled=0 again; work the other levers around it. With NR kept and today's applied fixes, the honest expectation is a 22 -> about 26-32 real fps floor in the open (52-64 displayed with 2x frame gen); the ReShade SSDO/PCGI/MagicDOF removal (est. 4-7 ms) is the one remaining large lever and is still an open user choice.

**USER DECISION 09-27: ReShade effects stay (SSDO / PCGI / MagicDOF).** With NR and ReShade both kept, the applied set (grass atlas mips, fence mode 0, skylighting occlusion 66/0.5, ReShade PerformanceMode, SSDO_MipSampling 4) is the whole fps work; remaining minor levers (uLargeRefLODGridSize 11->9, FarLODPixelSize 4->6, SimpleShadingPixelSize 6->8) are visual trade-offs left open.

**09-27:** ReShade PerformanceMode=1 makes the unused METEOR long-exposure shader fail to compile (banner, harmless); fixed with SkipLoadingDisabledEffects=1 (ReShade.ini [GENERAL], this build's name for load-only-enabled). The first launch with the applied set was a menu-only quit; in-world numbers still unmeasured.

**MEASURED 09-27 launch 10 (all fixes live):** real fps median 36.9, floor 34-35 in the open (from 22): the applied set worked. User then reported a weird flicker (menu + gameplay). Probe data: no NR skips, no duplicated frames, brightness jumps only in a burst at the session end (05:46-05:47), menu phase clean. Reverted the low-value suspects (ReShade PerformanceMode -> 0, SSDO_MipSampling -> 0, Skylighting 33 / 0.0); KEPT grass atlas mips + FenceWaitBusy 0 + SkipLoadingDisabledEffects 1. If the flicker persists, the fence mode is the next revert (FenceWaitBusy=1, costs ~3-5 real fps here).

**09-27 flicker resolved by revert:** the flicker was an occasional white flash = a raced frame from FenceWaitBusy=0; fence back to 1. Standing gains: mipmapped grass atlases + ReShade SkipLoadingDisabledEffects. Expected floor after the revert about 30-32 real fps (from the measured 34-35 with mode 0; 22 before everything).

**09-27 KEY FACTS for the fps problem:** (1) DSFG 0.57 has NO upscaler - its DLL says DLSS upscaling was removed in v0.48; EnableUpscale/QualityMode/RenderResolutionScale are dead keys, so the game has rendered native 4K since the 09-17 switch. (2) The Bottled CS 1.9 build carries CS's own Upscaling feature (DLL strings upscaleMethod/qualityMode/frameGenerationMode/dynRes; user settings persisted: upscaleMethod 3 DLSS, qualityMode 1 Quality, frameGenerationMode 1 FSR3 FG = the pre-08-29 40-60 fps config) but its shader files are parked in _backups/2026-09-24 - Bottled Shaders Upscaling parked and Disable at Boot/Upscaling=true locks it; Bottled has no neural rendering. (3) With NR at native 4K the main menu already runs 40-44 real fps, so no in-world setting can beat ~40; the only route to usable fps with NR kept is rendering below 4K again = CS Upscaling (DLSS Quality) + DSFG in NR-only mode, which is under investigation (workflow wf_5f50c24f-90c).
