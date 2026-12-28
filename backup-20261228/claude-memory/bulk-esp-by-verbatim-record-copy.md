---
name: bulk-esp-by-verbatim-record-copy
description: "Author a huge override ESP by copying record bodies byte-for-byte and aligning the master list, instead of thousands of houseCARL ops"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: c9eb9fab-2e2b-4e07-8e13-1980300e47d1
  modified: 2026-08-18T23:08:28.863Z
---

For a bulk patch of hundreds of records, do NOT hand-write houseCARL `bulk_apply` ops (618 armours
needed ~1500 ops — token-bound and error-prone). Instead write the ESP directly in Python: parse the
source with a minimal TES4 reader, copy each record body verbatim, and rewrite only the target
subrecords.

**Why:** it is exact, re-runnable, and lets per-record logic (name/slot heuristics) run in code
rather than in prose. Used 2026-08-18 for the 618 Ninirim + Cute Adventurer clothing frames.

**How to apply:**
1. **Skip the FormID remap entirely by choosing the master list.** Declare masters in exactly the
   source's own order, then append the source plugin itself. A plugin with N masters refers to its
   own records with index N — which becomes the appended slot. Every copied FormID then still
   resolves correctly, including armature and texture links. One patch per source plugin.
2. Clear the Compressed record flag (0x00040000) if writing bodies uncompressed.
3. `KSIZ` must carry the new count whenever `KWDA` changes. `BOD2` armour type is at offset 4,
   `BODT` at offset 8.
4. ESL-flag with 0x200 in the TES4 header — always legal for an **override-only** plugin, since the
   light window only constrains newly-defined records.
5. Verify by re-parsing the written file and asserting invariants over **every** record, then
   `housecarl_check_errors`. Spot checks are not enough at this scale.

Do not chase pythonnet + the DaysTool's bundled Mutagen for this — Loqui's registration will not
initialize in an embedded host. See [[mutagen-embedding-fails-loqui]].

**Reusable writer (2026-09-03):** `C:/1. AUTHORIA/_tools/requiem-clothing-patch/esp_tools.py` (Plugin reader, ARMO/COBJ/BOOK decoders incl. CTDA, `rewrite_subs`, `write_patch` with ESL + form 44 stamped) and `build_patch.py` as the worked example (Burlesque: clothing frames, REQ_DisableRecipe temper recipes, cloned HasPerk CTDA from the mod's own condition bytes, CNTO swap). Verify by re-parsing + `housecarl_read_plugin_file` on the written file; `check_errors` off-order lists links into a not-yet-enabled master as dangling, which is expected.
