---
name: nat-weather-swap-assessment
description: User wants to swap NAT III weathers out of AUTHORIA for a Community Shaders build; assessment done 2026-07-08
metadata: 
  node_type: memory
  type: project
  originSessionId: 956c7b91-b6b8-4d24-838f-7cd26cffe695
  modified: 2026-08-15T15:37:10.532Z
---

Goal (as of 2026-07-08): replace NAT.ENB III weathers in the AUTHORIA list (active MO2 profile "Deez Nuuuuuts"). Target chosen: **Astralite Weathers** (Nexus 156979, dual CS/ENB support) + **Soul Core ENB** (Nexus 162892, Shader Core-based). Already installed: Silent Horizons 2 Shader Core, KreatE, EVLaS, Moons and Stars, Splashes of Storms, Aurora Fix, ENB Extender/Helper, Water for ENB (Mindflux). Only missing hard requirement: Mists of Tamriel (Nexus 78703). MO2 uses Root Builder (ROOT folders in mods); AMON preset also Shader Core-based so infra swaps 1:1. Lux 7.1 archives in downloads for FOMOD re-run (Soul Core wants Bright Lighting template + its Fantabulous Lighting Templates). Astralite FOMOD includes SWF patch. Soul Core plugin covers Wyrmstooth + SEC weathers (replaces those NAT patches). No changes made yet — assessment only.

Assessment findings: only 6 of 3,675 active plugins have NAT-ENB.esp as a master — NAT-ENB Bizarre Shadow Fix.esp, NAT-ENB - WYRMSTOOTH patch.esp, Seasonal Weathers Framework - NAT-ENB III.esp, Lux - NAT ENB.esp, Authoria - Reqtificated - Wyrmstooth.esp (custom; NAT data only in 1 WRLD + 1 CELL record), Authoria - Patch - Reverb Interior Sounds - NAT-ENB.esp (custom; 1 SNDR). ENB preset is AMON ENB REBORN (ships Amon NAT III Esp Fix.esp; a dummy copy also exists in "Authoria - Dummy Plugins"). SEC - NAT3 - Patch.esp has no NAT master (edits SEC regions/climate only). Reqtificator must be re-run after the swap; DynDOLOD unaffected.

DONE 2026-07-09: Built CS profile "Deez Nuuuuuts - CS" (copy of "Deez Nuuuuuts", original untouched). Installed 30 new [NoDelete] mods (CS AIO PP from discord, Sky Sync, Cloud Shadows, Light Placer, CS Light, Tiny LPH, Lux CS, ISL Helper, Helios w/ Astralite+Seasonal+Lux options, MMSF, XEMI, Luma, Cubemaps x3, Terrain Shadows x9, Astralite 2.1.1 w/ SWF patch, Shooting Stars; Mists of Tamriel + Embers XD 3.2.4 + Glow Maps installed DISABLED). Disabled per friend Net's guide: EVLaS, ENB Binary, ELIF, ENB AA, ENB Terrain Blending Fix, Terrain Helper for ENB (CS AIO ships TerrainHelper.esp), KiLoader, KreatE, MLO2, AMON + NAT satellite mods; kept ENB Extender and Helper. KEY DECISION: NAT-ENB.esp stays ACTIVE as master-satisfier (Astralite loads last and wins); verified Authoria - Reqtificated - Wyrmstooth.esp references zero NAT data (NAT master is Reqtificator bookkeeping only — xEdit Clean Masters would drop it trivially). 9 plugins deactivated (AMONENB, Amon fixes, NAT patches, SEC-NAT3, Lux-NAT, Reverb-NAT). RESOLVED 2026-07-09: CS v1.7 self-disables when ENB is detected (its own FAQ: "not compatible with ENB"; detects via ENBGetSDKVersion; incompatible-DLL list includes ShaderTools.dll and EVLaS.dll). "CS+ENB compat" = both stacks INSTALLED, ENB binary presence is the switch. Final shape = TWO profiles, both verified zero missing files/masters: "Deez Nuuuuuts - ENB" (3,673 active: Soul Core + SH2 + KiLoader + EVLaS + KreatE + ENB Binary + ELIF + Terrain Blending Fix; CS-lighting layer OFF: Lux CS, Helios, CS Light, Tiny LPH, ISL Helper, MMSF/XEMI/Luma, cubemaps, Dovahnique CS) and "Deez Nuuuuuts - CS" (3,690 active: full CS stack; ENB stack OFF incl. SH2/Soul Core mods; Soul Core's 3 esps inactive; Astralite's own MoT patch esp ACTIVE instead; MoT + ENB Extender stay enabled). Switching profiles requires Root Builder Clear then Build (Autobuild=false). CS menu key must be rebound off End (Modex conflict) via CS first-run setup or General > Keybindings, then Save.

CORRECTION 2026-07-09 (see [[never-override-explicit-choices]]): the build was requested as CS(PP) + Soul Core ENB together on one profile, per user's explicit choice. Soul Core v2.1 installed: [NoDelete] Soul Core ENB (ROOT mod, Root Builder), Soul Core Plugin and Assets (Astralite ENB.esp + Soulmancer-tuned Astralite Weathers.ini, wins over Astralite mod), Wyrmstooth + ECSS patches. Re-enabled: ENB Binary Files, EVLaS, KreatE, Mists of Tamriel; Silent Horizons 2 stays enabled. Plugin order: Mists of Tamriel.esp > Astralite Weathers.esp > SWF patch > Astralite ENB.esp > WT patch > ECSS patch. Final verify: 3,692 active plugins, zero missing files/masters. Root Builder is MANUAL (Autobuild=false): profile swaps require Clear then Build in MO2 — this caused the first-launch shader errors (AMON root files still deployed). ENB binary needs .503+ (enbdev = manual download; current d3d11.dll from Jan 2026, version unverified). ReShade stack (Reshade - DLL, Silentium Noctis, Northman II presets — AMON-tuned) left enabled per user's pending decision.

SUPERSEDED 2026-07-25: profiles were rebuilt by Codex into "Deez Nutz" (old NAT+Cabbage ENB fallback) and "Deez Nutz - Astralite test" (active). A Bottle CS+ENB 1.7.0 fork build (InTheBottle/skyrim-community-shaders) was tried on the Astralite profile, then ROLLED BACK to pure ENB on 2026-07-25 at user request: disabled Bottle CS + KIEFX hotfix; enabled ENB Binary Files (v0.504, meets Soul Core's .503+), EVLaS, KiLoader, ELIF, ENB Terrain Blending Fix, Terrain Helper for ENB (provides TerrainHelper.esp — Bottle CS also shipped one, slot unchanged), Helios "NAT III Seasonal Lux - Authoria Selection" (name misleading: it IS the Astralite FOMOD selection, 12 esps) + "Authoria - Fix - Helios Luma GetRegion CTD". Luma Utility 1.7.0 + XEMI Utility 1.6.0 stay enabled — they are Helios requirements (per its Nexus page), NOT CS components. Helios's third requirement MMSF (Nexus 183073) is NOT installed — first suspect if Helios CTDs (it was disabled twice on 07-24). Full "Helios" mod (with _Radiant/_CS Tonemapping esps) stays disabled — was a Codex experiment. Pre-rollback backup: C:\1. AUTHORIA\profile-backup-pre-enb-rollback-20260725. Codex load-order policy lives in C:\1. AUTHORIA\AGENTS.md.

PLAN AUTHORED 2026-08-09 (runbook: `C:\1. AUTHORIA\ASTRALITE-CS-SWAP-PLAN.md`): user created profile
"DEEZ CS NUTZ" (active; clone of DEEEZ NUTTZZZ with LOD outputs + 5 grass caches + NGIO deliberately
disabled) for an Astralite + Soul Core on **CS 1.8.3 + Effects 11** build. Post-hotfix instance has NO
CS mods and NO Astralite/Soul Core installed (dropped in restore) — full re-download needed, all
manager-only. KEY ARCHITECTURE: Effects 11 (Nexus 179824) REPLACES ENBSeries — no ENB binary, no
KiLoader, no EVLaS (Sky Sync instead); ENB Extender and Helper STAYS (SH2 key decryption; installed
1.4.2, must update to 1.4.3) + SH2 Shader Core stays; Soul Core preset becomes a [NoDelete] ROOT mod
above SH2, auto-loaded by E11. "DALC Fix Preset" = KreatE preset keyed per-NAT-weather-EditorID →
retire; Soul Core's Fantabulous DALC Fix + KreatE is the route-B fallback if interiors look off (E11 FAQ:
KreatE compatible). Audit result: NOTHING in Seasonal Landscapes-Unfrozen / per-worldspace Unfrozen /
authored Seasons inis keys off weather records (only weather-keyed configs instance-wide: DALC preset +
disabled presets' _weatherlist.ini) — prior "Unfrozen hiccups" = wrong-season distant snow = stale
DynDOLOD, cured by regen with seasons (po3 ini verified: seasonal mode, all LOD swaps true). Authored
`Authoria - Patch - {Gray Cowl, Reverb Interior Sounds} - Astralite` survive in
`D:\1. MOD STUFF\- ARR STUFF\irreplaceable-core-20260725\authored-mods\` (SNCT-Astralite did not — delta
bundle or re-set volumes). Helios currently = NAT III selection, needs FOMOD re-run (Astralite+Seasonal+Lux);
its GetRegion-CTD authored fix is GONE post-hotfix (recover from delta bundle if CTDs). Gen order:
PGPatcher → TexGen → xLODGen (SSE Terrain Tamriel on for that run only) → DynDOLOD High + Seasons +
Grass LOD reusing the 5 existing caches (NGIO stays off; regen caches only if near-grass mismatches).

FILES STAGED 2026-08-09 (plan revised to v2 after archive analysis): 33 archives copied into
`C:\1. AUTHORIA\downloads` (0.39 GB). VERIFIED FROM ZIPS: CS 1.8.3 core bundles 26 features INCLUDING
SkySync + CloudShadows + TerrainShadows + TruePBR + UnifiedWater + LODBlending — separate Sky Sync/Cloud
Shadows mods NOT needed; Skylighting (staged), Effects 11 (staged), Wetness Effects (112739, MISSING) are
separate. Still to download: Mists of Tamriel 78703 + ENB Extender 1.4.3 + Wetness Effects 112739.
Lux CS 2.6.0 FOMOD: "Effect 11" main option = only Lux CS - Bulbs.esp + LightPlacer jsons (no Lux - HDR.esp,
no template step); also take "Lux Orbis Tweaks" (Lux Orbis CS.esp). Soul Core 2.1 preset BUNDLES its KreatE
Lux templates under enbseries\KreatE\ (route B: relocate to KreatE\Presets\). Exact new esp names:
Seasonal Weathers Framework - Astralite Weathers.esp / Wyrmstooth-Astralite-Weather-Patch.esp /
Astralite ENB - ECSS.esp / DynamicWindSkyrim.esp (ESL). USER ADDED Dynamic Wind lane: DWF 1.4 + DWS +
ParticleWind NG 3.5 + a NOTWL patch (729 configs generated 2026-08-09 from NOTWL 3.14 CNAM — installed
NOTWL is 3.14.0.0; must sit BELOW DWS so its 32 vanilla-tree overrides win) + Bobbing Framework lane
(Animated Ships installed ✓). EXCLUDED from CS profile: Native Mesh Light Flicker Fix (author: "CS isn't
compatible" — ENB-profile candidate) and Cabbage CS Preset v6 (needs Jiaye Discord AIO build + NAT.CS III,
ImageSpaces keyed to NAT-ENB.esp — archive only). NAT E11 preset v3 + NAT-CS.ENB.esp kept as E11 debug
fallback. Known gap: seasonal _WIN/_AUT tree variants have no wind configs (future authoring candidate).

EXECUTED 2026-08-09 (same session as plan v2; snapshot `profile-backup-pre-astralite-cs-20260809`):
Phases 0–4 file work done + houseCARL-verified on DEEZ CS NUTZ — 3798 mods enabled/86 disabled, 3976
active plugins = 3976 resolved, ZERO unresolved/missing masters. 20 ENB-lane mods disabled, 23 installed,
Extender 1.4.2→1.4.3 in place, Soul Core preset as Root Builder mod above SH2. 12 plugins deactivated
(11 NAT/AMON lane — AMONENB.esp had NO dummy — plus TerrainHelper.esp, sole provider was the disabled
Terrain Helper mod; official CS 1.8.3 ships no esp). 11 plugins inserted at exact slots (weather block
after the inactive SWF-NAT line; Lux CS - Bulbs.esp + Lux Orbis CS.esp before Helios_Lux.esp; authored
Astralite patches after the inactive Reverb-NAT line) + plugingroups updated. SWF-Astralite patch = 35
Region records, parses clean. GOTCHA hit during install: MSYS bash does NOT path-convert 7z `-o` args
containing `[` `]` (glob chars) — extraction lands in a phantom `C:\c\...` tree with exit 0; always
extract to a bracket-free temp dir and cp into `[NoDelete] *` folders. REMAINING: user re-downloads
Helios (181533, v1.01, archive lost) → I install its Astralite+Seasonal+Lux FOMOD selection (its NAT
esps already deactivated) → user runs Reqtificator → Root Builder Clear+Build → first launch (End-key
rebind, enable Skylighting/TerrainShadows/Wetness, delete stale SettingsUser.json) → gen runs (PGPatcher
→ TexGen → xLODGen → DynDOLOD, grass caches re-enabled for runs) → seasons×LOD sweep. Spawned chip
task_4162076e: re-author `Authoria - Patch - SRC - NATENB.esp` (1 WRLD+1 CELL+2 REFR, NAT-era, still
active) against Astralite winners.

TRIPLE-CHECK 2026-08-09 (user-requested; found + FIXED the seasons killer): `Astralite ENB.esp`
(Soulmancer's 35 REGN region-variation edits, Global=(null link) on every weather entry) was clobbering
`Seasonal Weathers Framework - Astralite Weathers.esp` (entries carry Season_* globals from SWF.esp) in
26/35 regions — seasonal weather gating dead in every major region; THIS is almost certainly last
attempt's "seasons hiccup" (July order had SWF patch BEFORE Astralite ENB = same bug). FIX: SWF-Astralite
now loads AFTER Astralite ENB.esp → wins 34/35 (verified by winner query; his WTHR styling unaffected).
WeatherFallowstone stays Lux-won (true under NAT too — pre-existing). SWF mechanism confirmed: 71
GlobalShorts + MCM Papyrus, engine evaluates region weather chances via globals — record winner is
everything, no runtime re-apply. Coverage delta: SWF-NAT patch had 40 regions, Astralite's has 35
(dropped: KarthspireRedoubt, DLC01Weather02/03, VolcanicAsh01/02 — optional future 5-region extension).
Snow flags fine (41 winners incl. Astralite ENB 18; NAT's 7 dormant). No plugin-paired ini competes with
Soul Core's Astralite Weathers.ini [Display] tuning (landscape mods ship no inis). SRC-NATENB verified
harmless: CELL/WRLD overrides lose to later plugins; live effect = 2 scenery refs (scale/pos), chip
withdrawn. Final verified state: 3976 active = 3976 resolved, zero unresolved/missing.

HELIOS DONE 2026-08-09 (later same day): re-downloaded 181533 v1.01, decoded ModuleConfig (206KB;
brightness step swaps the base Helios.esp per flavor; weather step installs Default-folder base esp;
conditionals add <Brightness> variant esp; SWF=Yes adds Seasonal esp). Stock brightness identified
empirically = RADIANT (installed Helios.esp sha1 = Radiant folder's). Installed into existing Helios mod:
Helios_Astralite.esp + Helios_Astralite_Radiant.esp + Helios_Astralite_Seasonal.esp (user-confirmed
Radiant + Ryften window patch; 6 Ryften Luma jsons overwrote MAIN's windowless Riften configs — stock gap
fixed, Authoria runs RYFTEN); NAT Helios esps left inactive on disk; 3 plugins at old NAT Helios slots,
group Lighting - Lux Patches. KEY ARCHITECTURE FACT: Helios uses a PARALLEL record space — its 84 WTHR +
54/35 REGN are all overrides of its OWN Helios.esp records (Helios_Weather*/Helios_Region* copies), zero
overrides of real weathers/regions → cannot clobber Astralite ENB styling or SWF region gating; the
Seasonal esp masters the SWF-Astralite patch (season-aware context detection, mirrors NAT-era wiring —
Helios_NAT III_Seasonal.esp had 40 records over the same parallel set). Final verified: 3992 plugins,
3979 active = 3979 resolved, zero unresolved/missing; vanilla-region winners after Helios: SWF-Astralite
34/35 + Lux 1 (unchanged). ALL install work complete — remaining: user runs Reqtificator, Root Builder
Clear+Build, first-launch CS config, then gen runs (grass caches on for TexGen/DynDOLOD).

SNOWY-HOLDS SNOW PATCH 2026-08-09 (user: "dawnstar/winterhold/windhelm should never snow in
spring/summer"): SWF framework DEFAULTS keep SN-region snow chances nonzero ALL YEAR (Jun/Jul/Aug
20-25 + storms; values live in save/MCM via SeasonsFrameworkMain int properties → globals; esp globals
all bake 0; DefaultValues() runs on OnInit; season-specific globals are script-zeroed outside their
season — that's the enforcement hook). Authored `Authoria - Patch - Snowy Holds Seasonal Snowfall.esp`
(houseCARL forward_record + bulk_apply compose; folder `houseCARL - Authoria - Patch - Snowy Holds
Seasonal Snowfall`): 6 regions (WeatherSnow/Winterhold/Windhelm + DLC2SolstheimSnow/SnowHeavy/
SkaalVillage01 — Solstheim included because Authoria - Seasons - Solstheim dresses the north
seasonally) re-keyed snow entries SN_Common→SN_Autumn + appended SN_Winter duplicates → snow possible
Sep–Feb, structurally impossible Mar–Aug regardless of MCM/save. Verified: readback clean,
check_errors 0/0/0, patch wins 6/6, 3980 active = 3980 resolved. Mountains/other SN regions left on
Common globals by design (MCM-tunable). WeatherType compose via bulk_apply works (fields: Weather/
Chance/Global). Final totals: 3799 mods enabled, 3993 plugins.

TERRAINHELPER CORRECTION 2026-08-09 (user caught via MO2 Missing Masters): deactivating
TerrainHelper.esp was WRONG in Authoria — `Vanaheimr Landscapes.esp` MASTERS it (Net's list has no
such consumer; July's Bottle AIO shipped its own copy = why "slot unchanged"). Fixed: mod re-enabled,
plugin restored after StormLightning.esp, plugingroups line re-added (Visuals - Weather & Sky).
TWO LESSONS: (1) before deactivating ANY plugin, check for active plugins MASTERING it (housecarl
load_order_status does NOT flag inactive-master breaks — run housecarl_check_errors full sweep after
plugin surgery; it lists missing masters in full). (2) **MO2 PRUNES unresolvable plugins from
plugins.txt/loadorder.txt on close** — "keep the line unchecked for slot preservation" does NOT
survive an MO2 session when the provider MOD is disabled (7 NAT/AMON-lane lines pruned; resolvable
inactive lines survive). Original slots recoverable from profile-backup-pre-astralite-cs-20260809.
Post-fix full sweep: 3,979 plugins, 0 missing masters, dangling refs all pre-existing vanilla noise.
Final: 3,800 mods enabled / 3,981 active = 3,981 resolved.

FIRST-LAUNCH FEEDBACK + EXPANSION 2026-08-09 (user: AP start room VERY dark, Moorside bright w/ heavy
bloom; snowing in Morthal in SUMMER → "expand to EVERYWHERE with seasons"): ROOT CAUSE of Morthal =
**Astralite gives snow Precipitation to AMBIENT weathers** (SkyrimCloudySN/_A, FogMA, FogCO,
CloudyMA_A, DLC1_SkyrimCloudyFV/_A get Sakura_Snow particles; vanilla = none) — these ride
Pleasant/Overcast globals that are nonzero in summer, bypassing all snow-global gating (incl. the
holds patch). FIX (all in `Authoria - Patch - Snowy Holds Seasonal Snowfall.esp`, now 34 REGN + 8
WTHR, wins all 42, check_errors 0/0/0): (1) stripped Precipitation from the 7 ambient weathers +
WyrmstoothStormFog (vanilla-parity: ambiance stays year-round, snowfall only from true snow weathers);
(2) re-keyed Common-gated true-snow entries to Autumn+Winter pairs (family-matched SN vs plain) +
winter dups across 28 more regions: 20 mainland SWF regions (TundraMarsh=Morthal, PineForest[storm
only, snow was already Winter], Whiterun, Solitude, Riften, Markarth, VolcanicTundra, Reach,
FallForest, Tundra, Falkreath, DarklightTower, FFRiften, Mountains, JaphetsFolly, Coast,
DeepwoodRedoubt, Labyrinthian×2, SolstheimMtns), 3 LOTD-SWF (Region206DUP, PassPassBoundary,
SancreTor), 2 Bruma (CYRWeatherBruma/MountainsSnow — were ungated), 3 Wyrmstooth (all entries were
ungated incl. Seasons_OvercastSnow/Seasons_CloudySnow → SN pairs; NOTE: SWF globals now drive WT snow
chances, a deliberate rebalance). SKIPPED by design: Glenmoril 100%-chance perpetual-snow regions
(re-key would leave them weatherless off-season), FV/Skuldafn/DA02/quest weathers, NoPrecip regions,
ash weathers. Framework month VALUES still save/MCM-driven for autumn/winter amounts. INTERIOR fix
(route B) DEPLOYED: KreatE mod re-enabled + new mod "[NoDelete] Soul Core - KreatE Templates"
(74 files, KreatE\ from preset Root payload; Preset.ini auto-selects "Soul Core" — no manual UI step).
Bloom/darkness knobs for user: E11 menu enbbloom section, verify CS HDR off; Skylighting isolation
test = toggle Skylighting off in CS menu in the dark room (AP start cell couldn't be probed —
AP - Gate to Sovngarde Edition.esp defines 0 cells). Final: 3802 mods enabled, 3981=3981 resolved.

HELIOS TIER SWAP 2026-08-10 (user: "still a little bright and flat" with Skylighting ON and AGIS
verified Enable=true in preset file): swapped Helios Radiant → **Default** tier. Helios.esp replaced
with archive's Default variant (sha1 09090fbf...), Helios_Astralite_Radiant.esp deactivated (line
kept; nothing masters it — check_errors clean). Ladder if still bright: Dim → Dark → Abyss, each =
same two-step swap (tier's Helios.esp + activate tier's Helios_Astralite_<Tier>.esp). Revert = restore
Radiant Helios.esp (sha1 7bda6027...) from archive + reactivate the Radiant esp. Pending user checks:
E11/SH2 panel weather-name readout (validates per-weather separation), Morthal summer, dark-room
Skylighting-vs-UseEffect verdict.

WIND TUNING 2026-08-10 (user: "trees weren't responding to wind"): NOT a failure — DynamicWind.log
proves dll loaded, all 729 NOTWL tree configs read (incl. Solstheim), ParticleWind + Bobbing live,
interior detection working. Cause = tuning: NOTWL configs scale CNAM sway DOWN from max-wind, and
Astralite calm weathers carry WindSpeed 0.31 (storms 0.55, some weathers 0) → effective sway ~0.05 =
invisible; vanilla swayed at full CNAM constantly. FIX: DWF wind-floor remap — set
fMinWindStrength=0.4 in `[NoDelete] Dynamic Wind Framework\SKSE\Plugins\DynamicWind\DynamicWind.ini`
(remap: final = min + raw×(max−min); calm 0.31→0.59, storm 0.55→0.73). Tunable LIVE via SKSE Menu
Framework UI → Dynamic Wind. If user wants stronger/weaker idle sway, adjust the floor.

CS CORE SWAPPED TO DISCORD AIO 2026-08-10 (user supplied CommunityShaders_AIO-2026-08-09 + Terrain
Helper 143149 v1.0.1, "use these"): new mods `[NoDelete] Community Shaders AIO` (369 files, 42
features incl. NEWER Effects 11 w/ volumetric-rays+color-correction shaders, ScreenSpaceGI,
LinearLighting, HDRDisplay, SnowCover, TerrainBlending/Variation, Upscaling w/ DLSS+FSR-framegen dlls;
ships TerrainHelper.esp but NOT the dll) + `[NoDelete] Terrain Helper` (dll+esp+feature ini — the CS-era
replacement). DISABLED as superseded: [NoDelete] Community Shaders (official 1.8.3), [NoDelete]
Effects 11, [NoDelete] Skylighting, [NoDelete] Wetness Effects, AND **Terrain Helper for ENB (now
Net-compliant — TerrainHelper.esp stays resolvable from the new mods; Vanaheimr master ✓, zero
dangling refs verified)**. AIO sits above TH mod at top of CS lane. NOTE: counts drifted between my
passes (user flips things in MO2 themselves between launches — always re-read state, never assume).
First launch after core swap: full shader recompile + recommend deleting stale
Overwrite\SKSE\Plugins\CommunityShaders\SettingsUser.json then re-Save in CS menu.

SHIFT+ENTER + KREATE FIXES 2026-08-10: user's 13:11 session RAN the AIO (fresh ShaderCache in
overwrite at 13:06 proves it; dev dll reports version 01080000 — do NOT read that as official 1.8.0)
but Shift+Enter was dead because the dev build's hardcoded combo (verified verbatim in dev Menu.cpp,
"always available") is SUPPRESSED until first-time setup completes — and no SettingsUser.json ever
existed (user never pressed Save; the setup dialog's own "press Enter to continue" eats the combo).
FIX: seeded `overwrite\SKSE\Plugins\CommunityShaders\SettingsUser.json` (no BOM) with
{"Menu":{"FirstTimeSetupCompleted":true}} — schema verified from source (State.cpp writes menu
settings under top-level "Menu"; NLOHMANN WITH_DEFAULT macro = missing fields take defaults, so a
minimal seed is safe; CS rewrites the full file on Save). SECOND FIND: `overwrite\KreatE\
UserSettings.ini` had **ActivePreset = ""** — KreatE ran with NO preset at 13:11, so Soul Core's
interior templates never applied (runtime UserSettings in overwrite outranks the shipped
KreatE\Preset.ini selector). Set ActivePreset = "Soul Core". Note: KreatE's own GUI key is 0x23 (End)
with Blocking=true — a second End-key squatter besides Modex; Soul Core PresetInfo ConfigVersion 1.3.2
vs KreatE runtime 2.0.0 (watch for migration quirks). LESSON: check overwrite for runtime configs that
clobber mod-shipped selectors after any "install a preset/config as a mod" step.

ROOT CAUSE OF ALL "FLAT/NO WHIMSY" FEEDBACK 2026-08-10: **Stock Game root has NO enbseries.ini and NO
enbseries folder — Root Builder was never Built after the Soul Core ENB + SH2 root mods were staged.**
Every session so far ran Effects 11 with NO preset (its own defaults) — the bloom tuning, "bright and
flat", "CS wasn't initializing" all happened preset-less. Fix = user runs Root Builder Build in MO2
(their standard Clear/Build flow, Autobuild=false); expected deploy = SH2 Root\enbseries + Soul Core
Root\enbseries+enbseries.ini merged (Soul Core wins). LESSON: after staging any Root-form mod, VERIFY
`Stock Game\enbseries.ini` exists before letting the user judge visuals. Same turn: CS ToggleKey
explicitly bound to Shift+Enter as [16,13] in SettingsUser.json (VK codes; combos = arrays — schema
from CS's own SettingsDefault.json dump; CS default ToggleKey=35/End which KreatE ALSO claims with
Blocking=true + Modex = three-way End conflict). KreatE preset path bug fixed: templates mod
restructured KreatE\Soul Core → **KreatE\Presets\Soul Core** (runtime 2.0 convention, confirmed by
NAT-era DALC Fix Preset layout); ActivePreset re-set to "Soul Core" (runtime had reset it to "Default"
when the folder wasn't found); DebugLogging=true for next-session diagnosis.

WIND FLOOR RETUNE 2026-08-10 (user: "wind is VERY strong" + doubted NOTWL patch): floor 0.4 was an
overshoot → set fMinWindStrength=0.2 (calm 0.31→0.45, storm 0.55→0.64, dead-calm→0.2). NOTWL patch
VERIFIED WORKING on disk: all 32 DWS tree configs overridden (patch higher priority, line 45 vs 46;
log's "729 Tree Configs" = patch total, same-named files VFS-merge), sample 0001306D shows the flailing
fix live — DWS backAmplitude 4.02 vs patch 0.18 (20x). Note the raised raw wind also drives GRASS
(engine wind + Soul Core grasswindmultiplier=1.6) — scene-wide intensity, not just trees. Sweet-spot
ladder: floor 0.15 gentler / 0.25 stronger; live-tunable in DWF's SKSE Menu Framework UI. If motion
CHARACTER looks wrong after strength is right (snapping/jitter), A/B DWF's Tree Handler toggle live.

SNOW COVER INCIDENT 2026-08-10 (user: "dawnstar in summer is completely fucked up, tons of winter
randomly"): CAUSE = the Discord AIO runs EVERY installed feature unless listed in SettingsUser.json
"Disable at Boot" (defaults = null = all 42 on) — its **Snow Cover** feature (real-time dynamic snow
painting) blotched white over Unfrozen's green summer Dawnstar. NOT the weather patch (region gating
can't paint ground). FIX: SettingsUser.json "Disable at Boot": {"SnowCover": true, "Snow Cover": true}
(map name→bool keyed by Feature::GetShortName per State.cpp; both spellings included, unknown keys
ignored). LESSON: on any CS core/AIO swap, enumerate NEW feature inis and decide default-on vs
disable-at-boot BEFORE the user launches (this AIO added SnowCover, TerrainVariation, HDRDisplay
(enableHDR:false default ✓), LinearLighting, SSGI, ExponentialHeightFog (enabled:0 ✓), Upscaling).
ALSO same day: converted preset delivery to DATA-form ([NoDelete] Soul Core ENB - Data +
[NoDelete] Silent Horizons 2 - Data enabled; root-form pair disabled on DEEZ CS NUTZ) — E11 dev source
verified Data\enbseries takes PRIORITY over game root; RB autobuild=true note stands (stale
Autobuild=false memory corrected). Screen-capture weirdness: if captures still look wrong with HDR off,
check hdrAutoDetected at runtime.

SNOW COVER RESTORED + WINTER-TREES DIAGNOSIS 2026-08-10/11: user WANTS Snow Cover (realtime
accumulation/melt). Verified from Bottle-compendium source: it accumulates on WeatherDataFlag::kSnow
× precip particleDensity, melts on clear/rain. FIX: removed the Snow FLAG from the 8 non-precipitating
ambient weathers (CloudySN/_A, FogMA, FogCO, CloudyMA_A, both DLC1 FV cloudies, WTStormFog — kept its
Rainy flag) in the snow patch, then RE-ENABLED Snow Cover (SettingsUser Disable-at-Boot entry removed)
→ accumulation now only under real autumn/winter snowfall ✓. WINTER TREES IN SUMMER DAWNSTAR final
answer: user RE-ENABLED the old LOD outputs (incl. Authoria - Dyndolod Output — DynDOLOD.esm/esp +
Occlusion.esp active again); that output is NAT-era + old-seasons, and "wrong-season distant snow /
winter trees" is the EXACT documented pre-swap bug that had the outputs stripped. Not a regression —
stale output. CURE = Phase 7 regeneration (now urgent since outputs are in use). po3 season state
verified healthy (current saves = 3|0 summer). NOTE ALSO: 388 _winter-model TREE records exist
(NOTWL winterL species, Bruma winter aspens, DynDOLOD BASERECORDs) — after regen, if bare NOTWL
winter-SPECIES base placements still show in green summer Pale, the follow-up is an authored seasonal
swap ini (winter-species → green sibling for SPR/SUM/AUT), same generator pattern as Solstheim.

WINTER-TREES DIAGNOSIS CORRECTED 2026-08-11 (user pushed back: "our lods have ALWAYS been for the
correct seasonal output" — they were RIGHT twice): (1) RETRACTED stale-DynDOLOD blame — po3 picks the
season at runtime (verified summer), stale output would be outdated-not-wrong-season; (2) RETRACTED
mass-EditorID-death theory — full audit of the Unfrozen NOTWL swap inis (103 distinct tokens vs all 83
seasonal-ecosystem esps via binary grep; substring false-positives rechecked via houseCARL) found the
system HEALTHY: exactly ONE dead line, SPR `oak_big_slim01_winter|oak_big_slim01_bare` (_bare never
existed) → re-keyed FormID form to `0x05D2DB~Skyrim.esm|0x01F372~Nature of the Wild Lands.esp`
[CORRECTION 2026-08-13 audit: that FormID re-key is NOT on disk — the lines are still EditorID-keyed
(`oak_big_slim01_winter|oak_big_slim01_summer` at SPR:6674 + SUM:6680; AUT:104 `_dry_winter`). They
resolve today (EditorIDs verified live) so the swap works, but the re-key remains to-do; see [[cs-preplay-audit-20260813]].]
(_summer). ARCHITECTURE LEARNED: Unfrozen places NOTWL WINTER-variant trees as BASE in cold zones and
swaps them green via SPR/SUM/AUT inis (~40 of NOTWL's 227 winter variants covered; _dry family = the
autumn targets, real). REMAINING HYPOTHESIS for summer-Dawnstar winter trees: placements using
UNCOVERED winter variants (or a placing plugin outside the ini's set) — awaiting user's screenshot to
identify exact species, then author missing FormID-keyed swap pairs. Tooling caveat recorded: `strings`
absent in Git Bash (empty file = all-dead false result — caught); binary grep substring false-positives
(oak_big_slim01_dry hit via _dry_winter) — verify prefix-suspect tokens via houseCARL editorid queries.

NOTWL WINTER FLORA PATCH SHIPPED 2026-08-11 (user's console screenshots identified the Dawnstar
culprits: beech_cluster_slim01_winter + oak_big01_winter TREEs and spruce_break_big01_winter STAT, all
NOTWL bases placed/rebased by **CT_10_Dawnstar_A1.esp** — town dressing using winter flora as permanent
scenery, never covered by the Unfrozen swaps): authored
`Authoria - Seasons Patches\Seasons\zzAuthoriaNOTWLWinterFlora_{SPR,SUM,AUT}.ini` — **214 FormID-keyed
swap pairs each** ([Trees] 204 + [Statics] 10) covering EVERY NOTWL winter-variant record with a green
sibling, minus the 33 already in Unfrozen's inis and the quest-owned whiterun_temple_tree (Gildergreen,
excluded). Works globally: any placer (CT_10_*, COTN patches) gets seasonal flora automatically.
Naming rules learned: birches use suffix-without-underscore forms (birch_big01SUM/AUT); some species
have only _autumn (willow_twisted, elm_forest_medium02/03) → used for all non-winter seasons; _dry_
winter→_dry; pine_dead_big02_winter has NO green sibling (only _ash) → left as-is. SPR = SUM content
(Solstheim house precedent). Generator pattern: cross_plugin_query full-table dumps (persisted files)
+ tab-separated awk join — plugin names contain SPACES, never split on space. Remaining wind question
answered same turn: NOTWL trunkAmplitude/Flexibility = 0 in CNAM for ALL trees (rustle-only is the
authored behavior, matches user's "always done"); offered single-species trunk-force experiment.

TRUNK TEST + FLAME WIND 2026-08-11: (1) trunk-sway experiment armed on ONE species —
`NotWL_3E525B.json` (spruce_forest_big01_summer, the common big forest spruce) set trunkAmplitude=2.0,
trunkFlexibility=3.0 (was 0/0; DWS vanilla configs are ALSO all-zero trunk, so semantics unproven —
if big spruces visibly bend at the trunk next launch, meshes support it and we can roll scaled trunk
values across all 729 configs; if nothing/distortion, rustle-only is the hard ceiling). Revert = set
both back to 0.0. (2) Flames blown too hard by wind: ParticleWind NG global knob
`ParticleWind.ini fDefaultStrength` 5.0 → 3.0 (scales ALL particle wind response — flames, smoke,
embers; per-hierarchy overrides live in ParticleWind\DefaultConfig.json as name→strength with 0 =
disabled, e.g. the shipped INTMenuFogParticles entries — targeted flame keys possible if global cut
isn't enough, key-format semantics unverified).

SNOW COVER ROUND 2 2026-08-11 (Dawnstar summer dead grass again): Snow Cover paints from TWO lanes
combined by max() in SnowCover.hlsli — (1) realtime weather accumulation via TimeSnowing (+1 snowing,
-1 rain, smooth decay = the melt), already gated by our snow-flag strips; (2) BASELINE snow from a
static worldspace mask (Shaders\SnowCover\Skyrim.dds) + its OWN linear calendar (MaxWinterMonth=0,
MaxSummerMonth=6, snow line lerped -20000..+20000) that IGNORES po3 Seasons, with
AffectGrassTint/AffectTreeTint=1 frosting grass+foliage → the "dead wintery groundcover". Also all 6
worldspace jsons pointed at nonexistent PBR snow textures (snow01_rmaos.dds, error 0x80070003 in
CommunityShaders.log) → paint rendered flat gray. FIX: in AIO Shaders\SnowCover\*.json (6 files) set
Summer+WinterHeightOffset=9999999.0 (baseline lane dead forever, weather lane untouched) and
MainTexture/AltTexture=Shaders/SnowCover/default/main (shipped complete PBR set). Lesson: my earlier
"weather strips make Snow Cover seasonal-safe" was WRONG — always read the feature's full model, not
just the accumulation function. Grass-cache lane checked + innocent (SUM cgid missing only for a 5x5
far-SW border block x-14..-18 y-34..-38; Dawnstar cells present). Beware tool-call JSON escaping: sed
replacement backslashes lost a layer and briefly wrote invalid \S escapes — use forward slashes in
CS texture paths (loader accepts them; other paths in those jsons already use them).

WIND ROUND 3 2026-08-11: logs PROVE prior edits loaded (ParticleWind.log "Default strength: 3";
DynamicWind.log read NotWL_3E525B.json) — user-perceived "not landed" was magnitude + bad test
species (spruce_forest_big01_summer 3E525B is a rare swap-target form, nearly unfindable). Trunk test
now GLOBAL: all 729 NOTWL-patch tree configs set trunkAmplitude=2.0/trunkFlexibility=3.0 (revert =
0.0/0.0). Flames: new AuthoriaFlames.json in [NoDelete] ParticleWind NG\SKSE\Plugins\ParticleWind\
pins fire systems to 1.0 (candles 0.5) vs global 3.0; smoke/embers stay global. ParticleWind config
grammar (Nexus 174812): keys = exact particle-system name | parent node name | full ">" path |
*wildcard* (case-sensitive, star both ends); priority exact>path>wildcard>default; value 0 = no wind
modifier injected (vanilla-still). KEY LOG TRICK: hierarchy names print on the LINE AFTER "for
particle hierarchy:" — grep -A1, not the line itself (this build logs an empty tail there). Campfire
flame nodes = FXfireWithEmbers (+ :N-suffixed variants → wildcard), torches = TorchFire/TorchFire01/
MXTorchFire01/MPSTorchFire01/pFireballCore05, forge = node named "Fire", lighthouse = Flames01-NN.

WIND ROUND 4 2026-08-13 (user verdict: grass fine, torches/braziers fine, candles ALWAYS blowing +
still strong, willow long leaves should flow like grass/an SMP skirt): CANDLE ROOT CAUSE proven in
ParticleWind.log — exact key candleflame01 0.5 only matched the bare CandleFlame01 hierarchy; MPS
candle meshes (MPSCandleFlame01.nif>MPSCandleFlame01>CandleGlow01-Emitter>CandleGlow01) rode DEFAULT
3.0 = the always-blowing candles. Matching semantics from log: exact keys match ANY path element
case-insensitively (torchfire caught TorchFire>...>pnewSmoke), wildcards scan the whole path (flames
caught FlamesTall01 mid-path). FIX in AuthoriaFlames.json: CandleFlame01 0.5→0.2, added "*Candle*":
0.2, added "MPSSmokeCandle01": 1.0 (exact beats wildcard — candle smoke keeps its drift). Next dial if
still bothersome: 0.0 = wind-immune candles. PATH CORRECTION: ParticleWind.ini lives at
SKSE\Plugins\ParticleWind.ini (sibling of the ParticleWind config folder, not inside it). WILLOWS:
NOTWL defines exactly 3 willow TREEs — willow_twisted_big01_autumn 2084D4 / _winter 2084D5 / _summer
53ED0B; boosted all 3 patch configs: leafAmplitude 4.5→14.0, back/front/side amplitudes
0.66/0.495/0.561→2.2/1.65/1.9, branchFlexibility 5.5→7.0; frequencies (2.75/2.75/2.2, leaf 1.0) and
trunk 2.0/3.0 untouched. Revert = those old values (generator baseline = CNAM amplitudes ×3).
Effective sway = config × remapped wind (calm 0.45, storm 0.64). OTHER willow families have NO DWS
configs (sway engine-vanilla): BSAssets.esm 46 Bruma willows, ECSS 11 + RP_TreeWeepingWillow 2 (+2
DynDOLOD BASERECORDs) — replicate the approved willow numbers there as follow-up. Wind floor left at
0.2 deliberately (grass is fine; floor moves grass too).

SUMMER SNOW/FOG AT SOLITUDE ON IMMEDIATE COC 2026-08-15 (user: happened twice, snowing/foggy at
Solitude in summer): NOT a patch/load-order bug — `WeatherSolitude` (07042A:Skyrim.esm) is won by
Authoria - Patch - Snowy Holds Seasonal Snowfall.esp and correctly gates its snow entries to
Season_Autumn_Snow/Season_Winter_Snow (both zeroed by SWF outside those months); FogCO entry is
gated to Season_Common_Overcast (unrestricted by design — ambient fog is supposed to be able to
appear any season, matches SNOW COVER ROUND 2 fix). ROOT CAUSE traced in `Seasonal Weathers
Framework - 1.01\source\scripts\SeasonsFrameworkMain.psc`: `Season()` (the function that zeroes
out-of-season globals) runs ONLY on the Papyrus events OnInit/OnPlayerLoadGame/OnSleepStop — it is
event-driven, not polled. On a fresh load there is a real window before OnPlayerLoadGame's handler
actually executes (worse on this load order given its script/plugin count) during which the engine
can already pick exterior weather from whatever season-global values were persisted in the save
(possibly stale from an earlier testing session at a different season). An immediate `coc` right
after load can land inside that window; once Season() finishes (a few seconds, or the next
OnSleepStop/cell reload) the globals re-zero and weather corrects — exactly matching user's repro
(broken on instant post-load coc, fine after reload/wait). CONFIRMED by user's own repro pattern
(fresh load + immediate coc = broken; reload/wait = clears). No manual "recalculate now" MCM button
exists (checked SeasonsFrameworkMCM.psc page 0 — only sliders + Save/Load profile + Restore
Defaults). WORKAROUND (not a mod fix): after loading a save, wait several real-time seconds (or do
any action that lets the Papyrus queue drain) before `coc`'ing anywhere, so Season() completes
before the engine evaluates weather at the destination.

**Why:** future sessions will continue this work (post-rollback boot check, snow-on-trees investigation: if wrong-season distant snow persists after rollback, DynDOLOD-with-Seasons regen is the next step; po3_SeasonsOfSkyrim.ini is seasonal mode with all LOD swaps on). PENDING RETEST after rollback: distant snow/winter trees. BODYPAINT BUG (2026-07-25, unresolved): body paints apply-but-nothing on both profiles/renderers; face paint works. ELIMINATED with evidence: skee64.ini (20 slots, no body kill switch), registration (list populates; CO scripts fine), textures ([UBE] paths exist), skee64.dll (official AE 0.4.20 matches runtime 1.6.1170; UBE's buggy test dll NOT installed), UBE body NIF (slot-32 partition present, clean), menu SWF (loose "Authoria - UI Positioning" racesex_menu.swf = same 0.4.20 with cosmetic recolor only — verified by extracting BSA copy via custom LZ4 parser in scratchpad). HARD EVIDENCE: save co-save SKEE block (parse: block at 'SKEE' 4CC, chunks OVRV x12 all empty) shows override registry EMPTY after applying paint → apply never reaches skee native. LAST SUSPECT: custom DLLs in "Authoria - UBE Patches" (RacemenuSexDisabler.dll hooks RaceSexMenu::AdvanceMovie per its own log, was live during failed tests; RacemenuHeadpartsExcluder.dll). Experiment pending: user disables that mod, applies paint, SAVES; I parse new co-save for overlay entries. If still empty → research skee 0.4.20 + 1.6.1170 + custom races upstream. Separate found bug: XPMSE.esp quests missing racemenupluginxpmse.pex/RaceMenuPluginSoS.pex (spawned task chip).
**How to apply:** user post-steps after rollback: Root Builder Clear then Build (Autobuild=false), verify 3745 mods/3914 plugins active, launch. Do NOT LOOT-sort — Authoria uses a managed fixed order; edit plugins.txt+loadorder.txt in lockstep at exact slots per AGENTS.md.
