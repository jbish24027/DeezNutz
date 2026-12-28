---
name: remi-backpack-pbr-glow-fix-20261112
description: "Orange glowing spots on Remiel = PG Patcher PBR gave 4 Dwemer scrap shapes on her backpack a glow map; fix mod installed 11-12 above PG Output - PBR, in-game check owed"
metadata:
  node_type: memory
  type: project
  originSessionId: 02fdd10b-5c62-47ea-9925-29ddf09deadd
  modified: 2026-11-12T16:42:52.641Z
---

**Symptom (user 2026-11-12, AZURITE E11 TEST profile):** small orange glowing patches on Remiel at shoulder, back, hip, thigh in a dark inn.

**Cause (file evidence, not yet confirmed in game):** not her Researcher outfit (no emissive anywhere) and not the collision body (no shaders).
It is her backpack `meshes\Fuse00\Armor\Backpack\HLIOBackpack*.nif` (Xtudo Dwemer Backpack, slot 47). `Authoria - PG Output - PBR` wins it and
turned shapes DwarvenScrap4:0, DwarvenGyro:0, DwarvenScrap3:0, DwarvenScrap3:2 into PBR with slot 2 = `dwarvenspidercenturion_g.dds` +
External_Emittance (glow takes the cell's light colour). The Xtudo original has no glow on them.

**Fix installed 11-12:** mod `Authoria - Remi Backpack PBR Glow Fix` (4 nifs: female_1, male_0, male_1, gnd) directly above
`+Authoria - PG Output - PBR` in the AZURITE profile modlist only (backup `.bak-remibackpack-*`). PBR kept; only the flag and slot 2 cleared
(8 blocks differ per file). Script: `_tools\remi-backpack-glow-fix\strip_backpack_glow.py` (`--write`); re-run it after a PGPatcher re-run
so the fix copies match the new output. Other PBR profiles do not have the mod enabled.

**How to apply:** "glowing spots" on an NPC/item after PBR -> check PG output copies of worn meshes for External_Emittance + a `_g` slot the
original lacks (any mesh reusing Dwemer spider/sphere textures is a candidate). Related: [[pg-patcher-pbr-embers-revert]].
