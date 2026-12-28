# Authoria June 2026 Field Notes

**Class:** ARCHIVE field note. Captures observed lessons from the Authoria Bard Workshop profile work.

> **Partly stale.** `C:\1. AUTHORIA - playthrough` and the Bard Workshop profile no longer exist, and
> the profile list has changed. For the current instance see
> [AUTHORIA_2026_08_STATE.md](AUTHORIA_2026_08_STATE.md); for the standing rules see
> [AUTHORIA_WORKING_AGREEMENTS.md](AUTHORIA_WORKING_AGREEMENTS.md). The Requiem patch lessons and the
> Vergi specifics below are still accurate.

## Core Rules

- Work in `C:\1. AUTHORIA - playthrough\profiles\Authoria - Requiem Reforged - Bard Workshop`; leave the main profile alone.
- Never offer "just disable" as the solution.
- Nothing should ever be placed below Flat Maps in this list.
- New armor mods belong with the existing modded armor/weapon section, not at the end.
- Plugins need the right `plugingroups.txt` assignment, not only rough load-order placement.
- For DBVO patch checks, scan the active Authoria UI mods and their optionals.
- Do not make real Skyrim's Got Talent core a requirement; preserve Authoria's no-core SGT shim design.

## Durable Technical Lessons

- Back up `modlist.txt`, `plugins.txt`, `loadorder.txt`, and `plugingroups.txt` before edits.
- Verify the selected MO2 profile in `ModOrganizer.ini`.
- Check new plugin entries appear exactly once in both `plugins.txt` and `loadorder.txt`.
- Parse BodySlide group XML and verify intended members exactly once.
- Validate generated ESPs with xEdit/SSEDump and grep for unresolved form links.
- For SSEDump temp mirrors, pass absolute plugin paths inside the mirror; bare filenames can fall back to Steam Data.
- If houseCARL MCP calls return generic invocation errors, say so and use only validated fallback writes.
- Mutagen `FormKey.Factory` uses `XXXXXX:Plugin.esp`.
- `new GroupMask(true)` worked where `GroupMask.All` was unavailable.
- Trust live dumps for master context. `Survival_ArmorWarm` resolved through `Update.esm` in the Vergi source context.

## Requiem Patch Lessons

- Derive from live Requiem comparables, not vanilla stats or memory.
- Weapons: set material/type/vendor keywords; do not hand-stamp damage-type keywords.
- Armor: set armor type, material/set, part, vendor keywords; do not hand-stamp Reqtificator output keywords.
- Ammo: stamp ammo weight, AP tier, material, vendor arrow, and RFTI no-damage-rescale directly.
- Bows need Requiem bow class, RFTI exclusions, and `NPCs Use Ammo`.
- Staves need Magic Redone staff school/tier keywords.
- Extra-slot backpacks/accessories should usually be AR 0 clothing frames, not armor taxonomy.
- Verify custom projectiles before overriding them; Vergi's arrow projectile already matched Requiem arrow physics.
- Leave COBJ recipe work as a separate pass unless condition/item cloning shapes are verified.

## Wings in the Wild (installed 2026-07-06)

- `Wings in the Wild - Critter Spawn Expansion` (Nexus SSE 182739): Vanilla Critters version + NoCC FLM ini (this list has NO Creation Club content in Stock Game\Data — check there before any CC-dependent FOMOD choice).
- Static patches skipped; `WingsInTheWild-patcher` (github.com/deusexmachiatto/WingsInTheWild-patcher) added to the Synthesis "Authoria - Output - Synthesis Worldspace" group instead.
- `Wings in the Wild.esp` loads directly BEFORE `Nature of the Wild Lands.esp`; plugin group `Visuals - Seasons and Landscape`; wired identically in all three profiles.
- Synthesis lives at `C:\1. AUTHORIA\tools\Synthesis`; its settings folder is a git repo — `git log -p PipelineSettings.json` reconstructs the full patcher history (used to prove a "missing" patcher was never there).

## Vergi Armoury Specifics

- Source mod: `DD - Vergi Armoury by Vergi`.
- Source plugin: `DD - Weapon Vergi Armoury.esp`.
- Patch mod: `houseCARL - Authoria - Requiem Vergi Armoury Patch`.
- Patch plugin: `Authoria - Requiem Vergi Armoury Patch.esp`.
- Source plugin group: `Gameplay - Armors and Weapons`.
- Patch plugin group: `Authoria - Reqtificated`.
- BodySlide group member: `DD - Einar Backpack`.
