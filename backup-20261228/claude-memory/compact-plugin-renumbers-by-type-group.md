---
name: compact-plugin-renumbers-by-type-group
description: "housecarl_compact_plugin re-lays records out BY TYPE GROUP, so creation-time FormIDs from bulk_create are STALE after compacting — re-derive every ID from the compacted plugin before writing configs/docs keyed to them"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 9ce2de8d-7a3b-4e11-9a7e-c00e9026bfc2
  modified: 2026-09-05T10:10:32.634Z
---

housecarl_bulk_create allocates FormIDs in call order (interleaved as authored), but housecarl_compact_plugin renumbers the whole plugin in GROUP layout order: all records of one type first, then the next type, each in original relative order. On 2026-08-20 this silently moved 62 of 64 records in "Authoria - Broken Feathers - Special Tips.esp" (32 MISC ended at 0x800-0x81F, 32 COBJ at 0x820-0x83F), and the 32 Ricochet JSON configs I generated from the creation-time IDs pointed 31/32 broken-arrow drops at the wrong record. Caught only by the adversarial verify pass (housecarl_resolve on every referenced FormID).

**Why:** compaction is a full re-layout, not an in-place flag; nothing external referenced the plugin yet, so the tool was right to renumber freely.

**How to apply:** compact FIRST, then author anything FormID-keyed (JSONs, INIs, docs, spec files) — or after any compaction, resolve every ID you are about to ship via housecarl_resolve and match by EditorID, never by remembered allocation order. A verify pass that resolves every shipped FormID to its expected editorid is the safety net that catches this class entirely.

Related: [[arrow-suite-requiem-integration]] [[hand-written-esp-needs-form-44]] [[bulk-esp-by-verbatim-record-copy]]

**2026-09-03 addendum (Rovan's Market Stall):** in-place compaction also DROPS unused masters and renumbers the index byte to match (2 masters -> 1 turned 02xxxxxx into 01xxxxxx). An override-only houseCARL patch of the compacted plugin ORPHANS (the tool warns 'external OVERRIDERS' and cannot repoint an override) - rebuild it: remove_record the old FormKey, set_field into= the new one, then re-flag light. It also warns when a start-game-enabled quest has no SEQ; write_seq into= a patch lands the .seq in that patch's folder - move it into the mod's own folder so the quest does not depend on the patch being enabled. See [[rovan-market-stall-install]].

**2026-09-05 addendum (Rovan 1.3.1):** in-place compaction now also (a) REWRITES an existing `SEQ\<plugin>.seq` in the
mod folder to the renumbered quest ID, and (b) CARRIES voice files: every `Sound\Voice\<plugin>\<voicetype>\*_<INFO
FormID>_1.fuz` is copied under the new INFO FormID, but the old-name copies stay behind as orphans (60 extra files) -
delete them with a `find -name "*_0000004[678]_1.fuz" -delete` style sweep. The external-referencer scan does NOT
catch a houseCARL patch whose script PROPERTY points at a renumbered record (the old FormID still exists as a different
record, so nothing dangles, `check_errors` stays clean, and the property silently targets the wrong form) - after any
compaction re-read every VMAD property that crosses into the compacted plugin and repoint it by EditorID.
