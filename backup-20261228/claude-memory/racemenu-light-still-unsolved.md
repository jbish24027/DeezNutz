---
name: racemenu-light-still-unsolved
description: "RaceMenu chargen light off - three theories killed by evidence; open. Also: vanilla Khajiit/Argonian on Female is BY DESIGN per RacemenuSexDisabler.ini"
metadata: 
  node_type: memory
  type: project
  originSessionId: d5eb6ef6-cd7c-47a5-9f3a-14fd496af7af
  modified: 2026-08-15T11:36:05.816Z
---

Two symptoms investigated 2026-08-14/15 (11-agent read-only sweep with adversarial verification). One is answered, one is genuinely open. Recorded so neither gets re-chased from scratch.

## Vanilla race on Female = intended behaviour (answered)

Vanilla races are NOT hidden at the record level — all 19 Playable races keep the Playable flag in their load-order winner and no plugin clears it. Hiding is done **at runtime, per sex**, by `RacemenuSexDisabler.dll` editing RaceMenu's SWF race list from a `RaceSexMenu::AdvanceMovie` hook. Config: `mods\Authoria - UBE Patches\SKSE\Plugins\RacemenuSexDisabler.ini`, 17 rules, `logLevel = 2`.

Only the 8 human/elf vanilla races carry `= Female`. The ini's own comment states the reason: *"Beasts (Khajiit/Argonian) are excluded - no UBE variant, so they stay available for both sexes."* So the expected Female list is **11 entries: 8 UBE + Khajiit + Argonian + Ohmes-Raht** — two of which are stock vanilla races. Seeing Khajiit or Argonian on Female is correct, not a break.

To hide them anyway, add under `[Races]` (MO2 closed): `0x013740~Skyrim.esm = Female` (ArgonianRace) and `0x013745~Skyrim.esm = Female` (KhajiitRace). FormIDs verified live. Consequence: Female list drops to 9, which is why they were left in.

If the race seen was a **human/elf** race instead, nothing is proven. The only fitting mechanism is the disabler's UI filter being wiped when RaceMenu's `SetRaceList` repopulates on a sex change; the one log line that would settle it (`[UI] sex={}: hid {}, visible {}{}`) is compiled into the DLL but suppressed at `logLevel = 2`. Raise to `4` to capture it. Everything upstream is confirmed working in the failing session: DLL loaded, all 17 rules resolved to live FormIDs, vtable hook installed, menu-open detected, SWF path resolved.

## RaceMenu chargen light off = OPEN

Three theories tested and **killed by evidence**. Do not re-run these:

1. **"It's a manual toggle from Racemenu Enhancer."** FALSE. `FUCK-RACE.dll`'s PDB exposes only `RaceLightManager::Initialize / ScanForRaceMenuLight / ApplyToLight / DrawWindow / DrawInlineSettings`. No Spawn/Create/Place/PlaceAtMe symbol exists, and `ApplyToLight` takes `NiAVObject*` — it walks and edits an **existing** scene node. The light is automatic; the Enhancer only adjusts it. Corroboration: `Racemenu - Character Creation Natural Light.esp` exists solely to recolor the light 255,255,255 → 201,189,137, which is pointless unless the game spawns it itself.
2. **Lux CS Light Placer bare-name blacklist.** KILLED for this record. `RaceMenuLight 000803` has origin `RaceMenu.esp` and last-override `Racemenu - Character Creation Natural Light.esp`; the two bare entries are `skyrim.esm` and `unofficial skyrim special edition patch.esp`. Neither matches, and `0x000803~RaceMenu.esp` is absent from the 442 FormIDs. Whitelist 0 entries, `bDisableAllGameLights false`, both global multipliers 1.0 — every observable input is a pass-through.
3. **The shadowcasting patch.** Reverted and verified; light stayed off. See [[shadowcasting-lights-patch]].

Also note: `cross_plugin_query references=["000803:RaceMenu.esp"]` returns **0 placed references** — RaceMenu.esp defines only 3 records (a ColorRecord, this Light, and quest 000800). The light is spawned by script/DLL, not placed in a cell.

**Still untested (in priority order):** (a) `EnableContactShadows: true` under Light Limit Fix in `overwrite\SKSE\Plugins\CommunityShaders\SettingsUser.json` — an assistant change from 2026-08-14 15:23 that was live during the failing session and has never been visually A/B'd; (b) Light Placer's global `TESObjectLIGH::GenDynamic` patch (v4.2.1.1), which is exactly the path a dynamic NiLight is generated from a LIGH base — unfalsifiable from files alone, test by disabling the `Light Placer` mod.

**Cheap discriminator available:** saves from 2026-08-14 include eight distinct character IDs, and `Save1_63245453` (04:27) is a completed chargen from **before** Light Placer's mod folder was created (05:24) and before any assistant change. Ask which of those chargens had a working light.

**2026-08-30 update — theory (a) is now KILLED too.** User hit both symptoms again on a fresh
save. `overwrite\SKSE\Plugins\CommunityShaders\SettingsUser.json` was last written 04:10, before
the 07:31 session, and holds `"EnableContactShadows": false`. So contact shadows were OFF and the
chargen light was still off. That was the top untested item; only Light Placer's
`TESObjectLIGH::GenDynamic` patch (test by disabling the `Light Placer` mod) is left.

**Sex disabler reconfirmed unchanged.** `RacemenuSexDisabler.log` from the same session ends at
`Resolved SWF RaceMenu path: _level0.RaceSexMenuBaseInstance.RaceSexPanelsInstance` with all 17
rules resolved and the hook installed — the `[UI] sex=...` tail line still never prints, exactly
as disassembled on 2026-08-15. `EnforceUI` still dies in a silent SWF fetch. See
[[racemenu-sex-disabler-never-runs]]. Nothing regressed; this is the same binary bug.

**Do not read UBE `RacePartDefaultGen ... using NordRace` rows as proof of the slider-map bug.**
The same session logs byte-identical wording for vanilla `ArgonianRace`, `ArgonianRaceVampire`
and `BGSSSE018_ArgonianRaceDoppelganger`, which are not broken - "using NordRace" is the generic
default-race constant, not something the slider map sets. Confirm the map separately: the
winning `races.ini` per UBE race, by plugin load order. On 2026-08-30 that was still
`Authoria - Master Patch - UBE.esp` at LO 3947 pointing to `sliders\UBE_Merged.ini` (74,828
bytes), i.e. the [[ube-racemenu-slider-map-conflict]] fix is intact.

## 2026-08-30 (second pass) - the two remaining light theories are now BOTH dead

**Light Placer: KILLED structurally, not by inference.** Read po3's own source
(`src/Hooks/Misc.cpp`, `Misc.h`). Its "Installed TESObjectLIGH::GenDynamic patch" line is NOT a
global hook on GenDynamic - it is `write_thunk_call` at exactly two vanilla call sites:
`TESObjectLIGH::Clone3D + 0x1D3` and `TESObjectREFR::AddLight + 0xB8`. A third-party DLL that
calls `TESObjectLIGH::GenDynamic` itself never passes through either site, so LP cannot suppress
it. Its `should_disable_light` also needs `ref && !ref->IsDynamicForm() && !kCanCarry &&
GetGameLightDisabled(...)`. **Do not run the "disable Light Placer and retest" A/B - it is
answered.**

**The loose `racesex_menu.swf` (mod `Authoria - UI Positioning`): KILLED.** It is byte-different
from RaceMenu.bsa's copy (113,198 vs 105,756) but I decompressed both and diffed the tag streams:
the ActionScript is identical. The only real deltas are the Vel'dun re-skin - `$Presets` recoloured
`#ffffff` -> `#aaa07a`, one extra "Entry" textfield, larger art. `_raceList` / `itemList` /
`entryList` / `RaceSexPanels` are present in both with identical counts.

## How RaceMenu's light and zoom actually work (from the SWF itself)

Both are native and KEY-driven; the SWF reads the bindings via `getMappedKey` in the **gameplay**
control context:
`_lightControl = "Sneak"` -> native `ToggleLight`; `_zoomControl = "Sprint"` -> native `ZoomPC`.
Authoria's winning controlmap is `Authoria - Quickload on F2` (beats Complete Controller Setup and
Gamepad Plus Plus): **Sneak = 0x1D Left Ctrl, Sprint = 0x38 Left Alt**. The bottom bar's
`$Light On`/`$Light Off` label is driven by the SWF variable `bShowLight`.

## Racemenu Enhancer (FUCK-RACE 2.0.2) owns the camera, and has its own light

- It **replaces** RaceMenu's camera and its Quick Zoom outright (mod page: "New Camera Controls",
  "Replace Quick Zoom"). Camera modifier is **CTRL** - the same key as RaceMenu's light toggle.
- Its DLL contains the literal strings `RaceMenu.esp`, `bShowLight`, `NPC Head [Head]`, and it
  calls `TESObjectLIGH::GenDynamic` (PDB shows the `NiLight*(TESObjectREFR*, NiNode*, char,char,char)`
  signature). So it looks up RaceMenu's LIGH itself and spawns the light itself; writing
  `bShowLight` keeps RaceMenu's UI label in sync - which is why the UI can read "light on" with no
  light in the scene.
- **Its settings have never persisted.** `Data\FUCKs\FUCK-RACE\` holds only an empty
  `references` folder; there is no settings.ini anywhere in the VFS, and FUCK's own
  `overwrite\FUCKs\FUCK\workspace.json` stores only the main window rect. So camera speeds,
  Quick Zoom distance/pan/down and light brightness/radius/colour reset to stock every launch.
  That is the recurrence mechanism.

User confirmed 2026-08-30 they toggle the light with **Racemenu Enhancer's Toggle Light button**,
not Ctrl - so the fault is inside the Enhancer's own spawn/apply path, and the Ctrl collision is a
separate (real) annoyance for the camera, not the cause of the dark light.

`RaceMenuLight 000803` itself: winner `Racemenu - Character Creation Natural Light.esp`, which
differs from RaceMenu.esp ONLY in Color (201,189,137 vs 255,255,255). Radius 256, FadeValue 1,
**Flags = 0 (no Dynamic flag)** - but that is stock RaceMenu, not a local edit.
