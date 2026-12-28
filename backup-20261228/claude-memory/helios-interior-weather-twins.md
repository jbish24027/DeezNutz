---
name: helios-interior-weather-twins
description: "Helios is NOT a lighting mod - it shows the outdoor weather indoors via 85 name-matched twin WTHR records looked up as 'Helios_<outgoingEditorID>'. Any weather mod that ADDS weathers breaks the match. Helios.esp masters only vanilla, so it survives an Astralite retirement."
metadata: 
  node_type: memory
  type: reference
  originSessionId: 391808bb-d247-452f-aee3-358bad54babc
  modified: 2026-09-25T21:58:25.857Z
---

Read 2026-08-24 from the mod folder, its Papyrus, and houseCARL.

**What it does.** Helios makes interiors show a dimmed copy of the weather happening
outside. It ships **zero light records and zero cell-lighting edits**.
`Helios.esp` (151 records, ESL, masters vanilla only) defines 85 interior "twin" weathers
named `Helios_<originalname>`, 54 interior weather regions, 7 interior sounds, 3
volumetric profiles, 1 imagespace, 1 quest. It overrides nothing.
**868 JSON files under the mod's `Luma\Cell\Helios.esp` folder** attach a Helios region
and a visible sky to each interior cell — no plugin does that, which is why the Helios
regions never affect the outdoors.

**The lookup is BY NAME.** `Helios_Alias.pex`: on cell change, if interior, read the
region via clutil.GetRegion, test the name for the `Helios_` prefix, then build
`targetEditorID = "Helios_" + mmsf.GetEditorID(outgoingWeather)` and fetch it with
`emittanceutil.GetByEditorID`, then SetWeatherInstant. **So a weather mod that RENAMES or
ADDS weathers silently breaks the match.** Astralite is safe only because it defines zero
new WTHR records — it retunes vanilla in place. Picta adds ~196 and repoints every region
and climate onto them: of the 112 weathers Picta's regions/climates can deliver, Helios
has a twin for **five**.

**There is no off switch.** The MCM has exactly one option, a debug toggle, whose tooltip
reads "Toggles debug notifications for weather changes, weather region, and fallbacks" —
so a fallback path EXISTS but what it falls back to was not settled from the compiled
script. **Cheapest test: enable the debug toggle, stand outside until a weather is
running, walk into any interior. It prints Outgoing / Target / fallback.** Do that before
authoring twins.

**Softener:** Helios's own 54 interior regions carry weather lists made of Helios twins,
so interiors still get a sane Helios sky even when the match fails. What degrades is the
outdoor-to-indoor MATCH, not interior weather itself.

**Plugin dependency map (matters for any weather swap):**
- `Helios.esp` — masters vanilla only. **Survives anything.** Keeps all 85 twins + 54 regions.
- `Helios_Astralite.esp` — 144 pure overrides (84 WTHR + 54 REGN + 6 SNDR), 0 defined.
  Masters Astralite Weathers.esp -> dies if Astralite is retired. Losing it only means
  interiors use Helios's default grade instead of Astralite's.
- `Helios_Astralite_Seasonal.esp` — 35 interior REGN, the ONLY carrier of the season gate
  indoors. Masters Astralite + Helios_Astralite + SWF + the SWF-Astralite patch -> dies.
  **But its content needs no weather-mod dependency at all** (it wires Helios's OWN twins
  to SWF globals), so it can be rebuilt as a Helios+SWF-only plugin. Do that.
- `Helios_Astralite_Radiant.esp` — brightness variant, ambient +~40%, currently OFF.
- `Helios_Lux.esp` — 37 records, strips the imagespace/lighting template Lux puts on 30
  room markers so the Helios weather imagespace can win.

**Cost of a full variant for a weathers-adding mod:** ~85 twin overrides + ~107 brand-new
twins. Large. The author's transform is derivable (drop precipitation, flags to Pleasant,
all imagespace slots to Helios_ImageSpace, the 3 Helios volumetric profiles, zero sun
glare/damage/wind, fog to 300000, ambient down ~65%, swap in the 7 Helios sounds) but
unproven — validate by scripting it against Astralite's weathers and diffing the output
against the shipped `Helios_Astralite.esp` before trusting it.

**Static verification 2026-09-25 (PBR profile, houseCARL):** all four Helios plugins active (Helios, Helios_Lux,
Helios_Astralite, Helios_Astralite_Seasonal) plus 8 Helios_Lux_JK patches; the 35 interior REGN are WON by
Helios_Astralite_Seasonal.esp with the SWF globals in place (Season_Common_Pleasant/PleasantA/Overcast/Rain/
Rain_Storm/Snow/Snow_Storm on Helios twins); the exterior chain still won by `Authoria - Patch - Snowy Holds
Seasonal Snowfall.esp` (34 REGN, SN_Season_* globals). 64 of the 84 twin WTHR are won by our
`Authoria - Patch - Astralite Dawn Warmth.esp` = pure forwards (delta vs Helios_Astralite: 64/64 identical).
Script chain present: Helios_Alias.pex + Helios_MCM.pex, clutil/emittanceutil from `Luma Utility` (LumaUtil.dll
1.7.0, Address-Library independent; log shows InitCell + CellChange hooks installed), mmsf from `MMSF`; 870 Luma
cell jsons across the plugin folders. Papyrus logs (2 real sessions of 09-16) carry zero Helios errors.
**Known gap:** `Astralite ENB.esp` (the Soul Core plugin) DEFINES 14 new WTHR (SkyrimStormRainRE,
SkyrimStormSnowBlizzard, Seasons_CloudySnow/02, SoulCairnBlood, JawzSkyrimStormRain, 8 DLC02 volcanic variants)
with NO Helios twin; winning REGN that can roll them = 12: Karthspire Redoubt, DLC01 Grove/Ice/Weather02/03,
Solstheim VolcanicAsh01/02 + RavenRock01, four Wyrmstooth regions. No mainland hold region. So the
outdoor-to-indoor match holds across mainland Skyrim; in those 12 areas some weathers fall back to Helios's own
regional list. Fix if wanted: author twins for those 14 (transform per the paragraph above), ~14 records.
Effects 11 side (separate): Soul's `_weatherlist.ini` has no Helios twin FormIDs, so interiors get the
enbseries.ini base grading under E11 rather than the outdoor weather's file - unchanged by the core swap.
Runtime test still owed: MCM > Helios > debug toggle, outdoors until a weather runs, enter an interior, read the
Outgoing / Target / fallback notification.

Related: [[seasonal-weather-chain]], [[picta-swap-assessment]], [[lux-cs-removes-shadow-lights]],
[[effects11-core-swap-20260925]].
