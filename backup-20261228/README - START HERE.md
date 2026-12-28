# Authoria custom-work backup

**Made:** 28 December 2026, before the planned full wipe and clean install.
**Covers:** everything we made, changed or fixed on top of the base list since the 27 July 2026 install.
**Checked:** every file was re-read and compared with its original by checksum. Result: all matched, zero missing, zero different.

Nothing in the original folders was changed or deleted by this backup.

## What is in each folder

| Folder | What it holds | Size |
|---|---|---|
| `01 Our mods` | The 375 mod folders we authored (`Authoria - ...`, `houseCARL - Authoria - ...`): patches, voice packs, SMP hair and coats, Follower Banter, BodySlide projects, fixed DLLs. Whole folders. | 21.5 GB |
| `02 Hand-placed mods` | 76 mod folders added since July that have no download on record. Several are our own builds (Eleonora DBReV, patched DLLs, HIMBO-fitted armour sets). Whole folders. | 18.1 GB |
| `03 Our edits in other mods` | Only the files we changed or added inside other authors' mods. Same folder layout as MO2: `<mod name>\<path>`. 23,490 files in 246 mods. | 6.2 GB |
| `04 MO2 instance` | Profiles (load orders, saves, INIs), `overwrite`, `_tools`, `tools` (Synthesis, DynDOLOD, PGPatcher and other tool settings), `_staging`, `Notes and Files`, older backups, MO2 downloads folder, `ModOrganizer.ini`, `AGENTS.md`. | 48.5 GB |
| `05 Outside MO2` | Work that lived outside the MO2 folder: DLL source code, SkyTimber and Follower Provisions builds, banter voice files and build, game settings folder, repo notes, Claude memory, session history, helper scripts and skills. | 38.2 GB |
| `06 Lists` | The lists described below, plus a copy of every mod's `meta.ini`. | 0.2 GB |
| `07 Cannot be re-downloaded` | 45 Skyking PBR conversions, plus 17 mods with no saved download and no Nexus ID. Whole folders. | 16.7 GB |
| `08 Character presets` | Every RaceMenu preset, exported head sculpt and BodySlide body preset, gathered in one place. | 4.6 GB |
| `- 1 TOOLS` | Moved here by you during the backup. Not touched by the backup scripts. | 9.9 GB |

**Private:** `05 Outside MO2\D - MOD STUFF - ARR STUFF (PRIVATE keys inside)` holds your author API key and GitHub recovery codes. Never upload that folder.

## The lists in `06 Lists`

- **`re-download-list.csv`** - the 416 mods from other authors added since July that were NOT copied in full. For each: Nexus link, version, the download file name, and whether that download is still on disk.
- **`all-mods.csv`** - all 4,766 mod folders with Nexus ID, version, size, and whether each is on or off in every profile, with its position.
- **`edited-files-backed-up.csv`** - every file in `03 Our edits in other mods`.
- **`character-presets.csv`** - every preset in `08 Character presets` and where it came from.
- **`skipped-machine-output.csv`** - what was left out on purpose.
- **`mods-placed-27-july-afternoon.csv`** - see "Things to know" below.
- **`big-files-placed-27-july-afternoon-not-copied.csv`** - see "Things to know" below.
- **`checksums.csv`** - a checksum for every file in the backup, so it can be re-checked later.
- **`meta-ini (every mod)`** - each mod's `meta.ini` (Nexus ID, version, notes, installer choices).
- **`how this backup was made (scripts)`** - the scripts that built and checked this backup.

## Left out on purpose

- **The base list** (about 3,600 mod folders, 407 GB) and `Stock Game`. The installer brings these back. `Stock Game` had no changes since 27 July.
- **Machine-built output** (173 GB): DynDOLOD, xLODGen, grass caches, BodySlide output, PG output, NPC face merges, UBE converter output. The tools rebuild these. Every tool's settings ARE in the backup.
- **Other authors' mods added since July** (416 folders, 114 GB): only our edits were kept, plus the re-download list.
- **OmniVoice caches** (26 GB): the voice model and Python environment, which download again.

## Things to know

1. **`D:\1. MOD STUFF\1. SKYRIM FILES` was deleted on 28 December, after this backup was made.** The saved downloads it held are gone: 202 of the added mods and 92 of the 27-July-afternoon mods lost their saved download. Both lists now have a column `download still on disk (checked 28 Dec after clean-up)`. Mods with a Nexus link can be downloaded again. Mods with no Nexus link on record (12 added mods, 8 GB, and the 92 afternoon mods, 58 GB) exist only in the live MO2 install unless they are copied into this backup.
2. **124 mod folders (80 GB) were placed on the afternoon of 27 July, after the main install.** They were treated as part of the base. If the clean install does not include them, use `mods-placed-27-july-afternoon.csv`: 92 still have their download on disk, 23 have a Nexus link, 8 with neither were copied in full into folder 07, and 1 (`my UBE output`, BodySlide output) was skipped.
3. **32 large files (18 GB, mostly BSA archives) were also placed that afternoon inside base mods.** They look like normal mod content and were not copied. They are listed in `big-files-placed-27-july-afternoon-not-copied.csv`.
4. **Edits made to base-list mods before 27 July 14:00 cannot be told apart from the base install by file date.** They are in the backup only if the file was changed again later.
5. **`luna.dds`** (exported face texture) was an empty 0 KB file in the original, so its copy is empty too.

## Putting things back after the clean install

1. Install the base list.
2. Copy the folders from `01`, `02` and `07` into the new `mods` folder.
3. Copy `03 Our edits in other mods` over the matching mod folders (same names, same paths).
4. Re-download the mods in `re-download-list.csv`.
5. Use the profiles in `04 MO2 instance\profiles` for mod order and plugin order.
6. Rebuild the machine output with the tools.

Claude can do steps 2, 3 and 5 for you and check the result.
