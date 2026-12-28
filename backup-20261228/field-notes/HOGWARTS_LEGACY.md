# Hogwarts Legacy — Mod Manager, Wipes and Troubleshooting

**Class:** REFERENCE field note, with a short ARCHIVE section at the end. Hogwarts Legacy (Steam app 990080,
Unreal Engine 4) is not a Bethesda game: houseCARL tools do not apply, and mods are `.pak` files managed by an
in-game CurseForge-backed menu. Found on one machine between 2026-05-28 and 2026-07-25. Coverage date:
2026-11-07. The source memory is mostly state, so this note is short.

## Where things live

- **Mod content:** `...\Hogwarts Legacy\Phoenix\Mods\<mod>\Content\Paks\WindowsNoEditor\*.pak`, one folder per mod.
- **The menu's "installed" list is NOT the folders.** It reads
  `%LOCALAPPDATA%\Hogwarts Legacy\Mods\UserData\<id>\library.json` (`<id>` was `87986`, HL's CurseForge game
  id), one key `installedMods` holding CurseForge records. Deleting the mod folders left the menu showing all 81
  mods (2026-05-28). Fix: with the game FULLY closed, back up to `library.json.bak`, then write
  `{"installedMods":[]}` (UTF-8, match the original BOM). A running game rewrites the file on exit and undoes it.
  Server re-sync repopulating the list is theoretical only, never observed.
- **Not the inventory:** `Saved\SaveGames\ModOperations.sav` (a pending-operation save; clearing it did nothing,
  2026-05-28) and `ModTutorial.sav` (tutorial flag).
- **Saves:** `Saved\SaveGames\<numeric account id>\`. Never touch. Loose `.sav` files in `SaveGames\`
  (`CheatPlus.sav`, `WolfCompanion.sav`) are per-mod settings.
- **Hotkeys** are baked into paks; read them from the mod's CurseForge page (`library.json` has each mod's
  `details.links.websiteUrl`).
- **ReShade** is separate from the mod menu: `Phoenix\Binaries\Win64\` gets `dxgi.dll`, `reshade-shaders\`,
  `ReShade*.ini/.log`. Photo-mode screenshots also land in that folder.

## Load order (HL does have one)

- The in-game Mods menu has a reorderable list; standard Unreal rule: the mod LAST in the list wins a
  same-asset conflict. Authors force it by prefixing pak names (`Z_...`, `z01_...`).
- Stored in `Saved\Config\WindowsNoEditor\GameUserSettings.ini` under `[CurrentModSettings]` as
  `+ModLoadOrder=(ModId=<id>,Order=<n>)` (higher Order = later = wins). `library.json` has no order field.
- Real conflict group seen: female-MC uniform / body mods all replace the legs or skirt. Put the look you want
  LAST (Stylish Slytherin's page documents "move it last to fix disappearing legs"). Patches load after their
  base (Talent UI Fix after Spells & Talents). Fix specific conflicts; do not hand-sort everything.

## Troubleshooting rules

- **Never bulk-disable mods to troubleshoot** (user refused, 2026-05-29, and was right). HL bakes mod data into
  the save: acquired pets, learned talents and spells, the modded head, placed items. Toggle only individual mods
  the user approves, prefer pure-UI mods over content mods, and use the in-game Mods menu (reliable
  deploy/undeploy), not file edits. This CurseForge manager is finicky.
- **Vanilla soft-lock "Welcome to Hogsmeade":** after the troll fight Gladrags forces a "try on your new gear"
  popup that can open hidden behind the screen while still capturing input. It happens on console without mods.
  Before blaming mods (Increased Gear Capacity and Character Editor were wrongly suspected 2026-05-29): tap
  Escape or Alt+Tab to surface it, switch Borderless to Windowed, or equip the cloak from the Gear menu.
- **DX12 display modes:** under DX12 the menu offers only Windowed and Windowed Fullscreen (no exclusive
  fullscreen; that appears only in DX11, which would lose ray tracing and frame generation).
  `FullscreenMode` in `GameUserSettings.ini`: 0 exclusive, 1 borderless, 2 windowed. Forcing 0 under DX12
  usually reverts to borderless; Windowed (2) is the reliable workaround.
- **ReShade AutoHDR crashes:** repeated `D3D12 CommandList->Close() E_INVALIDARG` crashes (2026-05-29) came from
  the ReShade AutoHDR add-on (native in-game HDR was off), not hardware or the preset.

## Complete wipe checklist (2026-07-25)

Steam's uninstall leaves files it does not own (15 GB left). All five spots, the first two are not enough:
1. `Phoenix\Mods` (was 12.4 GB, 59 mods).
2. `Phoenix\Binaries\Win64` (ReShade, plus photo-mode screenshots: ask first, they are personal).
3. `%LOCALAPPDATA%\Hogwarts Legacy` (saves, `Saved\Crashes` which grew to 640 MB, config, `library.json`, WB Games
   cache).
4. `C:\ProgramData\Hogwarts Legacy` (`.ushaderprecache`, 1.28 GB, easy to miss).
5. `Steam\userdata\<steamid>\990080` (Steam Cloud sync state).
Also check `Videos\Overwolf\Outplayed\Hogwarts Legacy` (personal recordings: ask).

- **Steam Cloud restores deleted saves.** `steam_autocloud.vdf` sits in `SaveGames\<accountid>\`, and Steam
  re-downloads saves on first launch. A save wipe sticks only if the USER turns off "Keep game saves in the Steam
  Cloud" (game Properties -> General) and optionally purges at store.steampowered.com/account/remotestorage.
  Claude cannot do this in Steam's UI.
- **Verified synced set** (UFS path strings extracted from `Steam\appcache\appinfo.vdf` by reading it as bytes,
  ASCII-decoding, regex for printable runs): `Hogwarts Legacy/Saved/Config/WindowsNoEditor` and
  `Hogwarts Legacy/Saved/SaveGames/{Steam3AccountID}`. So the cloud restores saves and `GameUserSettings.ini`
  (including stale `ModLoadOrder` lines) but NEVER the paks or `library.json`. This appinfo.vdf trick answers
  "does Steam Cloud back up X?" for any Steam game.
- Verify install state before assuming any path exists; this user reinstalls and wipes regularly. HL is on
  `C:\Program Files (x86)\Steam\...`, a different drive from the user's Fallout 4 library on `D:\SteamLibrary`.

## ARCHIVE: state as of 2026-11-07

Last recorded 2026-07-25 (not re-checked): fully wiped and uninstalled, no `appmanifest_990080.acf`, all five
locations above removed. Before that: 81 mods listed (72 folders removed 2026-05-28, ~12.6 GB), ReShade v6.7.3
with AutoHDR add-on and the Visio Naturalis SDR preset reinstalled 2026-05-29 (overlay key `=`, VK 187), game
at 4K DX12, HDR 2000 nits, DLAA, Nvidia Frame Generation, full ray tracing.
