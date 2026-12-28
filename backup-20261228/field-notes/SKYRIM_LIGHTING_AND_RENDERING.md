# Skyrim SE — Lighting, Weather and the Community Shaders Stack

**Class:** REFERENCE field note. What was learned chasing visual bugs on a Community Shaders +
Effects 11 + Silent Horizons 2 + Soul Core + Lux CS build between 2026-07-23 and 2026-09-10. Most of
these cost several in-game test cycles; several are records of being **wrong**, kept so the same wrong
turn is not taken twice.

## The meta-lessons, first

- **A plausible mechanism is not a demonstrated one.** On 2026-08-22 a real, correct code reading
  (`lerp(grey, sky, 2.0)` really is a 2× saturation extrapolation) was shipped as a fix for an exterior
  colour cast without ever confirming the mechanism was active. The actual cause was Screen Space GI,
  which the user found with an in-game toggle in 30 seconds. **When two mechanisms explain one symptom,
  the cheap in-game toggle settles it; reading more code does not.**
- **Measure, don't fit.** A "-85° hue rotation" model fitted three calibration points and failed on a
  fourth for weeks. The real transform was `frac(hue × 2)` — a doubling. A straight-line fit to a
  doubling is exactly why it never fit azure and violet at once.
- **An "identity" reading taken in the wrong place is worse than no reading.** The measurement that
  retired the rotation model was taken inside Whiterun, where a per-worldspace switch made the
  transform genuinely identity. That one measurement caused the entire regression.
- **Never conclude "key absent" from a neighbourhood scan of a binary.** Effects 11's
  `[PROCEDURALSUN] Size` was declared unimplemented because its string is pooled next to an unrelated
  UI label. Check the whole string table.
- **Check what the RENDERER reads before blaming a config file.** Effects 11 never reads
  `enbfxcompiler.ini` — grepping `CommunityShaders.dll` returns zero hits for it and every key in it.
- Colour complaints are about **strength, not tone** — see the last section.

## Community Shaders: settings are the first suspect

### Settings do not carry across AIO builds

`SettingsUser.json` (in `overwrite\SKSE\Plugins\CommunityShaders\`) survives an update because it lives
outside the mod. **`SettingsDefault.json` is NOT regenerated** — the new build silently reads the OLD
build's defaults file, and **every new feature has no entry in either file, so it runs on its
compiled-in default, which is ON.**

Result on 2026-08-19: the entire frame went magenta, intermittently, varying with weather and
worldspace. Culprits (both defaulting `true`): `Sky Gradient` and `Screen Space Reflections`. Sky
Gradient blends the sky's three stops in OKLab, boosts chroma back up, then clamps negatives with
`max(...,0)` instead of gamut-mapping — **clamping a negative green while red and blue survive IS
magenta.** SkySync then feeds that corrupted sky colour into the scene's directional ambient, so
geometry tints (shadows worst) while the drawn sky and HUD stay normal.

**Fix: move `SettingsDefault.json` aside so the new build regenerates it** (it then had 53 sections vs
the stale 48), then add explicit entries turning the new features off.

- **★ PARTIAL SETTINGS BLOCKS ARE REJECTED WHOLESALE.** Writing a short `{"Enable": 0}` block makes the
  loader log `Invalid settings for <feature>, using default` and run the feature **ON**. Proven twice in
  one day. Never hand-write a short block — edit inside the existing full block.
- **Key nesting is not guessable.** `Post Processing` is `{"ppsettings": {…}}`; a flat key is silently
  ignored. Struct field names in `SharedData.hlsli` give the key names but NOT the nesting. **Always
  read the REGENERATED `SettingsDefault.json` for the true schema before writing a key.**
- **An in-menu toggle does not necessarily persist.** After the session that proved SSGI was the cause,
  the saved file still read `Enabled: true` — it had last been written in an earlier session.
- **`Disable at Boot` semantics are inverted and easy to misread: `false` = NOT disabled = feature ON.**
- Some features need BOTH switches (`Disable at Boot` **and** the feature's own `Enabled`) plus a
  restart.

### Update method that produced zero conflicts

Extract the old archive and the new archive to scratch; hash-diff installed-vs-old-archive to find
**user** edits; hash-diff old-vs-new archive to find **upstream** changes; intersect for real conflicts.
Then: full folder backup → empty the mod folder → copy the new build → restore the user-modified files →
patch `meta.ini` → verify only expected files differ. On the 2026-08-19 update only 9 files were
user-modified and upstream touched none of them.

### Screenshots

- **CS's own screenshot key writes PURE BLACK** under frame generation — every pixel 0,0,0 — because
  the D3D12 proxy swapchain cannot be grabbed. **Use the GAME's screenshot key.** Check
  `getextrema()` before measuring any frame.
- CS's default screenshot key was **44 = PrintScreen**, the same key Skyrim uses, so one press fired
  both and produced a real PNG plus a useless black one. Set `Menu.ScreenshotKey = 0`.

### HDR auto-detection overrides the saved setting

CS runs its own HDR detection at `SetupResources` and turns HDR10 output ON even when the saved
settings say `enableHDR: false`. **The gate is `hdrAutoDetected`, not `enableHDR`** — while
`hdrAutoDetected` is false, detection re-runs every launch.

- Symptom: a flat, milky, desaturated frame with no white point — **NOT a hue cast** (mean R/G/B stay
  within ~3 of each other). Confirm by measuring: luminance P99 stuck near code 130/255, median
  saturation ~0.10. Decode through the PQ curve — code 130 = 101.7 nits, code 47 = 1.9 nits is a clean
  PQ signature. CS captures come out 16-bit RGB on the HDR path.
- In the log, look for `[HDR] Auto-configured HDR based on display: enabled` followed by
  `Set color space to HDR10 (PQ/BT.2020)`; a healthy SDR run stops at `Set color space to SDR (sRGB)`.
- Fix: `enableHDR: false` **and** `hdrAutoDetected: true`. Windows HDR being on for the display is the
  upstream trigger.
- **Partial blocks merge over `SettingsDefault.json`** for a block that already exists — the two-key
  `Menu` block proves the merge works — but see the wholesale-rejection rule above for a block being
  created fresh. Write with **no BOM and LF endings**.

### Three more CS settings that read as bugs elsewhere

- **Hair Specular breaks Sims-ported hairs.** Short white slivers "in" the hair, braids fine, small
  strands frozen and catching light: the anisotropic highlight follows mesh tangents, and ported hairs
  have inconsistent tangent/UV islands, so the highlight breaks into stable bright/dark patches. ENB never
  ran this path. Fix `"Hair Specular".Enabled → 0`, or HairMode 0 / lower glossiness. The FSMP wig flag
  was chased first and was NOT it.
- **Advanced Skin's stamina sweat applies to EVERY actor**, no player-only toggle: sweat = current
  stamina / max, starting below `StartSweat` (0.75 default). NPCs with a stuck exertion drain or max
  stamina 0 (mannequins) show full sweat at any threshold. `StartSweat = 0` disables it.
- **The in-game Save rewrites `SettingsUser.json`** — a deliberate toggle (HDR auto-detect, Unified
  Water) can be re-serialised back by a later session's Save. Recheck deliberate states after any session
  in which CS settings were saved.
- **AIO dev builds are public GitHub prereleases** (`community-shaders/skyrim-community-shaders/releases`,
  one per open PR, no Discord needed) — and **per-PR releases are DELETED when the PR merges**. Archive any
  build worth keeping. The 08-24 build REMOVED fire melt from Snow Cover entirely (CPU side gone;
  re-adding the HLSL fields would desync the constant buffer) — the only way to have it is the 08-19 build.

## The flora colour bug — the whole shape of it

Two months of "purple flowers render green/teal". Final root cause, verified in code and then in game:

**The AIO dev build's Snow Cover feature doubles any foliage hue above 198°.**
`Shaders\SnowCover\SnowCover.hlsli`, `ApplyFoliageColor()`: at `gmult` = 0 the else-branch is identity
but the if-branch is `frac(hue × 2)` for any hue > 0.55, with the saturation multiplier exactly 1.0.
Green leaves (H70–100) pass through untouched; blue/violet petals are doubled and wrapped. **It runs
BEFORE the `if (mult < 0.01) return;` early-out, so it fires with zero snow drawn.** Call sites:
`RunGrass.hlsl` (grass), `Lighting.hlsl` under `#if defined(TREE_ANIM)` (static flora),
`DistantTree.hlsl` (LOD).

It predicts every calibration point: 205→50 yellow, 239→118 green, 270→180 cyan, 288→216 blue.

**The Whiterun-vs-Morthal split was a per-worldspace switch**, not sun-vs-shade: `AffectTreeTint` is 1
in `Tamriel.json` and 0 in the five walled-city worldspaces, while `AffectGrassTint` is 1 in all six.
So static flora is rewritten in the open world only, and grass flowers everywhere.

**The fix that shipped on 08-19:** patch the stray `* 2` out of the shader rather than disabling the
tint, so the user keeps the feature. At `gmult` = 0 it becomes exact identity, and at `gmult` = 1 both
branches converge on 36°, which is the author's obvious intent.

**RETIRED 2026-08-24 on the user's instruction: no foliage-hue edit is to be forwarded across AIO
updates.** `SnowCover.hlsli` is stock again. With the snow line pinned (`gmult` 0) and tree tint off in
the worldspace configs, **grass hues above 198° still double, by CHOICE; trees are untouched.** If blue or
purple ground flora ever looks wrong, this line is why and the `* 2` removal is the fix — off by choice,
not oversight. The 08-24 build also gates the foliage tint on a per-mesh `NoFoliageTint` shader flag, a
finer lever than the worldspace JSONs. **The shader cache must be cleared for a shader edit to take** —
CS does not hash shader sources and FileWatcher is off (move `overwrite\ShaderCache` aside, expect a
~12-minute recompile).

**Excluded with reasons — do not revisit:** weather records (a light colour multiplies and can never
change which channel is largest); imagespaces and tonemaps (they preserve channel order); Soul Core's
per-weather direct-light filters (all read, all identity); Effects 11 code (7 of 8 shader files
byte-identical to release); the preset's `[VEGETATION]`/`[OBJECT]`/`[COMPLEXGRASS]` blocks (**those key
names return ZERO hits in `CommunityShaders.dll`; the renderer never reads them**); ParallaxGen; soft
lighting (the soft-light term multiplies through the petal's own albedo, so it cannot move a hue);
grass caches; LOD; wetness; texture headers; HDR colour space.

**Also unsound as a test: toggling Effects 11 in game.** Shift+Numpad* does three things at once —
unloads the preset's code AND settings, removes E11's hook on `Sky::SetDirectionalAmbientColors` so the
*light* changes too, and stops E11's own passes. The OFF frames were also ~half clipped to white.

**Retint mods that pre-compensate a bug must be retired when the bug dies** — their locked values will
over-rotate. But do NOT re-derive locked, user-approved values while the bug is still live.

## Snow Cover

- **Fire melt (08-19 build and earlier — the 08-24 build removed the feature) only recognises
  greyscale-palette flames.** The hook requires the draw's raw technique to
  have AddBlend + GrayscaleToColor, then a fire/flame/ember/candle keyword in the source or greyscale
  texture path, bound radius in (0, 512], within `FireMaxDistance`. **`GrayscaleToColor` comes from the
  mesh's `BSEffectShaderProperty` shaderFlags1 bit 4 (0x10).** Full-colour flame atlases (Embers XD's
  default style, and most VFX replacers) lack it, so `Tracked fires: 0` at an Embers campfire is
  CORRECT. Qualifying Embers styles: Embers HD Flames, Vanilla, Inferno.
- **HARD LESSON from the same hunt:** the fire detector was declared "a DLL bug, works for nobody" from
  a static scan that missed a **virtual** call (`SnowCover::Reset` through `State::Reset`'s vtable
  loop). The user had SEEN it work. **"Never called" from a direct-call scan is not evidence for a
  virtual method** — and their statement was the hypothesis.
- Melt only removes Snow Cover's *own* snow, never Seasons of Skyrim's. So in Seasons winter months the
  melt is invisible; test in another month.
- The snow line is `SummerHeightOffset` / `WinterHeightOffset` in `Shaders\SnowCover\*.json`. Setting
  both to a huge number removes all CS snow outside active snowfall — and since fire melt is a final
  multiplier, no CS snow means nothing to melt. It also pins `gmult` at 0, which is what exposed the
  hue-doubling bug.
- `Blacklist.txt` / `whitelist.txt` take **mesh shape names only** — useless for scoping an area.

### The altitude map bleeds

Snow Cover samples a world-space altitude map: `Shaders\SnowCover\Skyrim.dds`, BC4U, 3808×3008,
**exactly 128 world units per texel**, bounds from `Tamriel.json` MapMin/MapMax, term
`(value/255 − 0.5) × MapZscale`. **The map is heavily blurred, so tall mountains bleed into adjacent
narrow valleys.** A valley at true z ≈ −9200 read 138 = +3088 — a 12,000-unit error — so the shader
treated it as a mid-mountain slope and painted snow albedo on every static and cliff (deep BLUE in
shadowed light) and foliage tint on the trees (PURPLE).

- Reference values: Whiterun 118, Riverwood 115 (clean); Dawnstar 183, Winterhold 199 (legit snow).
- **Complaint pattern: "everything except sky and HUD is tinted, only in this one area."**
- Fix: decode BC4U in Python, clamp the valley box with a feather, and **re-encode ONLY the touched
  blocks** so the rest of the file stays byte-identical.
- **If a lowland reads ≥ 130, repaint that pocket.** Any deep valley beside a big mountain can do this.

### DynamicSnow (a third-party snow-deformation DLL) carves dirt by construction

DynamicShader-DynamicSnow (Nexus 189713) is an AI-generated port of an UNRELEASED Community Shaders
snow-deformation PR, shipped as two DLLs; the "Core" DLL is closed source and owns the swapchain
Present hook. It CPU-edits live landscape vertex buffers riding Smooth Terrain's subdivided meshes
(the page's "data layer only" claim is false both ways). Save-safe: no ESP, no MCM, no co-save,
footprints wiped on load; rollback = disable the mod folders.

- **Class is per landscape QUAD (quarter cell)** = MAX of classifier(base) and classifier(six layers);
  0 other < 1 snow < 2 sand < 3 mud, from LTEX diffuse FILENAME substrings (`snow01`, `snowpath`,
  `grasssnow`…). `UpdateLandscape` skips class-0 quads and sinks EVERY vertex of any other quad (snow
  1.0 / sand 0.4 / mud 0.65 × 18 units). **So dirt, rock and forest floor carve wherever their quarter
  cell also holds one strip of mud, marsh or snow.** Proven by disassembly and the DLL's own `v449-dbg`
  quad lines. CS Snow Cover's painted snow never carves (not a texture).
- Fix applied: a 2-byte classifier patch (`mov ebx,2/3` → 0, `_tools\dynamicsnow\patch_classes.py`) so
  only snow-textured quads carve; dirt inside a snow-rated quarter cell still does. `--check` after any
  update.
- Log-reading trap: `player-cell quads=[..]` has TWO senders — classes (S/A/M/-) and mesh resolution
  (Q/m/l/-). Do not read the second as classes.
- The mesh cache resets only on SAVE load and re-caches after >512 units of movement, so every door
  transition leaves stale pointers per frame until re-cache (the author's own "wrote data to the wrong
  object" crash class). **Standing rule: if a future CS AIO build adds Snow Deformation, uninstall this
  first.** A full CS build with the complete deformation stack exists in hand (the feature author's
  Alpha Test 1, Bottled-Shaders-only) — installing it is a renderer replacement, own session.
- Smooth Terrain 0.6.0 is not a bugfix bump: `fSmoothness` is gone and `iSmoothedQuads=3` /
  `iGradientStep=2` limit full smoothing to a 3-quad radius; DynamicSnow v2 added a `DynamicSnow.ini`
  capping `MaxFootprints=100` (author default 400; above ~400 the per-stamp rebuild doubles).

## Unified Water: cell-shaped holes in drawn water

**Signature: a cell-shaped rectangle of water SURFACE not drawn.** Straight edges on cell boundaries, a
hard corner, neighbouring cells fine. The water BODY is untouched — fish swim, kelp stands upright, you
still fall in, critter landing markers still sit at the surface height. Only the drawn surface is gone.

**Mechanism, measured from the shipped asset:** `meshes\water\WaterMesh.nif` is 783 bytes — 4 verts, 2
tris, one flat 4096×4096 quad = exactly one cell — and its `BSMultiBoundAABB` has
`HalfExtents (2048, 2048, 0.0)`. **The Z half-extent is ZERO**, so the cull volume is a flat sheet, not
a box. At some camera positions one cell's sheet fails the frustum test while its neighbours pass.

- **Do not re-audit records.** Cell water height/type, landscape heights, placed objects, distant-water
  tiles, DynDOLOD occlusion and the game inis were all checked at two separate sites and are correct
  AND identical to neighbouring cells that render.
- Fix: `"Disable at Boot" → "UnifiedWater": true`. The cost is only water SSS and PBR sun specular.
- **Untested alternative that keeps the feature:** the same mesh with `HalfExtents.Z` `0.0 → 2048.0`
  (one float at offset `0x0303`). A bigger cull box can only over-draw, never wrongly cull.
- **This fix has been silently reverted once**, by a CS-settings restore from an export zip packed
  before the fix. **Re-check the flag after any CS settings restore or AIO update.**
- Proving the feature is live without launching: it rewrites `UnifiedWaterCache\*.wc` +
  `UWLoadOrder.hash` whenever the load order changes. The `.wc` format is a 32-byte `WTCH` header
  (gridW, gridH, minX, minY, maxX, maxY, recordCount) then 32-byte records `<IfIiiiIf>` = (lodA,
  ~1.25e-4, waterTypeFormID, 0, cellX, cellY, flags, waterHeight); the FormID's high byte is the
  load-order index.

## Water transparency

Three things touch water; **only one changes how see-through it is**: Effects 11 `[WATER] Muddiness`
in the preset's `enbseries.ini`. `Water.hlsl`:
`shallowColor = lerp(shallowColor * refractionColor, ShallowColor, WaterMuddiness)` — 1.0 = flat opaque
tint, 0.0 = the scene behind shows through fully. It **also** multiplies `distanceMul.y`, so lowering it
slows the fade to DeepColor with depth: two effects from one number.

Unified Water has only SSS + sun-specular keys. Water Effects is underwater distortion only. WATR
records carry the colours themselves. `Muddiness` is a bare key with no time-of-day suffixes, and
`MuddinessInterior` in the preset is almost certainly inert (not in the DLL string table).

## Effects 11

- **The in-game panel is a two-column table.** LEFT ("Settings", fixed 400 px): buttons, then tabs
  **Main / Weather / Debug** carrying the enbseries.ini-style categories. RIGHT ("Effects", stretch):
  the merged technique dropdowns, then one tree per compiled shader file, with rows keeping raw labels
  like `|- Day - Intensity` and `|:: Enable Linear Blending` (`|::` = a static/define; changing it
  recompiles). **If the CS window is narrow the right column is pushed off-screen** — a user concluded
  the shader controls did not exist.
- **Only "Save & Apply" writes to disk.** Menu edits without it vanish on exit. It writes to the LOADED
  preset's inis, which in an MO2 setup may be the Data-folder copy, not the Root copy.
- **Sections it does NOT implement:** `[VEGETATION]`, `[OBJECT]`, `[GRASS]`, `[SKYLIGHTING]`. Those
  blocks in a preset are inert. Genuinely dead keys include `ScaleForPerverts`, `StarsCurve`,
  `EnableAnimatedStars`, every `*HDRWeighting`, `FixBlackCrush`, `EnableCloudsEdge`, the whole `[RAYS]`
  section, and **`AmbientLightingIntensity`**. `DirectLightingIntensity` IS applied.
- **★ Key names are per-section and must come from the DLL's string table.** `[FIRE]` registers exactly
  **FireCurve, FireIntensity, GlowCurve, GlowIntensity** plus a period suffix
  (`Dawn Sunrise Day Sunset Dusk Night InteriorDay InteriorNight`). A preset shipping bare `CurveDawn=`
  / `IntensityDawn=` is never read, so fire falls back to 1.0 and the menu correctly shows 1.00 in all
  16 rows. Meanwhile `[ENVIRONMENT] AmbientLightingIntensity*` really does use the bare name. **Never
  assume — `grep -oa` the DLL for the label shown in the menu; the label IS the key base.**
- **The procedural sun cannot cause a white sky.** `Sky.hlsl` gates it on the `IsSun` permutation flag,
  so it only ever writes the sun billboard's own pixels.
- **Some presets paint the sky with CLOUDS, not the dome.** A full-dome fog veil plus a painted panorama
  covers the sky to the zenith, so `CloudsIntensity` / `CloudsDesaturation` / `CloudsColorFilter` ARE
  the sky. `CloudsDesaturation = 1.0` removes hue mathematically.
- **The base `enbseries.ini` is the fallback for every weather with no per-weather file in force** — and
  a preset's base file can be a pure placeholder diverging from the authored per-weather values by 4×
  or more. Diagnose which file is in force by finding a key whose base and per-weather values predict
  different symptoms (stars are ideal). When repairing such a base: fix only the broken time slots, and
  **only ever reduce** — some authored values are far HIGHER than the base.

### Silent Horizons 2 v1.15 is incompatible with Effects 11

Its sole feature is **shader grafting**, and the `#pragma graft` directives live inside its **encrypted**
`.fx`/`.fxh` files. Effects 11 decrypts and compiles them with the plain D3D compiler, which ignores the
unknown pragma and then fails on every symbol the graft would have injected — 4 shaders fail with
`warning X3568: 'graft' : unknown pragma ignored` then `X3004/X3000: undeclared identifier` on
obfuscated names. **Nothing in a preset can prevent this. Stay on 1.10.** Update the shader core only if
the build ever moves to real ENBSeries.

### Effects 11 routing, and porting a preset authored for real ENB

Learned assessing and then shelving a preset (Picta) that was written for ENBSeries:

- **Effects 11 reads ONLY `_weatherlist.ini` and `_locationweather.ini`** — proven from source and from
  the DLL's seven WeatherManager log strings. A preset routed through the ENB Worldspace Weatherlists
  helper (`_worldspaceweatherlist.ini`) has every regional file silently unloaded: ~2.3% of its settings
  applied as shipped. When the worldspace file has one section for every worldspace it flattens
  losslessly — but **the root file already declares `WEATHER001…499`, nearly all empty, and
  `GetPrivateProfileString` returns the FIRST match, so appending yields nothing. OVERWRITE the root
  file.** Gated on `EnableMultipleWeathers`. `IgnoreWeatherSystem[Interior]` on a category ignores
  per-weather values even after the repair.
- **Fallback semantics:** a weather with no list entry falls back to the base `enbseries.ini` for its
  WHOLE config; a weather ini that omits a key inherits that key from the base.
- A KreatE preset packaged inside `enbseries\KreatE\` is ignored with "ENB isn't installed" — it belongs
  in `Data\KreatE\Presets\`. Interior lighting templates ride in that preset (61 in Soul Core's, none in
  Picta's).
- **A preset's multipliers are DIMMERS on the atmosphere real ENB supplies.** Under real ENB
  `[SKYSCATTERING]` (Intensity 4–10, AirGlow 1000) is nearly ALL of the dome light and gradient
  intensities of 0.02–0.075 sit under it. Effects 11 has no `[SKYSCATTERING]` (byte-proven twice); the
  sh2-branch version that existed for 22 hours upstream was only a `pow(dot,32)` sun halo plus cloud
  direct lighting — **ENB's atmosphere is closed code; there was never anything to port.** Raising an
  authored dimmer "back to neutral" 1.0 is a 4–100× brightening (the friend's "0.98 is not neutral" note,
  mirrored). CS itself has no atmospheric model at all — its Sky Gradient feature is a dither pass.
- **`DisableWrongSkyMath=true` in the base ini zeroes the game's imagespace sky scale**
  (`skyScale *= DisableWrongSkyMath ? 0 : GradientIntensity`) — under a preset whose clear-weather
  panoramas are transparent wisps the day sky IS the dome, and this crushed it ~×0.3. Set false.
  `UseProceduralGradientWeights` collapses the sky to a two-point blend and discards the middle stop.
- **Painted panorama layers can be a time-of-day carousel** (day / night-with-stars / sunrise / sunset)
  using **−1 alpha sentinels** in off-phases (the engine lerp crosses zero at the phase midpoint; the
  Effects 11 clouds path saturates negatives to 0, so −1 = fast fade, not subtraction). A "dark
  star-filled zenith cap by day" is the painting's own dark zenith over a bright dome, and no uniform
  light can equalise a lit dome against a dark painting. A preset may also author a 3-hour sunrise and
  sunset in BOTH its climate override and `[TIMEOFDAY]` — never "fix" that clock.
- **Wait-menu skips stall weather state** (discrete pops right after every skip, a lingering dawn
  painting). Judge skies ONLY in continuous play; a 24-hour wait-free reel is the test.
- The procedural sun corona IS implemented (`ComputeProceduralSun` in Sky.hlsl); `Size=0.01` in a preset
  is a dial, not a defect. Effects 11's dawn/dusk time-of-day weights sum to 1.5–1.86, not 1.0,
  inflating every keyed constant in those windows — sun-elevation shader terms are immune, keys are not.
- What was built and kept in backups: an analytic Rayleigh+Mie single-scatter atmosphere in Sky.hlsl
  (`PictaSkyScattering`, five composite sites, night byte-untouched, dials MasterScale / DomeBrightness /
  CloudVeilStrength / AirGlowStrength, a dark-pixel floor for cloud veils) and a vertex-alpha feathering
  script for a cloud mesh whose ten rebuilt panorama shells had razor seams. The experiment was closed on
  2026-08-27; Sky.hlsl was reverted to stock (hash-verified) and the ledger section describing Repair 18
  in the AIO mod folder predates that revert.

## Lights: two independent systems, and the mesh comes first

**Light Placer attaches real LIGH bulbs by model path. Community Shaders Light Limit Fix turns
ENB-Light glow planes into lights**, driven by `ParticleLights\<texture>.ini` files. **A mesh can
already be covered by the second system with no plugin and no LP json anywhere** — so inspect the mesh
before adding a light.

- Naming is NOT consistent: one mod uses shapes literally named `EnbParticleLight*`, another uses a NODE
  named `Enb Light` with a shape called `Flash01`. **Match on the texture instead** — and note a
  `BSEffectShaderProperty` texture does not appear in `nif_inspect`'s paths section, so grep the `.nif`
  bytes for `.dds` strings and check the filename against the `ParticleLights\` folder.
- CS particle-light radius = billboard bound radius × 0.5.
- **NEVER register a vanilla glow texture in `ParticleLights\` — there is no per-mesh scoping.**
  `glowsoft01` alone covers 58 Storm Lightning bolt meshes; `fxglowspotlinearalpha` covers spell VFX.
  Unregistered mod-specific texture → an ini is safe. Unregistered vanilla texture → an LP bulb, never
  an ini.
- Census result for scale: 73,349 winning loose meshes, 1,449 CS-eligible emitters, 433 already
  registered, ~93% of the rest spell/weather VFX on vanilla textures.

### Light Placer

- **LP matches the record's raw `MODL` string verbatim** — `gameModels.find(base->As<TESModel>()->GetModel())`
  into a case-insensitive `StringMap` that does nothing else. **No `Meshes\` stripping, no slash
  normalisation.** A mod storing `Meshes\...` paths in its records will never match a json key taken
  from the filesystem, and there is **no log error** — the entry is still counted. Take `models` strings
  from `housecarl_read_record` `Model.File` verbatim; when a mod stores `Meshes\` paths, list both forms.
- Exact `flags` tokens: `PortalStrict, Shadow, Simple, InverseSquare, Linear, UpdateOnWaiting,
  UpdateOnCellTransition, SyncAddonNodes, IgnoreScale, RandomAnimStart, NoExternalEmittance`. **There is
  no `Dynamic` token.** Unknown tokens are ignored one at a time, so the whole value is not discarded.
- `points` OR `nodes`, never both. `color` replaces the bulb's colour, it does not multiply.
  `IgnoreScale` stops fade and radius following object scale; position still follows.
- `IsDynamicLight` = the base LIGH's `kDynamic` flag OR shadow-casting OR the ref is an actor OR the base
  is an inventory object. **So flipping the base record's Dynamic bit IS a lever LP honours.**
- CS ISL protocol: LP packs flags into `niLight->ambient.red` (bit_cast), cutoff into `ambient.green`,
  formID into `ambient.blue`, size into `radius.z`. Defaults come from the LIGH when the json omits
  them: `cutoff` ← FalloffExponent (clamped 0.01–1), `size` ← FOV if < 50, `InverseSquare` ← LIGH flag
  bit `0x4000`, `Linear` ← bit `0x8000`.
- `whiteList` / `blackList` accept a ref ID, base ID, **parent cell ID, worldspace ID or location ID** —
  that is the tool for scoping.
- `ReloadLP` only disable/enable-cycles refs that ALREADY have LP lights. **A newly covered mesh needs
  its 3D reloaded** — reload the save, or `disable`/`enable` the ref. `logLP` on a selected ref lists
  its LP lights.
- Derive `points` from the mesh when ObjectBounds are 0,0,0 — hanging lanterns sit up to 280 units below
  their root, and vanilla-inherited bounds cannot tell you that. **ObjectBounds are not always
  trustworthy for offsets** even when non-zero: one crystal cluster's geometry sits at x +228 while its
  bounds claim ±228.
- **Light Placer STACKS every config that names a model; it does not pick a winner.** Two configs
  covering the same creature mesh double its light. When handing a set of models to another LP mod, cut
  them from your own json.
- **An LP json indented with U+3000 IDEOGRAPHIC SPACE is rejected whole** and the lights silently never
  appear (an upstream wispmother file). Byte-replace U+3000 with a space; re-check after every update.
- **Before attaching an LP light to a BASE object, census its references' `LinkedReferences`** and
  `blackList` the refs that already carry a light ref (an oil-lamp trap base: 204 refs, 75 already linked
  to a Lux flicker light — a blanket light would have double-lit 74 of them).
- **Third-party Embers patches are frozen at OLD emissive values** — a MIC-Embers merge carried glow planes
  and flame sprites at exactly 2× what Embers 3.2.6 ships, so the lamps glowed white-hot. For any "Embers
  fire too bright", diff the winning mesh's `BSEffectShaderProperty` Emissive Multiples against Embers'
  own copy first; a same-size in-place float write fixes it (`tools\nifcheck\nifdump.py` decodes the
  shader blocks and asserts consumed == block size).
- A retexture mod's copy of an emissive mesh beats a lighting mod's tuned copy by priority alone (the
  Blackreach sun sphere: ×8 emissive in the retexture copy, ×3 in Lux's losing copy). One float in the
  winning mesh is the fix.

### Dynamic flag = "does this light hit ACTORS"

Without it a light still lights static geometry, so the symptom is **"the room looks lit but characters
stay dark."** That is the first thing to check for that complaint. A sweep found 155 of 2,300 LIGH
records without it — but ~142 were spell/projectile/hand lights where `Flags = 0` matches vanilla.
**Leave those alone.**

### Do NOT mass-flip lights to shadow-casting

A patch flipping 1,317 non-shadow LIGH winners to `ShadowOmnidirectional` built clean, passed error
checks, won every record, and **made the game worse** — lanterns stopped emitting entirely, plus
widespread flickering. Reverted within one test session.

- **Why it cannot work:** the engine renders only a handful of true shadow-casting lights at once. Light
  Limit Fix raises the cap on NON-shadow lights only; the vanilla shadow-map path is untouched. ~1,300
  lights competing for a tiny budget makes the engine thrash and DROP lights.
- **Under CS 1.8.0 a shadow light with no shadow-map slot contributes ZERO light, not merely zero
  shadow** — `LightLimitFix.hlsli` gates on `ShadowBitMask` and `Lighting.hlsl` acts with a bare
  `continue`. Only 4 slots exist, handed out by camera-ranked luminance, and ISL makes that rank
  collapse as 1/d². **Backing away deletes the light outright in a single frame.** `Effect.hlsl`,
  `Particle.hlsl` and `Water.hlsl` skip Shadow-flagged lights unconditionally, so flame sprites, smoke
  and nearby water stop being lit at any distance.
- Pairing a shadow bulb with an NS sibling converts the blackout into a dimming — but **pop magnitude
  equals shadow strength**, so there is no split that gives both a visible shadow and no pop. The 4-light
  cap is engine-level (`iShadowMaskQuarter=4`).
- **The `NS` suffix means "No Shadow" and is an author's deliberate choice.** Lux ships paired variants
  and places NS where shadows would break the scene. Same for any record at `Flags = 0`.
- **Light Placer needs THREE things for a shadow, not one**: a shadowcaster lightbulb form, the `Shadow`
  flag in the json `data` block, AND a `shadowDepthBias` — with a hard guidance limit of **4
  shadowcasters per cell**.
- **The correct lever for "contact points look flat" is `EnableContactShadows` under `Light Limit Fix`**
  in `SettingsUser.json`. Screen-space, short-range, every LLF light including particle lights and LP
  fires, no record edits, no budget competition. `"Screen Space Shadows"` is a SEPARATE feature — the
  sun/directional light, exterior-only (`Lighting.hlsl` gates it behind `!InInterior`), so it never
  touches an inn fire.

### Casting-art lights: "spells in my hand give off no light"

Not a bug. Every vanilla hand spell already carries a `CastingLight`, but the records are
radius 30-50 (`MagicLightFireInHand` r36, `FrostHand01` r50, `ShockHand` r30, `HealHand01`
r50) - a hand's width - so they never reach a wall. Check the MGEF `CastingLight` radius before
hunting a suppressor. Light Placer's `skyrim.esm` blacklist cannot touch them: its GenDynamic
thunks sit only in `TESObjectLIGH::Clone3D` and `TESObjectREFR::AttachLight` (placed refs),
and ISL Helper skips every MGEF/PROJ/EXPL/HAZD-referenced LIGH on purpose.

**The lever is Light Placer's casting-art support (since Dec 2024, in 4.2.1):** hook
`ActorMagicCaster::AttachEnchantmentVisuals` -> `AddCastingLights`. Key an entry by the casting
ART (ARTO) FormID with `"formIDs": ["0x01B211~Skyrim.esm"]` (or the art's model path via
`models`); `points [[0,0,0]]` lands on the attached casting art (player) or the actor's magic
node (NPCs); one light per casting source; removed with the art; NPC casters included. Pick the
bulb by census: the LIGH the load order's own winning MGEFs pair with that art most often (4278
MGEFs, 230 arts). Skip Negative-flagged bulbs (Triumvirate shadow "Blackout" lights). Tuning that
matches Lux CS / iLluminous: fade 0.6-0.7, cutoff 0.1, radius 350,
`InverseSquare|IgnoreScale|PortalStrict`. **With `InverseSquare` and a vanilla bulb ALWAYS write
`cutoff`** - LP's default is the record's FalloffExponent (1.0), which collapses the light to
nothing. Shipped 2026-09-09 as `Authoria_SpellHandLights.json` in Glow Coverage; ledger
`SPELL-HAND-LIGHTS-20260909.md`.

### Lux CS removes shadows by design

Lux CS overrides ~1,006 placed refs and moves **every one** to Z = −30000, burying Lux Orbis's own light
refs; and its Light Placer JSONs attach only the `NS` half of Lux's shadow/NS pairs. So a fire casts
shadows only where Lux's own placed ref survives AND uses the shadow variant. **The symptom looks random
by location, which sends you hunting CS/ENB settings. It is neither — it is which light record a given
spot resolves to.**

Lux patches also **bury a patched mod's original light refs** (z pushed to about −8300 / −22300 /
−30000) and re-light the room themselves. So the decisive filter for whether an unlit candle mesh is
genuinely broken is: **does its mod have a Lux patch?** No Lux patch means the mod's own lights survive,
and adding an LP light DOUBLE-lights it.

### Interior shadow detail

`iNumFocusShadow` in `SkyrimPrefs.ini` governs per-object high-detail shadow allocation ("the maximum
number of objects to use very highly detailed shadows based on where you are looking"). At 0 the
symptom is "shadows still there but coarse". Bethesda's ladder is Low 1 / Medium 2 / High 4 / Ultra 4,
so **0 is below every preset and is a hand edit**. The game rewrites `SkyrimPrefs.ini` on exit and
BethINI re-tiers the key, so **re-check it after any run** — it drifted back to 0 twice.

The richer per-light shadows a user may remember from an ENB era are probably **EVLaS**, which Effects
11 hard-blocks (its incompatibilities are the ENB binary, KiLoader, and EVLaS). Restoring those means
giving up Effects 11 — an architecture decision, not a settings fix.

## Grass

- **CS "Enable Mesh LOD" does nothing without LOD nifs.** It swaps distant grass to
  `meshes\LOD\Grass\<source-mesh-name>_LOD0.nif`. With none present the setting is harmless but inert —
  as are Middle/Far LOD and Grass Lighting's Mid/Far LOD Brightness sliders.
- **CS "Grass Render Distance" is a ceiling, not a range.** Real reach comes from NGIO's
  `Overwrite-grass-distance` + `Overwrite-grass-fade-range`. Raising the CS number past that changes
  nothing. Knock-on: `EdgeFadeStart` is a *fraction of the CS render distance*, so a huge override means
  CS never fades grass at all and NGIO's own fade does the work.
- **CS "Procedural Grass" hides the game's own grass while enabled** — it looked like plain vanilla
  grass and bypassed the build's grass mods and seasons.

### Green grass in winter was DynDOLOD, not NGIO

- The grass-LOD billboard map has **no per-season variant** — the `_WIN` export points at the same file,
  all billboards are green/brown, and `WIN.cgid` appears **zero times** in an 869 MB DynDOLOD debug log.
  **Summer grass is baked into the `.WIN.bto` tiles**, so green starts exactly at the LOD boundary.
- A **missing** grass-cache file gives BARE ground, never green — so cache gaps were never the cause.
- **RETRACTED, recorded so it is not repeated:** NGIO's extended-distance loader was blamed first, from
  an inference about missing season strings in the DLL. Disproven in game — extended distance is
  innocent and stays ON.
- **Do NOT null-link grass in LOD tiles — it CRASHES the game.** Setting root `NiNode` children entries
  for `grasspassthru` groups to −1 across 618 tiles produced valid, re-parsable NIFs and a launch crash:
  Skyrim's object-LOD loader does not null-check the children array. The working fix is a **real removal**
  — drop the entries from the children array, decrement `numChildren`, fix that block's size-table entry
  (orphaned blocks left in-file are fine). **Test ONE tile in game before scaling.**
- **A DynDOLOD re-run wipes this — re-apply after any regeneration.**
- Isolated green *patches* in winter (not a distance band) are a land texture with no winter swap.
- **A grass mod that paints NEW land textures is dormant until the terrain pipeline regenerates** — its
  LAND overrides are buried by the Synthesis Worldspace output and by any terrain sculptor (Northern
  Roads re-sculpts 34 Blackreach landmark cells with vanilla `LCaveDirt`, which carries no grass), and with
  `Only-load-from-cache = true` a fresh worldspace needs a cache bake after that. Do not report it broken;
  it is dormant by construction. Full coverage where a sculptor wins needs a 3-way LAND patch (sculptor's
  heights + the grass mod's layers), a Synthesis re-run, then a re-bake — never override vanilla
  `LCaveDirt` globally or every cave-textured exterior grows Blackreach mushrooms.
- **NGIO `.cgid` files store RUNTIME FormIDs (the light index at bake time), and stale IDs still
  render.** Caches baked in July name plugins whose indices have since moved several times and the grass
  is correct; the user stood in freshly baked grass whose cached index was already one off. An ESL
  inserted before a grass plugin does NOT invalidate a cache — only terrain, grass records, models or NGIO
  placement settings do. (A full Tamriel re-bake was nearly prescribed on the FormID theory.)
- **CS "Procedural Grass" is ON by the user's explicit choice since 2026-08-27** on the CS profile,
  despite bypassing the grass mods and seasons. Not a bug to report.

## Seasons and weather: two systems that share only a calendar

**1. Unfrozen / Seasons of Skyrim = LANDSCAPE ONLY.** Proven by reading all 362 Seasons config files
across 51 mods: their only sections are Worldspaces, LandTextures, Statics, Trees, MovableStatics,
Activators, Flora, Furniture, Grass, Blacklist. **Not one weather section anywhere**, and no
Unfrozen-named plugin touches a WTHR, CLMT or REGN record. So "Unfrozen weather" does not exist.

**2. Seasonal Weathers Framework = the weather half.** The ESP defines 70 season globals plus a month
tracker; a start-game quest puts an ability on the player, and when `GameMonth` changes the script
writes a 0–100 number into each global. **A REGN weather entry has weather, a static Chance, and an
optional Global — and a filled Global REPLACES the static chance** (entries ship at Chance 0). 70
globals = 5 scopes (Common + 4 seasons) × 2 lanes (plain / snow-region) × 7 buckets.

- **★ There is no patch discovery.** No FormList, no keyword, no plugin-name check, no MCM registration,
  no SKSE. **A patch is REGN records and nothing else**, so a patch for ANY weather mod is possible
  without touching the framework. No per-season WEATHER records are needed, only per-season weather
  LISTS built from weathers that already exist.
- Caveat: a region can only roll a weather already in its list, so where a mod's regional list has no
  snow at all the patch must APPEND one (Chance 0 + a winter global).
- **When swapping weather mods:** count how many of the gated regions the new mod overrides, then author
  one REGN-only patch per lane, copying the NEW mod's region version so shape/sounds/map colour/flags
  carry, and filling the Global on every entry. **Disable all old carriers in the same session** or the
  loser's full list overwrites the swap.

### Helios is not a lighting mod

It shows the outdoor weather indoors via **85 name-matched twin WTHR records**, looked up as
`"Helios_" + GetEditorID(outgoingWeather)`. It ships zero light records and zero cell-lighting edits;
868 JSON files attach a Helios region and a visible sky to each interior cell.

**So a weather mod that RENAMES or ADDS weathers silently breaks the match.** A retune-vanilla-in-place
weather mod is safe. One candidate replacement added ~196 weathers and repointed every region and
climate onto them — of the 112 weathers its regions could deliver, Helios had a twin for **five**.

### Weather colour lives in TWO layers, and neither is read while the game runs

- **Layer 1 = the weather colour surface** (sky, clouds, fogs, sunlight, ambient/DALC). **Layer 2 = the
  VolumetricLighting (VOLI) records** — the coloured light filling the outdoor air / god rays, shared
  across dozens of weathers at 57–100% saturation. Five rounds of dimming layer 1 left a "residual" cast
  that was layer 2 at full strength. (Both were then reverted: the cast was Screen Space GI.)
- **Cities are NOT a separate colour path.** City worldspaces have a null Climate and inherit the parent
  through `UseClimateData + UseImageSpaceData + UseSkyCell`; their region lists hold stock weathers; their
  exterior cells have null ImageSpace / LightingTemplate. A "towns are still bad" report after a weather
  edit means **the running game predates the edit** — weather records are read at launch and never
  re-read. Compare the SkyrimSE process start time with the plugin mtime before hunting a town cause.
- A retired weather mod's WTHR records can survive as pure master carriers — zero regions and zero
  climates referencing them is the proof they are dead, not a coverage hole.
- When editing hundreds of weather colours in Python: houseCARL `forward` the WINNING records verbatim
  into the patch first (masters correct by construction), then one byte-pass with anchor-value asserts
  against houseCARL dumps — the documented NAM0 slot order was WRONG at slot 2; derive the slot map from
  data.

## Two more visual-bug shapes worth recognising

- **"A static object shimmers / vibrates / doubles"** on a CS build with upscaling: check the winning
  mesh for an `SLSF1_Refraction` shape. CS writes the refraction-normals buffer per object at internal
  jittered resolution and `DepthRefractionUpscalePS.hlsl` only subtracts the Halton jitter and
  bilinearly upsamples — **DLSS temporally accumulates colour, but this buffer is single-frame**, so
  the distortion re-samples every frame and frame generation interpolates the wobble. Any mesh with
  that flag will do it. Do not chase havok or duplicate refs first.
- **Screen Space GI lands on GEOMETRY and never on the sky.** That is the signature of "whole scene
  washed, sky through the trees correct". It reads the world's own albedo, so no weather record,
  volumetric-lighting record, image space, or region list can influence it — which is why six rounds of
  data-side dimming never touched it. **Dimming the light made it worse in relative terms:** with the
  direct and ambient light greyed, the bounce was proportionally more of the picture. To keep the
  ambient-occlusion darkening and drop only the colour bounce, set `EnableGI` false and `Enabled` true.

## Colour: strength, not tone

**When the user says a colour or cast is too strong, the fix is AMPLITUDE. Hue and brightness stay
identical.** Told plainly on 2026-08-20 after a "tone it down" request was answered with halved
saturation PLUS a warm nudge PLUS a red formula: *"now its fucking red. I didn't want the tone changed I
wanted the strength changed. the purpleish hue is okay."* **A hue they complain about may still be a hue
they LIKE — they want less of it, not a replacement.**

- **"Brightness identical" means LUMINANCE, not the max channel.** Holding the max channel fixed while
  desaturating BRIGHTENS deep dark colours by +50–85% and reads as "redder / worse". On light pastels
  the two are indistinguishable, which is why the bug hid for a round. **The correct transform for any
  darkness is `c' = L + (c − L) * k` with `L` = Rec.709 luminance.**
- A number like "25% would be good" is the TARGET strength (×0.25), not a reduction percentage.
- Warm nudges, hue rotations and channel formulas are TONE changes. Ship them only when the user
  explicitly asks for a different colour.
- **Scope follows the complaint's TIME AND REACH, verified against the data.** "Mornings too purple" =
  the dawn/dusk wash only, sky kept. "The red stays during the overcast day" = the whole weather colour
  surface at all four times, because the census proved the day red lived in the sky/cloud/sunlight layer.
  **Find where the complained-about colour actually lives before choosing scope.**

## Replacing the renderer build (learned 2026-09-24, Bottled Shaders 1.0.0 over the CS AIO)

- **Diff by md5 against three poles before forwarding a hand edit:** the installed live file, its
  `.bak-*` stock sibling, and the new build's copy. Upstream-unchanged (new == old stock) -> copy the
  live file over. Upstream-changed -> re-apply the edit by hand on the NEW file; copying the live file
  would delete whatever upstream added around it (the volumetric-ray clamp's line moved 73 -> 81 inside
  a new branch, and the AIO file lacks the sky-scattering path the new DLL binds). A JSON config whose
  key set grew or shrank is re-pinned by VALUE edits inside the new file, never by copying.
- **A settings block whose key set MOVED between builds is a partial block on the new build** and is
  rejected wholesale (feature runs ON). Predict it before the first launch by extracting the new DLL's
  settings-key strings per section and comparing with the saved block; for any moved block that must
  stay OFF (Screen Space GI here), use `Disable at Boot` for the first launch - it is the only
  pre-launch lever that survives the schema regeneration. Blocks whose key set is verified identical may
  be value-edited before the launch.
- **Read a build's ledger against the disk, not against itself.** The AIO ledger said grass tint was 1
  and a Sky.hlsl repair was live; both were stale (tints 0 on disk, Sky.hlsl stock since 08-27). Hash
  the live files before believing any "current state" prose, including your own.
- **A fork's Nexus release and the same feature's standalone Nexus release are NOT interchangeable.**
  Bottled bundles Effects 11 and Grass Optimizations built for its DLL; the standalone Effects 11 archive
  is an OLDER snapshot of the same shader files with the same ini version, so layering it on top breaks
  a render path with no version warning. Match shader files to the DLL that ships them.
- **A new swap-chain owner + a renderer's own upscaling = park the files AND lock the JSON** (both
  locks, as on 09-02); and hold Reverse Z off for the first launch when a third-party plugin copies the
  depth buffer (it converts depth targets to D32 and invalidates the cache on toggle).
