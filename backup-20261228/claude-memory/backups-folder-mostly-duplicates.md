---
name: backups-folder-mostly-duplicates
description: "Authoria backups/ folders are copies of live mod folders, so nearly all of them are pure duplication — diff against mods/ before keeping or deleting"
metadata: 
  node_type: memory
  type: project
  originSessionId: aaec0445-5c8a-49ca-ad1f-6c40250dd080
  modified: 2026-08-20T16:54:46.085Z
---

`C:\1. AUTHORIA\backups\<label>-<date>\` holds session scratch backups. Each subfolder is named
after a real mod in `mods\`, so redundancy is measurable: index `mods\` by
`filename|size` (~735k entries, ~20s) and compare.

**Measured 2026-08-01 across 21 backup folders / 31.0 GB:** only **41 files (8.5 MB)** existed
nowhere in the live `mods\` tree. Another 124 files (383 MB, in `ube-outputs-state-20260731` and
`clearance-20260731`) were same-path-but-different-size — genuinely superseded earlier versions.
Everything else was byte-identical to what MO2 was already serving. Deleted 19 folders / 30.1 GB;
kept `neckbib5-20260801` (newest, matches live) and `_superseded-uniques-20260801` (the 163
preserved files).

Note the two comparisons disagree and you need both: same-relative-path-within-same-mod catches
superseded versions, name+size-anywhere catches truly-orphaned files. A name+size match in a
different mod can be a false "not unique", so run the path-relative pass on any folder before
deleting it.

**Update 2026-08-20 (approved cleanup):** pruned again — all entries dated 07-31→08-15 went to
the Recycle Bin (incl. `neckbib5` and the `_superseded-uniques-20260801` vault of Aug-1 unique
files — 19-day-old superseded UBE-era outputs, judged dead ends; user was told it's the vault and
can restore from the bin). Kept the six 08-16→08-18 entries whose in-game tests were still
pending (lydia x2, serana-face-wire, veldun-preupdate, devotion-preupdate-0818, willow-dynamicwind).
See [[authoria-cleanup-20260820]].

**Why:** a backup that is identical to live has zero rollback value — it only looks like safety.
The instinct to keep 31 GB "just in case" was protecting 8.5 MB. See also
[[vss-recovery-for-unbackedup-files]] for the real blind spot, which is `overwrite\`.
**How to apply:** before keeping or deleting anything under `backups\`, diff it against `mods\`
and copy out only the files that differ. Report the unique-byte count, not the folder size.
