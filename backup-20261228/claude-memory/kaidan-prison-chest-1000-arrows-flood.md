---
name: kaidan-prison-chest-1000-arrows-flood
description: "Kaidan's prisoner chest gives 1000 Kaidan's Arrows; SAO quiver drops them 1 by 1 -> Papyrus VM freeze, broken inventory menu"
metadata:
  node_type: memory
  type: project
  originSessionId: fe024b38-a341-45e0-acfd-03a37d695ea4
  modified: 2026-10-24T18:16:14.793Z
---

Found 2026-10-24 (Papyrus.0.log, 1:32 PM): `kaiprisonchest` (11DB1F:0Kaidan.esp, winner `Authoria - Reqtificated - Kaidan.esp`) holds **1000x KaiArrow** (000800:Kaidan's War Bow Replacer.esp, weight 0). Taking it during K01 pushes the player over the Skyrim Arrow Overhaul quiver cap -> `sao_quivermanager.DropSurplusAmmo` drops 1000 -> one OnItemRemoved per arrow on ~15 inventory listeners (REQ_AmmoWeight adds/removes `REQ_Dummy_ArrowWeight_Medium` each time, NSR, PDV, FB, BF...) -> "Suspended stack count over threshold", VM frozen, the inventory menu breaks. Fix proposed: lower the chest count (not applied yet as of 10-24).

**USER CORRECTION 10-24: the inventory was already broken BEFORE the arrow drop.** The arrow flood is a real second problem, not the cause of the inventory bug. Log check: inventory menu opened 1:24:03, 1:24:10, 1:26:12 PM (InfinityUI.log) with nothing inventory-related in Papyrus; only earlier freeze = 12:23-12:27 init stall ([[init-stall-3ba-crosshair-backlog]]), cleared by 12:28. Inventory swf files (Vel'dun UI 21x9) unchanged since 07-27. Symptom still to be described by the user.

Also 10-24: the Kaidan "hold the baby" topic stays hidden for a BF **debug** pregnancy, because there's no FW.BabyItemFather == Kaidan (by design, see [[beeing-female-install-20261021]]).
