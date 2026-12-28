---
name: authoria-cleanup-20260820
description: "2026-08-20 cleanup: junction landmine defused in _codex_temp, Dragonknight staging + pre-CS profile backup archived to D:, junk recycled; downloads/ (247 GB) is the remaining space win"
metadata: 
  node_type: memory
  type: project
  originSessionId: 9312942a-58ba-47a9-9c67-175f7b223a9a
  modified: 2026-08-20T16:54:57.148Z
---

Approved cleanup of `C:\1. AUTHORIA`, manifest at `CLEANUP-SCAN-20260820.md` (project root).

**Junction landmine (the transferable lesson):** `_codex_temp\mo2_dragonknight\mods` was an NTFS
junction → the LIVE `C:\1. AUTHORIA\mods`. Scratch MO2 setups built by tooling can junction into
the real mods folder; a `Remove-Item -Recurse` there would have deleted the live build, and naive
size scans double-count through it (folder read 626 GB, real content 1.07 GB). Before deleting ANY
scratch/temp MO2 tree: scan for reparse points, remove each junction with plain `cmd /c rmdir`
(link only), verify the target folder's entry count unchanged, then delete the rest.

**Where things went:**
- `D:\AUTHORIA-Dragonknight-Staging-Backup-20260820` — whole `_codex_temp` (KittyClass
  Dragonknight source ESP+BSAs, scratch MO2, and the finished hand-built
  `Requiem - Dragonknights Tale Direct Patch.esp` — only copy anywhere; mod was never installed).
- `D:\AUTHORIA-Profile-Backup-pre-astralite-cs-20260809` — the only pre-CS-swap profile snapshot.
- Recycle Bin (~2 GB, NOT yet freed — user must empty): v1 friend-export zip (v2 of 08-20 kept),
  eleven backups/ entries 07-31→08-15, 5 MO2 crash dumps, empty `__temp__`. Includes the
  `_superseded-uniques-20260801` vault — see [[backups-folder-mostly-duplicates]].

**Remaining space win:** `downloads\` is 247 GB / 7293 files — the restore source for installed
mods (e.g. Kaidan 7z restore), so never bulk-delete; a curation pass limited to superseded file
versions is the offered follow-up. `overwrite\` (2.9 GB) and `_backups\` (hotfix runbook, active)
stay untouched. See also [[vss-recovery-for-unbackedup-files]].
