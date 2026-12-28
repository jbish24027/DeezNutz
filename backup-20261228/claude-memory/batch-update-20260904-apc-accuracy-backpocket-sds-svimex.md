---
name: batch-update-20260904-apc-accuracy-backpocket-sds-svimex
description: "2026-09-04 batch: APC 2.0.1, Accuracy 1.0.1, Back Pocket 0.2.2, Simple Diving 1.0.4 updated in place; Swimming Extensions (Svimex) 1.0.0 ADDED to all 6 profiles 09-04, COMPLETED 09-05 (1.0.1 + Svimex Pandora Cache overlaid into the same folder, no profile change) - behaviour patch still needs the user's Pandora run"
metadata: 
  node_type: memory
  type: project
  originSessionId: bd4233bd-14ac-4f10-bd79-e7fb1dd77abf
  modified: 2026-09-04T20:42:55.920Z
---

Full write-up: `C:\1. AUTHORIA\MODS-ADDED-20260904-APC-ACCURACY-BACKPOCKET-SDS-SVIMEX.md`. MO2 closed for every write.
Backups: `_backups\2026-09-04 - {APC 2.0.0 pre-2.0.1, Accuracy 1.0.0 pre-1.0.1, BackPocket 0.2.0 pre-0.2.2, Simple Diving 1.0.3 pre-1.0.4}`,
profile files `*.bak-svimex-20260904` (all 6 profiles, 4 files each), `_backups\PrismaOutfitWheel.json.bak-20260904-164147`,
`_backups\outfits.known-good.json.bak-20260904`, `_tools\outfit-wheeler\add_keepers.py.bak-20260904`.

Non-obvious facts:

- **Svimex (Nexus 189821) 1.0.0 is incomplete by the author's own admission.** 1.0.1 (fileid 800258) changelog: "I forgot
  to upload the animation caches, added now. Please re-run Nemesis / Pandora". A separate MAIN file "Svimex Pandora Cache"
  (fileid 800259, 432 bytes, "Mandatory for Pandora, install below the mod") appeared the same day - it is the
  `animationsetdatasinglefile` cache in the same shape as `HorsePower - Pandora Cache` / `SkyParkour - Pandora Patch`.
  Installed 1.0.0 as `mods\Swimming Extensions (Svimex)` (line after `+Simple Diving - Modder Resource Only` in every
  modlist), plugin `SwimmingExtensions.esp` (ESL-flagged, form 44) right after `SkyParkour.esp`, group `-- Animations --`.
  Until Pandora runs with the `svimex` patch ticked, ONLY the 1st-person swim idle (the one file that replaces a vanilla
  BSA animation) is live; the sprint swim, swim-enter and 1st-person directional files are new names nothing references.
  Its ESP = 12 sprint-breath INFO overrides (+ 2 DIAL) adding an `IsSwimming == 0` condition, Dawnguard's race condition
  forwarded; only Skyrim.esm + Dawnguard.esm touch those records, so it wins at any position. check_errors clean.
  No loose-file conflicts with Dynamic Female Swimming Idles / No More Swimming In Air / Stronger Swimming Animations.
- **Accuracy.ini carries two user flips** (`[LocalizedDamage:Humanoid]` and `[LocalizedDamage:Creature]`
  `bEnableFeatures = true`); the 1.0.1 ini is byte-identical apart from those, so the installed ini was kept. Re-check on
  every update. All 12 CIF JSONs were identical.
- **APC 2.0.0 / Accuracy 1.0.0 shipped .pdb files; 2.0.1 / 1.0.1 do not** - the stale pdbs were removed (in the backups).
  Both DLLs are Address-Library builds (version-independent) after the update.
- **Back Pocket's DLL is version-LOCKED to 1.5.97 / 1.6.1170** (the 0.2.0 meta note already said "1.6.1170 build");
  0.2.2 adds `[menus] hide_pocketed_from_disenchanting=true` (installed as shipped; no custom values in that ini).
- **Simple Diving (154534)** lives in the folder `Simple Diving - Modder Resource Only` (optional file 1.0.3-NoAnims,
  fileid 704391); the 1.0.4 "SDS Update" is DLL+pdb only and was layered into the same folder - meta.ini now lists
  BOTH fileids under [installedFiles]. Its Nemesis patches `sds1p`/`sds3p` are in the current Pandora output.
- **Outfit Wheeler after the light-plugin insert:** `add_keepers.py` crashed on the 3.0 file shape
  (`KeyError: 'wheels'` - the game rewrote the JSON as `actors -> 0x00000007 -> profile -> wheels`). Added a
  `wheels(doc)` shim (handles both shapes, concatenates all actors); calibrate 86/0 before AND after, reindex rewrote 0 -
  every outfit item comes from a light plugin that loads BEFORE `SwimmingExtensions.esp`, so no rawID moved. Snapshot
  refreshed: 12 outfits / 86 items (was 77).
- Census: full slots unchanged (Main 199, NSFW 208, DEEEZ 232, CS 240, PBR 242, PICTA 243 of 254); light +1 each.
- Archives filed: APC + Accuracy in `gameplay and quests`, Back Pocket in `ui`, SDS Update + Svimex in `animation`.

**Why:** the Svimex "installed but dormant, and the archive itself is short" state will read as a broken install later.
**DONE 2026-09-05:** 1.0.1 (fileid 800258, 93 new Nemesis-format cache txts under `animationsetdatasinglefile/<Set>/`,
every 1.0.0 file byte-identical, ESP unchanged) and the Pandora Cache (fileid 800259, 3 flat Pandora-format txts) were
overlaid into `mods/Swimming Extensions (Svimex)` - zero path overlap between the three sources, so no separate
"- Pandora Cache" folder and no profile write. meta.ini lists both fileids. Backup `_backups/2026-09-05 - Svimex 1.0.0
pre-1.0.1`. Ledger `MODS-ADDED-20260905-SVIMEX-101.md`. STILL DORMANT until the user runs Pandora (MO2-hosted, theirs)
with "Swimming Extensions - Swimming Overhaul" ticked into `Authoria - Pandora Output - NSFW` (last run 2026-08-27; the
Main profile has NO Pandora output enabled at all - pre-existing).
**How to apply:** on the next Svimex update, diff by hash against the folder, overlay, keep both fileids, and remind the
user to re-run Pandora. Related: [[apc-archery-stack-map]],
[[accuracy-blocked-on-cif-2]], [[wheeler-rawids-die-on-esl-change]], [[outfit-wheeler-30-update]],
[[mo2-hosted-tools-are-theirs-to-run]], [[skyrim-files-archive-layout]], [[install-ledgers-2026-08-09]].
