---
name: seasonal-weather-chain
description: "Seasonal WEATHER in Authoria = globals on REGN weather entries (Seasonal Weathers Framework), carried by 3 plugins; Unfrozen/Seasons of Skyrim touch ZERO weather records. Any weather-mod swap must rebuild the region wiring or seasons die."
metadata: 
  node_type: memory
  type: project
  originSessionId: 391808bb-d247-452f-aee3-358bad54babc
  modified: 2026-08-24T18:50:39.788Z
---

**Two systems, often confused. They share only the calendar.**

**1. Unfrozen / Seasons of Skyrim = LANDSCAPE ONLY.** Proven 2026-08-24 by reading all
362 Seasons config files across 51 mods: their only sections are Worldspaces,
LandTextures, Statics, Trees, MovableStatics, Activators, Flora, Furniture, Grass,
Blacklist. **Not one weather section anywhere.** No Unfrozen-named plugin touches a
WTHR, CLMT or REGN record. So "unfrozen weather" does not exist — swapping weather mods
cannot hurt Unfrozen, and protecting Unfrozen does not protect seasonal weather.

**2. Seasonal Weathers Framework = the weather half.** Mechanism, read from its bundled
Papyrus source: the ESP defines 70 season globals + a month tracker. A start-game quest
puts a constant-effect ability on the player; when the vanilla GameMonth global changes
the script writes a 0-100 number into each global for that month. **A REGN weather entry
has three parts: weather, static Chance, optional Global. A filled Global REPLACES the
static chance** (entries deliberately ship at Chance 0). 70 globals = 5 scopes (Common +
4 seasons) x 2 lanes (plain / SN_ for snow regions) x 7 buckets (Pleasant, PleasantA,
Overcast, Rain, Rain_Storm, Snow, Snow_Storm). 4 hardcoded seasons; Jan/Feb/Dec winter.
It also applies 4 seasonal IMAD image-space modifiers.

**★ THERE IS NO PATCH DISCOVERY.** No FormList, no keyword, no plugin-name check, no MCM
registration, no SKSE. A patch is simply any plugin whose REGN records point at those
globals. So a patch for ANY weather mod is possible without touching the framework.
**A patch is REGN records and nothing else** — the Astralite patch is 35 REGN / 0 defined,
the NAT-ENB patch 40 / 0. **No per-season WEATHER records are needed, only per-season
weather LISTS built from weathers that already exist.** Caveat: a region can only roll a
weather already in its list, so where a mod's regional list has no snow at all the patch
must APPEND one (Chance 0 + a winter global).

**The three carriers in this build (all die or fight on a weather-mod swap):**
1. `Seasonal Weathers Framework - Astralite Weathers.esp` — 35 exterior REGN.
   **Does NOT master Astralite** (masters: Skyrim/Dawnguard/Dragonborn/SWF) so it survives
   an Astralite retirement — which makes it a load-order hazard, not a broken plugin.
2. `Authoria - Patch - Snowy Holds Seasonal Snowfall.esp` — ~34 exterior REGN, currently
   the winner. Masters Astralite Weathers + Astralite ENB + **Mists of Tamriel**.
3. `Helios_Astralite_Seasonal.esp` — 35 **interior** REGN. See [[helios-interior-weather-twins]].
Together they gate 43 exterior regions.

**How to apply when swapping weather mods:** count how many of the 43 gated regions the
new mod overrides (Picta overrides 35 of 43, all with null globals — seasons would die),
then author one new REGN-only patch per lane, copying the NEW mod's region version so
shape/sounds/map colour/flags carry, and filling the Global on every entry. Disable all
old carriers in the same session or the loser's full list overwrites the swap.

Related: [[astralite-dawn-dusk-tone-down]], [[helios-interior-weather-twins]],
[[picta-swap-assessment]], [[ask-before-batch-load-order-writes]].
