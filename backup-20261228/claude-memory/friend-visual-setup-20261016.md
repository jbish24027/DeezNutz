---
name: friend-visual-setup-20261016
description: "Arkaeus's 'Authoria Visual Setup 2026-10-16.zip' (Downloads, 431 MB): NAT weathers + NAT E11 root preset, Bottled 1.0.14, CS Light, no Helios/Luma/XEMI/MMSF, ReShade off. His better interiors = SETTINGS (Contact Shadows ON, SSGI on, local shadow cache off, ISL Helper defaults 1/8 vs ours 2/6) + less flat fill - NOT the Bottled version. HARD: Bottled 1.0.12+ refuses KIEFX SH2 .fx in Data\\enbseries = Picta lane dies; never copy his package or whole SettingsUser.json"
metadata:
  node_type: memory
  type: project
  originSessionId: 91294a0d-ce03-47eb-8c5f-7425e9bd2ed4
  modified: 2026-10-17T15:49:46.874Z
---

Zip extracted read-only to the 10-17 session scratchpad `friend1016\extract`; comparison workflow results in
`friend1016\compare_out\` (5 lenses + synth + 2 verifiers). Nothing installed.

**Proven differences (his vs ours, 10-17):** Light Limit Fix EnableContactShadows true vs false; ScreenSpaceGI runs vs our
'Disable at Boot' ScreenSpaceGI=true (off since the 08-22 outdoor wash); EnableLocalShadows false/8 samples vs true/4; ISL
Helper his ships no ini (compiled defaults intensityScale 1 / shadowBoost 8 likely) vs ours 2 / 6 (SKSE_ISL.log: converted=1608
intensity=2.00 boost=6.00); he has CS Light (9 'Interior Windows' Light Placer JSONs = daylight bulbs at window meshes; plugin
has no CELL records); no Helios (Helios Luma JSONs give ~246 interiors UsesSkyLighting = flat sky fill 4-8x Lux's template);
ReShade off (ours: Northman II glow/bloom/blur passes) and no PureDark NR (ours F8 toggle); NAT E11 interior values (point curve
1.0 vs Picta 2.3-4.0 = amber vs deep red-orange candles, ColorPow 1.8 vs 1.5, fire 3.0/curve 1.2 vs 1.3/3.3).

**Ruled out:** real sun-through-window shadows (CS Interior Sun needs cell flag bit 15, set nowhere on either side), Screen Space
Shadows (exterior-only), the Bottled version itself (Interior Sun/Skylighting/IBL/E11 interior code identical; only LLF caster
handling + 4th interior shadow map changed). Bottled forces iNumFocusShadow 0 at startup.

**Traps found:** Bottled #2878 (1.0.12+) refuses encrypted presets outside game-root enbseries -> our SH2 in Data\enbseries would
fail = whole Picta grade gone. Interior-only SSGI = SceneSettings\InteriorOnly\<x>_ScreenSpaceGI.json {"_feature":"ScreenSpaceGI",
"Enabled":true} + global Enabled false + remove from Disable at Boot; pressing CS 'Save Settings' INDOORS then writes Enabled=true
globally (outdoor wash returns in every profile). SettingsUser.json is shared by all Bottled profiles. Breezehome = 0165A8 (0165A7 is
the Temple of Kynareth). Helios-lite (UsesSkyLighting false per cell, region kept) must sit ABOVE Helios.

**APPLIED 10-17 (user picked all four; MO2+game closed; backups `*.bak-friendlook-20261017`):** (1) SettingsUser.json
'Light Limit Fix'.EnableContactShadows true; (2) 'Disable at Boot'.ScreenSpaceGI false + 'Screen Space GI'.Enabled false +
overwrite\SKSE\Plugins\CommunityShaders\SceneSettings\InteriorOnly\Authoria_ScreenSpaceGI.json {"_feature":"ScreenSpaceGI","Enabled":true}
(format read from SceneSettingsManager.cpp@4ca678b: _feature + exactly ONE non-underscore key; State Save ignores scene state, so CS
'Save Settings' indoors DOES write Enabled=true globally); (3) ISL Helper ini intensityScale 2->1, shadowBoost 6->8 (mod ini; no overwrite
copy); (4) new mod 'Authoria - CS Light - Interior Windows' (9 CS Light 'Interior Windows' LP JSONs, md5 = friend's, lights
DefaultSunlight01NS + FXLightRegionSunlight, vanilla, no plugin) '+' above '+[NoDelete] Lux CS' in PICTA (line 75) and HPH (72). 149/300
window meshes resolve here (the 147 ws_* are Window Shadows Ultimate variants, absent). Helios's XEMI rule zHelios_LP.json retargets
DefaultSunlight01NS LP lights to Helios_WeatherFx -> check XEMIUtil.log 'patched' after launch. Post-launch checks owed by me:
CommunityShaders.log '[SceneSettings] Loaded InteriorOnly overwrite: Authoria_ScreenSpaceGI.json', SKSE_ISL.log intensity=1.00 boost=8.00,
SettingsUser 'Screen Space GI'.Enabled still false.
**Window Shadows Ultimate** (Nexus 150494, CarbonDice/Dlizzio, needs Ambient Templates 153425 + BOS + XEMI) = the mod literally named
for interior window shadows; its page lists LUX as INCOMPATIBLE. Unknown if the friend runs it (not in his zip) - ask him before chasing.

**CORRECTION 10-17 (friend's MO2 screenshot): 'Nat CS' is UNTICKED, 'Nat ENB' (Root) is his LIVE preset**, and he does NOT run
Window Shadows Ultimate. The compare workflow read Nat CS values - wrong for interiors. Nat ENB base (diff: natcs_vs_natenb.txt in the
session scratchpad, 274 base-ini key diffs): [ENVIRONMENT] IgnoreWeatherSystemInterior=true (base governs every interior), AmbientInterior
0.35/0.35 with AmbientDesaturationInterior 1.0 (neutral grey fill) vs Picta templates 0.82-0.86 day / 0.49-0.51 night desat 0; point 0.5
curve 1.0/1.2 desat 0.2 vs Picta 1.15/0.27 curve 2.3/3.6; ColorPowInterior 1.0 vs 1.8; FIRE 6.0 curve 1.2 vs 1.3/3.3; LIGHTSPRITE 0.22
curve 1.0 vs 0.42/0 curve 3.37; Specular amount 5 / power 4 / fromLight 0.5 vs 1 / 2.5 / 0.25; IBL interior reflective 0.1 additive
0.05; interior fog tint warm day 0.729,0.455,0.212 cool night x0.2; adaptation Interior max-brighten 0.05 (dark rooms stay dark).
His shaders = Nat ENB's plain NAT 3.1.1C .fx (TECHNIQUE=3), not in his Bottled package.

**How to apply:** user picks which settings to adopt; settle interiors in PICTA before building the baby
([[picta-astralite-baby-design-20261017]]) so the baby inherits them. Related: [[lux-cs-removes-shadow-lights]],
[[shadowcasting-lights-patch]], [[screenspace-gi-exterior-colour-cast]], [[e11-direct-lighting-dead-indoors]].
