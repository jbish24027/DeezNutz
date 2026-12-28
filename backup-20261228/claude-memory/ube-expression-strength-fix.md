---
name: ube-expression-strength-fix
description: "EFA cannot be ported to UBE and mostly needn't be - UBE beats it on most morphs; built a multiplier fix 2026-08-28"
metadata: 
  node_type: memory
  type: project
  originSessionId: 6dd34dd2-a4d9-48b7-8c2e-9d18ad31e372
  modified: 2026-08-28T15:15:53.931Z
---

**EFA cannot be made to work on UBE by installing anything.** EFA is authored for the
996-vertex vanilla head; UBE's is 11,498 verts and a different sculpt. EFA's own Nexus page
says non-vanilla meshes need a third-party patch the author does not supply. No EFA-for-UBE
port exists on Nexus under any search phrasing (checked 2026-08-28). MFEE cannot bridge it
either — it is add-only, in a namespace no game event (dialogue, combat, Conditional
Expressions, MFG) can reach, by its author's explicit statement. The 97-morph
`UBE_Morphs_Extended` pack already in the list does re-create the full expression set in UBE
topology, but it is stuck behind the `mfee` console verb and is useless for this.

**The surprise: UBE is not weaker than EFA.** Measured every morph on both, normalised for
head size. Median UBE/EFA ratio ~0.9, and UBE is *stronger* on anger (1.9-2.2x), puzzled
(1.8-2.7x), squint (2.2x), brow-in (1.9x), disgusted and fear. On "how much of the face
moves" UBE wins most expressions and nearly all the brows. **A straight EFA port would make
several expressions worse** — don't do it. Cherry-picking is the only sane transfer route,
and it needs Blender TRI Tools by jg1 (v1.1, 2022, Blender 3.2/2.79 only); PyNifly handles
current Blender but has no cross-topology transfer. Neither Blender nor Outfit Studio is
installed on this machine.

The real gaps are narrow: eyelid gaze-follow (0.17-0.23x), surprise (0.23-0.45x), happiness
(0.39-0.65x), brow-raise, and a few phonemes.

**Built `Authoria - Fix - UBE Expression Strength` (2026-08-28), live in all six profiles.**
Raises only those morphs' multipliers via [[tri-morph-multiplier-lever]]. Source files are
the copies from `Ultimate Body Enhancer - No Combat Expressions` (the load-order winner), so
NCE's settings survive; `CombatAnger`/`CombatShout` are frozen and never written. Every
boost capped at EFA's own reach x1.1. Must load **above** NCE, which stays above base UBE.
Only affects UBE-race actors — in this list that is the player, Lydia and Serana.

Cannot be fixed by scaling (no delta data at all): brows on blink, brows on look up/down,
and 43 of the 49 morphs on UBE's eye mesh. UBE's eye tri was deliberately left out of the
fix — boosting its Look morphs moves the eyeball and changes where characters appear to look.

**NCE gap worth knowing:** it zeroes `CombatAnger` on head, brows and lashes but **not on
the mouth** (mult 0.000006066, 6132 live deltas). So UBE actors still make a combat-anger
mouth shape with no matching face. Reinforces turning Conditional Expressions' combat
expression off — see [[cee-install-plan]].
