---
name: install-report-checklist-rerun-and-voicetype
description: "Every install report ends with a \"Tools to re-run\" list; dialogue mods get an NPC voice-type folder check (silent lines after re-voices)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 64398e23-949d-4466-8158-e760b57d088d
  modified: 2026-10-30T19:20:36.792Z
---

Adopted 2026-10-30 from Lewis's skills, as part of the user's "everything" pick in [[friend-deep-pass-20261030]].
Full checklist: `D:\1. MOD STUFF\authoria-repo\notes\installs-and-updates\INSTALL-CHECKLIST-tools-and-voice-types.md`.

**Why:** IVBOS re-voices and SkyPatcher voice changes move NPCs to another voice type, and a mod's lines in the old
`Sound\Voice\<Plugin>\<VoiceType>\` folder then play silent. The tool list stops the user missing a run.
**How to apply:** end every install/update report with "Tools to re-run: ..." (see [[mo2-hosted-tools-are-theirs-to-run]]);
for any mod with NPC dialogue, compare its voice folders against each speaker's winning Voice (plus the SkyPatcher layer).
