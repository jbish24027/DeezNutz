---
name: skyrim-files-archive-layout
description: "The user's mod archives live in D:\\1. MOD STUFF\\1. SKYRIM FILES, reorganised 2026-09-03 into category folders and re-swept 2026-09-12; five \"- \" prefixed folders there are hands-off; the tree itself is duplicate-free, but 98 archives are twins of files in MO2's downloads folder"
metadata: 
  node_type: memory
  type: project
  originSessionId: 5bd2f942-838c-4c6d-9d9e-0c80b1661c01
  modified: 2026-09-12T11:08:51.882Z
---

**Where archives are:** `D:\1. MOD STUFF\1. SKYRIM FILES\` (NOT `C:\Users\User\Downloads`, which is
now nearly empty - the browser downloads get moved here). Reorganised 2026-09-03 into:
`animation`, `armor`, `CS` (Community Shaders + lighting + terrain + wind + upscaler builds),
`creatures and npcs`, `gameplay and quests`, `pbr textures`, `racemenu` (hair/overlays/presets/skins),
`tools and frameworks`, `ui`, `voice and dialogue`, `weapons`, `weather`, `world and homes`,
`authoria own mods and patches` (user-authored zips + the Bish Base RaceMenu preset folder),
`_projects`, `_not skyrim`.
`_ORGANIZE-LOG-20260903.csv` in the root maps every old path to its new one (316 moves).

**2026-09-12 second pass:** 31 loose archives had piled back up at the root (mostly MCO movesets ->
`animation`); all filed. `_projects\magic pariah` holds the Meadowlark/Magic Pariah Blender + texture
source files (not install archives); `_not skyrim` re-created. The outer `D:\1. MOD STUFF` root is now
folders only (`- ARR STUFF`, `1. SKYRIM FILES`, `BG# mods`, `fo4`) - `- ARR STUFF` is hands-off too. Log:
`C:\1. AUTHORIA\MODSTUFF-ORGANIZE-LOG-20260912.csv`, plan: `MODSTUFF-ORGANIZE-PLAN-20260912.md`.
**2026-09-12 delete pass (user answered "delete" to all three questions):** 111 files, 5.86 GB, sent
to the Recycle Bin (not hard-deleted) - the 98 byte-identical twins of files already in MO2's
downloads folder, 14 superseded older versions, and the uninstalled Tullius 806 hair pack. Tree is
now 334 files / 73.5 GB. List: `C:\1. AUTHORIA\MODSTUFF-DELETED-20260912.csv`.
**Consequence to remember:** MOD STUFF is NOT a backup of MO2's downloads folder - the user chose to
drop the overlap. Some LIVE archives (Bobbing 2.0, Animated Ships 1.0.0, Smooth Terrain 0.4.0 and
0.6.0, FollowerParkour 2.2) now exist ONLY in `C:\1. AUTHORIA\downloads`; verified present there
after the delete.

**Hands-off folders (user's screenshot, 2026-09-03):** `- 1 TOOLS`, `- ARR patches`,
`- CUSTOM DBVO PATCHES PERSONAL BACKUP`, `- open perms`, `- UBE BS and conversion` (and its
`- UBE BS and conversion.7z` twin at the root). Never move, rename, or dedupe inside them.

**Duplicates policy:** only byte-identical (md5) copies were quarantined, never older versions -
older versions can be the LIVE one (Animated Ships 1.0.0 is used, 1.1.2 is a hold; Bobbing 1.2 and
2.0 are both live across profiles). Multi-version sets left in place for the user to prune.

**Why:** the old layout had 186 loose archives at the root plus stale `to add`/`2`/`misc` bins;
AGENTS.md pointed at `{armor,racemenu,ui,misc,2}` and was updated the same day.
**How to apply:** when looking for an install archive, search this tree by category; when a new
download lands, file it by the same categories. Related: [[update-sweep-20260827]],
[[never-override-explicit-choices]], [[friend-cs-build-exports]].
