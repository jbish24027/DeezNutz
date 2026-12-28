---
name: rally-meshes-vs-pbr-aio-barrels
description: "2026-10-18 - PGPatcher put Vanilla PBR AIO's atlas barrel texture on Rally's All The Things barrel meshes (built for Rally's tiling plank texture) = hoops/lid painted in the wrong place; Rally's 3 barrel meshes + 2 diffuse textures hidden (.mohidden), PGPatcher rerun owed by the user"
metadata:
  node_type: memory
  type: project
  originSessionId: 23c7a151-7481-4db0-a66f-cbffe19d857b
  modified: 2026-10-18T10:44:01.183Z
---

Symptom: barrels (BarrelFood01 etc.) looked like the texture sat in the wrong spot. Cause: Rally's All The Things
ships its own barrel01/barrel02/tgbarrel01 meshes whose wood UVs fit Rally's tiling plank texture. PGPatcher swapped
in `textures\pbr\clutter\barrel01.dds` from Vanilla PBR AIO, which is the vanilla atlas layout (lid + staves + hoops).

Fix (user chose PBR look): renamed to `.mohidden` in `mods\Rally's All The Things - FOMOD`: meshes\clutter\barrel01.nif,
barrel02.nif, tgbarrel01.nif, textures\clutter\barrel01.dds, barrel02.dds. Rally's `_n` normals were left as-is (unused
once PG repatches the vanilla mesh). The PG Output - PBR copy still wins until the user reruns PGPatcher.

Scan of the other Rally meshes PG touched: beehive, TG standing stone, honeycomb share the vanilla layout (fine);
shovels/brooms/saw/pitchfork/vendor cart/moth jars were BC1-sRGB and not visually checked.

**Why:** a mod with custom UVs + its own texture breaks when PGPatcher maps a vanilla-layout PBR texture onto it.
**How to apply:** when a PBR'd object looks misplaced, compare the winning mesh's original texture against the PBR
one before anything else. Related: [[pgpatcher-wipes-previous-output]].
