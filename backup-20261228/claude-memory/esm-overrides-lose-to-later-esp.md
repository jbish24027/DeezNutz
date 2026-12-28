---
name: esm-overrides-lose-to-later-esp
description: A mod's ESM-side overrides always lose to any later ESP, no matter where you put it in the load order
metadata:
  type: project
---

**Load order cannot fix this.** Skyrim loads every ESM-flagged file before every ESP, whatever
loadorder.txt says. So when a mod ships BOTH an esm and an esp, anything it only overrides in the
**esm** is outranked by any ESP that touches the same record — even one sitting far above it.

Found 2026-08-25: Picta ships `Picta - Weathers of Aurbis.esm` (load index 0x38) plus
`Picta - Weathers of Skyrim.esp`. NAT-ENB.esp sat between them. Picta's ESP won its 8 records
fine; the 25 records Picta only touched in the ESM all lost to NAT. Looked like a load-order
mistake, wasn't one.

**The fix is a patch that loads after the offender** — `housecarl_forward_record` with
`from_plugin` = the losing mod's own esm copies its version verbatim into a new plugin.

**ESL-flag the patch** (TES4 header flags |= 0x200). Safe whenever every record is an OVERRIDE of
a record defined elsewhere — the ESL FormID-range rule only constrains NEW records. An `.esp`
carrying ONLY the ESL flag (not the ESM flag) keeps its ESP load-order position, so it still wins.
This matters here because the full-plugin list rides the 254 cap — see [[authoria-full-plugin-cap]].

**Diagnose it with** `cross_plugin_query(plugins=[the-esm], group_by='winner')` — anything other
than the mod itself in that table is a record it is losing.

Verbatim forwarding also copies the source's DEFECTS. Check with `housecarl_check_errors` and
compare against the source before blaming the patch. Related: [[bulk-esp-by-verbatim-record-copy]],
[[mo2-plugingroups-must-be-updated]], [[mo2-files-are-crlf-sed-flattens-them]].
