---
name: outfit-wheeler-30-forceequip-lock
description: "Outfit Wheeler 3.0 regression: the DLL calls ActorEquipManager::EquipObject with a_forceEquip=TRUE (Papyrus abPreventRemoval) at all 6 sites, so every piece the wheel equips cannot be unequipped in the vanilla inventory or in the wheel; 2.8 passed FALSE. Patched with _tools/outfit-wheeler/patch_forceequip.py; re-check on every update"
metadata: 
  node_type: memory
  type: project
  originSessionId: 7374e35a-cd61-494e-b240-44c5cbc22b4b
  modified: 2026-09-04T09:58:29.585Z
---

**Symptom (user, 2026-09-03, new character Luna):** "I cannot unequip items from my inventory" - fails in the vanilla
inventory AND in the wheel's Edit Mode panel. Nothing else was at fault: OES NG had no outfit for the player (its
EquipObject hook skips the player and its refresh returns early with no outfit), no script equips the player with
abPreventRemoval, Item Equip Restrictor only restricts equipping, the wheel installs no hooks.

**Cause (disassembly, dumpbin):** 3.0.0's DLL (md5 d206a75e...) sets `mov byte ptr [rsp+38h],1` before every call of the
CommonLib `ActorEquipManager::EquipObject` wrapper (6 sites: outfit swap 0x1A273, retrieve+equip 0x1C36E, item toggle
0x3EE64, transfer-from-wardrobe 0x3F1B5/0x3F443/0x3F758). Arg layout: rcx manager, rdx actor, r8 object, r9 extra,
[rsp+20] count, [rsp+28] slot, [rsp+30] queueEquip, **[rsp+38] forceEquip**, [rsp+40] playSounds, [rsp+48] applyNow.
forceEquip is the engine's "prevent removal" (what Papyrus `EquipItem(item, abPreventRemoval=true)` sets). Its own
`UnequipObject` calls pass forceEquip=0, so the wheel cannot undo its own lock either. The 2.8 DLL has ZERO
force-equip blocks (3 with 0), so this is a 3.0 regression (v1.2's changelog already fixed "armor/weapon unequip lock
in native Skyrim menus" once).

**Fix applied 16:23:** `_tools\outfit-wheeler\patch_forceequip.py --apply` (7 bytes: the six equip sites -> 0, and the
manual item-toggle's UnequipObject -> forceEquip 1 so already-locked pieces can be freed by clicking them in Edit
Mode). Patched md5 e3dedd07...; backup `_backups\2026-09-03 - Outfit Wheeler 3.0 forceequip patch\`. `--check`
prints the state of any build; `--revert` restores. The swap path's unequip was left at 0 on purpose so the wheel
still respects other mods' locks.

**Why:** the mod's UI, log and settings give no hint - the only fingerprint is the x64 stack-argument byte before the
EquipObject call, and the only witness is the user.
**How to apply:** on every Outfit Wheeler update run `--check` first; if a new build shows forceEquip=1 blocks, update
ORIG_MD5/TOGGLE_UNEQUIP_RVA after re-locating the sites (search `C6442448 01 C6442440 01 C6442438`) and re-apply.
Pieces locked in an existing save: click them in the wheel's Edit Mode inventory panel (now force-unequips), or
console `player.removeitem <id> 1` + `player.additem <id> 1`.

**Re-select = unequip was a 2.x feature that 3.0 dropped, and the user wants it (16:50, "it was available before").**
Proof: 2.6/2.8 index.html gamepad hint "A: Equip / Unequip"; 3.0's reads "A: Equip Outfit" and its EquipSlot task only
toggles Addon slots ("Unequipped Addon"), a full outfit is simply re-equipped. (The "Skipped - Outfit ID already
equipped" string belongs to the AUTO system's TaskLambda, not the manual path - I misread it at first.)
**Restored 16:5x with `_tools\outfit-wheeler\patch_reselect_unequip.py --apply`** (UI-side, not the DLL): in app.js
`equipOutfit()`, a click/A on a FULL outfit that is currently worn now calls `StashSlotOutfit` (DLL unequips the
slot's pieces and moves them into the wardrobe) when Auto-Stash is on, else `ToggleItemEquip` per piece the player
inventory reports as equipped; toast added; index.html hint back to "Equip / Unequip". Marker comment
"// Authoria patch: re-selecting the worn outfit takes it off". Backups in `_backups\2026-09-03 - Outfit Wheeler 3.0
reselect-unequip patch\`. `--check` after every update (the script anchors on `lastEquipCallTimestamp = now;`).
Note: it takes off EVERY piece of that outfit, keepers included (that is what "unequip the outfit" means); pieces still
carrying the old prevent-removal lock must be freed once by clicking them in the studio.
**v1 trap (2026-09-04, "stuck me in the edit"):** the DLL's Stash*/Retrieve*/ToggleItemEquip TASKS rebuild the wheel
through the JSON builder wrapper 0x5D110(rcx, dl=editMode) with `mov dl,1` HARD-CODED (only EquipSlot/ChangeWheel
pass the payload's editMode), so any of those calls from Play Mode drops the UI into the 3D studio. v2 of the script
adds a second block in `window.openWheel`: for 4 s after our unequip the rebuild's editMode is forced false and, when
Auto-Close on Equip is on and Shift/keep-open was not used, `closeWheel()` runs 60 ms later. The wrapper stores dl
nowhere, so the DLL keeps no edit-mode state of its own. Blocks carry begin/end marker comments; `--revert` strips them.
**v3 (2026-09-04 05:58, after a two-lens review):** the override is a rebuild COUNTER (1 stash / N toggles, 1.5 s cap),
not a clock, so a real edit-hotkey open (which sets DLL edit state E4022 + camera) is never forced to Play Mode; block 1
is guarded with `!isEditModeActive()` because the studio's slot rail also calls equipOutfit; the toggle fallback runs
only when `activeTargetActorId` is the player (the DLL toggles on the ACTIVE target actor) and once per FormID; a
third block at the top of `closeWheel()` zeroes the flags; if the slot is still worn after the last rebuild (stash
no-op) a toast says so instead of closing. Pristine app.js/index.html: `app.js.035110` / `index.html.035110` in the
backup folder. Game session 05:14-05:57 on v2 ran 43 min with saves (the 04:08 freeze did not repeat). Related: [[outfit-wheeler-30-update]],
[[outfit-wheeler-keep-items]], [[oes-automatic-mode-eats-inventory]].
