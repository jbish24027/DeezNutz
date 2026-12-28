---
name: master-dependent-scan-and-verify
description: "HARD RULE: after disabling/removing any plugin, run a WHOLE-ORDER housecarl_check_errors for missing masters — and find dependents by parsing TES4 headers, never by grepping the first 64KB for the master's name"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: af6aa49d-d305-48a0-b012-839b37f3a715
  modified: 2026-08-27T19:21:45.457Z
---

Two failures, both hit live on 2026-08-27 during the Sacrilege→Everdamned swap, both of which let a
**game-start blocker** reach the user ("The masters for some plugins are not enabled").

**1. A text grep is not a dependent scan.** A subagent enumerated Sacrilege's dependents by ASCII-
searching the first 64KB of every plugin for `Sacrilege - Minimalistic Vampires of Skyrim.esp` and
reported "exactly 3 hits" with confidence. It **missed a 4th** — `Authoria - Patch - Reqtificator
Masterlist Relief.esp`, which declared it as master #0x2F. A proper recursive walk parsing each file's
**TES4 header MAST subrecords** found it immediately (script pattern: read 64KB, check `TES4` magic,
read HEDR size at offset 4, walk subrecords from offset 24 collecting `MAST`). Always parse the header;
never trust a string search. Scan **recursively** (`os.walk`), not just mod-folder roots.

**2. Scoping check_errors to your own new patch proves nothing about the order.** I ran
`housecarl_check_errors plugins=["<my new patch>"]`, got "0 dangling · 0 missing masters", and called
the install verified. The break was in a **pre-existing** plugin I never touched. **After any plugin is
disabled or removed, run `housecarl_check_errors` with NO `plugins=` scope** and read the
`missing master(s)` count for the whole order — that is the crash predictor. Expect thousands of
pre-existing `dangling ref` entries (vanilla `Skyrim.esm` alone contributes ~hundreds: `CWTestHold`
worldspace, Region records); those are noise. **`0 missing master(s)` is the line that matters.**

**Repair recipe when a kept plugin masters a removed one:** if its only tie is a worthless record,
`housecarl_remove_record target=<plugin> in_place=true acknowledge=true` drops it and **auto-prunes the
orphaned master**. But houseCARL **refuses to re-serialize while the master is missing** ("can't resolve
the references into it") — so temporarily re-enable the removed mod+plugin in the profile
(modlist.txt `+`, plugins.txt `*`, loadorder.txt line), do the removal, then revert those three lines.
houseCARL re-reads the profile fresh each call, so no restart is needed.

**Why:** the swap itself was correct and fully verified in isolation; the miss was a *coverage* gap in
how dependents were found and how the result was checked. A scoped pass can only ever confirm the thing
you built, not the order you changed.
**How to apply:** dependent scan = TES4-header parse, recursive. Post-removal verification = unscoped
`check_errors`, look at missing-masters. Do both before telling the user it's safe to launch.

Related: [[everdamned-install-plan]] [[plugin-census-wrong-while-mo2-open]]
[[reqtificator-254-master-cap]] [[authoria-hotfix-delta-backup]]
