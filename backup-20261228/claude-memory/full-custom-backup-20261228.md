---
name: full-custom-backup-20261228
description: "Full backup of all custom work since July lives at D:\\ARR R11 backups (made 2026-12-28) ahead of a planned full wipe + clean install; scope, what was skipped, open items, and that deleting anything still needs the user's say-so"
metadata:
  node_type: memory
  type: project
  originSessionId: 414d1bf8-3f78-4936-a603-32ea77d96365
  modified: 2026-12-28T11:43:17.715Z
---

User 2026-12-28: "back up all the customizations and fixes we kept since july. we are going to be fully deleting all skyrim/authoria stuff for a clean install after (wait for my say so)". Later the same session: "backup my character presets too".

**Backup:** `D:\ARR R11 backups` (the user named the folder). Index: `README - START HERE.md` in it. About 154 GB, ~604,000 files, every file checksum-verified against its original (0 missing, 0 different). `06 Lists\checksums.csv` allows re-checking.

**Layout:** `01 Our mods` (375 authored folders, full) / `02 Hand-placed mods` (76 post-July folders with no install archive recorded, full) / `03 Our edits in other mods` (changed files only, `<mod>\<relpath>`) / `04 MO2 instance` (profiles+saves, overwrite, _tools, tools, _staging, Notes and Files, _backups, downloads, ModOrganizer.ini, AGENTS.md) / `05 Outside MO2` (D:\Mods\Code, C:\stb, fpb, BANTER VOICE + BUILD, My Games, repo notes, Claude memory + transcripts + scratchpads + skills, Codex skills) / `06 Lists` / `07 Cannot be re-downloaded` (45 Skyking PBR conversions + 17 mods with no archive and no Nexus ID) / `08 Character presets` (all jslot, head sculpts, BodySlide presets).

**User's choices (do not re-ask):** other authors' mods added since July = our edits only + `06 Lists\re-download-list.csv` (416 mods); machine-built output (DynDOLOD, xLODGen, grass caches, BodySlide output, PG output, NPC merges, UBE converter output, 173 GB) = skipped, tool settings kept.

**Found during the work:**
- `D:\AUTHORIA 2.0 DELTA RECOVERY` and `irreplaceable-core-20260725` no longer exist anywhere on C: or D: (the AGENTS.md pointers are stale).
- Base install = 2026-07-27 ~13:00. A second wave at ~16:00 the same day placed 124 whole mod folders (80 GB); treated as base, listed in `06 Lists\mods-placed-27-july-afternoon.csv`. Edits to base mods before 07-27 14:00 cannot be separated by file date.
- During the backup the user moved `D:\1. MOD STUFF\- ARR STUFF` to `D:\- ARR STUFF` and moved a `- 1 TOOLS` folder into the backup folder. Leave both where they put them.
- The re-download list relies on archives in `D:\1. MOD STUFF\1. SKYRIM FILES`; whether that folder survives the wipe was not stated.
- `C:\ARR 3.0` exists and is empty (created 12-13), possibly the new install target; not confirmed by the user.

**Why:** the wipe removes the live instance, which was the only full copy of the custom work.

**How to apply:** restore from this backup after the clean install (steps are in its README). Do NOT delete anything Skyrim/Authoria until the user explicitly says so in chat. This memory folder is keyed to the `C:\1. AUTHORIA` path; if the new instance lives elsewhere, the memory will not auto-load there, so carry it over (a copy is in `05 Outside MO2`). GitHub repo [[deeznutz-custom-work-repo]] was last pushed 2026-12-13 and had uncommitted note edits on 12-28.
