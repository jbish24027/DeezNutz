---
name: fasterngio-offline-grass-cache
description: "FasterNGIO 1.4 (Nexus 194151, installed 2026-10-15 at tools/FasterNGIO, MO2 executable 24 'FasterNGIO - grass cache') bakes the whole NGIO grass cache offline in under a minute, Default + all four Seasons-of-Skyrim season files in one run - it replaces the five in-game Play passes; output goes to Overwrite; pick vanilla placement to match the engine, smooth removes cell-edge seams"
metadata:
  type: project
---

Installed 2026-10-15 from the user's download (zip in Downloads; extracted copy in that session's scratchpad). Files: FasterNGIO.exe,
dxcompiler.dll, dxil.dll, shaders/, README.md, LICENSE (GPLv3, source github.com/panthuncia/FasterNGIO). Registered in
ModOrganizer.ini [customExecutables] as entry 24 (backup `_backups/2026-10-15 - FasterNGIO setup/ModOrganizer.ini.before`).

What it does (README + Nexus page): parses the load order and game world directly, re-implements the engine's grass placement,
rejects blades inside objects by GPU ray tracing (D3D12/DXR; CPU BVH fallback), and writes NGIO .cgid files. Reads
GrassControl.ini (Overwrite-min-grass-size, the Only-pregenerate-world-spaces list = "All worldspaces", raycast config) and the
game INIs' [Grass] keys. With po3_SeasonsOfSkyrim.dll present it also writes .WIN/.SPR/.SUM/.AUT files per cell from Seasons'
own swaps (Season Type 0 = none). Cells with no grass get no file when Only-load-from-cache is on. Placement: vanilla (engine
grids, blocky edges) or smooth (default; blends across cell edges). Run from MO2 (window, pick worldspaces, Generate); outputs
land in Overwrite (no output-mod key is set here). Run by the USER (tool rule); I file the outputs afterwards with MO2 closed.

**Why:** the full regen owed since 10-12 ([[grass-cache-july-stale-regen-needed]]) was five in-game passes with staging rules
([[grass-cache-partial-regen-method]]); this makes a rebake a one-minute step, so grass tuning can iterate.

**How to apply:** tune GRAS densities first (the cache stores placed blades), then bake, look, adjust, rebake. Keep all season files
in ONE cache mod; the five old season mods become the fallback. Still true: bake after terrain is final (Synthesis Worldspace),
before DynDOLOD if grass LOD were on (it is mode 0 here).

**2026-10-24 bake 3 + VFS TRAP:** with "Rebuild cache files that already exist" ticked (REQUIRED after terrain changes,
otherwise existing cells are skipped), FasterNGIO run through MO2 rewrote the 88,214 existing cells IN PLACE inside the enabled
cache mod (MO2's VFS redirects writes to existing files into their owning mod) and put only the 329,936 new cells in Overwrite.
So the "old" mod is NOT a fallback after a rebuild: merge both into the dated mod (done: `Authoria - Grass Cache - Smooth
2026-10-24`, 418,150 files, entry renamed in all 9 profiles). The five season mods stay as the only fallback. The orange
"Ray-cast-texture-forms: expected formid:Plugin.esp, not '904'" line = one malformed ignore entry in GrassControl.ini (fix owed).
**PROCEDURE (2026-10-24):** UNTICK the live cache mod (MO2 closed) before every bake so all files are new and land in
Overwrite; with it ticked, "Rebuild" rewrites existing cells inside the mod through the VFS and the Output box is ignored.
"Grass in objects: Keep" test proved rejection was NOT behind the bare tundra (the LAND textures were).
