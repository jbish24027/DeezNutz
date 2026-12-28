---
name: winter-far-grass-green
description: Distant grass green in Seasons winter = NGIO extended-distance loader reads the non-seasonal default cache (no season support); fixed 2026-08-18 by Extend-grass-distance=false; winter/autumn grass caches are incomplete
metadata:
  type: project
---

**Symptom (2026-08-18):** in Seasons of Skyrim winter, grass beyond a fixed distance is summer-green in every
direction; near grass is correct. Community Shaders is NOT involved (all CS grass features off = no change).

**Cause:** two grass loaders. Loaded-grid grass = vanilla loader, hooked by Grass Cache Helper NG 1.0.1 which
rewrites requests to `<cell>.WIN.cgid` (no fallback). Beyond the grid = NGIO-NG's `GrassControl::DistantGrass`
(extended grass distance) with its OWN `Data/Grass/<cell>.cgid` path builder — NGIO-NG has ZERO season handling in
any version through 1.6.10 — so far cells load the DEFAULT cache (generated with seasons off = summer green).
GCH's Nexus page warns NGIO's hooks bypass it.

**ROOT CAUSE (2026-08-18, second and real one): DYNDOLOD GRASS LOD IS SUMMER GRASS IN EVERY SEASON.**
The Tamriel grass-LOD billboard map `LODGen_SSE_Grass_Map_Tamriel.txt` has NO per-season variant and the `_WIN`
export points at that same file; all 61 billboards are green/brown (zero snow grass); and `WIN.cgid` appears ZERO
times in the 869 MB DynDOLOD debug log — it read the base/default cache for every season pass. So grass is baked
green into the `.WIN.bto` tiles. Green therefore starts exactly at the LOD boundary. A MISSING grass-cache file
gives BARE ground, never green — so the cache gaps were never the cause of the green (user was right).
Options: seasonal grass-LOD regen (big), regen with grass LOD off, strip grass from `*.WIN.bto` only, or accept.

**Partial fix applied 2026-08-18 (still correct, but not sufficient):** `mods\Authoria - MCM and INI Settings\SKSE\Plugins\GrassControl.ini`
`Extend-grass-distance = false` (backup `GrassControl.ini.bak-extend-off-20260818`). Far grass now comes from
DynDOLOD's seasonal grass LOD (GrassLODMode 1). Alternatives: per-season plain-named cache mods; NGIO feature request.

**Second, separate defect:** the seasonal grass caches (`Authoria - Grass Cache - *`, all 2026-07-18) are
incomplete: Winter 14,943 files (Tamriel 5,010/8,184), Autumn 17,128 (Tamriel 6,293/8,184); Spring/Summer complete.
Holes = NGIO twice-crashed cells. Effect: bare near grass in those cells in winter/autumn, no LOD grass there.
Fix = precache with `Updating-Cache=true` (Season Type 1 then 4), move overwrite\Grass into the season mods, then
DynDOLOD rerun. See [[grass-cache-partial-regen-method]] for the exact procedure and the wipe trap.

Isolated green PATCHES in winter (not a distance band) = a land texture with no winter swap
(`Ignore auto generated WIN formswap = true` => only explicit *_WIN.ini swaps apply); audit run 2026-08-18.

Related: [[cs-snow-cover-melt]], [[never-launch-mo2-or-game]], [[synthesis-worldspace-overrides-all-land]].

**2026-08-18 — DO NOT null-link grass in the LOD tiles. It CRASHES the game.** Tried setting the root
NiNode children[] entries for `grasspassthru` groups to -1 in 618 level-4 `*.WIN.bto` files (length-preserving,
5.51 GB unlinked). Files were valid NIF and re-parsed perfectly; the game crashed on launch — Skyrim's
object-LOD loader does not null-check the children array. Fully reverted from
`D:\AUTHORIA-DynDOLOD-WIN-BTO-Backup-20260818`; launches fine. Any retry must do a REAL block removal
(shrink numChildren + renumber all refs; texture sets are shared so reference analysis is required), and
must be tested on ONE tile in game before scaling.
Remaining routes: regenerate DynDOLOD with grass LOD off (simple, no far grass any season), or seasonal
grass LOD (correct, needs seasonal caches DynDOLOD actually consumes + snow-grass billboards that do not
currently exist in the 61-entry map).

**RESOLVED 2026-08-18.** Stripped grass from all 618 level-4 `*.WIN.bto` tiles by REMOVING the `grasspassthru`
entries from the root NiNode children[] array + decrementing numChildren + fixing that block's size-table entry
(no renumbering needed; grass blocks left orphaned in-file). Tool: scratchpad `btotest\strip2.py`. One tile
tested in game before scaling. Verified: 0 grass linked, 0 null refs, 0 structural failures across 732 tiles.
Backup `D:\AUTHORIA-DynDOLOD-WIN-BTO-Backup-20260818`. User: "WAAAAY better", summer unaffected.
Autumn deliberately left alone. **A DynDOLOD re-run wipes this - re-apply after any regeneration.**

OPEN WISH: user wants the near/real grass to reach further before the DynDOLOD handoff. Levers, best first:
(1) re-enable `Extend-grass-distance = true` - NOTE my claim that NGIO's DistantGrass reads the non-seasonal
default cache was an INFERENCE from missing season strings in the DLL and was NEVER PROVEN; it was switched off
BEFORE the real cause (LOD grass) was found, so it may be innocent. Cheap to test, instantly reversible.
(2) `DynDOLOD-Grass-Mode = 2` (grass in active AND large-ref cells, DynDOLOD beyond that).
(3) raise uGridsToLoad - do NOT, save bloat/instability.

## FINAL STATE 2026-08-18 — user: "it's perfect"

**RETRACTED: NGIO's `DistantGrass` was NEVER the cause.** My claim that it reads the non-seasonal default cache
was an inference from missing season strings in NGIO-NG.dll and is now DISPROVEN in game: with
`Extend-grass-distance = true` restored, distant grass is correct in winter. Extended distance is innocent and
is ON. Do not switch it off again for this reason.

**The sole cause of green-in-winter was DynDOLOD's grass LOD** (summer grass baked into `*.WIN.bto`;
one non-seasonal 61-entry billboard map with zero snow grass; zero seasonal `.cgid` reads in the 869 MB
DynDOLOD debug log). Fixed by removing the `grasspassthru` groups from the winter tiles.

Final live grass config (`mods\Authoria - MCM and INI Settings\SKSE\Plugins\GrassControl.ini`):
    Extend-grass-distance   = true     (restored; gives long-range real grass)
    DynDOLOD-Grass-Mode     = 1
    Only-load-from-cache    = true
    Use-grass-cache         = true
    Overwrite-grass-distance / fade-range = 100000
Backups: `.bak-extend-off-20260818`, `.bak-dyndolodgrassmode-20260818`, `.bak-preextend-20260818`,
`.bak-grassregen-20260818` (all in the same folder).

Still open, low priority: autumn LOD grass untouched by choice; winter/autumn grass caches remain incomplete
(bare cells, NOT green) and NGIO has no working partial-regen path.
