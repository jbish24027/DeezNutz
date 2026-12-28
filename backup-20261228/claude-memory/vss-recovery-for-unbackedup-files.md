---
name: vss-recovery-for-unbackedup-files
description: "C: has active Volume Shadow Copies — recovered an overwritten RaceMenu preset from them 2026-07-30; use VSS before declaring a clobbered file lost"
metadata: 
  node_type: memory
  type: project
  originSessionId: 856a6d64-9f5e-48b5-b106-921761a3ab94
  modified: 2026-07-30T12:39:48.412Z
---

Files created/edited between delta-backup bundles (see [[authoria-hotfix-delta-backup]]) have no
backup on D: — but C: keeps Volume Shadow Copies (observed 6 shadows spanning ~3 days, roughly
daily). On 2026-07-30 the user's `overwrite\SKSE\Plugins\CharGen\Presets\bish - breton.jslot`
(created 07-28, never backed up) was overwritten in RaceMenu; three prior versions were recovered
from shadows and the newest (07-29 06:20) restored, hash-verified.

**Why:** the overwrite folder (presets, generated output) is a blind spot between bundles; VSS is
the only recovery path for it and it worked.

**How to apply:** enumerating/reading shadows needs an elevated process (UAC) — script pattern:
`Get-CimInstance Win32_ShadowCopy`, `mklink /d` to each `DeviceObject`, copy the target path out,
log to a file the non-elevated session can read. Recovered versions + the bad overwrite are kept at
`D:\AUTHORIA 2.0 DELTA RECOVERY\bish-breton-vss-recovery-20260730\`. Shadows rotate out within days
— act immediately after an accidental overwrite.
