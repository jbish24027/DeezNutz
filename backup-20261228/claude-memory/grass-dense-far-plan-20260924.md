---
name: grass-dense-far-plan-20260924
description: "Dense seasonal grass to the horizon (2026-09-24): NGIO 100000 / fade 0 (grid 11 -> 25 cells) + CS Grass Optimizations thinning off (MinDensity 1.0, EdgeFadeStart 0.85, InvisibleFadeCull 0.05, MeshCostBias 0, SimpleShadingPixelSize 4); how the culling shader actually thins, the costs, the fallbacks, and the Grass Cache Helper vs NGIO write-order trap - UNTESTED"
metadata:
  node_type: memory
  type: project
  originSessionId: 44b7cfb5-b3c6-4d20-af39-2729433b285f
  modified: 2026-09-26T09:41:22.726Z
---

Set 2026-09-24 for the user's "seasonal and dense as far as the eye can see" request with Bottled's
Grass Optimizations (same algorithm as the AIO's; DetectComplexCS identical, only UAV packing +
REVERSE_Z branches differ). `GrassControl.ini` (backup `.bak-grassopt-20260924`): Overwrite-grass-distance
28000 -> 100000, fade 14000 -> 0. NGIO grid = ceil((dist+range)/4096): 11 -> 25 cells (529 -> 2601
resident cells, ~4.9x cull-CS work, ~555 MB of cache streamed around Whiterun in spring/summer vs ~128
MB; 51 cache files per cell crossing instead of 23). Expect `ChosenGrassSettings: grid: 25, dist:
100000, range: 0` in NGIO-NG.log.

**How the shader thins** (GrassCullingCS, verified): per instance projPx = radius/dist*ProjScale; below
FullDetailPixelSize the keep chance falls linearly to MinDensity at MinPixelSize, then culled; MinDensity
1.0 = no thinning at all (0.069 kept 7% at the 1 px end). EdgeFadeStart is a FRACTION of
RenderDistanceOverride (0.176 x 100000 started fading at 17,600 units - alpha 0.70 at 42k); 0.85 fades
only over the last 15%. InvisibleFadeCull 0.29 removed grass still 29% visible; 0.05 keeps it. CS
"Grass Render Distance" is a ceiling; NGIO decides what exists.

Mesh LOD keys are inert: no `meshes/LOD/Grass/*_LOD0.nif` anywhere in the order. DynDOLOD's baked LOD4
grass billboards (2026-07-27, density 30, one shared 61-billboard atlas, all seasons) begin at the
loaded-cell edge, so real grass already sat over them in cells 3..11 and now does in 3..25 - accepted;
DynDOLOD grass mode 1/2 would hand the far band back to the billboards (the opposite of the request).
The five season caches already cover radius 25 (winter has fewer cells = bare/snow by design).

**Trap:** Grass Cache Helper NG (`AutoGrassDistanceSettings=1`) writes 6144/14128/radius 2 at every
launch and NGIO's write wins only by timing (06:22 vs 06:25 in the last log). If the order ever flips,
grass distance silently collapses. Re-checked 2026-09-25: the order is structural, not luck -
GrassCacheHelperNG.dll loads before NGIO-NG.dll (SKSE alphabetical, handles 110 vs 157) and applies at
DataLoaded, NGIO applies at the first grass-grid update minutes later. NGIO also carries a guard "calculated
iGrassCellRadius is {}! Using 32 instead" - radius 25 sits inside it; expect `grid: 25` in NGIO-NG.log.
Profile Skyrim.ini [Grass] (fGrassStartFadeDistance 20272, fGrassMaxStartFadeDistance 20272, iGrassCellRadius
2, bAllowLoadGrass 0) is overridden at runtime by GCH (load/create flags) and NGIO (distance) - not a clamp.
Verified in the Bottled 1.9 DLL: all 18 Grass Optimizations keys exist as strings; the culling shader
(GrassCullingCS.hlsl) confirms MinDensity = LODMinKeep (1.0 = keep chance 1 down to MinPixelSize, then a hard
sub-pixel cull), EdgeFadeStart = fraction of RenderDistanceOverride, RenderDistanceOverride tooltip "0 = use the
game's INI cap"; fGrassFadeRange 0 makes the game-side distFade a step at 100000 (x/0 -> saturate), harmless.
Caches: Tamriel 8184 cells (spring/default), 8159 summer, 6293 autumn, 5010 winter; missing cells near cities
are sea/off-map.

Fallbacks: 60000 / 0 (grid 15) with MinDensity 0.5, FullDetailPixelSize 6, MeshCostBias 0.2; or the mod
page's 40000 / 0. If grass ends in a hard wall at the edge, fade range back to 14000 (grid 28) and let
EdgeFadeStart 0.85 do the fade.

**TESTED 2026-09-26 (launch 5, first in-world session): real fps 40-44 (frame-gen probe), ~30 hitches
>100 ms and 10 >500 ms in 10 min.** Shader cache was full, no runtime cache generation - the cost is real.
The user refused to shrink it ("keep grass dense and far", friend runs it on a modest PC). Fact: the friend's
export seed (08-20) = GO DEFAULT thinning (MinDensity 0.069, MeshCostBias 0.4, EdgeFadeStart 0.176,
InvisibleFadeCull 0.29) with the PRE-09-24 distance = our old config, ~10-20x cheaper. Culling shader
(verified): projPx = ModelRadius*(1+sizeVar)/dist * ProjScale, ProjScale = screenH/(2*|fTop|); keep chance
lerps 1 -> MinDensity between FullDetailPixelSize and MinPixelSize; Mid/Far LOD tiers swap `_LOD0/_LOD1.nif`
meshes that do NOT exist, so far blades always draw full geometry (DrJacopo 3D tufts, 2.5-12 KB meshes).
Applied 09-26: MinDensity 0.35, MeshCostBias 0.25, SimpleShadingPixelSize 6, distance kept 100000 (backup
`SettingsUser.json.bak-grassthin-20260926`). Hitches = 51 cache files per cell crossing at grid 25; ONLY the
radius reduces them - next step if still bad: 60-80k + DynDOLOD grass mode 1 (user reruns DynDOLOD).
Compare the next session's probe/hitch numbers against these.
**Launch 6 (09-26 05:07):** same 41-42 fps at the start spot -> the far-band thinning is NOT the main cost; 25-26
fps later in a heavier area; hitches unchanged (30/8). Need per-pass attribution: CS Performance Overlay = HUD on
F10 (Menu.OverlayToggleKey 121 = VK_F10), shows CS pass timings, no file log -> user screenshots it (Win+PrtScn).
**GO author guidance (188628 posts 09-24..26):** 100000/fade 0/mode 0 IS his recommended visual setting, cap
~140000 (34 cells), thinning at defaults is what makes it cheap, loading time grows with distance (20000 + fade
23000 reported as a good compromise). Mid/Far mesh tiers need `meshes\LOD\Grass\<model>_LOD0.nif/_LOD1.nif` -
none exist anywhere yet; 2 users report periodic freezes with Mesh LOD ON. **DynDOLOD generates them:** test
builds (DynDOLOD.x64.exe + TexGenx64.exe dated 2026-09-25 + Edit Scripts, dyndolod.info Test Versions Mega
folder) over release Alpha-211 (installed here: Alpha-205, `C:\1. AUTHORIA\tools\DynDOLOD`); TexGen_SSE.ini
`CSGrassOptimizations=1` + HD Grass (Direct 0 / Ambient 100 / Smoothness 0); DynDOLOD_SSE.ini
`CSGrassOptimizations=1` + `CSGrassOptimizationsBillboard=DynDOLOD_flat_2x2plain_lod.nif`, Advanced mode,
"Create assets for CS Optimized Grass" -> atlas + updated full grass NIFs + _LOD0 + new _LOD1; author says
regenerate LOD WITHOUT classic grass LOD. User-run tools only; the WiP thread is
stepmodifications.org/forum/topic/21565. Friend comparison settled: their seed = GO defaults + old distance.

Related: [[grass-cache-partial-regen-method]], [[bottled-shaders-switch-20260924]].
