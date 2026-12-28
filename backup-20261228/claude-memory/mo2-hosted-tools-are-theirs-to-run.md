---
name: mo2-hosted-tools-are-theirs-to-run
description: "HARD RULE: never run ParallaxGen/PGPatcher or any generator that must launch THROUGH MO2 — prepare the inputs, then hand off"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8e70447e-0cc7-4236-aa5a-200ef768734f
  modified: 2026-08-28T10:14:23.365Z
---

2026-08-28, stated plainly mid-task: "dont run pg patcher for me, it needs to open through mo2."

Never invoke ParallaxGen / PGPatcher on my own. The same goes for every other generator whose
output is only correct when it runs inside MO2's VFS: DynDOLOD, TexGen, xLODGen, Synthesis,
the Reqtificator, BodySlide, Pandora, and the UBE converter.

**Why:** these tools read the merged virtual Data folder, not `mods\`. Launched from my shell they
see a different (or empty) view of the load order and write output built from the wrong inputs —
which then wins the VFS and silently poisons the build, exactly the trap in
[[stale-duplicate-output-mod-trap]]. The user launches them from MO2's executables dropdown, where
the VFS is live. This is also a preference, and per [[never-override-explicit-choices]] the reason
does not need relitigating.

**STANDING REFUSAL — do not ask them to run one either.** 2026-08-28, angrily, after I put a
DynDOLOD re-run in an action list: "i never fucking said we could run dyndolod. in fact in a
previous thread i said i refuse to fucking run those tools right now." They had said this before
and I did not have it written down. So: a generator run is NOT an action item, NOT a suggestion,
and NOT a recommendation until they raise it themselves. Do not soften it into "when you next
run X" or "worth a re-run at some point" either.

**BROKEN AGAIN 2026-08-28, same day:** "I AM NOT FUCKING RERUNNING DYNDOLOD YET IVE TOLD YOU FOUR
TIMES." I had correctly recommended NOT running PGPatcher — then closed with the bullet "roll it
into your next ParallaxGen pass, then DynDOLOD after it." That is the softened form this memory
already forbids, and burying it in an action list made it worse. **A generator name may appear in
an explanation of why something looks the way it does. It may NEVER appear in an action list, a
"left for you" section, or a next-steps bullet — not as a deferral, not as a conditional, not as
"whenever you next".** The cascade fact (PG regenerates PGPatcher.esp, which DynDOLOD masters) is
an argument for leaving things alone, never a schedule.

**How to apply:** do all the preparation — install mods, author patches, fix inputs, verify MO2 is
closed before writing — then solve the problem INSIDE what is already built. If something genuinely
cannot be fixed without a generator run, say that plainly as a fact and lay out the trade-offs of
living with it, then stop; the decision to run it is theirs to raise, not mine to prompt. This is
the explicit carve-out to [[helper-scripts-are-mine-to-run]]: houseCARL calls, Python helpers and
diagnostics stay mine, but anything launched through MO2 is theirs. Never offer to run one "just to
check". Related: [[never-launch-mo2-or-game]], [[never-override-explicit-choices]],
[[stay-on-the-asked-task]], [[tool-output-awareness]], [[ask-before-batch-load-order-writes]].
