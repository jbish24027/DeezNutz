---
name: powershell-brackets-glob-trap
description: "PowerShell Copy-Item/Get-Content/Select-String silently glob [NoDelete] paths - use .NET File methods or -LiteralPath for AUTHORIA mod folders"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 72e75d16-bbcb-4543-974d-348e2dfb39de
  modified: 2026-08-11T11:44:33.980Z
---

PowerShell cmdlets (`Copy-Item`, `Get-Content`, `Select-String`, `Get-Item`, `Test-Path`) treat `[` `]` in paths as wildcard character classes. Half the AUTHORIA mod folders start with `[NoDelete]`, so these cmdlets silently match nothing - a "backup" Copy-Item produced a 0-byte file and an earlier one never created the file at all, while the success message still printed (2026-08-11).

**Why:** the cmdlet doesn't error; it globs. A backup that silently fails is worse than no backup because I then edit the live file believing I'm covered.

**How to apply:** for any path under `C:\1. AUTHORIA\mods\[NoDelete] ...` use `[System.IO.File]::ReadAllBytes/WriteAllBytes/Copy` (literal, no globbing) or pass `-LiteralPath` explicitly - or use the Bash tool, which doesn't glob brackets in quoted strings. ALWAYS verify a backup's byte size against the source immediately after creating it. Also: piping through `sed` to build a backup strips CRLF line endings (lost 138 bytes = 138 lines once); rebuild byte-faithfully via .NET instead. Related: [[never-override-explicit-choices]] (check MO2 closed before every write).
