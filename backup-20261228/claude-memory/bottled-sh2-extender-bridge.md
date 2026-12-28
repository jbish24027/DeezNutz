---
name: bottled-sh2-extender-bridge
description: "Bottled Shaders 1.0.2+ compiles KIEFX-encrypted cores (Silent Horizons 2 = Picta's core) by calling ENB Extender 1.6.0's ENBExt_Compile through KiLoader - the mechanism behind 'Bottled works with Picta'; the Extender compiles ONLY from the game-root enbseries (Root Builder core mandatory), Effects 11 reads Data; live source = InTheBottle/Bottled-Shaders branch Bottle-Compendium (davo0411 and the repo's dev branch are August code); helper DLL must be left out; logs under AppData\\Local\\KiLoader; PROVEN on this instance 2026-10-01 (four effects compiled, Picta compile-time options honoured)"
metadata:
  node_type: memory
  type: project
  originSessionId: e4556cce-f5d1-44c7-8bc9-e39b38c252f1
  modified: 2026-09-30T19:00:24.482Z
---

**Mechanism (2026-09-30, shipped 1.0.4 DLL strings + live source + Extender 1.6.0 disassembly).**
`ENBExtender.cpp` `CreateEncryptedEffect`: a source starting `KIEFX` is mapped to a compile slot (only
enbdepthoffield / enbbloom / enblens / enbadaptation / enbeffect / enbeffectpostpass), then
`GetModuleHandleW(L"KiENBExtender")` + `GetProcAddress("ENBExt_Compile")`, `compile(slot, &code, &errors)`,
`D3DX11CreateEffectFromMemory`. Nothing but the slot index is passed. UI groups are recovered from the
compiled reflection and matched to the `.fx.ini` next to the copy E11 opened
("[ENBEXTENDER] Recovered groups for encrypted '{}': {}/{} parameters matched").

**Two readers, two folders.** Effects 11 reads the preset from `Data\enbseries` when `Data\enbseries.ini` +
`Data\enbseries` exist (else game root) and sniffs KIEFX there. `ENBExt_Compile` (1.6.0 rva 0x8f720) reads
`<current dir>\enbseries\<slot file>` - the DLL has no `Data\` string - and reads its `[EXTENDER]`
settings from the root `enbseries\enbfxcompiler.ini` at standalone init. So: the SH2 core must be in the
GAME ROOT (Root Builder mod `Silent Horizons 2 - Shader Core`) AND in Data (`[NoDelete] Silent Horizons 2
- Data`, so E11 detects the encrypted effect). Whether the Extender reads the root `.fx.ini` for
compile-time defines is circumstantial - mirror the preset's ini set into a Root twin as insurance.

**Log markers.** Success: `[EFFECTS11] Loaded encrypted FX file through ENB Extender: <file>` + the
"Recovered groups" line. Failure: `Encrypted preset: requires KiLoader and ENB Extender (KiENBExtender.dll)`,
`ENB Extender compile failed ({:#x})`, `Encrypted effect '{}' has no ENB Extender compile slot`,
`Failed to create effect from ENB Extender output`. KiLoader/Extender logs live in
`C:\Users\User\AppData\Local\KiLoader\SkyrimSE\Logs\` (KiLoader.log, KiENBExtender.log) - not Data\KiLoader.

**Requirements.** Extender **1.6.0** (1.4.3 has no `ENBExt_` exports and 15 static d3d11 imports that
1.6.0 dropped); for game 1.6.1170 the **Legacy (1.6.629-1.6.1179)** build, on D:. Ship ONLY
`KiLoader\Plugins\KiENBExtender.dll` in a new mod: `ENBHelperSE.dll` asks KiLoader for the ENB loading
point unconditionally and KiLoader refuses it with a dialog when no ENB is present (Bottle: "remove the
enbhelper.dll it comes with"; CS's `ENBHelper.cpp` reproduces its data). `KiLoader for Skyrim` 1.2.0 must
be ON (SKSE satellite loads KiLoader.dll itself, no ENB needed; plugins load synchronously at SKSE plugin
load, E11 compiles later at render-target creation - no race; Reload Shaders re-runs the bridge). KiLoader
may quit the game once to (re)install satellites. `ENB Worldspace Weatherlists` stays OFF. No ENB d3d11.dll.
Grafting lives inside the Extender's compile tree, so SH2 1.15 MIGHT work through the bridge - untested.

**Source-of-truth trap.** `davo0411/skyrim-community-shaders@new-parallax` (the user's link) and
`InTheBottle/Bottled-Shaders@dev` are the AUGUST upstream code (KIEFX key extraction, no scattering). The
live 1.0.x source is branch **`Bottle-Compendium`** (Effects11 commits 09-27 "SH2 fixes"; last commit
2026-09-30).

**Why:** Picta (Nexus 178136) ships only `.fx.ini` + `enbseries.ini` + weather inis on the SH2 core, whose
30 shader files are all KIEFX-encrypted; Bottled 1.0.0/1.0.1 could not read them.

**How to apply:** `C:\1. AUTHORIA\PICTA-DLSS5NR-PLAN-20260930.md` workstream A; read CommunityShaders.log
+ the AppData KiLoader logs before any relaunch. Related: [[bottled-e11-skyscattering-model]],
[[e11-weather-ids-masked-locationweather]], [[dlss-unlocked-optiscaler-on-bottled]],
[[picta-friend-package-20260930]], [[picta-swap-assessment]], [[sh2-115-grafting-breaks-effects11]].

## ADDED 2026-09-30 by the verification pass (three refuters on the live source + the 1.6.0 binary)

- Values reach the shader through `Effect::Load` reading the DATA `<name>.fx.ini` (keys `Group.Name`);
  `ResolveCompiledGroups` only recovers the group prefixes for variables the blob lost them on. Bottled's
  `Shaders\Effects11\SettingsPatches.json` then force-disables any preset's postpass AA / sharpen / blur /
  borders / vignette switches - Picta's are not honoured unless that json is edited.
- **The fidelity risk:** Picta's ~55 compile-time `|::` keys (tonemapper choice, weather separation, bloom
  pass count, dither, FilmEmu gamuts...) are Extender `#pragma uidefine` options; E11 clears its uiDefines
  for encrypted files and passes only a slot index; whether the Extender's compile core reads a ROOT
  `<name>.fx.ini` for them is disputed between readers of the binary (it builds such a path). If not, the
  render = "Picta's runtime values on SH2's DEFAULT compile-time configuration". Test = the
  `[EFFECTS11] Loaded N UI variables for effect` counts vs Picta's key counts (enbeffect 546, postpass 1174,
  bloom 433, adaptation 72) and whether `|::` entries appear in the editor. Mirror the four .fx.ini into the
  root anyway (cheap insurance); Bottle only says "it seems to load".
- Success markers = four `[EFFECTS11] Loaded encrypted FX file through ENB Extender:` + `Successfully applied
  effect` + `[EFFECTS11] Preset loaded from '...Data\enbseries'`; the `Recovered groups` line is OPTIONAL
  (returns early when the ini section has no keys or fewer than two group scopes). Failures surface as
  `[EFFECTS11] No preset in use: ... failed to load: <text>`; the Extender's own "Unable to open/read file"
  text = the root enbseries was not deployed.
- Keep `KiLoaderSatelliteENB.dllplugin` in the ROOT enbseries (the SH2 ROOT mod ships it, byte-identical to
  KiLoader's original) or KiLoader installs one and terminates the game for a restart. Set
  `EnableExternalShaderCache=false` + `EnableFallthroughShaderCaching=false` in the ROOT enbfxcompiler.ini
  for the first test (un-stripped blob, no game-root `enbcache\` that Root Builder would sweep into
  overwrite\Root). EVLaS stays off (Bottled's incompatible list). enbadaptation compiles but stays inactive
  (Picta EnableAdaptation=false). Standalone mode never injects the ENB_EXT camera/WVP defines, so SH2
  compiles its no-camera-data paths. Picta's Data `enbpresetoverlays.ini` is 206 NUL bytes (crash artefact) -
  remove it. Root Builder's autobuild IS live (09-27 mo_interface.log) despite the disabled child-plugin key.

## CORRECTED 2026-10-01 (bridge built in profile DEEZ CS NUTZ - PICTA; launch A1 still owed)

- "enbadaptation compiles but stays inactive (Picta EnableAdaptation=false)" was the AUGUST edit. Picta
  as shipped has EnableAdaptation=true, EnableVolumetricRays=true, DisableWrongSkyMath=true; the lane
  now runs the shipped base ini.
- `enbpresetoverlays.ini` is shipped that way (111 NUL bytes, then `[PRESETOVERLAYS]` text); not a crash
  artefact. Effects 11 never opens it. Left in place.
- UI-variable CEILING for the log check: 55 of Picta's keys are compile-time `|::` keys that can never
  appear as UI variables (Effect.cpp clears uiDefines for encrypted sources): enbeffect 524, postpass
  1150, bloom 427, adaptation 69.
- WeatherManager logs NOTHING on a successful list load; expected benign lines: "Effect file not found,
  skipping" for enbdepthoffield.fx / enblens.fx and "[WeatherManager] Failed to read sections from
  _locationweather.ini" (the shipped file's headers are commented out).
- Extender 1.6.0 static imports: KiLoader.dll, KiHalloc.dll, D3DCOMPILER_47.dll, CRT only. Its cache
  files are `enbcache\extexternal.sc` / `extfallthrough.fsc` in the game root; an old pair sat in
  `overwrite\Root` (moved out 10-01). Picta's shipped enblocal.ini sets both caches true.
- Saving in the Effects 11 editor writes into the Data mod (`Effect::Save`) and desyncs the root twin:
  run `_tools\picta-bridge\sync_root_twin.py` afterwards.
- As-built record: [[picta-lane-profile-and-shipped-rebuild-20260930]].

## PROVEN 2026-10-01, launch A1 (profile DEEZ CS NUTZ - PICTA, main menu only; sky not yet judged)

- KiLoader.log: "Initialized plugin 'KiENBExtender.dll' (ENB Extender) [1.6]", Default + SKSE loading
  points, no dialog, no restart. KiENBExtender.log: "ENB unavailable / Running standalone initialization /
  Successfully initialized" (three lines, nothing about which ini it parsed).
- CommunityShaders.log: four "Loaded encrypted FX file through ENB Extender" (bloom, adaptation, effect,
  postpass), four "Successfully applied effect", "[ExtendedEffect] Loaded weather data ... (103 weathers)"
  per effect, "Preset loaded from ...Data\enbseries". Each compile took under 0.4 s.
- UI variables logged: bloom 162, adaptation 31, enbeffect 191, postpass 220. These are NOT low: Picta's
  inis store every key twice (group-qualified + legacy unqualified) plus leftovers of options not selected.
  The Extender's cache `enbcache\extexternal.sc` (header KISHADERCACHE) holds the compiled UINames in
  plain ASCII: matching the group-qualified ini keys against it reproduces the logged counts exactly
  (162 / 191 / 222). **Compile-time `|::` options ARE honoured**: Bloom Mixing/Blending compiled with
  extended time separation (Picta: true) while CG.KiSuite compiled Day/Night/Interior only (Picta: false);
  Pass Count 7; Depth Tweaking 2 (Near/Far/Sky); UC2 tonemapper parameters. So the Extender reads the
  ROOT `<name>.fx.ini` (the twin) - keep the twin in sync. The fidelity question is closed.
- The Extender IGNORES `EnableExternalShaderCache=false` in the root enbfxcompiler.ini in standalone mode:
  it wrote a fresh `enbcache\extexternal.sc`, which Root Builder synced into `overwrite\Root`. Moved into
  `Authoria - Picta ENB - Root twin\Root\enbcache\` so later writes sync back to that mod.
- Harmless errors: "Failed to load texture file ...KiSU/Textures/SMAAAreaTexDX10.dds / SMAASearchTex.dds"
  (SMAA is force-disabled by Bottled's patches; the August mod had added those two textures) and the
  `_locationweather.ini` section error.
- The SH2 core's `UI\*.fxh` headers are KIEFX-encrypted too: defaults cannot be read (never decrypt).
- MO2 appended the four new lane mods, disabled, at the TOP of PBR's modlist when the user opened it:
  placed them at curated slots in PBR / CS / PICTA EXPERIMENT afterwards (`*.bak-picta-placement-20261001`).
  Lesson: write new mod lines into every profile that has the section, at build time.
