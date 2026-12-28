---
name: oar-320-raysense-11-sonders-leaning
description: "OAR 3.2.0 + RaySense 1.1 + Sonder's Raysense Wall Leaning installed 2026-08-23"
metadata: 
  node_type: memory
  type: project
  originSessionId: ecfd8312-54e9-4c61-87d0-670199d787d9
  modified: 2026-08-23T15:54:31.641Z
---

Installed 2026-08-23. OAR 3.1.6 -> 3.2.0, RaySense 1.0 -> 1.1, and
**Sonder's Raysense Wall Leaning 1.0** added as a new mod (no plugin, so no
load-order change; sits beside `Dynamic Female Wall Leaning`).

Non-obvious things worth keeping:

- **The two wall-leaning mods do not conflict.** `Dynamic Female Wall Leaning`
  replaces the furniture idle-marker animation; Sonder's replaces the standing
  idle and fires from a raycast after 2.5s facing a wall. Different base
  animations. Both are by SonderBain and are meant to coexist.
- **Sonder's genuinely needs OAR 3.2.0**, not just as a version bump: its style
  picker uses the Random condition with *replacer-mod scope*, which 3.2.0 added.
  On 3.1.6 the 1/3 split between the no-armour / light / heavy poses would not work.
- **3.2.0 also fixes KID-created keywords not being seen at game load.** The
  high-heel submods here resolve through the `HighHeel` keyword distributed by
  `Sonders Keyword Distribution Resources` (already installed), so this fix is
  what makes the heel variants fire — and it should equally repair the heel
  submods in `Dynamic Female Table Leaning`.
- `HighHeelsCondition.esp` is NOT installed. Every heel check here is an OR of
  (spell from that plugin) / (HighHeel keyword). Only the keyword half is live.
  That is fine — the dead half just never passes.
- The other RaySense mods do not compete: Cover Animation needs *no* wall in
  front plus sneaking, Edge Lookdown needs a drop ahead. Mutually exclusive with
  a wall directly in front.
- RaySense's plugin was byte-identical between 1.0 and 1.1, and its settings file
  was untouched from defaults, so the update lost no tuning.
- Slightly behind, deliberately left alone: OAR Math plugin and OAR Detection plugin.

Related: [[mo2-files-are-crlf-sed-flattens-them]], [[never-run-loot-manual-order]].

**2026-09-03: Sonder's Raysense Wall Leaning 1.0 -> 1.1** - only the 9 OAR config.json changed (new RaySense_Ledge / RaySense_Obstacle conditions that need RaySense 1.2.0, installed 08-28; stops leans against workbenches). Animations byte-identical.
