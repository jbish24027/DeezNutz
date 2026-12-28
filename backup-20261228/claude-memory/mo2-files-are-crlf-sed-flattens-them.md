---
name: mo2-files-are-crlf-sed-flattens-them
description: MO2 writes modlist/plugins/meta files as CRLF; sed -i silently rewrites every line to LF
metadata: 
  node_type: memory
  type: feedback
  originSessionId: ecfd8312-54e9-4c61-87d0-670199d787d9
  modified: 2026-08-23T15:54:17.996Z
---

Every MO2-authored text file in Authoria is **CRLF**: `modlist.txt`,
`loadorder.txt`, `plugingroups.txt`, and every mod's `meta.ini`.

**EXCEPTION, learned the hard way 2026-08-25: `plugins.txt` is NOT always MO2's.**
On a profile with local settings the GAME owns that file and rewrites it in **LF**,
with the header `# This file is used by Skyrim to keep track of your downloaded content.`
(MO2's own copy carries a different header and is CRLF). I "fixed" a profile's LF
plugins.txt to CRLF as a consistency repair; the next launch reverted it byte-for-byte.
**Read the header line before deciding a file's format is wrong** — if Skyrim wrote it,
LF is correct and there is nothing to fix. Do not manage that file's line endings.

`sed -i` strips the CR from every line. A one-line insert then shows up as a
whole-file rewrite — 4197 lines "changed" instead of 1. MO2 still reads the file
(Qt accepts both), so nothing visibly breaks, which is exactly why it slips past.

**Why:** it destroys the ability to diff an edit against a backup, which is how I
verify every load-order write here. It also silently reverts the moment MO2 rewrites
the file, so the damage is invisible in both directions.

**How to apply:**
1. Never trust `head -c N | grep $'\r'` to detect line endings — it gave a false
   "LF" on a file that was CRLF throughout. Count bytes instead:
   `python -c "d=open(p,'rb').read(); print(d.count(b'\r'), d.count(b'\n'))"`.
   Equal non-zero counts = CRLF.
2. After ANY `sed -i` on an MO2 file, re-convert to CRLF and re-diff against the
   backup. The diff must show only the intended lines.
3. Byte-size delta is the cheapest confirmation: one inserted mod line should be
   exactly `len(name) + 2`.
4. Prefer a Python byte-level edit over `sed -i` for these files.

Related: [[ask-before-batch-load-order-writes]], [[bash-tool-double-backslash-collapse]],
[[powershell-brackets-glob-trap]], [[authoria-hotfix-delta-backup]].
