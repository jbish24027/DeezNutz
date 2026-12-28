---
name: smp-hair-facegen-graft-tool
description: "2026-10-14: hairgraft.py puts an SMP hair into an existing facegen head nif without the CK, keeping face/record/head parts untouched; how a working physics bake is structured, the style guard, and the traps (TSOS/Men of Skyrim bakes are NOT the vanilla style their records claim)"
metadata:
  node_type: memory
  type: reference
  originSessionId: 8714b13a-8cba-4f6e-a284-eaf1cd40c73c
  modified: 2026-10-14T20:34:43.901Z
---

**User rule (2026-10-14, said hard):** "I did NOT say anything about changing faces. I ONLY want NPCs with
static hair to switch to their SMP hair equivalent if they have one." No face packs, no look changes.

**Tool:** `_tools\smp-coverage\hairgraft.py` (on `nifrw.py`) + driver `s13_graft_jobs.py` (per-NPC plan: which
bake shape, which SMP twin, companion pieces, per-NPC xml copy) + `hairgeo.py` (dynamic-shape positions,
"same silhouette" check) + `install_grafts.py` (copies the staged mod + the SMP-NPC crash fix into mods\,
registers both in the six non-Reforged profiles; refuses while MO2/game run). Staging lives in the session
scratchpad `staging\bulk-B`, `bulk-C`, `Authoria - SMP Hair Grafts` (pilot).

**What a working physics bake looks like** (measured on a jg1 SMP-FaceGen output vs its source hair nif):
the hair nif's physics bone NiNodes copied under the bake's `NPC Head [Head]` with identical local transforms;
the hair shape copied verbatim (geometry, BSDismemberSkinInstance -> root = BSFaceGenNiNodeSkinned, NiSkinData
skeleton xf and bind transforms unchanged) and renamed to the head-part EditorID; `NiStringExtraData`
`HDT Skinned Mesh Physics Object` = xml path on the root. Head/eyes/brows/tint untouched. Partition slots
31/41 -> 131/141 in the bake. The bake's own hair textures are kept; the SMP nif's shader/alpha are used.

**Engine/format facts learned:**
- SSE skinned BSTriShape/BSDynamicTriShape store Data Size 0 and NO triangles in the shape; geometry sits in
  the NiSkinPartition. BSDynamicTriShape tail = Particle Data Size (u32, 0) + Vertex Data Size (u32) +
  float4 x nvert head-space positions. nifrw.parse_shape_hdr keeps all of that raw in 'tail' (fine for copies).
- KS Hairdos SMP ships hair.nif (tagged) + hairHL.nif (same geometry, skinned to the physics bones, NO tag,
  rides along) + VirtualHead.nif (341-vert collision proxy, no shader). KS xmls name the shapes
  (`KSSMP_Cola`, `KSSMP_Cola_HL`, `VirtualHead`), so the graft writes a per-NPC xml copy with the bake's
  shape names and grafts VirtualHead as an extra shape. VHR xmls name bones only.
- The nif `NPC` node (no trailing space) is a skeleton node: treat as standard or the bone walk duplicates.
- TSOS Refined / Men of Skyrim Refined bakes point their HDPTs at vanilla hair paths but the baked geometry is
  something else (empty = bald looks; 7k-14k-vert custom cuts; world-space positions). Record model path is
  NOT proof of style. Guard: bake hair must be an exact static copy (vertex count) or pass the silhouette
  test (1-unit voxels, >=95% of bake voxels within one cell of the twin and >=90% the other way). Calibrated:
  SAME pairs 0.96-1.00/0.91-1.00, DIFF pairs 0.88/0.86-0.98. Bakes with mean z > 50 are world space; subtract
  the composed head node position before comparing.
- Full run 2026-10-14: 4,546 NPCs grafted (2,050 named + ~2,500 unnamed), 4,581 files, 2.2 GB, staged in
  scratchpad `staging\final\Authoria - SMP Hair Grafts` (+ `SMP-NPC crash fix` beside it). Skipped: ~620
  bakes whose hair is not the record's style (TSOS/Men of Skyrim men), ~145 bald-by-design, ~40 no twin.
  INSTALLED 2026-10-14 15:26 (user chose grafts over wigs): mod `Authoria - SMP Hair Grafts` at top priority
  (right under Testing_separator) + `SMP-NPC crash fix` above FSMP, both registered in the 6 non-Reforged profiles
  (modlist backups `.bak-smphair-20261014-1526`). houseCARL facegen check now reports SPLIT_BAKE for every grafted
  NPC (mesh from the graft mod, tint from the original) - EXPECTED and benign, the mesh is the same bake with the
  hair swapped; do not 're-place both halves'. In-game test still owed. Grafted list: `SMP-HAIR-GRAFTED-NPCS-20261014.txt`. `SMP-NPC crash fix` (jg1, file 389370) downloaded and staged - required.

**How to apply:** rerun `s13_graft_jobs.py <staging> --bucket B` / `--bucket C` after any face-source change
(NPC Plugin Chooser rerun, new overhaul), then `install_grafts.py <staging mod> --apply` with MO2 closed, THEN
`s15_model_twins.py <staging> --apply` (2026-10-14 16:09 CTD on Fralia: bucket-C grafts need the SMP twin at the
head part's static model path, see [[fsmp-facegen-model-bones-must-match-graft]]).
Related: [[smp-hair-outfit-coverage-scan-20261014]], [[npc-headpart-facegen-must-match]],
[[nif-block-rewrite-and-reskin-toolkit]].
