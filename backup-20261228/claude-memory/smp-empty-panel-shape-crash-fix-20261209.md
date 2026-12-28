---
name: smp-empty-panel-shape-crash-fix-20261209
description: "Coat-SMP builder emitted EMPTY \"Robe 2\"/\"Layer1 2\" panel shapes (zero-bone skin = crash SkyrimSE+0D384DE); builder fixed and 12 meshes reinstalled 12-09"
metadata:
  node_type: memory
  type: project
  originSessionId: 09b4bfa8-77e1-471c-8fa9-e20d3565072e
  modified: 2026-12-09T12:54:59.909Z
---

**Found 2026-12-09 while testing Hammerfell Garb (user: "keep rerunning, fixing, and testing through our checklist").** The 10-21 diagnosis in `_tools\coat-smp\CRASH-20261021-REDGUARD.md` (empty skinned shape "Robe 2" in the Redguard outfit = crash SkyrimSE+0D384DE, Alik'r Warrior) was never repaired; the 10-23/24 guard-feel rebuild re-emitted it. The 11-30 one-off crash at the Whiterun stables (+0D384DE, "Alik'r Warrior" BSTriShape) matches it.

**Fix:** `_tools\coat-smp\skill\scripts\build_skirt_rig.py` line ~1197: later panels are appended only `if len(q.pos)` (backup `build_skirt_rig.py.bak-20261209-emptypanel`). Rebuilt with `rebuild.py <design> --no-render` (all verify ALL OK) and copied by hand into `mods\Authoria - SMP Vanilla Coats` (each file ~550 bytes smaller, XMLs identical): men `clothes/redguard/redguardoutfit_0/1`; women 3BA + `!ube` `clothes/redguard/redguardoutfitf_0/1`, `clothes/robedarkbrotherhood/female/dbtorso_0/1`; `!ube/mrtt/stuff/marriagedress/dress_0/1`. Backup of the 12 replaced files: `D:\1. MOD STUFF\- ARR STUFF\coat-smp-backups\20261209-redguard-emptypanel`.

**How to apply:** after any coat-smp build, grep the build logs for `extra panels appended: .* 0 pts` (357 logs use panels; only these 6 designs had an empty one). Do NOT use install_stage.py for a single design: the stage holds ~190 files from other designs that differ from the installed mod. Still open from the old note: collider "ARG Skirt Side" has 9 verts and 0 triangles (not proven harmful). Also seen 12-09: on a man the Hammerfell back panel lets the baggy trouser leg poke through near the calf (row_margin 1..3 in designs\redguard_robe.py) - cosmetic, not fixed.

**Hammerfell hem "poke-through" closed 12-09 (my reading):** build table shows pull-in 0/0.00 and lining rest gap p10/med 4.25/7.06 from the trouser collider, so the panel does not rest inside the trousers. What shows at the hem is the trousers seen through the panel's ragged, see-through torn edge. leg_maxin has no effect on this design. Stop chasing it unless the user reports it.
