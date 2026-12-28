---
name: nif-block-rewrite-and-reskin-toolkit
description: "I can now rewrite SSE NIFs at block level in Python - add/delete blocks, graft bone trees and shapes between meshes, and re-skin shapes with new weights; lives in _tools\\magic-pariah-mm-rig\\ (nifrw.py + graft.py), byte-exact round-trip proven 2026-09-03"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 8d6204d3-5065-49b7-8bd8-da1d0615990c
  modified: 2026-09-03T14:08:29.870Z
---

`C:\1. AUTHORIA\_tools\magic-pariah-mm-rig\` — the block-level NIF toolkit built for the
Magic Pariah / Meadowlark physics graft ([[magic-pariah-meadowlark-physics-graft]]).

- **`nifrw.py`**: `Doc(path)` loads a stream-100 NIF into raw blocks + string table; `tobytes()`
  re-serializes with a rebuilt header (byte-exact identity on OS-exported meshes); `slots(type,
  bytes)` knows every block-ref / string-index offset for NiNode, BSTriShape,
  BSDismemberSkinInstance, BSLightingShaderProperty (shader type comes FIRST, before the name),
  NiAlphaProperty, NiStringExtraData; `rebuild()` drops unreachable blocks and renumbers
  everything. Delete = detach from the parent's children list, then `rebuild()`.
- **`graft.py`**: `build_skin()` writes NiSkinData + a single-partition NiSkinPartition
  (identity vertex map, identity bone list, per-vertex f16 weights + u8 indices packed into
  the 40-byte vertex at offset 28 for the usual 0x5B layout) from a per-vertex {bone: w} map.
  `knn_transfer()` moves weights between meshes by nearest neighbour (numpy, k=8, inverse
  square distance). Copying a NiNode subtree between meshes is safe when both were skinned on
  the same skeleton — verify by comparing the per-bone bind transforms in NiSkinData across
  files (worst diff 0.0009 here) and by composing node world transforms.
- **`verify.py`** pattern: re-serialize byte-exact, all blocks reachable, no dangling refs,
  positions unchanged, NiSkinData == packed partition weights, PIL point-splat PNG coloured by
  dominant bone (render before trusting any skinning).
- Independent parser check: houseCARL `nif_inspect` (NiflySharp = BodySlide's own library) only
  sees active providers — stage a temp copy in MO2's `overwrite` folder, inspect, delete it.
- Companion tools: `tools\nifcheck\trishape_cut.py` ([[nif-triangle-cut-tool]]), the parser
  `_tools\ube-neck-pin\from-bodypin3\nifparse.py`, `tools\nifcheck\nifdump.py`.
