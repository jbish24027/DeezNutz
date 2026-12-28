---
name: synthesis-0366-net10-and-pin-semantics
description: "Synthesis 0.36.6 + .NET 10 SDK build stack, and what the Mutagen/Synthesis version pin modes actually mean"
metadata: 
  node_type: memory
  type: project
  originSessionId: d7a8227f-9c9f-4443-ba37-ea736b5ade36
  modified: 2026-08-27T20:45:07.012Z
---

Authoria's Synthesis was upgraded 0.35.5 -> **0.36.6** on 2026-08-27, and **.NET SDK
10.0.400** was installed alongside 6/8/9 (side-by-side, nothing removed). Synthesis
0.36.x retargets patcher projects to net10.0, so the .NET 10 SDK is mandatory from
this version on — without it every git patcher dies with `NETSDK1045`.

Install layout: `tools\Synthesis` holds the release binaries (19 files/folders from
the GitHub zip) PLUS user state that must never be overwritten on an update —
`PipelineSettings.json`, `GuiSettings.json`, `Data\` (per-patcher settings), `.git\`,
`logs\`. Upgrade = copy the zip's 19 entries over the top, leave the rest. 0.36.6
drops `BuildHost-netcore\...BuildHost.dll.config`; delete it as a stale leftover.
Backup of the 0.35.5 state: `backups\synthesis-0355-to-0366-20260827-163900`.

**Version pin semantics (non-obvious, cost a wrong conclusion once):**

- `Match` = use the versions **the patcher project itself lists**. It does NOT mean
  "match the installed Synthesis". Requiem-Experience is Match and therefore stays on
  its own Mutagen 0.34.1 / Synthesis 0.21.4 even under Synthesis 0.36.6.
- `Manual` (the profile-level pin, currently Mutagen 0.53.1 / Synthesis 0.35.5)
  overrides each patcher's listed versions. 8 of the 10 patchers follow it via
  `Profile`.
- Read `ListedVersions` vs `TargetVersions` in the Synthesis log to see which won.

Verified 2026-08-27 under SDK 10: all 10 patchers build in the configurations
Synthesis 0.36.6 actually uses, and the 8 profile-pinned ones also build cleanly if
ever moved to Mutagen 0.54.4 / Synthesis 0.36.6 / net10.0. No pin change is needed.

See [[mfo-follower-overhaul-install]] — its `MFO.Synthesis` patcher is what forced
this upgrade (it pins Synthesis 0.36.6 / Mutagen 0.54.4 / net10.0).
