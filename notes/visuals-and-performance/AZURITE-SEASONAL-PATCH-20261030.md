# Azurite Seasonal patch (2026-10-30)

Profile: `DEEZ CS NUTZ - AZURITE E11 TEST` only. Untested in game.

## What was installed

- `Azurite Weathers III - Enhanced` 1.3.1 (Nexus 150269). FOMOD picks: Edited Sun (the author's recommended pick), 4K clouds,
  Mists of Tamriel patch, Alluring Sunsets patch. Darker Nights skipped.
- `Azurite Weathers - Alluring Sunsets and Sunrises` (Nexus 119148).
- Plugin order: Azurite Weathers III > Azurite Sunsets > Enhanced > Enhanced MoT patch > Enhanced Sunsets patch,
  all right after `Mists of Tamriel.esp`. All of them are ESL.
- `houseCARL - Authoria - Patch - Azurite Seasonal` (ESL, 81 REGN, form 44, 12 masters). Its plugin sits right after the
  unticked `Authoria - Patch - Picta Seasonal.esp`, in the `Authoria - Custom Patches` group.
- Backups beside the profile lists: `*.bak-pre-azurite-enh-20261030`, `*.bak-pre-azurite-seasonal-20261030`.
- `ModOrganizer.ini` selected_profile is now the test profile (backup `ModOrganizer.ini.bak-pre-azurite-seasonal-20261030`).

## Why Azurite's own seasons were not enough

- Azurite 3.35 gates 142 entries with SeasonWinter/SeasonRain, but leaves the big snow entries ungated.
  Before the patch, July snow was Winterhold 90%, Windhelm/Snow 59%, Mountains 66%, Tundra Marsh 65%,
  Coast 30%, Solstheim snow 70%, and Skaal and Coast Fog 100%.
- In winter it rained in Falkreath (22%) and about 6% elsewhere. SeasonWinter=5 also made it snow in spring.
- AzuriteSeasons.pex only updates on sleep or load, so a new game runs on the default values until the first sleep.
  SWF updates on init, on load, on sleep, and on a month change (through its ability), so the patch uses SWF globals.
- The official SWF "Vanilla - Azurite" file (2022) predates 3.35. It drops the Seasons_* weathers, so it was not used.

## Rules (same as the Picta Seasonal patch, 10-13)

- Snow only on SWF Autumn and Winter globals. The SN_ lane applies where the region was snowy before (July 30% or more).
- Rain only on Spring, Summer and Autumn, using the plain lane. Azurite's spring-only rain (SeasonRain) goes on Season_Spring.
- GlobalGloom entries (always off) are kept. Weathers without precipitation keep Azurite's static chances.
- Ash weathers count as ash, not snow, so Solstheim ash storms can happen all year.
- December snow is fitted to the old Snowy Holds amount (`snowy_dec.json`) by choosing how many snow entries carry over,
  with the Snow_Storm bucket as a lighter weight. All are within a few points except Tundra Marsh: 67% vs 57%.
- Regions that were 100% snow (Coast Fog, DA02, Japhet's Folly, Skaal) borrow non-precipitation weathers from a neighbour.
  Wyrmstooth had no snow weathers at all, so it got WeatherSnow's snow weathers.
- 34 Helios interior lists were copied from the Picta Seasonal patch. They use only Helios twins and SWF globals,
  and the Fallowstone list was left out.

## Result (live load order, read back through houseCARL)

The patch wins 81 of 81 regions, and every list matches the plan exactly. No patched region snows from March to August
or rains from December to February. 0 dangling references, 0 missing masters.

These 53 regions still break the rules on purpose, as designed: the Forgotten Vale, the Soul Cairn, Volkihar's storm island,
Frostfire Glade, Skuldafn, Fallowstone, the LotD Planetarium, Helios_WeatherFx, and other-realm mods (Glenmoril, Olenveld,
Unslaad, DAc0da, ksws07, Gray Fox, Icemoth, Inigo, ECSS).

Climates: the Fair is dry. SkyrimClimate's fallback (100% snow) is only used where no region covers the ground, so it was left alone.

## Rebuild

Tools and data are in `C:\1. AUTHORIA\_tools\azurite-test\seasonal\`: `gen_azurite_seasonal.py` builds the ops,
and `season_model.py` runs the month model. The scripts point at the 10-30 session scratchpad, so repoint `SP` before reuse.
Re-export the REGN winners and WTHR flags with houseCARL first. Any Azurite update means rebuilding this patch.
