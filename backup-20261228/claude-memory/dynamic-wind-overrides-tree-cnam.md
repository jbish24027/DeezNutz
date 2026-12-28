---
name: dynamic-wind-overrides-tree-cnam
description: HARD RULE - Dynamic Wind SKSE JSONs override TREE record CNAM at runtime; editing tree wind in a plugin does NOTHING. Check SKSE\Plugins\DynamicWind\Trees FIRST.
metadata:
  type: feedback
---

Tree sway in this setup is driven by **Dynamic Wind** (SKSE), not by the TREE records.
`[NoDelete] Dynamic Wind Framework` + `Dynamic Wind - Skyrim` + `Dynamic Wind - NOTWL Patch`
sit at the TOP of the modlist (highest priority). The NOTWL patch holds **729 per-tree JSON
configs** in `SKSE\Plugins\DynamicWind\Trees\`, keyed `<8-hex>.json` for vanilla-defined
records and `NotWL_<6-hex>.json` for NotWL-defined ones. `DynamicWind.ini` has
`bTreeHandlerEnabled=true`, `fMinWindStrength=0.2`, `fMaxWindStrength=1.0`.

**Why:** on 2026-08-18 I spent THREE rounds editing `BranchFlexibility` / `LeafAmplitude` on
the willow TREE records via an ESP patch, each time telling the user it was "confirmed active"
because houseCARL showed my patch winning the record. It changed nothing in game, because
Dynamic Wind re-applies its JSON values at runtime and the record CNAM is never read. The user
had to push back three times. houseCARL "winner" = record truth, NOT runtime truth.

**How to apply:** before touching tree wind, list `SKSE\Plugins\DynamicWind\Trees\` and check
whether the tree has a config. If it does, EDIT THE JSON, not the plugin. Same reflex for any
symptom an SKSE runtime framework could own (see [[two-light-systems-check-mesh-first]] and
[[racemenu-light-still-unsolved]] - same class of mistake). Never report a fix as confirmed on
file-level evidence alone; say plainly that it is unverified until the user tests.

**The willow case (fixed 2026-08-18, USER CONFIRMED "looks good").** The three willow configs were the single most extreme
tree in all 729: leafAmplitude 14.0 (median 4.3, max of the set), branchFlexibility 7.0 (max),
back/side amplitude 2.2/1.9 (both max). 407 configs - most of the forest the user likes - share
amplitudes (0.495, 0.66, 0.561) on the same frequencies (2.75, 2.75, 2.2); the willow ran
exactly ~3.3x that on every axis, and ~12x its own authored CNAM vs the ~3x the generator gave
every other tree. A generation anomaly, not a design choice. Set the 3 willow JSONs to the
407-config majority values + median leaf/branch. Backups in
`backups\willow-dynamicwind-20260818` - moved OUT of the mod tree, because these config
loaders glob every filename including `.bak` (same trap as SkyPatcher).

**Also from that session:** houseCARL's `set_field` creates a FULL plugin by default. I added one
to a list already at 253/254 and pushed it to 254/254 with zero headroom. ESL-flag every new
houseCARL patch at creation - and RE-CHECK the flag after each `set_field`, because a rewrite of
the file can clear it. See [[authoria-full-plugin-cap]].

Related: [[notw-animations-addon-install]], [[never-override-user-diagnosis]]
