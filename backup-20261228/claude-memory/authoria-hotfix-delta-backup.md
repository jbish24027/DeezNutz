---
name: authoria-hotfix-delta-backup
description: How to back up and restore the user's Authoria customizations across a Wabbajack hotfix; runbook + script live on D:
metadata:
  type: project
---

Before every Authoria modlist hotfix, the user's customization delta (added armor mods,
authored Requiem/Interesting-NPCs patches, Kaidan Meeko patch, honey/food mods, deliberate
enable/disable choices) is backed up so the hotfix can install clean and the work merged on top.

**Runbook: `D:\AUTHORIA 2.0 DELTA RECOVERY\HOTFIX-RUNBOOK.md`**
**Generator: `D:\AUTHORIA 2.0 DELTA RECOVERY\build-authoria-delta-backup.ps1`** (v2, written 2026-07-25)

Layout (CHANGED 2026-07-27): the MO2 instance is now `C:\1. AUTHORIA` itself — the update was
installed there and `C:\1. AUTHORIA - playthrough` no longer exists. Working profile is
"DEEEZ NUTTZZZ"; the other two are "Authoria - Requiem Reforged - Main Profile" and
"- NSFW Profile". Backups still on `D:\AUTHORIA 2.0 DELTA RECOVERY`. `AGENTS.md` did NOT
survive the update — restored 2026-07-27 from the 07-21 bundle's `history-and-reports\AGENTS.md`
and re-augmented with the instance layout.

**The trap that silently breaks the backup:** diff the profiles by ENABLED STATE, never by
name presence. MO2 writes every mod folder into every profile's modlist.txt, so mods restored
after a hotfix appear in the baseline profile as DISABLED (`-`) entries. Measured 2026-07-25:
name-presence diff reports 26 added mods, enabled-state reports 169 (~88 GB). The original
2026-07-21 Codex script (`history-and-reports\build_authoria_2_delta_backup.ps1`) used
name-presence AND points at the old pre-move instance path `C:\1. AUTHORIA` — do not reuse it.

Prior bundle `2.0-pre-hotfix-2026-07-21` (135 mods, 102.6 GB) was restored 2026-07-23:
131 copied, 4 deliberately skipped as superseded by the hotfix (Open Animation Replacer 3.1.6
Update, Requiem Birthsigns Redone 1.1.0 Update, Skyrim Water Reflections Engine Fix, and the
stale generator output "Authoria - Output - NPC Appearances - Interesting NPCs").

**Restore scope (user-defined 2026-07-25, `RESTORE-SCOPE.md`):** restore ONLY armors +
bodyslide output, authored patches, OBody/RaceMenu presets, the `ui` folder MINUS both
Eleonora mods, the `misc` folder, and RaceMenu hair/overlay additions — 108 of 169 mods.
Dropped: the Interesting NPCs/3DNPC suite, Astralite/Soul Core weather, controller setup,
Bobbing/OIF frameworks. Nine kept patches have dropped targets (missing masters) — flagged
in RESTORE-SCOPE.md, user notified, awaiting their call. Backup still saves all 169; scope
only narrows what gets restored. Bundles now also carry `source-archives\` (armor, racemenu,
ui, misc, `- UBE BS and conversion.7z`) so they stand alone, ~114 GB per bundle.
Cross-drive copy of unrecoverable material: `C:\1. AUTHORIA\irreplaceable-core-20260725\`
(4.04 GB, 22 authored mods + the UBE BS conversion archive, hash-verified).

**Why:** the user updates this list repeatedly and each hotfix threatens ~88 GB of personal
patching; the process must be reproducible without rediscovering it.
**How to apply:** verify `backup-summary.json` shows `complete: true`, `treeMismatches: 0`, and
addedMods ≈169 (not ≈26) BEFORE installing any hotfix. Restore by merging onto the hotfixed
profile using the manifest's before/after anchors — never overwrite a hotfixed profile wholesale.
Regenerate generated outputs rather than restoring them. Never LOOT-sort and never run Synthesis
or the Reqtificator for the user (see [[never-override-explicit-choices]] and
[[nat-weather-swap-assessment]]).
