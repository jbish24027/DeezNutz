---
name: veldun-ui-fomod-choices-and-dbvo-carryover
description: "Vel'dun UI is on 1.0.6 (2026-08-17); proven FOMOD choices + reconstruction toolkit live under _tools; DBVO 1.1.1 needs the carried-over dialogue menu; folder names are swapped vs archive names"
metadata: 
  node_type: memory
  type: project
  originSessionId: d28e33fc-d149-4807-b06a-e5dc283cde4d
  modified: 2026-08-17T20:44:23.931Z
---

Vel'dun UI (Nexus 176230) updated 1.0.5/1.0.5a/0.9.6 -> 1.0.6 on 2026-08-17 by rebuilding the three folders from the archives with the SAME FOMOD choices, not by reinstalling in MO2. Report: `C:\1. AUTHORIA\MODS-ADDED-20260817-VELDUN-SPELLHOTBAR-TIMEFLIES.md`.

**Folder <-> archive names are swapped (do not "fix" without asking):** "Vel'dun UI Overhauls - Patches" is built from the *Vel'dun UI Patches* archive; "Vel'dun UI - More Patches" is built from the *Vel'dun UI Overhauls* archive; "Vel'dun UI" = main archive. "Vel'dun UI - 21x9" is a disabled leftover in all 4 profiles.

**Proven choices** (each reproduced the old install byte-for-byte before applying to 1.0.6): `C:\1. AUTHORIA\_tools\mod-install-helpers\veldun-choices\choices_new_*.txt`, readable in the report. Key ones: 16:9, Slimventory, BOTTOM preset, CNO Knotwork, Aura's sorting, no COCKS/Favorites/QuickLoot/Floating-Subtitles patches in the main FOMOD; Spell Hotbar (Nexus) now ticked in the Patches FOMOD. Three options are provably indistinguishable (COCKS crafting categories, Inventory Bars, Local Map Upgrade - Slimventory overrides their files); left unticked.

**How to redo it next update:** `python _tools\mod-install-helpers\fomod_tool.py providers <extracted archive> "<mods\folder>"` shows which options the installed files came from; `simulate <archive> <choices.txt> --inst <folder>` must print EXACT MATCH before you trust the choices; then `--out <staging>` and robocopy /MIR /XF meta.ini into the live folder. Old archives stay in `C:\1. AUTHORIA\downloads`.

**DBVO carry-over (must survive future updates):** the user runs Dragonborn Voice Over **1.1.1**, which needs a DBVO-patched `dialoguemenu.swf`. Vel'dun 1.0.6 removed its DBVO option ("not needed with DBVO 2 / ReVoiced"). The 1.0.5 DBVO variant is byte-compatible (base dialoguemenu unchanged) and lives in mod "Vel'dun UI - DBVO Dialogue Patch (1.0.5 carry-over)" directly above "Vel'dun UI". Re-check the base file hash on every Vel'dun update; drop the folder only after a move to DBVO 2.

**Why:** the user demanded the choices be replicated exactly; the FOMOD has ~30 groups and MO2 stores no choice record, so hash-matching against the archive is the only proof. **How to apply:** never reinstall Vel'dun by hand-picking; run the tool, require EXACT MATCH, keep the DBVO folder, list new 1.0.x options in the report for the user to opt into (2026-08-17 unticked newcomers: Flick, SKSE Menu, Apparel Preview, A Matter of Time, Kill Feed, QUI, Everdamned, Skills of the Wild, Character Menu SE Simonrim/Biggie). Related: [[dragonborn-reskin-masks-veldun-menus]] (many Vel'dun More Patches files are overridden by the Dragonborn Reskin mods above them), [[spell-hotbar-icon-csv-precedence]].
