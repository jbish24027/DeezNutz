---
name: save-inventory-favorites-parser
description: "Read the player's inventory (worn + favorited items) straight out of a Skyrim SE .ess with _tools\\save-forensics\\save_inventory.py; the ACHR change-form layout, the ExtraHotkey favorite flag, and the RefID value-1 trap that changeforms.py still gets wrong"
metadata: 
  node_type: memory
  type: project
  originSessionId: 0b4364c9-331e-4837-ad3a-4db15efb7463
  modified: 2026-09-06T13:12:38.949Z
---

`python _tools\save-forensics\save_inventory.py <save.ess> <out.json>` prints every inventory item
of the player (formID, plugin, local id, count) with its extra lists, and two views: FAVORITED and
WORN. Built 2026-09-06 to answer "make the weapons I have favorited stronger" without the game.

**Layout (from Resaver's ChangeFormACHR, verified byte-exact on Luna's save):** player = ACHR change
form for 0x14 (rtype 1). Data = INITIAL (27 bytes for MOVE: cell refID + pos/rot) | [havok] | int32 +
4 unknown bytes | [form flags] | [base] | [scale] | actor extra-data list (vsval count + entries) |
INVENTORY (vsval count; item = refID + int32 count + vsval nLists + per list vsval nEntries + entries)
| ANIMATIONS (vsval len + bytes) | actor-specific tail (unparsed, ~half the blob). Extra entry = type
byte + payload per Resaver's table (22 Worn, 23 WornLeft, 36 Count, 37 Health, 40 Charge, 73 HotKey,
153 TextDisplayData, 155 Enchantment, 156 Soul, 159 UniqueId, 160 Flags ...).
**Favorited = an ExtraHotkey (type 73) entry with value -1** (0..7 = hotkeyed). Equipped = Worn (22).

**TRAP:** RefID type 0 is an index into the formID array **minus one** (0 = null). `changeforms.py`'s
`resolve()` indexes without the -1, so anything it resolved was off by one (a keyblade read as an
"AI Overhaul" record). `save_globals.py` and `save_inventory.py` have it right; do not reuse
changeforms.resolve. Save plugin index -> name comes from the save's own full/light arrays.

Related: [[save-file-forensics-for-visual-bugs]], [[helper-scripts-are-mine-to-run]].
