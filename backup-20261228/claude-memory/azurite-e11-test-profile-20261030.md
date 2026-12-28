---
name: azurite-e11-test-profile-20261030
description: 2026-10-30 profile "DEEZ CS NUTZ - AZURITE E11 TEST" = Azurite Weathers III + NAT Effects 11, built after the Picta x Astralite mix failed (white sky). Astralite author says NEVER E11-compatible. Untested in game.
metadata:
  type: project
---

User 10-30 (frustrated after mix profile gave white sky, trees still, grass weak): wants the 8/20 feel but on Effects 11; Astralite's Nexus
page says the author will never make it Effects-11 compatible (the 8/20 build ran Astralite + Soul Core under CS 1.8.3 + E11 anyway and looked
good in game, but it was unsupported). Picked **Azurite Weathers III** (Nexus 42731, Dlizzio/JonnyWang, v3.35; "works with or without ENB/CS",
self-misty, filmic ini) as the substitute. NOT "Azurite III CS" (162153): that add-on is for Community Shaders' own tonemapping, needs
Cloud Shadows/Skylighting/Sky Sync, not E11.

**Built 10-30 (MO2 + game closed):** new profile = copy of DEEZ CS NUTZ - PICTA (no saves, no CRDW cache). 17 Picta-lane mods '-' (Darkened
override, Picta ENB data, Root twin, Picta assets 4K, Picta ESM + patches, Seasonal/Fair/Helios/Clear Skies/Lok Vah Koor/over-NAT, July DOF,
Improved Sky Meshes), kept ON: ReShade Picta lane preset, SH2, Extender 1.6.0, PBR everything. ON: `Authoria - Effects 11 Core - NAT (plain)`
(Preset 4 shaders) with two NEW mods above it: `Authoria - NAT E11 Preset 7 (test)` + `Authoria - NAT III E11 True Light Edit 4.0 (test)`;
NEW `[NoDelete] Azurite Weathers III` above Praedys Sky AIO; Azurite Weathers III.esp (ESL, vanilla masters only) after Mists of Tamriel.esp
in plugins/loadorder + plugingroups. NAT E11 Plugins 1.0.3 (NAT-CS.ENB.esp, needs NAT-ENB.esp) deliberately NOT installed. Azurite's own ini
(filmic curve) NOT merged. Build script: `_tools\azurite-test\build_azurite_profile.py`. Picta profile + mix profile untouched.
An older empty-ish copy of the folder was refreshed in place (rm of a profile dir is blocked by the safety check).

**Expect on first launch:** E11 per-weather NAT files won't match Azurite weather names -> base settings only; DOF/postpass depend on SH2 files;
tuning needed. Fallback profiles: `DEEZ CS NUTZ` (Astralite lane, 269 newer mods missing) and the Picta profile.

**Traps hit:** profile txt files have MIXED CRLF/LF line endings (split with splitlines(keepends=True)); CC plugins are in no scannable folder so
never test "master missing", follow dependents of the plugins you turned off instead.

**SEASONS NOT DONE (checked 10-30 after user asked "did you triple check weathers and seasons patches? no snow in summer"):** I had NOT.
In the test profile Azurite Weathers III.esp wins all 24 Skyrim/Solstheim REGN it touches (nothing loads after it; Picta Seasonal off) and
its lists have ZERO globals -> SWF cannot steer them; static snow all year: Winterhold 90%, Windhelm/Snow 59%, Mountains/TundraMarsh 65%,
Coast 30%, Solstheim snow 70%. Azurite's own AzuriteSeasons.pex only sets SeasonWinter/SeasonRain globals + IMADs; no REGN uses them.
Other regions/interiors our Picta Seasonal covered (Bruma, Wyrmstooth, LOTD, Solstheim south, 35 Helios interior REGN, Frostfall severe list,
Fair CLMT dry) NOT yet re-checked. Official optional file exists: SWF (63562) "Seasonal Weathers Framework - Vanilla - Azurite Weathers"
(2022-02-16, predates Azurite 3.35). Plan offered: user downloads it, I check it vs 3.35 and build an Azurite Seasonal patch with the Picta
Seasonal rules (no winter rain, snow autumn/winter only, Dec snow = old Snowy) + whole-order sweep. Data: scratchpad azurite_regn_weathers.jsonl.

**CORRECTION + full read 10-30:** Azurite 3.35 HAS its own seasons: 142 REGN entries gated by its globals SeasonWinter (000854: summer 0,
spring/autumn 5, winter 10), SeasonRain (000855: spring 10) and GlobalGloomDUPLICATE001 (000843, 0 = off), set monthly by AzuriteSeasons.pex.
3.35 added Seasons_CloudySN / Seasons_OvercastSN / Seasons_FogMA to every region. Real result (script esp_read.py + regn_compare.py, scratchpad):
SUMMER snow still 59-90% in Windhelm/Snow/Mountains/TundraMarsh/Winterhold, Coast 30%, Solstheim snow 70%, Skaal + CoastFog 100%; WINTER rain
in Falkreath 22%, Pine/Whiterun/Solitude/Reach/Tundra ~6%; spring snow via SeasonWinter=5. Official SWF "Vanilla - Azurite" (2022, 35 REGN,
13 SWF globals) PREDATES 3.35: drops the Seasons_* weathers + Riften FF fog/rain + Tundra FogRE; Winterhold = 1 entry StormSnow 100.
User also gave Azurite Enhanced 1.3.1 (150269: 92 WTHR + 9 IMGS + 6 VOLI; options edited sun, 4K/2K clouds, Darker Nights, MoT patch,
Sunsets patch) and Alluring Sunsets 3 (119148: 18 WTHR, 3 CLMT, 15 VOLI). Neither touches REGN. All ESL, staged in scratchpad azurite-stage2.

**BUILT 10-30 (user "Yes, go (MO2 closed)") - TEST PROFILE ONLY, untested in game.** Installed Enhanced 1.3.1 (FOMOD: Edited Sun =
the RECOMMENDED pick, not Azurite's sun as I first said; 4K clouds; MoT + Sunsets patches; no Darker Nights) + Alluring Sunsets, plugins
after Azurite. NEW `houseCARL - Authoria - Patch - Azurite Seasonal` (ESL, 81 REGN: 47 exterior regenerated from live winners with the
Picta Seasonal rules on SWF globals + 34 Helios interior lists reused from Picta Seasonal), slot right after unticked Picta Seasonal esp.
Read-back: wins 81/81, lists = plan, 0 rule breaks, 0 errors; Dec snow fitted to old Snowy (Tundra Marsh 67 vs 57). Used SWF not
Azurite's globals because AzuriteSeasons.pex only updates on sleep/load. ModOrganizer.ini selected_profile = AZURITE E11 TEST now.
Notes: `D:\1. MOD STUFF\authoria-repo\notes\visuals-and-performance\AZURITE-SEASONAL-PATCH-20261030.md`; tools `_tools\azurite-test\seasonal\`.
Any Azurite update -> rebuild the patch. Judge seasons over several in-game days (running weather persists).
