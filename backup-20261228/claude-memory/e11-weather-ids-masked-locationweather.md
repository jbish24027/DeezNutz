---
name: e11-weather-ids-masked-locationweather
description: "Live Bottled Effects 11 masks weather-list IDs to the low 6 hex digits on read AND at runtime lookup - _weatherlist.ini no longer depends on the ESM's load index (the August 381A0001 list still works); duplicate section NAMES lose silently (first wins) while a re-listed ID moves to the LAST section - append with unique names, never blind-overwrite; WeatherIDs lines cut at 1023 chars; ESL-flagged plugins keep their light slot in the masked bits; _worldspaceweatherlist.ini still unsupported; _locationweather.ini = [worldspace local ID] location local ID = fake weather ID, gated on [WEATHER] EnableLocationWeather, only in cells with a Location - the route for per-worldspace fixes"
metadata:
  node_type: memory
  type: project
  originSessionId: e4556cce-f5d1-44c7-8bc9-e39b38c252f1
  modified: 2026-09-30T16:43:47.178Z
---

Read 2026-09-30 from `WeatherManager.cpp` + `EffectManager.cpp` on `InTheBottle/Bottled-Shaders@Bottle-Compendium`
(diffed against the August code the DLL strings still match).

- `ParseHexID` now returns `stoul(hex,16) & 0x00FFFFFF`; `EffectManager` strips the plugin index from
  `sky->currentWeather->formID` the same way before `GetEffectiveWeatherID` / `FindWeatherEntry` /
  `GetWeatherIndex`. So the load-index dependence recorded in [[picta-swap-assessment]] and the
  "REGENERATE if the ESM moves" note in Picta's `_weatherlist.ini` are retired for Bottled. Local-ID
  collisions between plugins are now the theoretical risk (Picta's are 1A0001..; low).
- Parsing still uses `GetPrivateProfileSectionNamesA` + `GetPrivateProfileStringA`, so the shipped
  root file's empty WEATHER001-499 sections still shadow appended ones: OVERWRITE the root list.
- Section name must start with `WEATHER`; `FileName` relative to the enbseries folder; `WeatherIDs`
  comma list; a weather with no entry falls back to the base `enbseries.ini`; missing file -> warn.
- `_locationweather.ini`: each section name is a worldspace local FormID in hex; each entry
  `<location local hex>=<fake weather hex>`; at runtime worldspace = parentCell's worldspace,
  location = `parentCell->GetLocation()`; `locationID == 0` -> no override; `[WEATHER]
  EnableLocationWeather` must be true (Picta ships false). The fake ID is then looked up in the weather
  list, so it must have a WEATHER entry. `GetWeatherIndex` also feeds `enbWeather[0/1]` to the shaders.
- `_worldspaceweatherlist.ini` (Kitsuune's KiLoader plugin) is still never read.

**Why:** the friend's per-worldspace Picta fixes (worldspaces Picta base does not cover) were authored
for the ENB helper; under Effects 11 they route either globally by weather ID or per worldspace via
`_locationweather.ini`, and only where cells carry a Location (census with houseCARL first).

**How to apply:** intake checklist in `C:\1. AUTHORIA\PICTA-DLSS5NR-PLAN-20260930.md` section 5.
Related: [[bottled-sh2-extender-bridge]], [[esm-overrides-lose-to-later-esp]], [[wheeler-rawids-die-on-esl-change]].

## CORRECTED 2026-09-30 by the verification pass (three refuters, one empirical ctypes test on this box)

- "Overwrite, never append" was WRONG: any section whose name starts with `WEATHER` (case-sensitive, any
  number, no 001-499 range - the 499 was Picta's shipped stub count) is read. A DUPLICATED section name is
  silently ignored (first wins); an ID listed again under a NEW name is re-mapped (LAST wins) - that is the
  way to override a mapping without rewriting the file. Append with unused numbers (091+ on the live list).
- A `WeatherIDs` line is read into a 1023-char buffer and cut mid-token (a cut token becomes a bogus valid
  ID): split long entries across sections sharing one FileName. Section-name total < 32 KB.
- Masking keeps the LOW 24 BITS, not "the local ID": full plugins become index-free, but an ESL-flagged
  plugin's FExxxYYY masks to xxxYYY = light-slot dependent. Six light plugins define WTHR here (Helios,
  Supernova, ksws03, Lux - Forgotten City, Dragon Tweaks, AP Sev Cut); two full plugins sharing low-24-bit
  IDs collide (last section wins). Census before importing any foreign ID (`wthr_census.py`).
- Never drop the friend's 502-section list over ours: it removes 1B0005/9/10/11/12/13 and re-maps 1A0249,
  0C821E, 012F89, 0D9329, 0C8221. Merge: keep the live 90 sections, append realm entries only.
- `_locationweather.ini` matches the CELL's own location exactly (engine GetLocation: encounter-zone
  location > cell XLCN > worldspace XLCN fallback - the fallback is disputed, test with one Bruma line
  `[A764B] 6036AD=<fake>`); both current and previous weather become the fake ID (no transitions) -> single-
  mood realms only; fake IDs non-zero and free in the census; `[WEATHER] EnableLocationWeather=true`;
  section `[0]` for interiors; lists re-read by the editor's Reload Shaders (no restart); log
  `[WeatherManager] Loaded location weather for N worldspaces`.
- Everything for E11 lives in `Data\enbseries` of the Picta Data mod; the friend's Root-layout lists and
  his `Picta - Weatherlists\*.ini` / `_worldspaceweatherlist.ini` are inert.

## ADDED 2026-10-16 (built and verified: interiors routed by location in the Picta lane)
- Interior cells have no worldspace -> the section is `[0]` (or `[00000000]`; both parse). Runtime key =
  `parentCell->GetLocation()` (XLCN, else the encounter zone's location); APStartCell has neither -> base ini.
- The section is read through the Windows profile API with a 32 KB buffer: BARE `id=fake` lines, no inline comments (an
  inline-comment format made the section 39 KB and Effects 11 silently dropped ALL of it). Comments only outside the section.
- No fallback from a worldspace section to `[0]` and none the other way: exteriors can never match an interior line.
- Fake ids need a `[WEATHERnnn]` section; a routed file may be SPARSE (omitted keys/periods inherit the base ini, omitted
  fx rows inherit the root fx ini) but `[BLOOM]`/`[LENS]` stay dead while the base IgnoreWeatherSystemInterior flags are true.
- Light-plugin location ids are light-slot dependent (19 of the 961 mapped). Generator + API read-back:
  `_tools\picta-bridge\picta_authoria_overlay.py` / `verify_lighting_tune.py`. See [[picta-lighting-tune-20261016]].
