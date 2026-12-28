---
name: never-run-loot-manual-order
description: Authoria never uses LOOT; install order and plugin order are both hand-placed and I must choose the position myself
metadata: 
  node_type: memory
  type: feedback
  originSessionId: e64e2ea0-bd46-4b03-bc05-2c783575ee00
  modified: 2026-08-14T13:54:12.824Z
---

Authoria's load order is entirely hand-curated. LOOT is never run. Never tell the user to run it, and never leave a plugin's position "for LOOT to sort out."

**Why:** the order encodes deliberate decisions LOOT would undo. Sorting would scramble the separator groups in `modlist.txt` and the group blocks tracked in `plugingroups.txt`.

**How to apply:** when adding a mod, decide BOTH positions yourself and state the reasoning.

1. *Install order* — `modlist.txt`, which resolves file conflicts. Place inside the correct `_separator` group. Remember lower line number = higher MO2 priority.
2. *Plugin order* — `plugins.txt` + `loadorder.txt`, which resolve record conflicts. Groups are contiguous blocks; find the block via `plugingroups.txt` and insert inside it, next to the most closely related plugin.

The two schemes are independent. A UI overhaul that must win every file conflict can sit near the top of `modlist.txt` while its plugin sits in a normal group block. Adding a plugin means editing four files — see [[mo2-plugingroups-must-be-updated]]. Check MO2 is closed first, per [[never-launch-mo2-or-game]].
