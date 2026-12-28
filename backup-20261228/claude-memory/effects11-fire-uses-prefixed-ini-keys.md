---
name: effects11-fire-uses-prefixed-ini-keys
description: "AIO-era (08-23): [FIRE] read FireCurve*/FireIntensity* only. CORRECTED 2026-10-16 for Bottled: canonical Intensity*/Curve* AND the legacy Fire* names are both read, canonical wins, an editor save strips the legacy names - Picta's bare keys work; get key names from the DLL string table / source per DLL build"
metadata:
  type: reference
---

Proven 2026-08-23 by grepping the CS AIO DLL's setting-name table
(`mods\[NoDelete] Community Shaders AIO\SKSE\Plugins\CommunityShaders.dll`).

The Effects 11 `[FIRE]` section registers exactly four setting names:
**FireCurve, FireIntensity, GlowCurve, GlowIntensity**. The ini key is that name
plus a period suffix (`Dawn Sunrise Day Sunset Dusk Night InteriorDay
InteriorNight`), e.g. `FireCurveInteriorNight`.

Soul Core's preset ships `CurveDawn=` / `IntensityDawn=` (bare ENB names) in
`[FIRE]`. Effects 11 never reads those, so fire fell back to 1.0 for every slot
and the Weather tab showed 1.00 in all 16 rows. My 2026-08-22 edit wrote the
bare `Curve*` names and was therefore completely inert - the menu was right and
the file was wrong.

**Rule: get the key name from the DLL's string table, not from the preset file.**
`grep -oa` the DLL for the label shown in the menu; the label IS the key base.
Other sections do use bare names (`[ENVIRONMENT] AmbientLightingIntensity*` is
correct), so the mismatch is per-section - never assume.

Still unapplied on purpose: `FireIntensity*` (preset intends 1.1-1.6, engine
uses 1.0). Ask before writing it.

Fixed 2026-08-23: `FireCurve*=2.0` written into `enbseries.ini` + all 21 weather
preset inis. Backup `_backups\2026-08-23 - E11 FireCurve key fix\`.

Related: [[effects11-menu-layout]], [[cs-aio-build-update-traps]]

## CORRECTED 2026-10-16 (Bottled 1.0.11, EffectManager.cpp 216-219, verified by the lighting-tune workflow)
`RegisterTimeOfDaySetting("Intensity","FIRE")` / `("Curve","FIRE")` plus `SetSettingLegacyKey(... "FireIntensity")` /
`("FireCurve")`: BOTH spellings are read. Same period: canonical `IntensityDay` beats `FireIntensityDay`; an unsuffixed
canonical `Intensity=` overrides every legacy value; any E11 editor save of a FIRE value rewrites the section with the
canonical names only. Picta's bare keys are therefore live under Bottled. Write new files with the bare names only.
Also verified: `[WINDOWLIGHT]`, `[COMPLEXFIRELIGHTS]`, `[COMPLEXPARTICLELIGHTS]`, `[OBJECTGLOW]` are not implemented by
Bottled's E11 (dead text). See [[picta-lighting-tune-20261016]].
