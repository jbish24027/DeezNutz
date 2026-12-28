---
name: picta-wind-vs-astralite-20261029
description: "User liked the 8/20 wind (Astralite era). Dynamic Wind config unchanged since then; the difference is Picta weathers: 88 of 129 have WindSpeed 0, so calm weather = floor only."
metadata:
  node_type: memory
  type: project
  originSessionId: 9d70e047-464a-4773-bf74-2c1658671817
  modified: 2026-10-29T09:22:51.660Z
---

2026-10-29: the user said the late-summer wind looked best around 8/20. Verified that DynamicWind.ini (floor 0.2, max 1.0),
the 729 NOTWL tree JSONs (last edit = willow fix 08-18) and ParticleWind (08-13) are all unchanged since then.

The difference is the weather input. Astralite (8/20, profile DEEZ CS NUTZ): calm ~0.31, rain ~0.48, storm ~0.55, so the
remapped wind was 0.45 calm to 0.64 storm. Picta 1.1.1 (since 9/30): 88 of its 129 own weathers have WindSpeed 0 (all clear,
fog and mist weathers), cloudy averages 0.25, storms average 0.47 and go up to 0.94. Result: calm weather drops to the 0.2 floor
(about half the sway), and storms reach about 0.95 (stronger than before).

APPLIED 2026-10-29 (user OK, MO2/game closed): DynamicWind.ini fMinWindStrength 0.45 + fMaxWindStrength 0.65 reproduces
the Astralite 0.45-0.64 band. One-line ini change; it also drives grass. Backup of the old ini: C:\1. AUTHORIA\backups\dynamicwind-ini-20261029. No other copy of the ini overrides it (overwrite checked). In-game check owed (clear day + storm).

**Why:** avoid re-discovering this when the user brings up the wind again.
**How to apply:** start from this; check MO2 is closed and back up the ini before writing.
Related: [[dynamic-wind-overrides-tree-cnam]], [[picta-111-update-20261012]], [[nat-weather-swap-assessment]]

**10-29 PM in-game (mix profile, new game, WINTER):** grass moves better, trees "doin nothin" (one tree twitches every ~10 s).
DW log: 813 tree configs loaded, target strength 0.46-0.52. Winter Seasons swaps: 387 tree swaps; 54 swap a configured tree,
30 of those land on a winter form with NO DW config (29 from xAuthoriaWinterMasterConfig_WIN.ini, 27 Seasonal Landscapes.esp
forms) -> those trees lose sway in winter. Partial cause only; why ALL trees stand still is still open. PG Output - PBR (regenerated
10-29) wins 924 tree nifs but sample alder_cluster_big01aut.nif is block/flag-identical to NOTWL (Tree_Anim kept). Glob trap: python
glob on '[NoDelete]' paths needs glob.escape. Script: scratchpad winter_trees.py (re-derive if gone).
