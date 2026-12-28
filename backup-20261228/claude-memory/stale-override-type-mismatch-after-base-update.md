---
name: stale-override-type-mismatch-after-base-update
description: "HARD-WON 2026-09-26: a base mod update that REUSES a FormID for a different record type turns every older patch's override of that ID into a type-mismatched override (TexGen/DynDOLOD 'Record [ARMA] is being overridden by record [ARMO]', CTD-class); Einar Wardrobe 5.5 vs its UBE patch and our Masterlist Relief patch; fix = drop the stale override record"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 44b7cfb5-b3c6-4d20-af39-2729433b285f
  modified: 2026-09-26T10:37:00.271Z
---

**Seen 2026-09-26 (TexGen refused to continue):** `Record [ARMA:FE26A804] in file DD - Einar Wardrobe.esp is being
overridden by record [ARMO:FE26A804] in file DD - Einar Wardrobe UBE patch.esp`. Cause: `DD - Einar Wardrobe.esp`
was updated to 5.5 on 2026-07-15 and its author REUSED local ID 0x804 - it was the belt ARMO `aaa_EinarWardBelt`,
in 5.5 it is the ARMA `aaa_OBJidunTunic2` (used by ARMO 0x843 `aaa_IdunWardRobe2`). The TOTOxDD UBE patch
(2025-08-17, no Nexus id) still overrides 0x804 as the belt ARMO, and our `Authoria - Patch - Reqtificator
Masterlist Relief.esp` (2026-08-27) copied that stale override (houseCARL forward FROM the UBE patch). Winner for
0x804 = an ARMO body over an ARMA form -> Idun Wardrobe 2 broken/CTD on equip. houseCARL shows the mismatch as
different `type=` for the same FormID in different scans and a `tree` whose base row has `EditorID=aaa_OBJidunTunic2`.

**Why:** the load order had one such case (TexGen's loader lists every one: grep the TexGen/DynDOLOD log for
"is being overridden"). Any base-mod update can do this silently; MO2 shows nothing.

**How to apply:** (1) after ANY base-mod update, re-check every patch that overrides it with a raw signature
compare (script `drop_stale_804.py` pattern: parse GRUPs, map FormID index -> master, compare the override's
signature with the master's record signature); (2) fix = DROP the stale override record (surgery: remove the
record bytes, shrink enclosing GRUP sizes; back up first), never "forward" it; (3) then check what the base now
defines at that ID and whether the new records (5.5's Idun items 0x843/0x845/0x847) need their own UBE lane;
(4) rerun TexGen/DynDOLOD only after the log is clean. Related: [[master-dependent-scan-and-verify]],
[[compact-plugin-renumbers-by-type-group]], [[ube-outfit-lane-architecture]].
