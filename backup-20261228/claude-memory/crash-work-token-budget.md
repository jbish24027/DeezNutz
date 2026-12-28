---
name: crash-work-token-budget
description: "User feedback 2026-10-12: 'you're using too many tokens on this gpu crash thing' - stop deep-diving the nvgpucomp64 crashes; give the cheap practical steps and move on to the mod work"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e4556cce-f5d1-44c7-8bc9-e39b38c252f1
  modified: 2026-10-12T10:42:15.268Z
---

**Rule:** the GPU/driver crash investigation is capped. No more workflows, dump analysis, blob tests or skeptic panels on
it unless the user asks. Offer the cheap steps once (driver update, Landscape Seams off, the hardware note already on
record) and continue with the install plan and the friend's picks.

**Why:** after three crashes I ran two multi-agent workflows plus hand analysis; the user said "you're using too many
tokens on this gpu crash thing" (2026-10-12, right after I launched a third workflow with a 3155-blob hardware test).
The findings are already recorded in [[authoria-machine-instability-14900k]], [[bottled-107-lod-shadow-crash-trigger]]
and [[crash-dump-analysis-toolkit]].

**How to apply:** if it crashes again, note the facts in two lines (module, time, what preceded it) and the one next
step. Spend tokens on what the user asked for next, not on proving the diagnosis.
