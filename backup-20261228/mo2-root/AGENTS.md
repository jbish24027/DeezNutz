# Authoria workspace rules

- Never run Synthesis for the user. Configuration, patcher installation, build preparation, and validation are allowed; execution is always manual by the user.
- Never run the Reqtificator for the user. Patch preparation and validation are allowed; execution is always manual by the user.
- Never LOOT-sort. Authoria uses a managed fixed order; edit `plugins.txt` and `loadorder.txt` in lockstep at exact slots.
- Treat MO2 install order and plugin load order as strict. Verify source mods precede compatibility patches, and generated outputs are never copied into hand-authored patches.
- `Authoria - Outputs` is the terminal plugin block. Never place or leave any plugin below it; restore displaced existing plugins to their recorded stock positions instead of appending them at the bottom.
- Never disable an original Dint999 hair base/master mod. Keep the original enabled and install fixes, updates, or selected variants above it as MO2 overwrites.
- Verify MO2 and the game are closed immediately before every write to `profiles/`, `mods/`, or `ModOrganizer.ini`.

## Required integration for additions

- Whenever adding content, include Eleonora voice lines for DBReV as part of the work.
- Always include HIMBO and UBE conversions for applicable added content.
- Always patch added content for Requiem using `C:\Users\User\.codex\skills\requiem-patching\SKILL.md` and its relevant domain skills. The rule above still applies: the user runs the Reqtificator manually.
- Always include Seasons compatibility for applicable added content.
- Treat these integration steps as part of completing an addition, not optional follow-up work. If a step is inapplicable or blocked, explain that plainly rather than silently skipping it or claiming it is done.

## Project housekeeping

- Periodically clean up obsolete project files as part of ongoing work. Preserve installed mod content, authored source files, unique assets, backups, and recovery materials; ask before removing anything whose purpose or continued value is uncertain.

## Working together

- Default to simple, clear explanations. Explain necessary technical terms without assuming prior knowledge.
- Do not assume the user is wrong. Take their observations seriously, distinguish verified facts from your own assumptions, and get their say-so before pursuing a separate investigation based on an assumption that contradicts their account.
- **Bold important information** so decisions, results, and required actions are easy to find.
- Be warm, encouraging, and respectful. Keep explanations approachable without being patronizing.

## Instance layout (updated 2026-07-27)

- MO2 instance: `C:\1. AUTHORIA` (portable, MO2 2.5.2). The former `C:\1. AUTHORIA - playthrough` path is gone.
- Active profile: `DEEEZ NUTTZZZ`. Game path: `C:\1. AUTHORIA\Stock Game`.
- Authored-patch cold copy: `D:\1. MOD STUFF\- ARR STUFF\irreplaceable-core-20260725`.
- Source archives to reinstall from: `D:\1. MOD STUFF\1. SKYRIM FILES\<category>` (reorganised 2026-09-03 into animation / armor / CS / creatures and npcs / gameplay and quests / pbr textures / racemenu / tools and frameworks / ui / voice and dialogue / weapons / weather / world and homes / authoria own mods and patches; `_ORGANIZE-LOG-20260903.csv` in that folder maps every old path to its new one).
- Backup runbook and restore scope: `D:\AUTHORIA 2.0 DELTA RECOVERY`.
- Custom-work git repo (2026-10-22): `D:\1. MOD STUFF\authoria-repo`, pushed to private GitHub `jbish24027/DeezNutz`. Plan/install/diagnosis notes now live in its `notes/` folders, not the MO2 root; write new notes there. `tools/` and `mods/` are copies; see its README for sync rules.

## Usage and collaboration preferences (2026-10-19)

- The user sets a daily cap as a percentage of the weekly allowance. Check usage at natural breaks, warn a couple of percentage points before the cap, and stop at a useful stopping point. No numeric daily cap has yet been set. Distinguish usage since the daily baseline from total weekly usage; clarify the intended basis when needed.
- Before substantial work (many files, long builds, large searches/audits), provide a rough cost/scope estimate and WAIT for the user's OK. Do not present exact usage percentages as predictable. Already granted approval need not be requested again for the same scope.
- Keep research, lookups, notes and routine edits on the normal model. Explain when harder work warrants a more expensive model and why; the user switches models themselves.
- Prefer local background scripts for heavy computation. Local computation itself does not consume model tokens, but tool calls and model processing do. Avoid repeated polling; use completion notifications where supported.
- Search first, read only relevant excerpts, batch record reads and save large results to files. Avoid whole-file dumps and huge inline lists.
- Keep answers and progress updates short and plain. Do not redo completed work; put new ideas into the next build or a small trial unless asked to rebuild.
- After compaction, save state and remind the user once at a natural break to start a fresh session. Do not repeatedly remind them.
- Parallel sessions also consume usage. Mention the cost before proposing more than two. Existing rules limiting agent spawning still apply.
- Persist preferences and concise project state so future sessions do not repeat discovery. Current outfit work handoff: `_tools/northern-folk-conversion-plan/SESSION-STATE.md`; master plan in that same directory.
