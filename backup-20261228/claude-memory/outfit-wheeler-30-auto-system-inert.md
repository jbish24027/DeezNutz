---
name: outfit-wheeler-30-auto-system-inert
description: "Outfit Wheeler 3.0.0 disassembly (2026-09-05): its auto system never equips - the swap (0x198B0) is reached only from the EquipSlot JS listener; the evaluator (0x2AC20, fired by cell/location/combat/menu events) only tracks context, marks the worn slot and runs auto-stash. bAutoCity/Home/Swim INI keys are never read; the master flag has no INI key or checkbox and defaults ON. PATCHED OFF 2026-09-05 (patch_autosystem.py) as the test of the user's diagnosis"
metadata: 
  node_type: memory
  type: project
  originSessionId: 787c4fb1-e820-46f6-8b8e-61aebb5fb47c
  modified: 2026-09-05T13:31:55.315Z
---

Measured on DLL md5 e3dedd07 (3.0.0 + forceequip patch) with dumpbin /DISASM (run with `MSYS_NO_PATHCONV=1` from Git
Bash or `/DISASM` is rewritten into a path). Flag globals (.data, file offset 0xDAE18+): 218 autoCloseOnEquip,
219 bAutoStashInactive, **21A autoSystemEnabled (MASTER; UI-only key, no INI key, static default 1)**, 21B bAutoCity,
21C bAutoHome, 21D bAutoCombat, 21E bAutoSwim. INI loader 0x6BAD1-0x6BC09 sets 218-21E except 21A; the SaveSettings parser
0x447F4-0x44B12 overwrites all from the UI payload. Reads: 21A by the context function 0x2C020 (`cmp [21A],0; je` ->
return 1) and by the evaluator 0x2AC20 (`xor r13d,r13d; cmp [21A],r13b; je exit`); 21D only inside 0x2C020; 219 by the
swap 0x198B0 and auto-stash 0x18ED0; **21B/21C/21E are never read** - `bAutoSwim=0` in the INI changes nothing.

Context function 0x2C020 returns 1 default, 2 combat, 4 in water (water level), 8 swimming (actor-state bit), 0x10
sleeping, 0x20 mounted, plus location/night/rain/snow bits. Event sinks (RTTI): BGSActorCellEvent,
TESActorLocationChangeEvent, TESCellFullyLoadedEvent, TESCombatEvent, MenuOpenCloseEvent (ContainerMenu, InventoryMenu,
Sleep/Wait Menu) - so a shoreline swim triggers it through cell changes. Evaluator 0x2AC20: stores the mask per actor
(unordered_map keyed by formID 7), marks the fully-worn slot (0x5A30, exact worn-set match - never true if she wears
anything extra, e.g. a quiver or jewellery), then calls 0x18ED0 = auto-stash for the player or each follower: moves every
NON-worn piece of the non-active outfits into the wardrobe chest (RemoveItem reason 4); worn pieces are excluded via a
hash set built from the worn list (0x1AB10). The swap 0x198B0 has ONE caller, 0x46FF0, a `_Func_impl` lambda whose vtable
(.rdata 0x9DC98) is built only in listener callback 0x41830 (registration table at 0x42060). So nothing in the build
auto-equips; the UI tags, filters and icons are bookkeeping only.

## 2026-09-05 09:31 - PATCHED OFF at the user's direction ("its caused by outfit wheeler im sure")
`_tools\outfit-wheeler\patch_autosystem.py --apply`: DLL file offset 0xDAE1A 01 -> 00 (md5 e3dedd07 -> d24e0910f8b6c738
10bea9b03d123362) and modals.js line 267 `autoSystemVal ... : true` -> `: false` with an "Authoria patch" marker, so the
Settings panel cannot re-enable it. Backups `_backups\2026-09-05 - Outfit Wheeler auto system off\`. `--check` on every
update, `--revert` to undo. Both earlier patches verified intact afterwards (forceequip blocks 0 + toggle 1, reselect
blocks True/True/True). This is the TEST of the user's diagnosis: if water in/out still changes the outfit with the auto
system dead, the wheel is exonerated by a result they can see. Not yet played.

**Why:** the INI keys imply a working auto-switch; it does not exist, and the only thing the auto system did on water was
auto-stash inventory pieces on cell changes. **How to apply:** never argue the wheel is innocent from disassembly alone -
the user's word beats the model; keep the patch until they say the symptom is gone or persists. Related:
[[outfit-wheeler-30-update]], [[outfit-wheeler-30-forceequip-lock]], [[dirt-and-blood-bath-strips-player]].
