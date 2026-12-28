---
name: lucien-oes-slot32-investigation
description: "Lucien renders naked — slot-32 body armor never equips; fixed via Outfit-record override, not OES"
metadata: 
  node_type: memory
  type: project
  originSessionId: c7f3f395-542c-490e-b316-f46e8250b125
  modified: 2026-08-01T14:49:38.825Z
---

2026-08-01. Lucien Flavius (`005900:Lucien.esp`, ref `00591F`) rendered naked under
Outfit Equipment System NG. Gloves/boots/backpack/pouch equipped fine; only the **slot-32 body**
failed. In-game `showinventory` was the datum that cracked it: the body sat in inventory with
**no `- Worn` tag** — present but unequipped, not stripped and not invisible.

**Key evidence:** a direct console `equipitem 5A000D63` also failed. That clears OES as the cause —
OES only ever owned the 2-second re-apply churn (`Armors equipped: 5` every poll tick, forever;
the count is the outfit-list size, not successful equips). Everything that *stayed* equipped was
tagged `- Outfit`; Skyrim's AI re-asserts outfit items and reverts non-outfit gear, and with
`AllowExternalEquipment = false` OES blocks the AI's equip while the AI's unequip still lands —
so slot 32 deadlocks empty.

**Fix shipped:** `Authoria - Lucien Traveler Outfit.esp` (mod folder
`houseCARL - Authoria - Lucien Traveler Outfit`) overrides `JRLucienOutfitDefault`
(`005902:Lucien.esp`) to hold Traveler outfit `0xd63` / gloves `0x83f3` / boots `0x83f4` /
backpack `0xd5d56`. Rear Pouch `0xd67` deliberately **omitted** — it is the slot-52 item, and
SOS grafts slot 52 onto body armor, so every failing state had something contesting 52.

**Ruled out with evidence** (don't re-tread): Wet and Cold (survival effect gated
`GetPlayerTeammate == 0`; backpack ARMO has no VMAD); meshes and armatures (male NIFs healthy,
8 shapes, `SBP_32_BODY`, ImperialRace listed); SOS graft (blacklist + clean armors + pouch removal
together did NOT fix it); Fine Clothes competing for slot 32 (in inventory but not worn).

**Still unexplained:** the first capture showed slot 32 *empty* with the body still refusing to
equip — outfit-item precedence doesn't account for that.

Related: [[oes-ng-cosave-authoritative]], [[never-override-explicit-choices]]
