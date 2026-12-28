---
name: hand-written-esp-needs-form-44
description: A hand-rolled TES4 writer leaves header form version 0 and MO2 calls it an Oldrim form 43 plugin - stamp 44 at offset 20
metadata: 
  node_type: memory
  type: feedback
  originSessionId: c9eb9fab-2e2b-4e07-8e13-1980300e47d1
  modified: 2026-08-19T08:12:22.615Z
---

A plugin written by a hand-rolled binary TES4 writer (see
[[bulk-esp-by-verbatim-record-copy]]) lands with **form version 0** in its TES4 header, because the
8 header bytes after the FormID are easy to zero-fill. MO2's plugin check then warns "not form 44 …
made for Skyrim LE (Oldrim)". The warning is misleading: only the header stamp is blank. Records
copied from a real source keep their own form 44, so the data is genuine SSE format.

Hit 2026-08-18 on the two Requiem clothing patches from the Ninirim / Cute Adventurer install.

**This is NOT a houseCARL trait** — an earlier note blamed houseCARL, but its own authored patches in
this order all measure form 44. Only the hand-written files were affected.

**Why:** the warning fires on every launch and reads like a broken mod, so it costs a diagnosis each
time until the stamp is fixed.

**How to apply:** in the writer, the TES4 record header tail is
`timestamp(2) + versionControl(2) + formVersion(2) + unknown(2)` — pack `44` into the third field
rather than zero-filling all eight bytes. Equivalent post-hoc fix: write the uint16 at **file offset
20**. Two bytes, no relayout, no record touched, save-safe. Do NOT use the Creation Kit re-save the
MO2 message suggests — it rewrites the whole plugin and risks far more than it fixes.

Neighbouring offset worth not confusing: **offset 8** = flags dword, where `0x200` is the ESL/light
bit ([[authoria-full-plugin-cap]]). Both are single-field header edits, both save-safe.

Verify with `od -An -tu2 -j20 -N2 <plugin>` after every write.
