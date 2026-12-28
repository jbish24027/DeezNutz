---
name: nograss-ltex-given-grass-20261024
description: "2026-10-24 bare \"grass-looking\" patches (Riverwood by the river) = vanilla/mod *NoGrass LTEX (same texture, only twigs/pinecones); user chose \"grass everywhere\": 90 NoGrass LTEX given their grassy twin's list in DEEZ NUTS.esp; bake owed"
metadata:
  node_type: memory
  type: project
  originSessionId: 6dfd5638-08e7-4578-bcbf-7443d39c40d8
  modified: 2026-10-24T18:08:21.300Z
---

User report 10-24: no grass on circled patches by the river outside the Sleeping Giant Inn, Riverwood (cells 4..6,-11..-12).
Cause (verified): those spots are painted with `LFieldGrass02NoGrass` / `LPineForest02NoGrass` — same TXST as the grassy
texture, but WW gives them only fluff/pinecone/twig. Cache was fine (bake 3, 09:45; cgid FormIDs still resolve).

User picked "give the no-grass textures real grass everywhere". Done IN PLACE in `DEEZ NUTS.esp` (mod Authoria - xEdit Output):
90 of 101 *NoGrass LTEX forwarded from their winner, then `Grasses` CopyFrom the twin (editorid minus "NoGrass"; manual twins for
Seasonal Landscapes `LTundraSUMNoGrass`->`LTundraSUM01` etc.). Seasonal NoGrass variants (WW Seasons SUM/SPR/AUT/WIN) included =
Seasons compat. 11 left alone (no twin or twin has no grass: river/ocean mud+sand, els dirt grass, clover, WWMossRock03,
RockElsweyrMoss01, `WWLFieldGrass02NoGrassWIN`, `LPineForest02NoGrassPersistent`). Also includes riverbed/ocean-floor/desert ones
(user said all). Backup `_backups/2026-10-24 - NoGrass gets grass/DEEZ NUTS.esp.before` (md5 f9dd75d2...). New masters all active
in all 9 profiles. Owed: user runs FasterNGIO with "Rebuild" ([[fasterngio-offline-grass-cache]] procedure), then looks in game.
Lesson: parallel in_place writes to one plugin collide ("Unable to remove the file") — run them one at a time.

**2026-10-25: rebake DONE** (Rebuild on, Riverwood cells Tamrielx0004/5y-011 rewritten 10:18). In-game check owed.
