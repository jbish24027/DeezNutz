---
name: swap-must-carry-every-dependent-feature
description: HARD RULE - when swapping a core system (weather mod etc.) every feature that depended on the old one must work on the new one before the swap is called done
metadata:
  node_type: memory
  type: feedback
  originSessionId: ca7edc79-9d9f-4ed1-88fc-8d333eaa0988
  modified: 2026-10-13T09:13:22.165Z
---

When we switched to Picta, seasonal weather died: Picta's regions won with no season links and no
winter snow (Markarth rained at the end of December, found 2026-10-13). The risk was known in
[[picta-swap-assessment]] but the seasonal patch was never built, and the swap was treated as done.
The user was furious: a swap must be "flawlessly careful".

**Why:** the user relies on features like seasons silently carrying over. A known gap I don't close
turns into a broken playthrough they have to find themselves.

**How to apply:** before calling any swap finished, list every feature the old system fed (seasons,
interior twins, patches that mastered it), confirm each one works on the new system with a record
check, and either build the replacement in the same job or tell the user plainly that it is still
broken. Never let a known gap sit in a memory note only. See [[seasonal-weather-chain]].
