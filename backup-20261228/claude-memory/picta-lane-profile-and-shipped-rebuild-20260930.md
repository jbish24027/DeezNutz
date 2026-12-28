---
name: picta-lane-profile-and-shipped-rebuild-20260930
description: "Picta-on-Bottled lane AS BUILT 2026-10-01: profile 'DEEZ CS NUTZ - PICTA' (PBR's live lists + lane switch), Picta exactly AS SHIPPED (user: nothing from August) in new mods, Extender 1.6.0-only mod + KiLoader + SH2 root core + root twin; Picta ships its weather routing for the ENB Worldspace Weatherlists plugin, so the E11 _weatherlist.ini is generated from the shipped 01_Skyrim.ini; KreatE runs standalone without ENB and applied the Soul Core preset (fog zeroed on 52 Lux templates) - both KreatE mods are OFF in the lane; all saves sit in the unrouted AP start forest (base ini = white), judge the sky in Tamriel only; launch A1 owed, L0 (PBR) owed first. Final decisions: XeFG 2x, DLSS Quality, friend's list-wide changes held."
metadata:
  node_type: memory
  type: project
  originSessionId: e4556cce-f5d1-44c7-8bc9-e39b38c252f1
  modified: 2026-10-01T11:45:45.271Z
---

Full as-built record: the "As built 2026-10-01" block at the top of
`C:\1. AUTHORIA\PICTA-DLSS5NR-PLAN-20260930.md` (mods, list changes, known-accepted items, launch
steps, log checklist). Scripts: session scratchpad `lane_lib.py` / `lane_switch.py` / `build_mods.py` /
`post_verify_fixes.py`; tool `_tools\picta-bridge\sync_root_twin.py`.

**User decisions (their words).** "copy PBR profile to use as new PICTA profile"; "shipped - we won't
use anything from our august adventures"; core stays 1.10; "if bottled has anything configured for
Picta I want to honor that first above anything else" (Bottled has nothing Picta-specific, only the
generic SettingsPatches.json); "lets go more fps" = DLSS Quality from the first upscaled launch; XeFG
2x; "go with shipped fixes from bottled first" = friend's list-wide record changes held; "just do the
logical thing" = interior-fog remover off in the Picta profile now, Bruma weather-compat plugin off
when the friend's Bruma patch goes in. The user also said "simplify these decisions": give one-line
picks with a recommendation, not explanations, unless asked.

**As built.** New mods: `[NoDelete] Picta ENB 1.0.1 - Data (shipped)`, `[NoDelete] Picta - Weathers of
Aurbis 1.0.1 (shipped)`, `Authoria - ENB Extender 1.6.0 - KiENBExtender only`, `Authoria - Picta ENB -
Root twin`. 4K pack: shipped clouds.nif restored. `houseCARL - Authoria - Picta over NAT` reused (clean).
The August mods `[NoDelete] Picta ENB - Data` / `[NoDelete] Picta - Weathers of Aurbis` stay disabled.
Off in the lane: NAT plain E11 core, all Soul Core mods incl. `[NoDelete] Soul Core - KreatE Templates`,
`KreatE`, Astralite Weathers + clouds + the three Astralite patches (Snowy Holds masters Astralite),
Extender 1.4.3. Plugins: Picta esm after `VweaponsALL.esl` (before PGPatcher.esp / DynDOLOD.esm), Picta
esp + Picta over NAT after `Mists of Tamriel.esp`; Helios_Astralite pair and Remove Interior Fog - Lux
deactivated. 4,040 mods on, 4,145 live plugins, 246/254 full, 0 missing masters. PBR untouched.
`overwrite\Root\enbcache` (Extender 1.4.x caches) moved to `_backups\2026-10-01 - overwrite Root enbcache...`.

**Things learned that generalise.**
- Picta ships its routing as `_worldspaceweatherlist.ini` -> `Picta - Weatherlists\01_Skyrim.ini`; its
  root `_weatherlist.ini` is 499 stub sections. Effects 11 reads only the root list, so the lane's list
  is generated from the shipped 01_Skyrim sections (91 with files + 9 interior), original kept beside it.
- KreatE 1.5.0 runs WITHOUT ENB ("D3D11 initialized (standalone hook)") and loads the preset named in
  `overwrite\KreatE\UserSettings.ini` [Preset] ActivePreset (shared by every profile; currently
  "Soul Core"). Picta's archive carries its own KreatE preset under `enbseries\KreatE\` (17 interior
  weather files); KreatE ignores a preset in the ENB directory when ENB is absent, so it needs the Data
  layout `KreatE\Presets\<name>\`. A `PresetSettings.ini` override exists in the DLL strings
  (location/key untested). Not installed yet.
- Unrouted weathers fall back to the shipped base `enbseries.ini` ([SKY] gradient 50, clouds 40 =
  white under Bottled's formula). All seven saves of the profile are in the AP start forest
  (SevSovngardeDark, unrouted): never judge the sky there. Tamriel, Whiterun tundra, Rift, Solstheim are
  100% Picta-native and routed (winner census by a verifier).
- Shipped base ini: EnableAdaptation=true, EnableVolumetricRays=true, DisableWrongSkyMath=true
  (the "off" values in older notes were August edits).
- The 4K archive's placeholders decode to magenta mirrored text "Panorama Textures NOT Installed!";
  Cloudy_Windy 11-15 are referenced by the esm. Five MQ "unique" cloud textures exist in no pack.
- MO2 rewrote PBR's plugins.txt between two of my reads (user opened MO2): re-base on the live lists
  right before a lane write, not on a day-old copy.
- A verification workflow (6 lenses + skeptics, read-only) caught the KreatE and enbcache issues my own
  checks missed; worth repeating before any first launch of a new lane.

**Why:** the user wants Picta judged as its author shipped it under Bottled's own rules, on a lane that
matches the live PBR list, before any tuning.

**How to apply:** after the user's launches read the logs per the plan's checklist before any relaunch.
Next stages: B0/B1 (DLSS Quality + XeFG 2x via dlss-unlocked, PBR), C1 (friend's textures, patches,
routing), KreatE preset follow-up. Related: [[bottled-sh2-extender-bridge]],
[[bottled-e11-skyscattering-model]], [[picta-friend-package-20260930]],
[[dlss-unlocked-optiscaler-on-bottled]], [[ask-before-batch-load-order-writes]].

## Picta 1.1.0 / Bottled 1.0.7 (2026-10-06) - staged update in progress

Stage 1 BUILT: Bottled 1.0.7 in the shared folder (log is now BottledShaders.log - CommunityShaders.log is stale),
FurShells + HairBacklighting off at boot, LandscapeSeams ON (user pick), Picta-only mod `Authoria - ReShade - Picta lane
preset` (SSDO_Plus + PCGI_One off, MagicDOF KEPT - "keep depth of field thats my fave", PerformanceMode on). Stage 2 = Picta
1.1.0 ENB + Weather Mod together with a CORRECTED weather list (shipped one has wrong storm IDs), all four 1.1.0 repairs
(user "fix all"), new game. Stage 3 = DLSS Performance + trims. Skipped GPN (1.5.97 only), XPMF, Simplicity of Snow.
Details in the plan doc block "PICTA 1.1.0 / BOTTLED 1.0.7 (2026-10-06)".
