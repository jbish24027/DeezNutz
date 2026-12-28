---
name: npc-headpart-facegen-must-match
description: "Changing an NPC's HeadParts without regenerating facegen breaks the face (missing-texture purple) — the record edit must never land first"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: eb950a1d-0ad1-48b3-af53-cb22f333328b
  modified: 2026-08-02T08:26:09.876Z
---

Never change an NPC's `HeadParts` list as a separate, earlier step from producing the matching facegen. The facegeom NIF is baked *against* that list; desyncing them breaks head texture resolution and the face renders missing-texture **purple** in game.

**Why:** on 2026-08-02 Kaidan's `HeadParts[0]` was swapped `karlach_scalp` → `_Fuse00_Yasha_ScalpMale` (`00083B:_Fuse00HairPack01.esp`) ahead of any facegen work, on the stated assumption that "facegen is authoritative, so the record edit is visually inert until the mesh carries the hair." That assumption is WRONG. The record copy was provably faithful — `FaceMorph`, `TintLayers`, `TextureLighting`, `FaceParts`, `Weight` all identical to the prior winner — and the swap alone still ruined the face.

**How to apply:** order is (1) build and verify the new facegen, (2) only then flip `HeadParts`. Both must be live together. Reverting the `HeadParts` list restores the face immediately; NPC appearance is not stored in the save, so loading after the fix is enough — no save surgery, no new game.

Corollary: an NPC's facegen can legitimately contain shapes no record produces (Kaidan's had hand-baked `karlach_hair`/`karlach_hair_2`). Never infer "the record edit is safe" from the record side alone — inspect the facegen.

Related: [[oes-permanent-visuals-via-skin]], [[facegen-diagnostics]]
