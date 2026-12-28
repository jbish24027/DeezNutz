---
name: bottled-e11-skyscattering-model
description: "Bottled 1.0.4 Effects 11 reads ENB [SKYSCATTERING] with Bottle's own HLSL (every gradient band is multiplied by GradientXIntensity x GradientIntensity, then air glow MULTIPLIES that) - CORRECTED 2026-09-30 by the verification pass: Picta's SHIPPED gradient (0.025 x 0.075) + shipped scattering (AirGlow 1000) models to a sane blue sky (zenith 0.43-0.85, sunward horizon 3-6); the AUGUST regrade (1.0 x 2.0) + that scattering is the white (200-740); shipped gradient + cut scattering = black. Baseline under Bottled = key-level restore of the shipped gradient keys, scattering untouched, dial from an in-game reading. [PROCEDURALSUN] is dead under Bottled. Nothing applies until the encrypted preset compiles"
metadata:
  node_type: memory
  type: project
  originSessionId: e4556cce-f5d1-44c7-8bc9-e39b38c252f1
  modified: 2026-09-30T19:50:59.886Z
---

**Mechanism (live source, branch Bottle-Compendium; shipped `Shaders\Effects11\SkyScattering.hlsli`).**
`Effects11.cpp:663-697`: each band = Desat(ColorFilter(Curve(record)) * GradientXIntensity * **GradientIntensity**).
`Effects11.cpp:210-222` transforms: Amount -> Amount^2, AirGlowRange -> 1/r^2, SunGlowRange -> 10/r^2,
AtmosphereThickness -> 100/t^2, HorizonRange -> 1/h^3, ScatteringColor pre-tinted by ColorFromSun and sunFade.
Dome: `result = skyColor*(1 + AirGlow/(1+away*AirGlowRange'))`, lerp toward ScatteringColor*Intensity by
`Amount^2/(1+away*spread)`, `*= 1 + SunGlow*sunAboveHorizon/(1+away*SunGlowRange')`, then
`lerp(skyColor, lerp(top*0.5, result, earthShadow), aboveHorizon)`. Gate: `enableEffect && [EFFECT]
EnableCloudsScattering` (true in Picta, Soul Core, NAT). **Hard gate: `enableEffect` requires
`IsPresetLoaded()` = the encrypted enbeffect compiled - until the Extender bridge works, NO gradient key
and NO scattering applies** ([[bottled-sh2-extender-bridge]]). "Exterior only" is an editor label; interior
periods drive interiors (Picta authors AirGlow/Amount 0 there). Registered SKYSCATTERING keys: Intensity,
Amount, AirGlowIntensity/Range, SunGlowIntensity/Range, MoonGlowAmount/Range, HorizonRange,
AtmosphereThickness, ShadowAmount, ColorFromSun, ScatteringColor, Dust*, CloudsLighting*, the Enable* bools.
**[PROCEDURALSUN] is NOT registered** in 1.0.4 (dead text; the August Repairs 5/10 are inert); the sun is
Bottled's own `Procedural Sun` feature in SettingsUser.json (disk radius 0.00925, disk 6.0, halo 0.4).

**The corrected model** (refuter's `r1_skymodel.py`, includes the GradientIntensity factor my first
`skymodel.py` omitted; pre-tonemap, SH2 tonemapper encrypted and unmodelled; noon, sun 55 deg):
- Picta shipped grade + shipped scattering: zenith 0.43-0.85 blue, horizon-away 2.2-4.1, sunward 3.5-6.3.
- August regrade (GradientIntensity 1.0, Top 2.0, Horizon 1.5) + shipped scattering: 200-740 = WHITE.
- Shipped grade + scattering cut to Soul magnitudes: 0.001-0.03 = BLACK (air glow multiplies the gradient).
- August regrade + cut scattering: 0.5-1.0 flat dome. Soul Core reference 0.56-1.35.
Picta's ini ratios vs Soul Core (Intensity 10 vs 0.5, AirGlow 1000 vs 0.45) do NOT carry to output because
Picta's gradient is ~1/1000 of Soul Core's; the two are a coupled pair. Never mix regimes.

**Baseline under Bottled = Picta as shipped, key-level:** restore from `_backups\2026-08-25 - pre-regrade`
ONLY the [SKY] GradientIntensity*/GradientTopIntensity*/GradientHorizonIntensity*/GradientMiddleIntensity*/
GradientDesaturation* keys (six exterior periods, 117 routed files) plus CloudsIntensity Dawn/Dusk/Night and
[ENVIRONMENT] FogColorMultiplier Dawn/Dusk/Night (Repairs 12/13b compensated the regrade) and the bloom cap;
keep FogAmountMultiplier cap 3.0 and the 0.92 direct-light dim (decision); keep the LIVE base enbseries.ini
(adaptation off, volumetric rays off, DisableWrongSkyMath false, base placeholder fixes) and set only its
[SKY] gradient keys to the shipped structure - NEVER copy the backup base ini back (its [SKY] 50/30,
CloudsIntensity 40, VolumetricFog 40 placeholders return). Dials after an in-game reading only:
AirGlowIntensity 1000 -> 300-500 (whole dome), Intensity 10 -> ~4 and SunGlowIntensity 1.0 -> 0.5 (sunward
band; Intensity also lights the cloud paintings, so never Soul-Core-sized). Verify colour filters
byte-identical. The 14 non-Picta stub inis (interiors, MQ, Base_Weather) are E11 defaults - leave them.

**Why:** Picta authored dimmers under ENB's closed atmosphere; Bottle's reimplementation uses ENB's key
names with his own formulas, and the shipped pair happens to land in range while the August compensation
pair does not.

**How to apply:** plan doc workstream A step A4; model night separately (AirGlowNight 1000, range 0.15 on
the 0.02 x 0.0625 night gradient) before launch A1. Use `os.walk`, never glob, on `[NoDelete]` paths.
Related: [[bottled-sh2-extender-bridge]], [[picta-scattering-bridge]], [[color-strength-not-tone]].

## UPDATED 2026-10-01: the user chose Picta ENTIRELY as shipped

No key-level restore was done: the lane runs a fresh copy of the shipped preset, base ini included
(the "keep the LIVE base ini / never copy the backup base ini back" advice above is superseded by the
user's "nothing from August"). Consequence: weathers with no entry in the list use the shipped base
ini ([SKY] GradientIntensityDay 50 / Dawn 30, CloudsIntensityDay 40, AirGlow 1, Intensity 15), which
this model puts far above white; routed Picta weathers use the 0.025 x 0.075 + AirGlow 1000 pair
(blue). Judge the sky only under a routed weather in a Tamriel exterior. The model has no adaptation
term and no DisableWrongSkyMath term (shipped: adaptation ON, DisableWrongSkyMath true). Night still
unmodelled. See [[picta-lane-profile-and-shipped-rebuild-20260930]].
