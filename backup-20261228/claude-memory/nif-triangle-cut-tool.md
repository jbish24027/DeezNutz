---
name: nif-triangle-cut-tool
description: "I can delete geometry from a Skyrim mesh in code - tools\\nifcheck\\trishape_cut.py drops triangles and leaves vertices, so BodySlide slider data stays valid; built 2026-08-28 for the Katari neck"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 4be3c88e-86e3-42d9-a55d-f0a27d19ddb5
  modified: 2026-08-28T14:42:53.483Z
---

`C:\1. AUTHORIA\tools\nifcheck\trishape_cut.py` — remove geometry from a mesh without OutfitStudio.

**The trick: drop TRIANGLES, keep VERTICES.** An orphaned vertex is never rasterized, so the
visual result is identical to a real delete, but:
- BodySlide `.osd` slider data is indexed by vertex, so it stays valid — cut the ShapeData
  reference mesh and a rebuild keeps the change;
- the edit is tiny and a `.bak` restores it exactly;
- no vertex compaction, no skin-weight rebuild, no tangent recompute.

Two lanes, both round-trip **byte-identical** on an empty drop set (always run that check first):
- `cut()` — skinned shapes: rewrites only the NiSkinPartition block (per-partition `nt`, `tris`,
  `tris_copy`), patches that block's size in the header size table. The BSTriShape header needs no
  edit because skinned SSE meshes carry 0/0/0 there.
- `cut_static()` — unskinned (ground/inventory) shapes: geometry is in the BSTriShape itself, and
  **`dataSize` spans vertexData AND triangles**, with a 4-byte tail after them. Get the header
  length from the parse (`vbuf_off - base`), not from `block_size - data_size`.

**`_0` and `_1` MUST get an identical triangle set** — they are morph targets for one index
buffer. Compute the drop set once (union across files if a rule is position-based) and apply it
everywhere; a per-file z-cut silently produces different sets.

Companions: `islands()` / `static_tris()` return connected components, which is how you find a
discrete piece (a collar, a strap) to remove. `_tools\katari-neck\` has the worked example —
`neckpick.py` picks by island size + height with assertions that fail loud if the mod updates,
`apply_cut.py` / `apply_cut_extra.py` apply it with backups.

**Identify before you cut.** Shape NAME lies: `_Fuse00_Katari_ColNeck` was an 81-vert SMP
*collision* proxy (`per-triangle-shape` + `<tag>ColNeck</tag>` in the SMP xml), not the collar —
deleting it would have broken the dress cloth collision. An EMPTY texture set is the tell for a
collision proxy. The real collar was an island inside the jacket shape. Render before deciding:
`nifparse.load_mesh` positions → a point-splat PNG per island → Read it. Related:
[[ube-outfit-lane-architecture]], [[desktop-gui-automation-capability]].
