# DeezNutz — Authoria custom work

Authoria - Requiem Reforged Skyrim Modlist.

Our own stuff for the Authoria Skyrim setup, with history. Private.

## What's where

| Folder | What it holds | Source |
|---|---|---|
| `notes/installs-and-updates` | Install plans, "mods added" ledgers, update notes, batch plans | **Moved** from `C:\1. AUTHORIA` root |
| `notes/visuals-and-performance` | Picta / CS / Bottled / PBR / grass / lighting / water / FPS notes | Moved |
| `notes/characters-and-voice` | Eleonora DBVO, Lydia, Serana, Kaidan, SMP hair, UBE skin/dirt notes | Moved |
| `notes/gameplay-and-mods` | Everything else: Requiem, MCM, stances, quivers, homes, misc plans | Moved |
| `tools/` | Helper scripts and project folders | **Copy** of `C:\1. AUTHORIA\_tools` |
| `mods/` | Hand-authored mod folders (`Authoria - …`, `houseCARL - Authoria - …`) | **Copy** of `C:\1. AUTHORIA\mods` — MO2 is untouched |

`notes/MOVED-FROM-MO2-ROOT-20261022.csv` lists every note that was moved and where it went.

## What is deliberately left out

- **Generated output** (DynDOLOD, xLODGen, TexGen, PG, Pandora, Synthesis, xEdit, BodySlide, UBE Converter output, RFTI) — the tools rebuild it.
- **Grass caches, NPC / 3DNPC merges, BodySlide projects, Vanilla Bodyslides, SMP Hair Grafts** — bulk, regenerable.
- **Third-party binaries**: dlss-unlocked / OptiScaler, main menu videos, the built Reqtificator `app` and its backups (its `Source` is kept).
- Any single file over 50 MB, `bin/`, `obj/`, `build/`, `__pycache__`, `.pdb`, `.mohidden`, `.bak*`.

## Updating

`tools/` and `mods/` are snapshots. To refresh them, ask Claude to "sync the repo" — it re-copies from the MO2 instance with the same rules, then commits and pushes.

Files are stored byte-for-byte (`.gitattributes: * -text`), so CRLF line endings in game files are never changed.

## backup-20261228

Small files saved off the PC on 28 December 2026, before the full wipe and clean install.
The full backup (about 154 GB) is local at `D:\ARR R11 backups`; this folder holds the parts small enough for GitHub.

| Folder | What it holds |
|---|---|
| `README - START HERE.md` | The index of the full local backup |
| `lists/` | Re-download list with Nexus links, full mod list, edited-files list, every mod's `meta.ini` |
| `profiles/` | Mod order, plugin order and INI files for all 11 profiles (no saves) |
| `mo2-root/` | `ModOrganizer.ini` (Nexus key removed), `AGENTS.md`, compiler settings |
| `character-presets/` | RaceMenu presets, BodySlide body presets, exported heads |
| `claude-memory/`, `field-notes/`, `codex-skills/` | Claude's notes and the Requiem patching skills |
| `dll-source/` | SunHelm Follower Needs rebuild source and build logs |
| `edits-in-other-mods/` | Files we changed inside other authors' mods since 28 July (up to 50 MB each) |
