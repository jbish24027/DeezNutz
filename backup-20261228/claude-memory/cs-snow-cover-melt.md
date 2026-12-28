---
name: cs-snow-cover-melt
description: CS Snow Cover fire melt only recognises greyscale-palette (vanilla-style) flames; Embers XD flames never register; snow line edited off 2026-08-11 removed all CS snow outside snowfall
metadata:
  type: project
---

Realtime snow accumulation/melting in the CS build is the **Snow Cover** feature inside
"[NoDelete] Community Shaders AIO" (Bottled Shaders dev build 2026-08-09, settings v1-8-0-0).
Full record: `C:\1. AUTHORIA\CS-SNOW-COVER-NOTES.md` (section 8 is RETRACTED, section 9 is current).

**HARD LESSON 2026-08-17:** I declared the fire detector a "DLL bug, works for nobody" from a
static scan that missed a VIRTUAL call (`SnowCover::Reset` via `State::Reset`'s vtable loop).
The user had SEEN it work. Their statement was the hypothesis and I overrode it. Never again:
"never called" from a direct-call scan is not evidence for a virtual method.

**How fire melt actually works (verified by disassembly + PDB):** the effect-shader hook requires
the draw's raw technique to have AddBlend + GrayscaleToColor, then a fire/flame/ember/candle
keyword in the source or greyscale texture path, bound radius in (0,512], within FireMaxDistance.
`Reset` fades each tracked fire's strength toward 1.0 at 1.6/sec while seen; count = fires with
strength*radius >= 1. GrayscaleToColor comes from the mesh's BSEffectShaderProperty
shaderFlags1 **bit 4 (0x10)** = Greyscale_To_PaletteColor.

**Consequences in this build:**
- Flames spell (Flame VFX Edit / KittyVFX) HAS the flag + GradFlame01 palette -> registers.
- Embers XD flames (3.1.9, 3.2.6, FYX EmbersXD edition, PG Output copies) LACK it (full-colour
  mx_fireatlas02) -> `Tracked fires: 0` at any Embers campfire is CORRECT, always was.
- User's Candle Flame VFX Edit lacks it too.
- Fix routes: Embers XD FOMOD "Flames Style" -> **Vanilla Flames** (+ FYX vanilla edition + redo
  PG Output copies), or upstream request to drop the GrayscaleToColor requirement.

**Snow line:** all six `Shaders\SnowCover\*.json` were edited 2026-08-11 to
SummerHeightOffset = WinterHeightOffset = 9999999 (shipped 20000 / -20000, proven from the AIO
archive in downloads). That removes ALL CS snow outside active snowfall, so nothing melts in clear
weather. This is the most likely "it worked, then stopped". The texture repoint in the same edit
to `Shaders/SnowCover/default/main` was correct (shipped PBR paths don't exist in this build).
User's 08-17 "keep snowfall-only" choice was made before this consequence was proven - re-ask.

Snow line math: snow when p.z > -SeasonalAltitude; two sources max()'d (altitude/season, weather
accumulator TimeSnowing); fire melt is a final multiplier, so no CS snow = nothing to melt.

RESOLVED 2026-08-17: whole chain CONFIRMED in game (red-tint test + max melt radius + Flames = big cleared circle).
White under the melted layer = Seasons of Skyrim winter snow, a different system Snow Cover cannot melt =>
in Seasons winter months (12,1,2) melt is invisible; test/see it in non-winter months or `set gamemonth to 4`.
Embers flame styles: XD/orange/yellow NO palette; **Embers HD Flames**, Vanilla, Inferno QUALIFY (from 3.1.9 archive).
Panel route needs no file edit: Worldspace Config -> Weather and Seasons -> Summer 20000 / Winter -20000 -> Save.
Panel labels: "Melt Snow Near Fire", "Tracked fires: %u", "Config status", Debug Info shows
TimeSnowing / SnowingDensity / Month.

**History lives in [[nat-weather-swap-assessment]]** (sections 'SNOW COVER INCIDENT 2026-08-10', 'SNOW COVER RESTORED',
'SNOW COVER ROUND 2 2026-08-11'): weather-only was a DELIBERATE 3-part design (9999999 snow line + Snow-flag strip on
8 ambient weathers in `Authoria - Patch - Snowy Holds Seasonal Snowfall.esp` + texture repoint) so Snow Cover never
paints over Unfrozen's green Dawnstar in summer. Net (Discord, 2026-08-18) confirmed: some fires aren't labelled
fire, Flames works, melt only removes Snow Cover's own snow, never Seasons' snow => in Seasons winter no visible melt.

Related: [[never-override-user-diagnosis]], [[embers-xd-326-cs-migration]],
[[never-launch-mo2-or-game]], [[two-light-systems-check-mesh-first]].
