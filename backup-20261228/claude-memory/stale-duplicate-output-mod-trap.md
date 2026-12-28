---
name: stale-duplicate-output-mod-trap
description: A raw generator-output folder dropped into mods/ outranks the curated copy and silently reverts BodySlide-built meshes
metadata: 
  node_type: memory
  type: project
  originSessionId: d15e4bd5-fa87-482f-a658-e81378a21451
  modified: 2026-08-13T21:04:40.287Z
---

Dropping a **raw tool-output folder** into `mods/` makes MO2 auto-discover it, enable it, AND
activate its plugins — at a priority that can sit above the curated copy of the same output.

**Case 2026-08-13:** `my UBE output` (raw UBE Converter run, 2026-07-21) appeared at modlist
priority 106. Symptom reported: "neck gap". Actual damage, all silent:

- 21 files stolen from `Authoria - Bodyslide Output - UBE` (114) — Helga gloves + Obi's Cimmerian
  set reverted to **unbuilt reference-body** meshes (gloves 1.6 MB raw vs 202 KB built). A
  reference-shape body under a preset-built head IS the neck gap.
- 7 of 7 files stolen from `houseCARL - Authoria - Fix - Corsican Raider UBE Meshes` (160).
- 4527 files stolen from `Authoria - UBE Converter Output` (162), the curated superset (+433 files).
- `my UBE output.esp` + `my UBE output 2.esp` activated, duplicating
  `Authoria - Output - UBE Converter{,2,3}.esp`, each with its own SkyPatcher armor ini.

**Fast diagnosis:** don't chase the head. Build a relative-path `HashSet` per mod folder and
intersect the suspect against every mod BELOW it. Overlap count + priority order names the victim
in one query. Then hash-compare a few overlapping files — raw vs built sizes differ enormously.

**Fix applied:** flipped the mod to `-` in `modlist.txt` and dropped its 2 plugins from
`plugins.txt`, `loadorder.txt`, `plugingroups.txt` (all four files, see
[[mo2-plugingroups-must-be-updated]]). Reversible; folder left on disk.

Also found: `houseCARL - Authoria - Bloodskal Blade Not Silver` no longer exists in `mods/`. It was
already disabled, so no functional loss, but the folder is gone.

**Why:** the curated output and the raw run share ~99% of their paths, so nothing errors and nothing
looks wrong in MO2 — only in-game geometry shows it.
**How to apply:** after ANY report of a visual regression following "I moved something", diff
`modlist.txt` against the newest `.bak-*` FIRST. A line that appears with no matching removal is a
newly discovered folder, not a reorder.
