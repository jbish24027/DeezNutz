---
name: picta-swap-assessment
description: "PLAN ONLY 2026-08-24: Picta - Weathers of Aurbis - Repainted 1.0.1 to replace Astralite + Soul Core. Feasible under Effects 11 (same shader core) but needs 4 authored patches; Picta 1.0.1 ships broken references; 4K assets are archived."
metadata: 
  node_type: memory
  type: project
  originSessionId: 391808bb-d247-452f-aee3-358bad54babc
  modified: 2026-08-24T18:51:42.687Z
---

Assessment written 2026-08-24, plan at `PICTA-SWAP-AND-CS-UPDATE-PLAN-20260824.md`.
**PLAN ONLY — nothing installed.** User decisions: 4K assets, CS keeps the sun (no EVLaS),
drop Mists of Tamriel, update the shader core, carry Astralite's wetness boosts, and
**seasonal weather is a hard requirement**.

**Verdict: feasible.** Picta and Soul Core share the Silent Horizons 2 shader core, so the
ENB swap is like-for-like — both are 37 sections / ~2000 keys and Effects 11 reads the same
16 and ignores the same 21. No new capability loss.

**PROOF Effects 11 is live** (a subagent wrongly called it inert): the CS log has
`Loading Feature: 'Effects11'` and `[WeatherManager] Weather file not found: ...` walking
Soul Core's `_weatherlist.ini`. The disabled `[NoDelete] Effects 11` MOD is a red herring —
the AIO build supplies Effects 11 itself.

**THE ROUTING PROBLEM (main ENB work).** Picta routes weather files through the *ENB
Worldspace Weatherlists* helper. Effects 11 has ZERO support for it (no such string in the
DLL); it reads only `_weatherlist.ini` and `_locationweather.ini`. Picta's own flat list is
a leftover pointing at a folder absent from the 1.0.1 package. **As shipped, all 100
regional looks never load.** Fix: the per-worldspace list is a single file covering every
worldspace, so it flattens with no loss. Picta's short WeatherIDs (`1A0001`) are the real
FormIDs **with the load-order byte stripped** — verified against its REGN records
(`041A0001`). Generating the flat list is mechanical (110 entries) but is tied to the ESM's
load slot — same family of trap as [[wheeler-rawids-die-on-esl-change]].

**Picta's [FIRE] uses the bare ENB names**, so it hits the same dead-key bug already fixed
for Soul Core ([[effects11-fire-uses-prefixed-ini-keys]]) across ~140 files. Its brightness
is 25 base / 5 per weather vs Soul Core's 1.0-1.6 — port the CURVE only.

**KreatE preset must be relocated.** Picta packages it inside `enbseries\KreatE\`; the DLL
says "Preset found inside of ENB directory but ENB isn't installed. Ignoring preset..." —
it must go to `Data\KreatE\Presets\`. Soul Core's preset carries 61 interior lighting
templates, Picta's carries none, so interiors change.

**★ SEASONS ARE PRESERVABLE — my first answer ("accept the loss") was WRONG.** See
[[seasonal-weather-chain]]. Picta overrides 35 of the 43 seasonally-gated regions and all
397 of its weather entries carry a null global. Needs two REGN-only patches (~42 exterior,
~35 interior). **The seasonal LOOK works only if the routing fix above is done**: the WTHR
records of Picta's green vs snow families are nearly byte-identical (they differ by WIND
band, not season), but their ENB files differ by 202 values — direct light goes warm-neutral
to cool-blue. So the season shows up through Effects 11, not through the records.
Result is **winter-vs-not-winter**, not four distinct seasons: only 2 of Picta's family pairs
line up rung-for-rung (Whiterun Tundra/Snow Tundra, Reach Mountains/Snow Mountains).

**PICTA 1.0.1 SHIPS BROKEN REFERENCES.** 12 weather links in its own REGN/CLMT records point
at FormIDs it never defines; **7 regions end up with an EMPTY weather list** (Darklight
Tower, 4x Mind of a Madman, Shrine of Boethiah, Forgotten Vale Canyon, 2x Soul Cairn
outskirts, Volkihar Castle Isle) plus a broken Soul Cairn climate. Darklight Tower is one of
the 43 seasonal regions. Needs a repair patch regardless of anything else.

**MODDED WORLDSPACES.** ~50 modded worldspaces get nothing from Picta (it covers 24 vanilla
+ DLC). Most roll plain vanilla weathers — and **Picta renames 4 vanilla weathers into
cinematic MQ one-offs** (SkyrimCloudy->Helgen intro, SkyrimFog->cart scene,
SkyrimStormSnow->dragon altar, HelgenAttackWeather->dragon attack). So Bruma, Unslaad,
Olenveld, Sancre Tor and 5 Vigilant worlds would get cinematic skies. 4-record forward patch.
Picta also collapses SkyrimClimate to one weather (a thunderstorm); Astralite already
collapses it to one (cloudy), so it is a content change, not a structural regression.

**DEPENDENCY CASCADE (scanned from every active plugin's masters).** `Astralite Weathers.esp`
is mastered by **8** active plugins, `Astralite ENB.esp` by 4, `Mists of Tamriel.esp` by 4 —
and dropping Mists alone breaks the user's own Snowy Holds Seasonal Snowfall patch. Retire
all of it in ONE session. `Seasonal Weathers Framework - Astralite Weathers.esp` does NOT
master Astralite and survives — a load-order hazard, not a break.

**LOAD ORDER: the hard rule holds.** Picta's page says load after DynDOLOD, but the LOD /
occlusion / FWMF / water tail plugins touch **zero CLMT and zero REGN** — the only records
Picta must win. Its WRLD/CELL copies are vanilla-valued forwarding copies. So Picta sits
where Astralite sits, above the output block ([[nothing-below-flat-maps-and-outputs]]).
Install position ~modlist line 3170: below Lux, Rudy Falling Leaves and Lamae's Gaze, above
Astralite. Keep `Picta Series - Improved Sky Meshes` ENABLED and BELOW (Picta's plugin needs
4 of its meshes); keep `Praedys Sky AIO` ABOVE (needs 2 of its aurora meshes, keeps stars.nif).

**4K ASSETS ARE ARCHIVED** — only 2K is a live MAIN file. 4K = fileId 745308, 940 MB down /
3.1 GB installed. Both asset files are 1.0.0; only ENB+Plugins moved to 1.0.1, so 4K is not
stale. Install 4K **or** 2K, never both.

**Silent Horizons 2 core 1.15 is nearly empty:** vs the installed 1.10 it is 2 files added
(SMAA LUTs Soul Core already ships byte-identically), 10 changed, 0 removed. The effect,
bloom and adaptation UI headers are BYTE-IDENTICAL, so those settings names did not change.
Changelog is one line (postpass grafting) and Picta's 2224 keys never mention grafting.
Safe, optional. Update BOTH copies (Data + Root Builder) — other profiles use the latter.

Related: [[helios-interior-weather-twins]], [[seasonal-weather-chain]],
[[cs-aio-build-update-traps]], [[effects11-menu-layout]], [[screenspace-gi-exterior-colour-cast]].


---

## ★ VERDICT 2026-08-25 — THE PRESET CANNOT BE PORTED AS AUTHORED. TWO BLOCKERS.

**BLOCKER 1 — ROUTING. Fixable by us, and it is the whole game.**
Picta routes its 91 exterior weather inis through `_worldspaceweatherlist.ini`. Effects11's
WeatherManager reads ONLY `_weatherlist.ini` and `_locationweather.ini` (proven from branch source
AND from the shipped DLL's 7 WeatherManager log strings). Picta's own root `_weatherlist.ini` has
10 filled entries: 9 interiors that work + 1 exterior pointing at a 1.0.0 folder that does not ship.
**As installed ~2.3% of Picta's authored settings apply; repaired it reaches ~56%** (Soul Core ~56%).
REPAIR RECIPE, verified:
- Picta's worldspace file has exactly ONE section; all 24 worldspaces map to the same nested list,
  so flattening is LOSSLESS.
- ★ TRAP: the root file already declares WEATHER001-WEATHER499, nearly all empty. All 100 nested
  section names COLLIDE. `GetPrivateProfileString` returns the FIRST match, so APPENDING silently
  yields nothing. **The root file must be OVERWRITTEN, not appended to.**
- Sub-path FileName values DO resolve (path is joined under enbseries/). Not a problem.
- Gated on `EnableMultipleWeathers` (Picta already sets true) — confirm after any preset edit.
- CAP: Picta sets `IgnoreWeatherSystem=true` on 11 categories and `IgnoreWeatherSystemInterior` on
  6; those ignore per-weather values even after the repair.
- Fallback semantics: a weather with NO list entry falls back to the base enbseries.ini for the
  WHOLE config; a weather ini that OMITS a key inherits that key from the base.

**BLOCKER 2 — SKY SCATTERING. Not fixable, and NOT a staleness problem.**
Picta drives `[SKY] GradientIntensity` to 0.025 by day (Soul Core: 1.0) — net **1/3400 of neutral at
the zenith, 1/370 at the horizon** — and rebuilds the sky from `[SKYSCATTERING]` (Intensity 10.0,
Amount 0.5-0.9, ScatteringColor white with ColorFromSun 1.0 so dawn/dusk hue is picked live off the
sun). Soul Core leaves the gradient at 1.0 and uses scattering as a thin overlay, off entirely on 8
of 21 weathers — which is why Soul Core is fine and Picta is not. **Scattering is a garnish for Soul
Core and the entire sky for Picta.**
★ **UPSTREAM DELETED IT ON PURPOSE.** `effect11sh2` was squash-merged to dev 2026-08-01 (PR #2302)
WITH scattering; on 2026-08-02 the lead maintainer merged PR #2599 "chore(effects11): remove
SKYSCATTERING" (-139/+4), reason given: inconsistent procedural scattering and randomized
cloud-lighting. **It existed for ~22 hours.** Current dev and main have zero. The only binary that
ever carried it was the per-PR prerelease for #2302, deleted by CI seconds after merge.
**Do NOT chase an effect11sh2 build:** it buys ~1 percentage point, is frozen 3+ weeks behind dev,
LOSES the shipped build's [WATER]/[DEPTHOFFIELD] block, still lacks worldspace routing, and means
maintaining a private fork of a rejected feature.

**WHAT IS AND IS NOT REACHABLE (corrected — an earlier "fatal" call was refuted):**
- REACHABLE: the procedural sun corona IS implemented (`ComputeProceduralSun` in Sky.hlsl) and Picta
  authors `[PROCEDURALSUN] GlowIntensity=500.0` in 111 of 118 files. It REPLACES baseColor and is
  tinted by the record's Sun colour (white in 101 records), so the black SunGlare does NOT kill it.
  Sun-tracking cloud rim light is also implemented and read.
- REACHABLE: `UseProceduralGradientWeights` (base ini only, absent from all 118 weather files,
  Soul Core runs it false) collapses the sky to a two-point blend and DISCARDS the middle stop —
  the one band Picta left least crushed. Setting it false restores it. One line, not a wall.
- NOT REACHABLE: the hemisphere-wide sun-relative sky-DOME gradient. Effects11's sky colour comes
  purely from view elevation; there is no azimuthal term.
- CS has NO atmospheric model at all: zero Rayleigh/Mie/aerial-perspective/transmittance-LUT.
  Its "Sky Gradient" feature is a dither-and-smooth pass (ChromaPreservation/DitherStrength/
  Smoothing), byte-identical between the 08-19 and 08-24 builds — the magenta bug was never fixed.

**THE REMAINING ROUTES:** (a) repair routing + raise the gradient back toward 1.0 across ~117 inis =
a re-graded Picta, scripted, no DLL change, reversible — the cheap experiment, do this first;
(b) real ENBSeries on a separate MO2 profile = Picta as authored, but that profile loses frame gen,
Snow Cover, SSGI, Skylighting and TruePBR; (c) install Picta's ASSETS only (sky meshes, cloud
panoramas, textures) and keep Soul Core; (d) drop it.

**★ AIO DEV BUILDS ARE NOT DISCORD-ONLY.** They are public GitHub prereleases at
github.com/community-shaders/skyrim-community-shaders/releases, one per open PR, no login needed.
The live build is `v1.8.0-pr2677`, asset `CommunityShaders_AIO-2026-08-24T13-15Z.7z`.
**Per-PR releases are DELETED when the PR merges — archive any build worth keeping.**
