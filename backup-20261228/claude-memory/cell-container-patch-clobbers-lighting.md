---
name: cell-container-patch-clobbers-lighting
description: "A patch that overrides a CELL only to carry a REFR also wins the CELL's lighting fields — check them against the pre-patch winner before shipping"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 6a56bf85-b995-414d-b5a1-b0a8164cab48
  modified: 2026-08-02T09:27:45.171Z
---

To override a placed reference (REFR/PlacedObject), a plugin must also carry its parent CELL record — and that CELL override wins the cell's **own** fields too: `Flags` (HasWater), `ImageSpace`, `LightingTemplate`, and the whole `Lighting` substruct. A houseCARL-generated "load-order patch" can emit that parent CELL with vanilla values, silently reverting Lux / interior-overhaul lighting for that cell.

Found on `Authoria - Patch - Redcap Sleeping Giant Note.esp` (2026-08-02): it moved one note in RiverwoodSleepingGiantInn, but its CELL body carried vanilla `ImageSpace`/`LightingTemplate` and no `HasWater`, overriding Lux + Ivy Riverwood Overhaul + [[authoria-hotfix-delta-backup]]-era Reqtificated patches at override_depth 27.

**Why:** the intended change (a REFR position) is invisible in the CELL's own field diff, so the patch looks harmless and the lighting regression only shows in game.

**How to apply:** after restoring or generating any patch that overrides a CELL, read the CELL with `conflict_tree=true`, find the plugin that won it *before* yours, and align `Flags`/`ImageSpace`/`LightingTemplate`/`Lighting.*` to that winner. `bulk_apply` `CopyFrom` is refused on scalars and substructs ("not valid on scalar/substruct") — read the source values and `Set` them explicitly instead. Forwarding the whole CELL is wrong here: Mutagen models the child refs inside the CELL, so a whole-record forward drops your own REFR override.
