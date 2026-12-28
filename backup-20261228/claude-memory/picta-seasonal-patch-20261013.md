---
name: picta-seasonal-patch-20261013
description: "Seasons rebuilt for the Picta lane 2026-10-13: ESL 'Authoria - Patch - Picta Seasonal.esp' (82 REGN + WTHR + CLMT + Frostfall FLST) + Helios exit-weather script override; zero winter rain, old snow amount; PICTA profile only"
metadata:
  node_type: memory
  type: project
  originSessionId: ca7edc79-9d9f-4ed1-88fc-8d333eaa0988
  modified: 2026-10-13T12:49:53.590Z
---

**Why it exists:** Markarth rained at the end of December. Picta 1.1.1 gives every region one of two static
17-entry lists with no SWF globals: a RAIN list (21 regions incl. Markarth and the Reach, 25% rain every month, 0
snow) and a SNOW list (20 regions, 25% snow every month incl. summer). Picta's esm defines six snow MASTER weathers
(C05, D05, D06, E02, E05, E06) that only the snow list uses. All three Astralite-era carriers were off in the lane.
See [[swap-must-carry-every-dependent-feature]], [[seasonal-weather-chain]].

**User picks 2026-10-13 (all the recommended options):** zero rain Dec-Feb outdoors and indoors; December snow back to
the old Snowy Holds amount; fix Helios exits by script; southern Solstheim seasonal.

**As built (v3):** mod `houseCARL - Authoria - Patch - Picta Seasonal`, ESL, form 44, 13 masters (Skyrim, Update, DG, DB,
BSHeartland, LotD, Wyrmstooth, Picta esm, Helios, SkyrimFair, SWF, Frostfall, SWF-LOTD). Exterior REGN = 32 Picta core +
Darklight Tower repair + Labyrinthian Maze (34 Picta-won) + 3 Solstheim south + 3 LOTD + 2 Bruma + 2 Bruma UWC (012F89 ->
Picta C01) + 4 Bruma v3 (Great Forest North, Highlands, Mountains, Gold Coast: rain on Spring/Summer/Autumn copies,
storms on Common_Rain_Storm, Picta cinematic IDs -> C01/D02; they also feed 10 open-sky caves) + 3 Wyrmstooth = 51; 35 Helios interior REGN (Helios_Astralite_Seasonal mapping + Snowy snow rule). Also WTHR
54F2A0 WyrmstoothStormFog precipitation stripped (Snowy's old strip) and Flags Rainy -> Cloudy (v3, so nothing
classes it as rain in winter), CLMT 000A15 Wanderer's Fair back to dry, Frostfall
`_Frost_SevereWeatherList` + Picta E03/E04/E05/E06. Rules: SWF-Astralite by-name bucket rule on Picta rungs; snow =
Autumn in place + Winter duplicate, never Common/Spring/Summer; plain-lane rain = three copies on Spring/Summer/Autumn
rain (0 in winter, identical otherwise); extra Winter_Snow copies where Dec snow fell below old Snowy. PICTA slot: after
`Authoria - Patch - Reverb Interior Sounds - Astralite.esp` in plugins/loadorder; plugingroups `|Authoria - Custom
Patches`; modlist under the Wanderers Fair Picta Climate mod. Builders: scratchpad `build\gen_ops.py` + `gen_ops_v2.py` + `gen_ops_v3.py`; whole-order check `build\final_sweep.py`
(10-13 result: no Skyrim/Solstheim/Bruma/Wyrmstooth region rains Dec-Feb or snows Jun-Aug; left as designed: Forgotten
Vale, Volkihar storm island, Frostfire Glade snow, and non-Tamriel realms).

**Helios exit fix:** mod `Authoria - Helios - Picta exit weather` (PICTA modlist, directly above `+Helios`) ships a
recompiled `Helios_Alias.pex` (source beside it): on leaving a Helios interior a Helios_Skyrim*/Helios_DLC1_Skyrim* twin
goes outdoors as the matching Picta MASTER weather instead of the unrouted vanilla stripped name (rendered too bright).
Shipped pex == recompile of shipped psc per function, so the source was authoritative.

**Rollback:** delete the one Picta Seasonal line in each of the four PICTA list files and the Helios-exit modlist line.
Do NOT restore `*.bak-pictaseasonal-20261013`: they predate a parallel session's Holidays Floating Lanterns add.

**Not done / known:** Studio HPH profile (also Picta 1.1.1) not enabled; PICTA EXPERIMENT must stay off (older Picta
esm). Still ungated as in the old design: Forgotten Vale, Fallowstone (Lux), PIC_CLMT_Skyrim fallback, 14 other Bruma
regions. December rain the patch cannot gate: DragonsWeatherNG dragon weathers. Judge seasons over several in-game days
(the save's running weather persists). Any Picta update renumbers FormIDs -> re-check. Grass cache regen already owed
([[grass-cache-july-stale-regen-needed]]).

**Update 2026-10-17: no longer PICTA only.** The `Authoria - Preset Studio - HPH` profile now carries the seasons piece at
the same slots as PICTA (standing rule: Picta lane and Preset Studio stay in step). modlist: `houseCARL - Authoria - Patch -
Picta Seasonal` between `Wanderers Fair - Picta Climate` and `Holidays Floating Lanterns`; `Authoria - Helios - Picta exit
weather` directly above `Helios`. plugins/loadorder: the esp right after `Authoria - Patch - Reverb Interior Sounds -
Astralite.esp`; plugingroups `Authoria - Custom Patches`. Backups `*.bak-hphseasons-20261017` beside the four files. Census
unchanged at 241/254 full (ESL). The `Picta Seasonal - No Fair` variant folder is NOT in HPH's modlist; MO2 will append it
disabled at the parked top slot on the next HPH activation, matching PICTA's own disabled parked line.
