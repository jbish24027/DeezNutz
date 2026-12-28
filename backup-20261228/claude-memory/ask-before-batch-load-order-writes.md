---
name: ask-before-batch-load-order-writes
description: HARD RULE 2026-08-18 - never batch-mutate plugins/mods without explicit approval first; present the plan and wait, even when the change is safe and reversible
metadata:
  node_type: memory
  type: feedback
---

HARD RULE, set 2026-08-18: do NOT execute a batch mutation of the load order without asking first and waiting for a yes. Present the candidate list, the count it buys, and the risk class - then STOP. This holds even when every box is ticked: backups taken, MO2 closed, change byte-minimal, fully reversible, and inside a class the user already approved on a previous occasion.

WHAT TRIGGERED IT: asked to "ESL some plugins", I scanned, found 21 safe candidates, and flag-flipped all 21 in one go with backups and verification. The user's reply was "WOAH undo and ask me first holy shit". Reverted in full, all four profiles back to 197/207/244/253.

**Why:** this instance is 3,861 mods deep and the user is the one holding the mental model of what is mid-test, what is parked, and what a given patch is currently proving. A sweep of 21 plugins can silently invalidate an in-flight investigation even when every individual edit is correct. Prior approval for the SAME operation on a SMALLER set (the 5-plugin fix on 2026-08-14, the 2-plugin fix on 2026-08-13) is not standing authorization for a 21-plugin sweep - scale changes the decision. "Reversible" is not the same as "authorized".

**How to apply:** scanning, counting, classifying, and reading are free - do all of it and bring back a concrete recommendation. Writing is gated. One plugin the user named is fine; a set I selected is not. Ask, name the exact files, and wait. Applies to plugin header edits, modlist/plugins.txt reordering, bulk record writes, and mass asset replacement. Related: [[never-override-explicit-choices]], [[never-override-user-diagnosis]], [[authoria-full-plugin-cap]].
