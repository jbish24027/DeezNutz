---
name: fsmp-facegen-model-bones-must-match-graft
description: "HARD-WON 2026-10-14: FSMP CTD (hdtsmp64 generateMeshBody, Fralia Gray-Mane) - a grafted SMP facegen hair crashes when the hair HEAD PART's model nif is a static copy with fewer bones than the grafted shape; FSMP takes facegen bone names from the model, slots past it stay garbage. Fix = twin copy at the static model path (s15_model_twins.py); absent/dummy model paths are safe"
metadata:
  type: project
  originSessionId: 9ea48bf9-1d17-4b25-83ac-9412930d4137
  modified: 2026-10-14T20:43:55.282Z
---

**Crash:** 2026-10-14 16:09, first in-game test of the SMP hair grafts. hdtsmp64.dll (FSMP 3.5) in
`SkyrimSystemCreator::generateMeshBody` building the per-NPC xml `facegeom\Skyrim.esm\00013B9C.xml`,
shape `BloomWomenFrailaVaporMH` (Fralia Gray-Mane): `skinInstance->bones[i]` was a non-null garbage pointer
(0x0003000200010000 = index data) and `node->AsNode()` faulted. Bone lists in the grafted nif were correct.

**Mechanism (FSMP source, ActorManager::Skeleton::processGeometry):** for every facegen geometry the engine
loads the HEAD PART RECORD's model nif. FSMP takes bone names 0-7 from the game's facegen extra data (FMD,
filled from that model) and bones 8+ from that model's own first geometry; a bone it cannot name is skipped and
its slot keeps whatever the engine left ("FaceGen > 7 leaves garbage"). Fralia's hair HDPT
(`BloomWomenFrailaVaporMH`, NPC Appearances output) points at Bloom's PRIVATE static copy
`actors\character\Blooms Orc Women\Hair\Vapor.nif` (2 bones, 14,511 verts) while the graft put the KS SMP
Vapor (10 bones, 19,185 verts) in the bake -> 8 slots garbage. The per-NPC facegen xml is only read on the
"facegen clone" path, which runs when some part has NO loadable model - the grafted `VirtualHead` shape (no
HDPT) is what triggers it, so the crash fires exactly on KS-style grafts whose hair model is a short static nif.

**Safe classes:** model path = the SMP twin itself (s13 bucket B, 4,497 of 4,546 grafts; VHR wins vanilla
paths) and model path absent/dummy (engine loads nothing, FSMP resolves bones from the facegen clone - 41 rows,
e.g. Cuyima 3DNPC "cuyXHairHP"). **Unsafe:** static copy present at a different path (25 NPCs, 40 files:
Bloom women, Irileth/Ria/Svana etc. WeelBones packs, Foamimi Glenmoril, Gonz Stonehills, Val Serano Arlin...).

**Fix (staged 16:33, INSTALLED 2026-10-14 ~16:50 with MO2 closed; 40 files byte-verified, VFS winners confirmed; in-game test owed - walk past Fralia in the Whiterun market):** `_tools\smp-coverage\s15_model_twins.py <staging>
[--apply]` - for every bucket-C graft, copies the SMP twin to the static model path (main hair + grafted HL
companions) inside `Authoria - SMP Hair Grafts`, verifies bone lists equal the bake's, and STRIPS the
`HDT Skinned Mesh Physics Object` tag from the copy when the graft added VirtualHead (so only the per-NPC xml
system is built - keeping the tag would make FSMP build a second system on the same bones from the pack's own
xml). VHR/Tullius-style (bone-only xml, no VirtualHead) copies keep the tag. Report:
`scratchpad\staging\model-twins\model_twins_report.csv`. Non-grafted NPCs sharing the path (Gorza) are fine:
their 2-bone bake only reads FMD slots 0-1.

**Why:** the graft validated the bake against the twin but never checked what the HDPT record's model path
resolves to; FSMP's facegen skinning depends on that model, not on the bake.

**How to apply:** after every s13 rerun, run s15 into the same staging and install both (install_grafts.py does
not know about s15 yet). Any new SMP head-part bake: the record's model nif must carry the same bone list as the
baked shape, or be absent. Related: [[smp-hair-facegen-graft-tool]], [[smp-hair-outfit-coverage-scan-20261014]].
