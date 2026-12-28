---
name: pgpatcher-set-mods-dialog
description: "PGPatcher's Set Mods dialog: checkbox = mod has parallax/CM textures (auto), and checked rows sort ABOVE unchecked ones, so visual position is NOT MO2 order"
metadata:
  node_type: memory
  type: reference
  originSessionId: 8e70447e-0cc7-4236-aa5a-200ef768734f
  modified: 2026-08-28T08:33:03.084Z
---

Verified 2026-08-28 by matching every visible row against the active profile's modlist.

Three things about the dialog that are not obvious from looking at it:

1. **The checkbox is not a priority control.** It marks whether PGPatcher detected parallax or
   complex-material textures in that mod — the same rows that have a value in the Shader column.
   Every unchecked row had an empty Shader column: FWMF maps, generated outputs, UI, cubemaps,
   NPC merges, BodySlide outputs. Nothing for PGPatcher to source, so unchecked is correct for
   them and there is no reason to tick one by hand.

2. **The list sorts checked-first, then unchecked.** Within each group the order is exact MO2
   priority (top = MO2 winner, zero inversions on both groups). But the two groups INTERLEAVE in
   MO2 — measured spans were MO2 #88..#4011 for checked against #24..#224 for unchecked. So the
   unchecked block sitting under the red "Losing Mods on Bottom" banner does NOT mean those mods
   lose to everything above. Never read a mod's conflict standing off its position in this dialog.

3. **"Lock to MO2 Loose File Order" should stay ticked.** It makes the hand-curated MO2 order the
   single source of truth, so there is nothing to hand-sort and the ordering survives a re-run
   after any mod-order change. This matches [[never-run-loot-manual-order]].

**How to apply:** when the user opens this dialog, verify by name-matching rows against the active
profile's modlist rather than eyeballing — a screenshot only shows part of a scrollable list, so say
which rows were actually checked. Purple rows are mods PGPatcher has not seen before; with the lock
on they are placed automatically. PGPatcher itself is theirs to launch, per
[[mo2-hosted-tools-are-theirs-to-run]]. Related: [[tool-output-awareness]].
