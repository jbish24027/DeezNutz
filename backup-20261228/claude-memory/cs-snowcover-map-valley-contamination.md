---
name: cs-snowcover-map-valley-contamination
description: CS Snow Cover paints whole low valleys as snowy where its blurred altitude map (Shaders/SnowCover/Skyrim.dds, BC4U 3808x3008, 128 units/px) bleeds mountain values into them - Magpie Manor/Darkshade read +3088 vs true -9200 and rendered blue-white with purple trees; fixed 2026-08-19 by clamping the valley region in the map to 112
metadata:
  type: project
---

Found 2026-08-19 while chasing "Magpie Manor is blue". CS Snow Cover samples a world-space altitude-reference map: `[NoDelete] Community Shaders AIO\Shaders\SnowCover\Skyrim.dds` (BC4U, 3808x3008, exactly 128 world units per texel, bounds from Tamriel.json MapMin (-233472, 208896) / MapMax (253952, -176128), term = (value/255 - 0.5) * MapZscale 75000, added to fragment z). The map is heavily blurred, so tall mountains bleed into adjacent narrow valleys: Darkshade valley (Magpie Manor, foot of the big ridge) read 138 = +3088 while the yard's true z is about -9200 - a 12,000-unit error, so the shader treated the valley as a mid-mountain slope and painted snow albedo on every static and cliff (deep BLUE in shadowed light) and foliage tint on the trees (PURPLE). Reference values: Whiterun 118, Riverwood 115 (both clean), Dawnstar 183, Morskom 188, Winterhold 199 (legit snow). Blacklist.txt/whitelist.txt take MESH SHAPE NAMES only - useless for an area.

**Fix that worked:** decode BC4U in Python (numpy, 1 s), clamp the valley box (world x 79000..98500, y -11000..8500) to 112 with a 24-px feather, re-encode ONLY the touched blocks (1,721) so the rest of the file stays byte-identical, verify by re-decoding. Backup `Skyrim.dds.bak-pre-valleyfix-20260819`. Deployed 2026-08-19 15:50.

**Why:** any OTHER deep valley beside a big mountain can show the same whole-scene blue/white paint; the complaint pattern is "everything except sky and HUD is tinted, only in this one area".
**How to apply:** sample the map at the complaint location vs Whiterun (~118) and Dawnstar (~183); if a lowland reads >=130, repaint that pocket the same way. Tooling inline in the 2026-08-19 session; same decode also proved the case. Related: [[cs-flora-color-investigation]] (the foliage hue side of Snow Cover), [[cs-aio-build-update-traps]] (the same day's separate global-grading breakage), [[magpie-manor-plan]].
