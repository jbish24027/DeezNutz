---
name: housecarl-silently-drops-unparsable-plugins
description: "houseCARL excludes a whole plugin from the session when Mutagen cannot parse one record, so conflict trees can under-report"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 4d18e68f-0479-4505-842e-1022c42d8555
  modified: 2026-08-28T12:55:04.610Z
---

When Mutagen hits a record it cannot parse, houseCARL drops the **entire plugin** for the session.
Reads still succeed and still name a winner — they just never see that plugin. A conflict tree
says "1 plugin touches this record" when two do. `housecarl_load_order_status lookup='<plugin>'`
prints the exclusion and the offending record; check it before trusting a shallow conflict tree.

**The one case in Authoria, fixed 2026-08-28.** `DBVO Fix - SDA.esp` and `DBVO Fix - DaCoda.esp`
each carried a type-7 dialog child group whose parent DIAL record was missing from the file —
the tool that built them wrote the INFO override and its correctly-labelled group but not the
parent topic. Mutagen reported it as "Dialog children group did not match the FormID of the
parent". Repaired by inserting a verbatim DIAL override of the labelled topic immediately before
its group (see [[eleonora-dbvo-coverage-audit]]); both plugins now parse and
`housecarl_check_errors` is clean. Backups sit next to them as `*.bak-orphangroup-20260828`.
A pack update would reinstate the broken files.

**The general diagnostic**, if this shape turns up again: the group label is usually RIGHT — check
which DIAL owns that INFO in the master before assuming the label is the error. Relabelling the
group to the preceding DIAL would silently move the response onto the wrong topic.
Related: [[master-dependent-scan-and-verify]], [[bulk-esp-by-verbatim-record-copy]].
