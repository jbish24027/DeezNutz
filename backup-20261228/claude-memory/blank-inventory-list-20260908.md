---
name: blank-inventory-list-20260908
description: "2026-09-08 12:42-12:43, Luna at Jorrvaskr: inventory opened with the Show Player In Menus model but an EMPTY item list. Save forensics proved the data was intact (121 stacks / 10,742 items in the 12:43 save, identical after the 12:48 reload) - display-side transient; trigger unknown because SKSE plugin logs are overwritten at relaunch"
metadata:
  type: project
  modified: 2026-09-08
---

**Symptom (user):** opened the inventory, the 3D player showed (Show Player In Menus), no items listed.
User's diagnosis: a glitch that reloading fixes. Status: supported by every file check - only the user
can confirm the list rendered after the reload.

**Evidence (all from disk, no game launch):**
- `_tools/save-forensics/save_inventory.py` on Save45 (12:41), Save50 (12:43, SSSO save right before
  the quit) and Save46 (12:48, first manual save after the reload): 122 -> 121 -> 121 stacks, the
  12:43 and 12:48 inventories are byte-for-byte the same list. Nothing was eaten by OES / Outfit
  Wheeler / MFO.
- Between 12:41 and 12:43 an outfit swap happened (romper + 3 KW_SerasArmor pieces out, 3 other
  Sera pieces in, wig and arrows unequipped, +100 gold, five items 1->2). Unknown whether by the
  wheel, OES or a trade; it is the last inventory activity before the blank menu.
- Skyrim Souls runs the inventory UNPAUSED with movement enabled (bInventoryMenu=true,
  bEnableMovementInMenus=true). InfinityUI applies 0 patches to InventoryMenu.swf. I4 and moreHUD IE
  logs clean.
- Papyrus.1.log: a 134-deep `_SKII_BlockHitScript.OnHit` stack dump at 12:37:22 (player casting
  Requiem - Magic Redone spell BF005C17 at Halted Stream Camp) - script congestion, but SkyUI's item
  list is engine+SWF, not Papyrus, so not the cause.

**Benign thing that looks scary:** the player's ACHR change form carries 14 NEGATIVE-count entries
(iron sword/axe/dagger/heavy bow/shield, lockpicks, torches, diluted Requiem potions, The Book of
the Dragonborn). They are the removed starting kit deltas, present unchanged since at least the 12:18
save when the menu worked. Not an anomaly.

**Trap:** SKSE plugin logs (`Documents/My Games/Skyrim Special Edition/SKSE/*.log`) are overwritten
at every launch; only Papyrus logs rotate (.0-.3). For a transient menu glitch, read the SKSE logs
BEFORE the user relaunches, or the trigger is gone. If it recurs: close/reopen the menu first, note
what was done just before (outfit swap / trade), and copy the SKSE log folder before relaunching.
Related: [[save-inventory-favorites-parser]], [[outfit-wheeler-30-auto-system-inert]],
[[oes-automatic-mode-eats-inventory]], [[papyrus-crosshair-event-backlog]].
