---
name: expression-tri-winner-landscape-20261025
description: "Expression .tri files are NOT shared: 1,062 winning expression tris across 84 mods (671 unique, 827 MB) in DEEEZ NUTTZZZ; a global boost must touch all of them"
metadata:
  type: project
---

Scanned 2026-10-25 (profile DEEEZ NUTTZZZ): **1,062 expression .tri files win** across 84 mods,
671 unique by content, 827 MB total. Most NPC replacers (True Sons 206, Men of Skyrim 181,
Authoria NPC Merge 70, HPH 53, Argonian/Khajiit overhauls, dozens of single-NPC replacers)
ship their own private head/brow/mouth/lashes tri copies, so EFA only reaches vanilla-path heads
and a per-family tweak leaves everyone else untouched.

Measured reach (multiplier x max delta / bbox) is roughly equal across EFA, HPH, UBE (after
[[ube-expression-strength-fix]]) and True Sons heads, so "more expressive" means a uniform
multiplier boost applied to **every** winner, built as one override mod (~830 MB) with the
[[tri-morph-multiplier-lever]]. Scanner + family comparison scripts: scratchpad `expr/`
(scan_winners.py, families.py); rewrite from the layout note if gone.

**Why:** avoids re-discovering that one shared head file does not exist.
**How to apply:** any expression-strength change = regenerate against the current winners
list, not just EFA/UBE. Keep UBE CombatAnger at 0 (NCE), leave phonemes/blink/eye-mesh Look
morphs alone unless asked.
