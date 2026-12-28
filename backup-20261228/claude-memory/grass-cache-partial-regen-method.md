---
name: grass-cache-partial-regen-method
description: "PROVEN 2026-08-19 method to regenerate NGIO grass cache for only some cells - pre-fill PrecacheGrass.txt with cell_<WS>_x_y \"done\" lines; NGIO ignores file presence, writes base-named files and APPENDS to existing ones; driver script grass_regen.py"
metadata: 
  node_type: memory
  type: project
  originSessionId: 9a43b8e7-0b19-41bd-935d-ecdecbe3c85d
  modified: 2026-08-19T17:37:38.682Z
---

Proven 2026-08-19 (5 real passes for Magpie Manor + Morskom, 70 cells, all verified) — supersedes every earlier guess, including the 2026-08-18 pilot notes.

How NGIO-NG 1.6.8 (+ Grass Cache Helper NG 1.0.1) actually generates:
- It walks EVERY cell (grid -64..64) of each worldspace in `Only-pregenerate-world-spaces`, regardless of which cache files exist. File presence NEVER gates generation (that is why the 08-18 "delete to force regen" tests looked invariant).
- The only gate is the progress file `Stock Game\PrecacheGrass.txt`: one line per done cell, `cell_<WorldspaceEditorID>_<x>_<y>`, CRLF. It logs "Resuming grass cache generation now with N entries completed". Pre-fill it with every Tamriel cell EXCEPT the targets -> a Tamriel pass takes ~20 s and touches only 5x5 blocks around the target cells.
- Output is always BASE-named `<ws>x####y####.cgid` (sign inside the 4-char pad). Season suffix is added only on READ by Grass Cache Helper -> rename outputs yourself per pass.
- Writing a cell whose base file exists APPENDS a second block to that file through the VFS (corrupts it) -> move the Default base files of the whole processed area (targets + 2-3 cell margin) out of the mod before a pass; restore afterwards. New files land in `overwrite\Grass`.
- Content follows the pinned `Season Type` in po3_SeasonsOfSkyrim.ini (1 win, 2 spr, 3 sum, 4 aut). The list's "Default" cache was generated in SUMMER state (Season Type 3), NOT seasons-off (0): with 0, snowy Dawnstar cells produce no file at all. A cell with no grass in a season produces no file (Winter lacks 3 Morskom cells by design).
- `Updating-Cache = true` only prevents the start-of-run wipe of Data\Grass (through the VFS = all five cache mods). Left = true permanently on purpose now.
- MO2 must be CLOSED for every file move and reopened for each launch (stale VFS otherwise). Trigger = the pre-filled file present; plain Play works; NGIO deletes it when finished and the game exits.

Driver: `C:\1. AUTHORIA\_tools\magpie-manor\grass_regen.py` — `stage <WIN|SPR|SUM|AUT|DEF>` (stage Default files out, write progress file, pin season), `collect <pass>` (rename/move target outputs into the season mod, park margin outputs), `finish` (restore staged files + inis, final count). Backups of everything touched: `_backups\2026-08-19 - grass regen magpie-morskom\` (old-<pass>, discarded-<pass>, originals-targets); full pristine copy of all five caches: `D:\AUTHORIA-GrassCache-Backup-20260818`.

**Why:** the user wanted only two areas regenerated; this is the only way NGIO can do it, and the naive "delete + regenerate" route silently corrupts the Default cache.
**ORDER RULE (learned 2026-08-20):** bake grass ONLY AFTER the terrain is final (Synthesis worldspace re-run, landscape patches enabled) — the 08-19 manor bake ran before Synthesis and every tuft floated when the merged terrain went live; re-baked the 2 changed cells on 08-20. The driver now takes env overrides `GRASS_REGEN_JOB` (backup folder name) and `GRASS_REGEN_CELLS` ("x,y;x,y"; stage set = targets ±3).

**How to apply:** reuse grass_regen.py with a new TARGETS list; never run a pass with MO2 open; Default pass = Season Type 3. See [[nothing-below-flat-maps-and-outputs]] (cache mods live in the outputs block) and [[never-launch-mo2-or-game]].


**NEW-WORLDSPACE VARIANT (proven 2026-08-21, IFD Lydia's bandit-fortress canyon `0ICBBanditFortressWorld`).**
A brand-new worldspace is much simpler than a partial re-bake and needs NO pre-filled progress file:
- Driver: `_tools\ifd-lydia\grass_regen_ifd.py` (`stage DEF|WIN|SPR|SUM|AUT` -> user presses Play ->
  `collect <season>` -> `finish`). It pins `Only-pregenerate-world-spaces` to the ONE worldspace and writes an
  EMPTY `PrecacheGrass.txt` as the trigger; a pass then takes ~6 seconds instead of walking Tamriel.
- **THE TRAP THAT ALMOST BIT: the append-corruption applies from the SECOND pass onward, even on a new
  worldspace.** Pass 1 (Default) is safe because no base file exists. But `collect DEF` files 7 base-named
  files into the Default cache, and passes 2-5 write base-named files for those SAME cells -> append ->
  corruption. The driver now moves the Default base files into `_backups\...\staged-default` on any
  non-DEF `stage` and restores them on `finish`. Always stage them out before a seasonal pass.
- Five game launches, one per season. Season Type: DEF pass uses 3 (summer, matching how the rest of this
  build's Default cache was baked), then 1/2/3/4. `finish` restores both inis byte-exact and Season Type 5.
- Result: 7 cells x 5 seasons = 35 files; per-season totals went 20918/14943/20915/20893/17128 -> each +7.
  Folder-name casing differs between the season mods (`grass` vs `Grass`) — harmless on Windows; the driver
  resolves it case-insensitively.
- **WHY IT MATTERED:** this build sets `Only-load-from-cache = true`, so a worldspace with no cache has NO
  GRASS AT ALL. Check that setting before deciding a bake is optional.
- Verify each pass by three signals: the trigger file is GONE (NGIO deletes it on success), the NGIO-NG log
  ends `Grass generation finished successfully!`, and `overwrite\Grass` holds the expected non-zero files.
- Leftover to decide: a newly baked worldspace is NOT in the permanent `Only-pregenerate-world-spaces` list,
  so a future full regeneration skips it. Add it there if the cache should be reproducible.


**CORRECTION 2026-08-21 — THE 08-19 MAGPIE REGEN LEFT 98 CORRUPT FILES.** The "all verified" claim above is
WRONG. A full parse of every cache file dated on/after 2026-08-01 (382 files) found 98 malformed, ALL dated
2026-08-19 (the Magpie/Morskom run); ZERO from the 08-21 canyon run, which staged properly. Breakdown:
88 files hold 2 concatenated documents, 10 hold 3; 20 distinct Tamriel cells
(x0006y0027-28, x0007y0027-29, x0008y0027-31, x0009y0024-28, x0010y0024-28); per season Default 20,
Winter 18, Spring 20, Summer 20, Autumn 20. Of them 32 are the SAME bake written twice (byte-identical
halves) and 66 are two DIFFERENT bakes concatenated (July grass followed by August grass) — for those the
WANTED content is the SECOND document. Repairable OFFLINE by truncating/extracting the correct document; no
game launch needed. Verified parser: scratchpad `v_cgid.py` (`analyze()` returns docs / consumed / size).
Also measured: a 3000-file random sample of the whole cache is 4.30% malformed -> roughly 4,000 files from
the ORIGINAL 2026-07-18 bake carry the same doubling. Long-standing; the build has been running on them.
**Why seasonal files get doubled too:** NGIO only ever writes BASE-named files, so an existing base file is
what gets appended to; `collect` then renames that already-doubled file to the season suffix. Staging the
Default base files out therefore protects every season, and skipping it corrupts every season.

**cgid FORMAT (derived and cross-checked 2026-08-21).** u32 nTypes; per type: u32 pathLen (incl NUL), path
bytes, f32, u32 GRAS FormID, 3 bytes flags, u32 nBlocks; per block: 28 bytes (7 floats), u32 nInstances,
u32 stride (always 16), nInstances * 32 bytes. Not 4-byte aligned. Corruption signature: the parse ends
before EOF and a second valid header sits at that offset.

**SEASONAL PASSES ARE POINTLESS FOR A WORLDSPACE NOT IN THE SEASONS WHITELIST — check first.**
`po3_SeasonsOfSkyrim.ini` has a `Worldspaces` whitelist per season section. `0ICBBanditFortressWorld` appears
in NONE of them, so Seasons of Skyrim performs zero swaps there and the grass is identical in every season by
design (confirmed: same 3 grass models and same GRAS FormIDs in all 35 files; 3 of 7 cells byte-identical
across all five; total instance spread 50 = 0.24%, i.e. run-to-run jitter, not season signal). The files must
still EXIST per season because the reader looks for the suffixed name — but they can simply be COPIED from
the Default bake. **Cost of not checking: I had the user launch the game five times when one would have done.**
Next time: grep the Seasons ini for the worldspace BEFORE planning passes; if absent, bake once and copy to
.WIN/.SPR/.SUM/.AUT.

**BLACKREACH BAKE 2026-09-03 (Grassreach install) - existing-worldspace single-pass variant.** Driver
`_tools/blackreach-grass/grass_regen_blackreach.py` (stage / collect / finish). Differences from the canyon driver:
it parks ALL old cache files of the worldspace from all five season mods before the pass (append guard), and
because Blackreach is in no Seasons whitelist one pass feeds all five mods (base file in Default, suffixed copies
elsewhere). Result: 37 cells (was 9), ~10 s pass, 12 of Grassreach's 14 grass records in use. One cell
(x-001y-003) came out as TWO different documents from the SAME run (the log prints only periodic progress lines,
so a cell generated twice is invisible there); kept the second document, originals in the job backup. Always run
the structural parse on the outputs. The ini pins are restored byte-identical by `finish`; the seasons ini that
wins is the one in overwrite\SKSE\Plugins, not the mod copy. Grass-only regen needs NO other generator.
