---
name: outfit-wheeler-30-update
description: "Outfit Wheeler 3.0 (2026-09-03): INI MOVED to Data/SKSE/Plugins/OutfitWheeler.ini with sections Hotkeys/Gamepad/AutoSystem/Appearance (MCM/Settings copy is dead); chest FormID bug persists (fix at file offset 0x156); item loader now resolves plugin+localID first, rawID is fallback"
metadata: 
  node_type: memory
  type: project
  originSessionId: 7374e35a-cd61-494e-b240-44c5cbc22b4b
  modified: 2026-09-03T20:21:01.690Z
---

Updated 2.8 -> 3.0 on 2026-09-03 (Nexus 187557, still no changelog; author's page description is the only spec).
Backup: `_backups/2026-09-03 - Outfit Wheeler 2.8 pre-3.0` (mod folder, old settings INI, overwrite JSON,
known-good snapshot, the 3.0 archive). Live only in the 3 CS profiles (DEEZ CS NUTZ, - PBR, PICTA); the mod is
disabled in Main / NSFW / DEEEZ NUTTZZZ. Plugin stays ESL-flagged at the same position, so no rawID reindex was
needed (calibrate 77/0 before and after).

**TRAP 1 - the settings INI moved.** 3.0's DLL reads ONLY `Data/SKSE/Plugins/OutfitWheeler.ini`; the strings
`Data/MCM/Settings/OutfitWheeler.ini` and `Data/SKSE/Plugins/PrismaOutfitWheel.ini` are gone from the binary.
The user's rebinds (Shift+Y edit, Shift+Z play, RB+DPad Down) would have silently reverted to N / V.
Sections proven from the loader disassembly (rva 0x6b9c8-0x6bc3d, SimpleIni GetValue(section,key)):
`[Hotkeys]` kEditModeKey/kEditModeModifier/kPlayModeKey/kPlayModeModifier; `[Gamepad]` kGamepadPlayKey/
kGamepadPlayModifier; `[AutoSystem]` bAutoCloseOnEquip(new)/bAutoStashInactive/bAutoCity/bAutoHome/bAutoCombat/
bAutoSwim; `[Appearance]` fWheelScale/fWheelOffsetX/fWheelOffsetY(new). `bMasterAutoSystem` and `[General]`
no longer exist. Our file now lives at `mods/Authoria - MCM and INI Settings/SKSE/Plugins/OutfitWheeler.ini`
(CRLF, 1/0 bools); the old `MCM/Settings/OutfitWheeler.ini` was deleted (copy in the backup). The in-game
Settings modal only exposes keybinds, gamepad, auto-stash and auto-close; the four bAuto* context toggles are
INI-only now and default ON in the UI code, so they were carried over as 0.

**TRAP 2 - the chest bug is still there.** 3.0's ESP (699 bytes, masters only Skyrim.esm, still ESL) places
`OutfitWheeler_WardrobeChestRef` at local 0x000002; the resolver (rva 0x1b000) tries EditorID, then
`LookupForm(0x800/0x801,"OutfitWheeler.esp")`, then the same on `"PrismaOutfitWheel.esp"`, needing formType
0x3D. Fix re-applied: REFR FormID 0x01000002 -> 0x01000800, 4 bytes at **file offset 0x156** (was 0x20F in
2.7/2.8). houseCARL resolves `000800:OutfitWheeler.esp` = the chest, check_errors clean. The Angarvunde03
CELL dirty edit is still shipped and still loses to Lux. Check offset + flags byte on every update.

**Fixed for real in 3.0: the plugin+localID path.** The item loader (rva 0x56352-0x564d3) now calls
LookupLoadedModByName -> compile index at +0x478 -> `(idx<<24)|localID`, else LookupLoadedLightModByName ->
+0x47a -> `0xFE000000|(idx<<12)|(localID&0xFFF)`, then LookupByID; only if BOTH fail does it fall back to
`rawID`. localID is accepted as an unsigned number or a "0x..." string (nlohmann type checks 6 / 3). The old
`LookupForm<TESForm>` formType==0 footgun is gone. The loader looks for a top-level `actors` key (new per-actor
format with `formMeta`, `uniqueID`, `enchantmentID`, `isAddon`) and falls back to the legacy `wheels` array,
so the 4-wheel / 23-slot / 77-item file loads as the player's profile and gets rewritten in the new shape on
first save. Still take `--snapshot` before launches; not yet proven in game.

Other 3.0 facts: DLL version resource finally truthful (3.0.0; 2.8 said 2.7.0). 22 context icons under
`PrismaUI/views/PrismaOutfitWheel/icons/`. Edit Mode is now a live 3D studio (orbit/zoom/WASD, right-click
panel drag, follower wheels, addon slots, Shift-click audition). Wardrobe has NEVER been proven working here:
`wardrobeContainerFormID` is 0 in every JSON ever saved (16 files checked); after the first 3.0 session read
that field - non-zero means the chest resolved.

**Why:** an unlogged path change plus the same FormID bug are exactly the two things a "clean update" hides.
**How to apply:** on every Outfit Wheeler update, grep the new DLL for `.ini` path strings and for
`mov edx,0x800`, hex-dump the ESP's REFR FormID, and diff the INI key set. Related:
[[outfit-wheeler-keep-items]] [[outfit-wheeler-version-resource-lies]] [[wheeler-rawids-die-on-esl-change]]
[[outfit-wheeler-27-wardrobe-esp]] [[bash-tool-double-backslash-collapse]]

## 2026-09-03 (15:39, CORRECTED 16:30) - the chest DOES resolve; `wardrobeContainerFormID` is a red herring

I wrongly concluded at 15:39 that the chest failed because it is a TEMPORARY reference in a never-loaded cell. An
adversarial review disproved it from the saves: the 2026-08-31 saves (older Luna character, never in the holding cell)
carry a change form for the chest `FE0F7800` with CHANGE_REFR_INVENTORY and 33 stashed entries, written under the 2.8
plugin whose chest was still a temporary ref. Temporary refs ARE in the form table after data load (the 08-23 note
was right). And **the 3.0 JSON writer hard-codes `wardrobeContainerFormID: 0`** (asm 0x1800625EE) and never reads it
back, so that field proves nothing either way. The wardrobe has worked since the 08-30 0x800 renumber.
Real proof of life: the wheel's CLOUD inventory tab showing items, a "Transferred from Wardrobe Chest & Equipped"
notification, or a save change form for `FE0F7800` with flag 0x20.

The persistent rebuild of `OutfitWheeler.esp` (REFR flag 0x400, persistent group, 675 bytes, backup
`_backups/2026-09-03 - Outfit Wheeler chest persistent/`) is KEPT because every holding chest in the load order is
persistent (1498 persistent vs 92 temporary named CONT refs) and it costs nothing, but it fixed no symptom. Re-apply on
updates: chest ID 0x800 (+ persistent flag as convention).

3.0 wardrobe UI (from app.js/index.html): inventory panel tabs PLAYER / FOLLOWER / CLOUD (the wardrobe's contents,
`cloudInventory`); right-click a slot -> "Store in Wardrobe" / "Retrieve to Inventory"; right-click the background ->
"Stash in Wardrobe" (all inactive outfits) / "Take All from Wardrobe"; Settings -> "Wardrobe & Automation" ->
"Auto-Stash Inactive Wheel Outfits to Wardrobe Chest" (= bAutoStashInactive, currently 1).

## 2026-09-04 - the 3.0 game rewrote the JSON; add_keepers.py now reads both shapes

First 3.0 launch happened (file saved 05:21). The overwrite JSON is now `{activeTargetActorID, actors: {"0x00000007": {formMeta,
profile: {activeWheel, wheels}}}, wardrobeContainerFormID: 0}`. Items still carry plugin + localID + rawID. `add_keepers.py`
crashed (`KeyError: 'wheels'`); a `wheels(doc)` shim was added (both shapes, all actors concatenated), backup
`add_keepers.py.bak-20260904`. Inserting `SwimmingExtensions.esp` (light) in `-- Animations --` shifted NO outfit item:
every item's plugin loads earlier, calibrate 86/0, reindex 0 rewritten. Snapshot now 12 outfits / 86 items.
See [[batch-update-20260904-apc-accuracy-backpocket-sds-svimex]].
