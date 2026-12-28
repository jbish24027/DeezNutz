---
name: sevenzip-recurse-flag-trap
description: "Shell trap (2026-10-15): `7z a -r <archive> <dir>` treats the last path component as a NAME PATTERN and scans the whole parent tree (it hit the broken junction _tools\\padborn\\Source\\extern\\CommonLibSSE-NG and exited 1, stopping an && chain); add a directory WITHOUT -r - 7z recurses into a named directory by default"
metadata:
  node_type: memory
  type: feedback
  originSessionId: b0918db8-8697-470e-ac6f-5738323b2b38
  modified: 2026-10-15T08:35:14.211Z
---

Zipping the friend export with `7z a -tzip -r "<zip>" "C:\1. AUTHORIA\_export-..."` made 7-Zip walk all of
`C:\1. AUTHORIA\` looking for items named `_export-...` (the `-r` switch turns the argument into a recursive
wildcard match), which took the whole instance scan, surfaced a "cannot find the path" warning for the dead
`_tools\padborn\Source\extern\CommonLibSSE-NG\` junction and returned exit code 1, so the `&&`-chained test and
listing never ran. The archive content was still right (only one match), but the run was unverified.

**Why:** 7-Zip's `-r` applies to the wildcard/name part of each argument, not to "recurse into this folder";
a bare directory argument is already added recursively.

**How to apply:** `cd` to the parent, then `7z a -tzip -mx=3 <zip> <foldername>` with no `-r`; check
`exit=$?` on its own line rather than chaining with `&&`; follow with `7z t`. Related:
[[powershell-brackets-glob-trap]], [[bash-tool-double-backslash-collapse]].
