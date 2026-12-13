# Starting-area lantern investigation — 2026-10-20

User observation: lanterns appear to try to glow but do not properly glow or illuminate surroundings. Happens with RaceMenu light both ON and OFF; investigate area lighting, not RaceMenu.

Active profile verified: DEEZ CS NUTZ - PICTA. Read-only investigation; no installed mods/profile edits.
Actual replacement area: Through the Woods - Alternate Perspective Addon / AlternatePerspective - Sev Cut.esp, CELL 000002 (SEVAPstartcell). Original APStartCell is replaced; its Lux conflict is not evidence of this issue.

Verified:
- Red lantern REFR 00023F, base STAT 00023E (Sev Cut), position 459.10547,946.11444,349.61603.
- Blue lantern REFR 0001E6, base STAT 0001E5, position 866.32605,668.9494,271.9547.
- Winning meshes: meshes/Oaristys/The Witcher/Lamps/Lantern02_red.nif and Lantern02_blue.nif, both from Through the Woods. Both single-shape EnvironmentMap shaders; emissive RGB 0,0,0; no own-emission/glow shader flags and no particle-light blocks. This supports lack of visible self-glow; do not indiscriminately make the whole metal lantern emissive.
- Separate placed lights exist and are not initially disabled.
- Red light REFR 000241 (Sev Cut): Lux Orbis patch changes base from 0B15EE:Skyrim.esm to 000891:Lux Orbis.esp; moves from 457.13602,942.2465,407.81232 to 494.6499,788.21204,403.03952; removes LightData including FadeOffset 1.65. Base falloff exponent changes 1 to 5, radius remains 512, base fade 1.35 to 1.5. Likely contributor to weak/misplaced illumination, not in-game confirmed.
- Blue light REFR 0001EA: patch changes base from 0E2172:Skyrim.esm to 000B61:Lux Orbis.esp. Current radius 425, fade 1, falloff 1, Dynamic/Flicker/PortalStrict. No proven explanation yet for complete absence of blue spill lighting.

2026-10-25 findings:
- Blue light REFR 0001EA carries an XRDS radius override of -5.745987 (in Sev Cut itself, kept by the Lux patch). Negative radius = no spill. Fix: remove the REFR Radius field.
- Red light: forward the Sev Cut original of 000241 (back at the lantern, LightForgeFire01, FadeOffset 1.65).
- Since 10-24 the lantern meshes win from Authoria - PG Output - PBR (Skyking TtW PBR). No glow texture ships; glass glow still not addressed.
- Planned patch: `Authoria - Start Room Lanterns Fix.esp` (ESL), must load after `AP Sev Cut - Lux Orbis Patch.esp`, above Authoria - Outputs. Dry runs passed; write blocked because MO2 + Skyrim were open.
- BUILT 2026-10-25: mod `houseCARL - Authoria - Start Room Lanterns Fix`, ESL, PICTA profile only. plugins/loadorder/plugingroups right after the Lux patch; modlist just above TtW PBR (Skyking). Verified winner for both refs, 0 errors. Backups `*.bak-startlanterns-20261025` in the PICTA profile. In-game check owed.

- 2026-10-25 later: user reports lanterns still unlit. Light fix verified winning for both refs. Glass glow work: winning lantern NIFs are PGPatcher output, so the fix goes in as PGPatcher INPUT, not a mesh edit. Staged mod `Authoria - Start Room Lantern Glow` (staged at `_tools\start-room-lantern-glow-stage`): glass-only `lantern_red_g.dds` / `lantern_blue_g.dds` (BC7 sRGB) at textures\PBR\oaristys\the witcher\lamps, plus a same-name copy of Skyking's `PBRNifPatcher\Through the Woods - Alternate Perspective Addon.json` with emissive true, colour 1,1,1,1, scale 2, slot3 = the _g path. Install = mod directly above `Through the Woods - Alternate Perspective Addon - PBR (Skyking)` in PICTA, so its json wins by file override. INSTALLED 2026-10-25 07:35 in PICTA (modlist backup `.bak-lanternglow-20261025`); all 3 files verified winning. A parallel Remiel hair session wrote modlist 2 s later; both lines kept. Shows after the user's next PGPatcher run (already owed).

Evidence: start-room-lighting-records.jsonl (old room), sev-start-lighting-records.jsonl (actual area), both in _tools.
Next: controlled local patch trial restoring red light placement/appropriate reach, investigate glow-mask-capable lantern mesh treatment; assess blue light in game before claiming complete fix. Avoid global Lux edits, whole lantern glow, blind load-order changes. User approved focused investigation, not a large rebuild. Check MO2/game closed immediately before every mods/profiles write. No Synthesis/Reqtificator/LOOT.

## 2026-10-25 11:00 re-check (user: "still no light or glow")
- PGPatcher DID run today 08:18-08:19 (output `Authoria - PG Output - PBR`). Its `lantern02_red.nif` / `lantern02_blue.nif` carry the glow correctly for CS 1.9 PBR: glow slot = `lantern_*_g.dds`, emissive 1,1,1 x2, SLSF1 External_Emittance (CS `Lighting.hlsl`: PBR emissive = `PBRFlags & HasEmissive`, not the vanilla Glow_Map technique). Same shape as Dawnguard Arsenal PBR's emissive entries.
- BUT `Authoria - PG Output - PBR` is UNTICKED in PICTA (modlist line 52) since between 07:35 and 10:15; MO2 pruned PGPatcher.esp + PG_1.esp from plugins/loadorder. Game session started 10:43 without it -> lantern meshes = Through the Woods originals (no glow). Who unticked it: unknown, ask the user.
- Light refs: both win from the fix, no EnableParent, no scripts reference them (0 refs in the AP/Sev Cut plugins), cell has 0 room markers, bulbs are beside/just above the lanterns (blue 59u, red 58u; red lantern sits on post 0001EE). Light Placer blacklist (`[NoDelete] Lux CS\LightPlacer\Lux CS.ini`, bare `skyrim.esm`+USSEP + 442 REFR ids) matches the ref's defining file and winner file (source `Settings.cpp GetGameLightDisabled`), not the base LIGH plugin -> does NOT disable these two. Light side has no file-level fault left; only the in-game render is unverified.
- Restore recipe (MO2 + game closed, PICTA only): modlist line 52 `-` -> `+`; plugins.txt insert `*PGPatcher.esp` between line 149 (`Lux Via - Markarth Entrance and  Farm Overhaul - USMP Patch.esp`) and 151 (`Helios.esp`), `*PG_1.esp` between 4197 (`Authoria - Sybille Outfit.esp`) and 4198 (`Water for ENB - Patch - FWMF...`); loadorder.txt same neighbours (198/200, 4256/4257); plugingroups add `PGPatcher.esp|Authoria - Outputs` and `PG_1.esp|Authoria - Outputs` (no PG_2.esp this run). DynDOLOD output is unticked in PICTA, so no DynDOLOD master issue.
- RESTORED 2026-10-25 11:37 (MO2 + game closed, user's OK): `Authoria - PG Output - PBR` re-ticked in PICTA; PGPatcher.esp back after the Lux Via Markarth USMP patch with the reshuffled 10-plugin master stretch restored to its 05:22 order; PG_1.esp after Authoria - Sybille Outfit.esp; plugingroups `Authoria - Outputs` for both. Result = 05:22 backup + Gore Remiel patch, minus PG_2.esp (not produced by the 08:19 run). Backups `*.bak-pgrestore-20261025`. Verified: both plugins active from the PBR output, 0 missing masters, both lantern meshes now win from the PG output. In-game look owed.

## 2026-10-29 REAL CAUSE (user: "literally zero light")
- SEVAPstartcell is an EXTERIOR cell (worldspace SEVAPstartforest, climate SevSovngardeClimate -> weather SevSovngardeDark 000801:AP Sev Cut - Music + Sovn.esp), unrouted in Picta -> E11 uses BASE enbseries.ini exterior keys.
- Since the kept 10-14 15:18 in-game E11 save, base exterior PointLightingIntensity = 0.25 and curve 2.42 (shipped 12.5 / 1.5; every routed Picta weather file 1.25 / 1.5). E11 `OverridePointLightColor` = pow(color, curve) * intensity, so a half-strength lamp ends near 4%. This crushes ANY point light in unrouted exteriors.
- Fix staged: scratchpad point_light_fix.py sets the 6 exterior Intensity keys to 1.25 and 6 exterior Curve keys to 1.5 in both ini twins + user_edits_20261014.json (interior keys untouched). Dry run passed.
- Shadows staged: shadow_lights.json = 2 ShadowOmni LIGH + 2 REFRs at the lantern bulb points, into the fix ESL, pairing with the existing NS bulbs (cell has no other live shadowcaster near; 00004F has radius -56, dragon light far below).
- Also seen: 000244 Lux ember (1072,190,309) has REFR radius -354 (from the Lux patch) = dead light. Not touched.
- Both writes BLOCKED 10-29: MO2 + Skyrim were open.
- APPLIED 2026-10-29 (MO2 + game closed, user OK "apply both"): base ini exterior PointLighting Intensity 0.25 -> 1.25, Curve 2.42 -> 1.5 in Darkened override + Root twin + user_edits_20261014.json (backups .bak-startlamps-20261029); interior keys untouched. Fix ESL gained LIGH 000800 red shadow (fade 0.9) / 000801 blue shadow (fade 0.7), REFR 000802/000803 at the bulb points in SEVAPstartcell, paired with the NS bulbs. ESL flag kept, active, Update.esm added as master. Backup esp .bak-shadow-20261029. In-game look owed.

## 2026-10-29 afternoon: screenshots + in-lantern fix
- User screenshots (Documents\My Games\Skyrim Special Edition\Photos\Screenshot365-369): no light reaches ANY surface (candles on table/rock, both lanterns). Live Stock Game\enbseries.ini = 1.25/1.5; weather unrouted; CS LLF/Linear Lighting normal -> E11 strength ruled out.
- Lantern NIFs (PG Output PBR): red 39x39x66 (ref scale 0.75), blue 38x38x64; solid, no alpha, Cast_Shadows. Bulbs were outside (red above top, blue 43u to side).
- APPLIED (MO2+game closed, user OK): 000241 -> 459.10547,946.11444,374.5; 0001EA -> 866.32605,668.9494,303.95; 000244 radius removed; shadow records 000800-000803 removed. Backup .bak-inlantern-20261029. All 3 refs verified winning from the fix ESL.
- Still unexplained: room-wide no spill. Next: CS Light Limit Fix -> Enable Lights Visualisation screenshot.

## 2026-10-29 evening: user "unchanged" -> screenshots were mostly cell SEVAPselection (00000E), not SEVAPstartcell
- SEVAPselection lights: blue lantern bulbs 0001EC/0001EB radius -5.745987 (dead) + 35u outside lanterns 0001E8 (752.86,-710.62,224) / 0001E7 (827.12,-197.38,231.37); ember 000256 radius 30.9, ~200u from desk candles. Desk candles 000243 (1150.02,-1337.25,295.27), shrine-with-candles 46B53D on octagonal table 0001D9 (832.97,-1588.12,251.16): no light near either.
- STAGED (dry run passed, blocked: MO2+game open): 0001EC -> 752.85535,-710.6214,256; 0001EB -> 827.1195,-197.37671,263.4; radius removed on 0001EC/0001EB/000256. New REFRs of DefaultCandleLight01NS 088238:Skyrim.esm: desk 1150.02,-1337.25,312 + shrine 832.97,-1588.12,275 (parent 00000E), angel candles 1084.61,193.51,285 (parent 000002).
- APPLIED 2026-10-29 (MO2+game closed, user OK): all staged edits + new REFRs 000804 desk / 000805 shrine (SEVAPselection) / 000806 angel candles (SEVAPstartcell), base DefaultCandleLight01NS. All verified winning; SEVAPselection cell copy matches Lux patch (only timestamps differ). Backup .bak-selection-20261029. In-game look owed.

## 2026-10-30: lanterns not visibly lit
- User: room lighter, lanterns themselves look unlit. Glow textures win (Authoria - Start Room Lantern Glow) and are bright (red avg 216,71,72; blue 44,117,175). E11 [OBJECTGLOW] = 1.0 exterior / 5.0 interior; start area is exterior.
- APPLIED (MO2+game closed): Astralite E11 mod -> enbseries\Authoria - Start Room\Start_Room_Glow.ini (OBJECTGLOW exterior periods 5.0) + _weatherlist.ini [WEATHER965] WeatherIDs=C5A801 (FEC5A801 masked; light-slot dependent). Backup _weatherlist.ini.bak-startroomglow-20261030.

## 2026-10-30 later: user "WEAK, nothing different"
- The OBJECTGLOW fix was a NO-OP: Effects 11 (Bottled source, EffectManager.cpp) registers no OBJECTGLOW section at all; Picta's OBJECTGLOW keys are dead ENB leftovers. Route removed: _weatherlist.ini restored byte-identical to .bak-startroomglow-20261030; Start_Room_Glow.ini moved to session scratchpad.
- Real lever = CS PBR emissive in the mesh (winning PG Output nifs: External_Emittance, glow slot, emissive 1,1,1 x2). Raised emissive_scale 2.0 -> 8.0 in the input json (mod Authoria - Start Room Lantern Glow + _tools stage copy). Backup json .bak-scale2-20261030. Takes effect only after the user's next PGPatcher run.
