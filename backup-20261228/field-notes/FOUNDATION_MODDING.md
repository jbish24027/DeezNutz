# Foundation — Modding (Lua API, build menu, art pipeline, patching mod.io mods)

**Class:** REFERENCE field note, with a short ARCHIVE section at the end. Foundation (Polymorph Games,
Steam app 690830) is a Lua-modded city builder, not a Bethesda game: no plugins, no load-order sorter, no
houseCARL tooling applies. Everything here was found or measured on one machine between 2026-08-25 and
2026-11-05 (game 1.11.0.20 to 1.12.0.14, ~46 mod.io mods). Coverage date: 2026-11-07.
Anything not confirmed in game is marked "(untested in game as of <date>)".

Cross-game habits that also apply here (back up before touching, one verified change per launch):
[AUTHORIA_WORKING_AGREEMENTS.md](AUTHORIA_WORKING_AGREEMENTS.md).

## Setup and tools

- **Paths.** Game: `C:\Program Files (x86)\Steam\steamapps\common\Foundation`. Mods, logs and savedata:
  `C:\Users\User\Documents\Polymorph Games\Foundation\mods\` (drop an unzipped mod folder there for local dev;
  `mods\data\` is per-mod savedata). Logs in the parent folder: `foundation.log`, `modding.log`,
  `missing localization.txt`. SDK examples: `<game>\mods\Example *.zip`. DLCs: `<game>\dlc\agriculture`,
  `<game>\dlc\guivre_garden`; `foundation.isDlcEnabled("agriculture")` gates DLC content.
- **Best API reference: `<game>\mods\vs-code-snippets.json`.** 611 CLASS (every data/asset class with
  properties, types, defaults), 154 ASSET (every vanilla asset ID per type), 84 ENUM. It has a trailing comma
  before the final `}`, so strict JSON parsers fail; strip it. It beats the wiki, which is mostly stubs.
  Refreshed by the game on updates (2026-10-08 for 1.12). LuaCATS defs for lua-language-server:
  https://github.com/Spinnernicholas/polymorph-foundation (point the LSP library at its `meta/` dir).
- **Hot reload:** `Ctrl+Shift+R` in game.
- **Logs.** The "START GAME ERROR: Mod 'X' could not be loaded" dialog maps to `modding.log` lines
  `Mod loading failed: 'X'`. The real cause is the ERROR lines just above. A mod skipped for a missing
  dependency appears only in `foundation.log` (see Dependencies below), never in `modding.log`.
- **Enabling a local (non-mod.io) mod.** It is not enabled automatically. `usersetting.config`
  `<NewGameModList>` holds enabled ModId GUIDs in load order (later = loads later). Edit only with the game
  closed, or enable it in the in-game mod list. On a fresh install the list is an empty `<NewGameModList/>`;
  prefer the in-game list over injecting GUIDs.
- **mod.io.** Distribution is https://foundation.mod.io, zip with `mod.json` at the zip root. The user prefers
  in-game subscriptions (auto-update); manual named folders were deleted once mod.io had the same mod. Two
  copies of one ModId conflict. The in-game browser shows "not installed" for anything not subscribed, even if
  the folder exists. mod.io pages are JS-rendered (WebFetch gets only the title): use the built-in browser,
  load `https://mod.io/g/foundation/m/<slug>`, read `document.body.innerText` ("Version:", "Last updated",
  "ID"). Same-origin `fetch('https://mod.io/v1/games/@foundation/mods/@<slug>/dependencies')` works only for the
  slug currently loaded (others 401).
- **Dependencies are enforced since game 1.12.0.13 (2026-10-09).** foundation.log:
  `GamCModManager::loadAllEnabledMods  Cannot load mod 'X' because dependency mod 'Y' is not installed`, and the
  mod is skipped entirely. Before that they were advisory. Dependencies must load ABOVE dependents. Known
  chains: Covered Bridge Set V4 (4800423, v4.0.4) needs Foundation EBF (936477), Common Resources (144827, slug
  `egg-v1`) AND Market Addition V3 (4904114, slug `market-addition-v3`, v3.0.3). Forest Folk and Butter need
  Common Resources. Preserves adds salt recipes when Common Resources is present. EBF provides
  `BUILDING_UNLOCKER_LIST_DEFAULT`, which vjraymon monuments append to.
- **Your own patch mods: leave `Dependencies` out of `mod.json`.** The game refuses to load the patch if any
  listed dependency is missing. Guard every target with `foundation.findAsset(id)` instead, so the patch loads
  whether or not the target mod is present, and put the patch LAST in the list.

## How mods are built

### Lua API surface

- A mod is `mod.json` (manifest) + `mod.lua` (entry) at the root. Other scripts load via
  `myMod:dofile("path.lua")`, which passes the mod object as `...`.
- Mod-object methods (verified from strings in `foundation.exe`): `registerAsset`, `overrideAsset`,
  `registerAssetId`, `registerAssetProcessor`, `registerClass`, `registerEnumValue`, `registerPrefabChild`,
  `registerPrefabComponent`, `registerBehaviorTree`, `registerBehaviorTreeNode`, `registerGuest`,
  `registerVillager`, `dofile`, `log`, `logWarning`, `logError`, `msgBox`.
- Globals: `foundation` (`createMod`, `createData`, `createAsset`, `createObject`, `findAsset`), `event`
  (`register`, `unregister`, `clear`), `polygon`, `color`, `quaternion`, `random`. LuaSocket is at
  `<game>\mods\libs\socket\core.dll`. 87 `ON_*` runtime events exist (e.g. `ON_COMPONENT_INITIALIZED`,
  `ON_NEW_DAY`, `ON_BUILDING_COMPLETED`).
- Data model: everything is a table with `DataType` + `Id`. `overrideAsset` patches a vanilla asset by `Id`;
  list fields take `Action = "APPEND"` or `"OVERRIDE"`. Overrides have no remove-one action, only APPEND or
  replace-whole-list. Cross-mod `overrideAsset` by Id works without the target being in your own
  `generated_ids.lua`. A NESTED partial override (e.g. only `Cost.BuildRightTaxes`) keeps the sibling fields
  (verified in game 2026-11-01).
- Buildings: `BUILDING` (`BuildingType` GENERAL / MONUMENT / DECORATION / HOUSING / MASTERPIECE /
  FORTIFICATION) composed of `BUILDING_PART`s; parts carry a `ConstructorData` (DEFAULT, SCALER, WALL, BRIDGE,
  GATE, SLOPE, BASEMENT, ASSEMBLAGE, RANDOM_PART, PART_SWITCHER). Production = `BUILDING_FUNCTION_WORKPLACE` +
  `JOB`. Text: `localization/<code>/text.json`, either keyed by category (`BUILDINGS`, `RESOURCES`, ...) or, in
  a mod, `{ "<any group>": { key: text } }` (groups are cosmetic).
- **`generated_ids.lua` is engine-written GUID mapping.** Don't hand-edit casually (see the texture trap below
  for the one time it was edited on purpose).

### Reading data from Lua: what is NOT exposed

- `foundation.findAsset(id)` returns an object good for nil checks and `:spawn()`. Its data fields are NOT
  readable (`asset.Id`, `.ImmigrationProbabilitySettingList`, `.Cost` all read nil). So a patch must use
  CONSTANT values, never "read the vanilla value and scale it".
- Undocumented reflected properties of `COMP_BUILDING_MANAGER` such as `BuildingDataInstanceList` read nil.
  Only the documented `level:find("COMP_BUILDING_MANAGER")` -> `unlockBuilding(asset)` / `lockBuilding(asset)`
  is reachable. The per-save build-menu flag therefore cannot be edited from a mod.
- In Foundation a `COMP_TREE` can be a building part (TK Deko decoration trees). Filter wild trees with
  `getComponent("COMP_BUILDING_PART") == nil`.
- A `{r,g,b,a}` table is the colour format (as in Fantasy Decorations `particles.lua`).

### Breaking changes seen in the field

All verified in the local schema at 1.11.0.20 unless noted:
- **1.11.0.12:** `COMP_RESOURCE_DEPOT.Capacity` -> `OutputCapacity`, new `InputCapacity`.
  `BUILDING_FUNCTION_RESOURCE_DEPOT.CanBeUsedForInputInventory` now defaults true; set false for vanilla-style
  extensions.
- **2026-02-20 "Build anywhere"** (in no changelog page): parts can no longer be built on water just by being
  in a multi-part building. Set `IsForceMonument = true` on the `BUILDING`, or restructure as a monument with
  sub-buildings.
- **1.11.0.17:** `GAME_CONDITION_RESOURCE_QUANTITY_NUMBER.IsInStockage` -> `IsInStorage`.
- **1.12:** workplace recipes moved to `WORKPLACE_RECIPE` assets. Vanilla `ASSIGNABLE_BUILDING_FUNCTION_LIST`,
  `BUILDING_FUNCTION_ASSIGNABLE` and `*_RECIPE_A..F` assets were removed (classes remain). Asset
  `BUILDING_PART_MONASTERY_STONE_CROSS` removed. `ExecuteOnceActionList` is new (runs only on buy);
  appended `UNLOCKABLE.ActionList` actions replay on every load. Changelog:
  https://www.polymorph.games/foundation/modding/changelog/1.12
- A property that is removed or renamed makes the whole mod fail to load, not just the line. Codex's 1.12
  cleanup renamed `InputInventoryCapacity` -> `InputInventoryCapacityMultiplier` in ~10 mods.
- Unresolved: community tutorials use `BuildingType = "MODS"`, but the shipped `BUILDING_TYPE` enum lacks it
  (a `BUILDING_TYPE_MODS` localization key exists; 1.12's build-menu config lists a MODS tab, and Codex's
  `BuildingType = "MODS"` edits on 2026-10-09 put tiles in it, but loading without error was the only check).
  The documented fallback is `registerEnumValue("BUILDING_TYPE", "MODS")`.

### Art pipeline (Blender -> FBX -> mod)

From RaisinMuffin's mod.io beginners guide:
- Parent the mesh to an **empty axes** object. The empty's NAME becomes the prefab path segment:
  `registerAssetId("models/cube.fbx/Prefab/<EmptyName>", "PREFAB_X")`.
- Texture: Image Texture node into **Base Color** of the Principled BSDF.
- FBX export: **X-axis forward**, **Apply Transform** checked, into `models/`, texture PNGs beside it.
- Everything is **case sensitive**; file names must match the Lua strings exactly.
- Engine-generated, never hand-authored: `<model>.fbx.meta` (XML GUID map for materials, meshes and prefab
  nodes, written on first load) and `generated_ids.lua`. Only the original author can generate
  `generated_ids.lua`, and it MUST ship in the upload. FBX sub-asset ids (materials, prefab nodes) come from
  the `.fbx.meta`, NOT from `generated_ids.lua`.
- Package: zip the CONTENTS of the mod folder; `mod.json` at the zip root.
- Official texture pack (watermarked vanilla textures for matching style; must NOT be repackaged into a mod):
  https://www.polymorph.games/foundation/modding/texture-pack (v6, 2026-01-05, adds Modest Church).
- Derived caches live in `Documents\Polymorph Games\Foundation\cache\fbx_{config,data,model}\<fbx GUID>`
  (named by the FBX's `generated_ids.lua` GUID). Safe to clear; the game rebuilds them.

## The 1.12 build menu (what gets listed, and what cannot be fixed)

Verified 2026-10-09/10 from `game.package` strings, `foundation.exe` accessor names, and decoding a quicksave.

- `DEFAULT_BUILD_MENU_CONFIG.BuildingTypeDataList` = LOGISTICS, RESOURCE_PRODUCTION, FOOD_PRODUCTION,
  GOODS_PRODUCTION, SERVICE, ADMINISTRATION, DECORATION, MASTERPIECE, BRIDGE, FORTIFICATION, MODS, GENERAL, plus
  an "All" tab. **No tab for MONUMENT, HOUSING, TRANSPORTATION or WALL.** Vanilla monuments are typed
  LOGISTICS (Tavern) or ADMINISTRATION (Manor, Castle).
- Each BUILDING has a per-save record `PlaCInstBuildingData` (`IsDisplayInBuildMenu`, `State`). The menu shows
  a building when display=true, State=UNLOCKED and its type has a tab. **Once persisted in a save the flag is
  never cleared**, so no asset change un-lists a building in an existing save.
- **Mod building records are always created with display=1** (vanilla LOCKED records get 0). For mods the rule
  is simply State=UNLOCKED, and the All tab shows every type including MONUMENT.
- **`IsHidden = true` on a BUILDING IS the build-menu filter.** The only vanilla IsHidden buildings are
  `BUILDING_HOUSE` and the 5 `BUILDING_QUARRY_*_DEPOSIT`; they are unlocked, display=1, and never appear.
  Wrong turn: an earlier audit said "IsHidden is not a listing filter" from misaligned GUIDs (it also claimed
  all 27 monuments were IsHidden). Decode `game.package` yourself before trusting a vanilla table.
- **Blank tiles** = sub-buildings with empty or invisible part lists exposed as top-level tiles. When
  `AssetMiniatureBuildingPart` is nil the first part of `AssetBuildingPartList` is used as the preview.
  Vanilla sub-buildings attach only through a `PROGRESS_UNLOCK_BUILDING_PART { OwnerBuilding, SubBuildingList }`
  unlock action, which never sets the display flag. Appending to a monument's `SubAssetBuildingList` cascades
  an unlock WITH the display flag. Living Quarters (984784) is the one installed mod that appends there; its
  12 sub-buildings are the blank tiles (6 per Manor + Castle x 3 levels). Other blank sets: Water Mill, Stone
  Gate / Windows Decoration UI subs, Harbour, Pastry, Electuaries, Smokehouse, Preserves' `PRESERVING_HOUSE`
  ("No parts to build": a Tavern sub-building with empty `AssetBuildingPartList`; build it via Tavern -> Add
  sub-building).
- EBF's `COMP_BUILDING_UNLOCKER` calls `unlockBuilding` for `BUILDING_UNLOCKER_LIST_DEFAULT` in `onEnabled` on
  EVERY load (that is where the SubAssetBuildingList cascade comes from).
- Recipes compendium: one row per `WORKPLACE_RECIPE`, grouped under text key `BUILDING_TYPE_<type>`.
  MONUMENT has no vanilla key, so it shows "#BUILDING_TYPE_MONUMENT" until a mod supplies it. Mods that use
  literal names as keys ("Path Maker") show as "#Path Maker" until some mod supplies an identity key.

### What to do about Living Quarters, and what failed

- **Do NOT touch Living Quarters / Monument Storage unlock paths. Accept the blank tiles** (or disable the mod).
  UI Fixes v1.4.0 converted LQ to the vanilla pattern (emptied 4 monuments' `SubAssetBuildingList`, set
  `IsManuallyUnlocked` + `BuildingType = "MONUMENT"`, appended `SubBuildingList` unlock actions). In a new game
  buying the Manor produced a panel of three house icons and an empty parts list. REVERTED 2026-10-10.
  Converting another author's sub-buildings from outside is not safe.
- Failed, don't repeat: `IsManuallyUnlocked = true` + unlock hook (v1.1.0: no effect on the existing save and
  duplicated LQ entries); `BuildingType = "MONUMENT"` alone (v1.3.0: the 6 tiles stayed in an existing save);
  `Hide Sub-building Tiles` v1.0 (a mod flipping `IsDisplayInBuildMenu` through `BuildingDataInstanceList`,
  which reads nil; deleted).
- **Working direction, one open risk:** `Hide Sub-building Tiles` v2.0.0 (ModId
  `d2051452-5c6a-40b5-9dec-5dbec45a22bb`) does plain `overrideAsset{ Id, IsHidden = true }` on an explicit list
  of 71 sub-building ids, guarded by `findAsset`, logging "N sub-buildings hidden". Must sit at the BOTTOM of
  the mod list (moved there 2026-11-01; v1.0.1 added `PRESERVING_HOUSE`). Whether IsHidden also hides them from
  the monument "Add a sub-building" panel was not recorded in the memory (untested in game as of 2026-11-07).

## Patching other people's mods

- **Three ways to patch.** (1) A separate local patch mod using `overrideAsset` (survives mod.io updates; load
  it last; guard with `findAsset`). (2) Editing the Lua inside the mod.io folder (fast, but a mod.io update
  silently overwrites it; re-check after every update). (3) Adding files to a mod.io folder (dangerous, see
  the texture trap). Prefer (1).
- **Always back up first** (this machine used `Documents\Polymorph Games\Foundation\repair-backups\<topic>-<date>\`).
  Codex's 2026-10-09 edits to ~50 files inside mod.io folders had no backups.
- **Known 1.12 hand-fixes inside mod.io folders (each fails the whole mod otherwise):**
  Cross-Monument Parts (5017121) `bin/17_unlock_monastery.lua`: comment out the 2 remaining
  `BUILDING_PART_MONASTERY_STONE_CROSS` entries. Preserves (5635956) `generated_ids.lua`: append
  `PRESERVES_RECIPE_BERRIES_PRESERVE_SALT` and `PRESERVES_RECIPE_VEGETABLES_PRESERVE_SALT` (author forgot them;
  the game refuses ids not in the file). Monument Storage (6158818) `scripts/storagedoor.lua`:
  `DataType = "BUILDING_PROCESS"` -> `"BUILDING_PROGRESS"` (typo). Re-applied 2026-10-10 at Cross-Monument 3.0.0,
  Preserves 1.1.0, Monument Storage 1.0.1. A START GAME ERROR naming Preserves + Cross-Monument Parts means a
  mod.io re-download wiped the fixes. Check mod.io for author updates before re-applying.
- **Texture trap (flat/untextured buildings on 1.12; 27 mods broken by the first fix).** Mod FBX files
  reference vanilla textures by file name (`Tex_Castle_Modest_Wall_Stone_01A_Diff.png`,
  `Tex_Gen_Wall_Plaster_01A_Diff.png`, `Tex_GEN_Roof_Tiles_01A_Diff.png`...). 1.12 still holds those PNGs in
  `game.package` but no vanilla material uses them, so no texture asset exists and the importer finds nothing:
  foundation.log "Can't generate preview material for murChateau because the material should have an albedo",
  walls render flat. Extracting the PNGs from `game.package` (raw PNG at index offset + 1506655; index entry =
  name NUL u64 offset u64 size) and copying them beside each FBX (215 files, 50 textures) is the fix, but
  **a file added to a mod.io mod folder without an entry in its `generated_ids.lua` makes that whole mod fail**
  ("Cannot find ID for scripting ID 'models/X.png'; this ID should be generated by the mod's creator"). 27 mods
  failed at once. The second script appended `{ "models/.../X.png", "", "<uuid4>" }, -- added by local texture
  fix` to each IdMap. Engine texture lookup (exe strings) only checks mod assets and game assets, never
  arbitrary disk paths. A mod.io update overwrites both PNGs and ids: rerun both scripts, then clear
  `cache\fbx_*`. (untested in game as of 2026-11-07)
- **White tool heads (Homegrown 5813140, Fantasy Decorations 38664), 2026-11-05.** Homegrown `models/shed.fbx`
  material `Metal` takes DiffuseColor from `steel.jpg`; Fantasy Decorations pitchfork / fire-axe use
  `Material.Tools` -> `NPC_Tools_01.jpg`, which 1.12 no longer ships (tools use Tex_CHR_Accessories atlases).
  Ruled out: corrupt vanilla-texture copies, vanilla TOOL overrides, NPC_Tools shadowing, progressive JPEG.
  Unproven suspect: Stabled Guests (5719296) also ships `models/steel.jpg` (name clash).
  Attempts: (a) Lua binding of the material to `steel.jpg` via `registerAssetId` + `overrideAsset AlbedoTexture`
  plus a new `NPC_Tools_01.jpg` with a generated_ids entry -> **native crash** (CrashRpt access violation in
  `foundation.exe` loading a quicksave; last log line `ComCEvent<GenCAtlas *,unsigned int>::triggerWithoutProfile
  m_iterationData wrong pointer`). Both changes were applied together, so the culprit is unknown; REVERTED.
  (b) `AlbedoColor = {0.42,0.44,0.47,1}` on the texture-less material: loads, **no effect**, removed.
  (c) Retry with a single added `NPC_Tools_01.jpg` (progressive, 1024) + generated_ids entry, cache not
  cleared: result not recorded (untested in game as of 2026-11-07). Rule that came out of it: after a native
  crash, re-apply ONE change per launch; file additions are the prime suspect.
- **Capacity math (vjraymon mods share a duplicated `common.lua`).** Villagers = `BUILDING_PART.Capacity` x
  `BUILDING_FUNCTION_HOUSE.OccupationCapacityMultiplier`. `registerFunctionHouse(prefix, lvl)` registers
  `<prefix>_HOUSING_LVL<n>_SETUP` and `_FUNCTION` with multiplier `0.80 - 0.20*lvl` = 0.60 / 0.40 / 0.20, so
  capacity DROPS as a house upgrades. Asterix registers tier 1 only
  (`ASTERIX_VILLAGE_HOUSING_LVL1_FUNCTION`; parts `ASTERIX_VILLAGE_<FBX upper>_PART` for asterix, abraracourcix,
  assurancetourix, cetautomatix, ordralphabetix, panoramix, gauloise1, gauloise2). House Additions registers
  tiers 1-3 (`HOME_VJR_V5_HOUSING_LVL{1,2,3}_FUNCTION`; parts `HOME_VJR_V5_<HOMEn>_PART` for HOME2-7 and HOME11;
  `NEW_GATE_PART` is a gate, left alone). Capacity is read at building init: already-placed houses keep old
  values. Vanilla `BUILDING_FUNCTION_HOUSING` has `IsCapacityOverriden = true` (density-based; core part
  Capacity 0) and multiplier 1.0; whether a multiplier applies on top of density is unverified.
- **Costs.** Part "Upfront Cost" in the tooltip is `BUILDING_PART.Cost.BuildRightTaxes`. The default gold charge
  on mod parts is vanilla `DEFAULT_BALANCING.PartModificationUpfrontCost` = 1 x resource GUID
  `c89df32a-a1c8-4ec4-9a0d-9813ff2598b7` (inferred to be GOLD). To free them: override `Cost.BuildRightTaxes`
  to GOLD 0 on an explicit id list (1,385 ids generated by running the mods in a Lua stub env; verified in game
  2026-11-01 on Wall Banner). vjraymon mods set cost 0 (materials too) if the "NoSandbox" mod
  (ModId `8f186d4a-7b5d-4b8a-b959-43bd254ca95b`) is enabled.
- **Covered Bridge Set V4 "inaccessible" buildings** (diagnosed 2026-08-25 from mod source). Bridge parts are
  `NAVIGABLE = false`. Each house prefab's `PATH_A_0` / `PATH_B_0` nodes carry `COVERED_BRIDGE_V4_PATH_COMP`
  (`scripts1.10/compCoveredBridge.lua`), which on enable finds the end-ramp `_START_/_END_COMP_GUARDING_LOCATION`,
  raycasts ~30 degrees down for TERRAIN and moves the door node to the bank. It fails if the guarding location
  is not found or no terrain is hit (`logWarning "coveredBridge: Bridge extremity NOT on terrain"`). It runs
  ONCE (persisted `initDone`, in `onEnabled`, at first placement). **Rule: ground both end ramps before placing
  houses.** A house placed early stays broken; demolish and re-place it. The mod sets neither `IsForceMonument`
  nor `SubAssetBuildingList`, so the Build-anywhere change may bite it.
- **Mushrooms (6468918, Limewood), 2026-11-05.** Hut idle because the generator puts 100 patches on random trees
  across the whole map (nearest ~128 m; day length 60 s). Wrong turn: a v1 patch put patches on the trees
  nearest the hut, which were TK Deko decoration trees (building parts), never harvested. Fix v2 in
  `scripts/generation.lua`: `IsWildTree()` filter; ON_NEW_DAY `supplyHuts()` removes patches on decoration
  trees and keeps 18 mushrooms on open ground 7-22 m from each hut (spots rejected when a downward `rayCast`
  hits BUILDING_PART / BUILDING_PART_NON_INTERACTIVE / WALL_PART / PLATFORM / BRIDGE, or water; 5 rays). Success
  signals in `modding.log`: "Removed 8 mushroom patches (...) from decoration trees." and "Mushroom huts: placed
  N mushrooms near 1 hut(s)". VERIFIED in game 2026-11-05: 16/week; output is hauled to the market and eaten,
  so the hut showing only 2-4 is normal. `RESOURCE_CONTAINER_CONFIG_MUSHROOMS.ResourceValue` 1 -> 4 was added on
  request (untested in game as of 2026-11-07). The mod's weekly `setup()` orphans patches (harmless).
- **Save inspection.** Quicksaves can be decoded with a regex-based parser (scratchpad `mush\savelib.py`;
  `game.package` asset format: names table after `object version `, records `[u32 nameIdx][u32 x3][u32 type]`).
  Useful for "did the workers ever touch these" questions.
- **Cosmetic nuisance:** Asterix house name signs are baked `models/Enseigne*.png` textures; removing them means
  replacing the PNGs with transparent ones in the mod.io folder (lost on update). Not done.

## Clean reinstall and recovery

- Wiped 2026-10-10 at the user's request (saves included, with explicit confirmation): `Documents\Polymorph
  Games\` (saves, mods, logs, `usersetting.config`, modlist.xml, cache, crash reports),
  `Steam\userdata\<id>\690830`, `steamapps\shadercache\690830`, Temp leftovers, registry
  `HKCU\Software\Polymorph Games`. The game folder is removed through Steam (`steam://uninstall/690830`).
- **Survives the wipe: mod.io subscriptions** (46 mods). First launch re-downloads them; unsubscribe on mod.io
  first for a blank slate. Local patch mods are gone (sources live only in session history).
- **Checklist after a reinstall:** (1) enable dependencies per the chains above; (2) enable local mods in-game;
  (3) re-apply the three 1.12 hand-fixes; (4) re-run the texture fix if buildings are flat (script pair above);
  (5) fix a bad display with `usersetting.config` `<DisplayMonitor>` / `<Resolution>` (the game once saved
  DISPLAY2 at 682x2560; DISPLAY1 is the 3840x2160 main monitor).
- **Working style demanded by this user:** one verified change per launch; say plainly what is unverified; no
  speculative patches. Two sessions ended with the user furious after batches of unverified edits (27 mods
  failing at once; "YOU ARE WASTING MY TIME" after the Hide-tiles attempt).

## Traps

- Deleting a playthrough in-game ("Warning: Playthrough Deletion") and "Remove Mod" are user actions seen in
  the log; do not read them as bugs.
- A mod.io update overwrites every in-folder edit (Lua, PNGs, generated_ids). List your in-folder edits.
- `generated_ids.lua`: a missing entry for a registered id, or an extra file with no entry, fails the whole mod.
- Camera zoom is NOT moddable (checked 2026-08-25, game 1.11.0.20): the limits are on `PlaCDataCameraConfig`
  (`MinimumDistance`, `MaximumDistance`, `WheelZoomFactor`, ...), absent from all 611 exposed classes. The
  camera is reachable only as a GAME_OBJECT (`self:getLevel():find("Camera")`) for transform ops. 146 mod.io
  mods searched for "zoom"/"camera": zero. Community workaround: centre on high ground. Do not re-investigate
  without a game update.

## ARCHIVE: state as of 2026-11-07

Taken from the last memory entries (2026-11-01 to 2026-11-05); not re-checked on disk.

- Game 1.12.0.14 (fresh install of 2026-10-10), ~46 mod.io subscriptions.
- Local mods in `Documents\Polymorph Games\Foundation\mods\`:
  - `Housing Capacity` (ModId `97446246-5d35-428f-ae74-119c4e2d7ddc`): vanilla houses x1.5 multiplier, Asterix 4
    per house, House Additions 6 / 9 / 12 by tier (multipliers 1.0 / 1.5 / 2.0). Loads last; no
    `Dependencies`. Whether the multiplier applies on top of density-computed vanilla capacity: untested in game
    as of 2026-11-07.
  - `UI Fixes` v1.5.0 (ModId `97632729-fc5d-4554-9dbb-77dfccba6237`): cosmetic only (preview parts for Asterix,
    Forest Folk, Platforms, TK Deko, DWD, Wall addition x4, Cliffside blank stairs; text keys
    BUILDING_TYPE_MONUMENT / MASTERPIECE and identity keys).
  - `Hide Sub-building Tiles` v1.0.1 / v2 line (ModId `d2051452-...`), at the bottom of `<NewGameModList>`.
  - `Population Boost` (ModId `675ead22-e92a-458b-9f4f-d0bb94fc8ce5`), rebuilt 2026-11-01 with constants: 20
    starting villagers; part upfront cost GOLD 0 on 1,385 ids (verified for Wall Banner); starter resource
    buildings; progress-tier rewrite (`PROGRESS_TIER_LABOUR_T4/T5`, City Market Hall + Belfry moved to
    `PROGRESS_TIER_COMMON_T2`, influence cost 0); free MODS building `POPULATION_BOOST_TREASURE_CART` paying 3000
    GOLD once (`InitialGoldCapacity` 4000). All of this except the cost override: untested in game as of
    2026-11-01.
- Hand-fixes in mod.io folders (re-check after updates): Cross-Monument Parts 3.0.0, Preserves 1.1.0, Monument
  Storage 1.0.1, texture PNGs + generated_ids entries (27 mods), mushroom patch in 6468918.
- Reverted 2026-11-05: Homegrown steel.jpg binding and Fantasy Decorations tool-texture changes (crash). Retry
  (c) outcome unrecorded.
- Backups: `Documents\Polymorph Games\Foundation\repair-backups\` (mushroom-*, homegrown-steel-20261105,
  fantasy-deco-tools-*). Codex staging: `Documents\Codex\2026-11-01\foundation-tuning\`.
