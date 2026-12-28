---
name: restart-bsod-amcache-hive-20261213
description: "Blue screens during Restart on 12-12 and 12-13 (0x50 in nt!CmpCheckRegistry2) = Windows choking on a damaged app-compat registry file, almost certainly Amcache.hve; fix (rename it aside, elevated) offered 12-13, not yet done"
metadata:
  node_type: memory
  type: project
  originSessionId: d5501824-a9b1-4727-b4f3-2878f317acf4
  modified: 2026-12-13T12:20:38.103Z
---

**2026-12-13:** user reported "computer keeps not restarting correctly". Event log: Restart clicked 12-12 18:55 and 12-13 07:11, each followed by bugcheck 0x50 at the same code offset (also 11-28 10:27). Normal shut-downs and the 12-09 / 12-10 restarts were clean.

Dump `C:\Windows\Minidump\121326-12906-01.dmp` (copied out with one UAC click via elevated robocopy, then cdb unelevated): `AV_R_(null)_nt!CmpCheckRegistry2`, stack NtLoadKeyEx -> CmLoadAppKey -> CmpInitHiveFromFile -> CmCheckRegistry. Stack leftovers read `...INDOWS\a...` and `...ache.hve` = my inference `C:\Windows\appcompat\Programs\Amcache.hve` (folder is access-denied unelevated, so file state not yet seen). Same spot every time = one damaged file, not the random hardware pattern in [[authoria-machine-instability-14900k]]; the damage itself probably came from an earlier crash (my guess).

**Fix DONE 12-13 (user said yes, one UAC click):** Amcache.hve (11,272,192 bytes, written 07:08:53, 3 min before the crash) + .LOG1/.LOG2 renamed to `*.bad-20261213` in the same folder; file was not locked. Windows rebuilds it. **Restart test by the user owed**; if restarts stay clean for a couple of weeks the .bad files can go (ask first). To undo: rename them back, elevated. Zero-fill scan after both crashes: clean.

**How to apply:** dumps in C:\Windows\Minidump are readable only after an elevated copy; the user is fine clicking one UAC prompt when asked first.
