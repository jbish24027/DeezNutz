---
name: spell-hotbar-icon-csv-precedence
description: "Spell Hotbar 0.1.2 installed 2026-08-17; its I4 config hijacked the magic-menu spell icons until hidden 2026-08-23; icon reskins are CSV+PNG in SKSE\\Plugins\\SpellHotbar\\images and the LAST loaded CSV wins (alphabetical), so the Vel'dun frames beat Option 7 White; DAR shout anims 110100-111500"
metadata: 
  node_type: memory
  type: project
  originSessionId: d28e33fc-d149-4807-b06a-e5dc283cde4d
  modified: 2026-08-17T20:47:21.416Z
---

Spell Hotbar (Nexus 110763, v0.1.2 = current main; Spell Hotbar 2 is a separate mod) installed 2026-08-17 in the Wheeler block above "Wheeler Icon Embellishment", plugin `SpellHotbar.esp` (light) after `Wheeler - UI.esp`. Also installed: "Spell Hotbar - Option 7 - White (Reskins and Presets)" (Nexus 115356) above it, and the Vel'dun Spell Hotbar patch (2 files inside "Vel'dun UI Overhauls - Patches").

**Mechanism (read from the DLL source, render_manager.cpp):** every `*.csv` in `SKSE\Plugins\SpellHotbar\images` is loaded via directory_iterator (no sort - NTFS/USVFS give alphabetical), and `add_default_icon` REPLACES an existing key. Both the Vel'dun patch (`default_icons_veldun`) and Option 7 (`default_icons_nordic`) redefine only `BAR_EMPTY` + `BAR_OVERLAY`, so "veldun" (later alphabetically) wins and Option 7's white frames stay hidden; Option 7's font override (`9_$ConsoleFont_Futura Condensed.ttf`, hardcoded path in the DLL) would still apply. Reported; the user chose "full Vel'dun" the same day, so Option 7 White is DISABLED in all 4 profiles (folder kept). If they ever want White: re-enable it AND move the two veldun icon files aside - do NOT disable "Vel'dun UI Overhauls - Patches" (16 other patches).

Other facts: its DAR folders 110100-111500 collided with nothing; requirements (JContainers, PapyrusUtil, po3 PE+Tweaks, I4, OAR, SkyUI) all present; default keybinds are the number keys (favorites hotkeys) - user sets them in the MCM.

**Why:** two mods silently fighting over the same two icons looks like "the reskin doesn't work". **How to apply:** when a Spell Hotbar icon change "does nothing", list the images folder alphabetically - the last CSV defining the key is what shows.

## Magic-menu icon takeover (fixed 2026-08-23)

Spell Hotbar also ships an **I4 (Inventory Injector) config** — `SKSE\Plugins\InventoryInjector\SpellHotbar.json`,
264 formId rules, every one assigning `SpellHotbar/spell_icons.swf`. That is what put its painterly art on
**spells, powers and shouts in the magic and favorites menus**. I4 loads its jsons alphabetically and the last
matching rule wins; `SpellHotbar.json` sorts 132nd of 153 enabled configs, so it beat almost everything —
19 shouts from *I4 Shout Icons Overhaul*, 7 from *Rotols More Icons*, and the generic school rules in base I4
for the rest.

**Fix applied:** renamed the file to `SpellHotbar.json.mohidden` (MO2's own hide idiom, already used 4x in this
instance). No mod folder created, no modlist edits, undo = right-click -> Unhide in MO2.

**The hotbar itself is unaffected** — proven, not assumed: the DLL renders from `images\*.png` + CSV
(`icons_vanilla.csv` has exactly 264 lines, matching the 264 json rules), and never reads Interface\ or the swf.
The leftover `Interface\SpellHotbar\spell_icons.swf` is inert with the json hidden.

**Why:** "the mod's icons are winning in the magic menu" reads like a load-order problem but Spell Hotbar's menu
route is a completely separate file from its hotbar route. **How to apply:** any mod whose icons appear in SkyUI
menus is doing it through an I4 json — check `SKSE\Plugins\InventoryInjector\`, and remember I4 resolves by
FILENAME alphabetical order, not MO2 priority. Related: [[veldun-ui-fomod-choices-and-dbvo-carryover]].

## Numpad keybinds (set 2026-08-28)

Keybinds live in **14 GlobalVariables** in `SpellHotbar.esp`, held in FormList `SpellHotbar_Keybinds`
(00080D). Index 0-11 = hotbar slots 1-12 (`SpellHotbar_Keybind0`..`11`, FormIDs 000801-00080C),
index 12/13 = Next/Prev Bar (00080E/00080F). **The mod ships every one at -1 (unbound)** - nothing
else in the order overrides them. `SpellHotbarInitQuestScript.OnInit()` calls `_registerKey(i)` for
`i < 12` ONLY, so preset globals for Next/Prev Bar would never RegisterForKey on a fresh game.

Applied via the **preset** route instead of a plugin: `Authoria - Spell Hotbar Veldun Fit` (the
3840x2160 sizing preset) now also carries the binds, so ONE MCM load does both. Loading a preset
calls `rebindSpellKey` + `rebindNextBarKey`/`rebindPreviousBarKey`, which register properly. Costs
no plugin slot - relevant given [[authoria-full-plugin-cap]].

Map: slots 1-10 = Numpad 1-9 and 0 (79 80 81 75 76 77 71 72 73 82), slot 11 = Numpad `*` (55),
slot 12 = Numpad Enter (156), Next Bar = Numpad `+` (78), Prev Bar = Numpad `-` (74).
**Numpad `.` (83) deliberately left free** - it is Campfire `hotkey_harvest_wood` in
`Authoria - MCM and INI Settings\SKSE\Plugins\CampfireData\Profile1.json`. Numpad `/` (181) left
free for OStim freecam. Next/Prev Bar are gated on `UI.IsMenuOpen("MagicMenu")`, so sharing + / -
with OStim's scene keys is harmless. NumLock state is irrelevant (DirectInput scan codes).

**Why:** loading ANY preset rewrites all 14 binds AND the sizing AND every per-bar flag from the file
- keeping one preset that carries everything stops the two from clobbering each other.
**How to apply:** any Spell Hotbar setting change belongs IN that preset json, not just in the MCM,
or the next preset load wipes it. Scan-code truth is
`OStim Standalone\Interface\scanCodes\scancode.json`.
