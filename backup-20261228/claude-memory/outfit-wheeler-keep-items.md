---
name: outfit-wheeler-keep-items
description: "Outfit Wheeler has NO keep/exclude list - it strips every worn armor not in the target outfit (shields only exemption) and stashes it in the chest; the fix is to put keepers in every outfit, and its JSON IS disk-authoritative"
metadata: 
  node_type: memory
  type: project
  originSessionId: 6ba4e952-0d8b-468a-9880-fb4390132c0f
  modified: 2026-08-22T15:56:27.345Z
---

**Outfit Wheeler has no "keep these items on" feature.** Not in the wheel UI, not in the INI. The
DLL's complete INI surface is 12 keys: 4 hotkeys, 2 gamepad, `bAutoStashInactive`, `fWheelScale`,
`fWheelOffsetX`, and the 4 `bAuto*` auto-system flags. No ignore/protect/exclude concept exists
anywhere in the binary or the five UI files.

**What a swap actually does** (`PerformOutfitSwap`, verified by disassembly 2026-08-22):
1. Resolve the target outfit's items into a FormID list.
2. Collect every worn item, filtered to: form type ARMO, NOT record-flag NonPlayable (0x4),
   `GetPlayable()` true, and **`HasPartOf(0x200)` false — i.e. anything on slot 39 (shield) is
   skipped**. That shield skip is the ONLY exemption, and the same filter runs in the save, stash,
   retrieve and equip paths (18 call sites, all mask 0x200), so a shield can never even be stored
   in an outfit.
3. Unequip each worn item whose FormID is NOT in the target list. **Items that ARE in the target
   list are skipped** — that is the lever.
4. **With `bAutoStashInactive=1` each stripped piece is then `RemoveItem`'d into
   `OutfitWheeler_WardrobeChestRef`** — it leaves the inventory entirely, not just the body.
   "Retrieve" in the wheel menu is *meant* to bring it back — but see the 2026-08-23 section: the chest is EMPTY in every save, so it does not.

**So the fix for "keep my backpack/jewellery on" is to put those items into every saved outfit.**
The strip loop skips them, and auto-stash also skips anything in the ACTIVE outfit's list.

**Unlike OES NG, Outfit Wheeler's JSON is disk-authoritative** — it is not a co-save mirror. The DLL
logs `Successfully loaded data from disk: Data/SKSE/Plugins/PrismaOutfitWheel.json` at kDataLoaded
AND again on post-load-game, so hand-editing the file WORKS (contrast
[[oes-ng-cosave-authoritative]], where the same instinct is a silent no-op). Write UTF-8, no BOM.

**HARD: `rawID` is the ONLY item field that works — the plugin+localID path is DEAD CODE.** The
deserialiser calls `TESDataHandler::LookupForm(localID, plugin)` and then keeps the result only if
`formType == 0` (`cmp byte [rax+0x1a], 0` / `cmove`) — the classic `LookupForm<TESForm>` footgun,
since `TESForm::FORMTYPE` is `FormType::None`. Armor is formType 0x1A, so that test ALWAYS fails and
every item falls through to the `rawID` branch. **An entry written with `rawID: 0` is silently
dropped at load** — it never reaches the wheel, the log still says "Synced 11 wheel outfits", and
nothing in game changes. This cost a wasted test round on 2026-08-22; do not trust the
plugin+localID pair, ever.

`rawID` is a RUNTIME FormID and must be computed from the live load order:
regular `(loadIndex << 24) | localID`, light `0xFE000000 | (eslIndex << 12) | (localID & 0xFFF)`.
Index counting gotcha: `plugins.txt` omits the ~60 implicit masters/CC entirely (they still load and
still consume indices), while a bare, asterisk-less line in it IS an inactive plugin to skip. Walk
`loadorder.txt` and treat "absent from plugins.txt" as active — getting this wrong shifted every
index by 12 full / 48 light. `add_keepers.py --calibrate` re-derives every index from the rawIDs the
mod wrote itself and must report 0 mismatches before any write. A load-order change invalidates
every stored rawID, so re-run `--calibrate` after one.

Tool: `_tools\outfit-wheeler\add_keepers.py` (`--list`, `--add "Plugin.esp|0x81E"`, `--only`,
`--remove`; dry-run unless `--apply`; backs up to `_backups\` each write).

**Applied 2026-08-22:** Einar enchanted backpack (slot 60), Vergi amber Tree crystal necklace
(slot 35 — the plain `aaa_Treecrystal`; II is teal, III is green), Vergi Shaman bracelets (slot 59,
the HDT one — only that variant has a BodySlide build), Vergi Maya earrings (slot 43) added to all
8 outfits EXCEPT `underwear` / `pajama dress` / `cozy pj's` (user's call). `dreamy gown` got only
the backpack + earrings: it already carries a silver leaf necklace (slot 35) and copper wrist
bracelets (slot 59), and two items on one slot is an engine coin-flip. Test pending.

**2026-08-22 follow-on — the Einar backpack was moved from slot 60 to slot 47** because Skyrim Arrow
Overhaul's quivers are ARMO records on slot 60 and one slot holds one item, so the bag was evicting
the quiver. That is not cosmetic: SAO's quivers ARE the arrow carry-capacity system
(`SAO_QuiverManager`), and its `RemoveQuiver()` drops every arrow when a quiver comes off with no
replacement. Four records changed to 131072 (slot 47, the back/backpack slot, which nothing in the
user's outfits uses): ARMO `aaa_EinarBackpack` + `aaa_EinarBackpackench` and ARMA
`aaa_ObjEinarBackpack` went into `Authoria - Patch - RaceMenu UI Misc Requiem.esp` (it already won
those ARMOs); the UBE-lane ARMA `aaa_ObjEinarBackpack_UBE` had to be edited IN PLACE in
`Authoria - Output - UBE Converter.esp` because that plugin loads AFTER the patch — **re-running the
UBE converter reverts it.** 19 meshes were re-partitioned 60 → 47 (`_tools\outfit-wheeler\
repartition.py`, originals in `_backups\2026-08-22 - Einar backpack slot 60 to 47`), including the
BodySlide ShapeData so a rebuild keeps it; the disabled `my UBE output` copies were left alone.

**A slot move is 2 layers, not 1:** the ARMO/ARMA `BodyTemplate.FirstPersonFlags` AND every mesh's
BSDismember partition id. Leave the meshes and the piece goes invisible. And check for a UBE-lane
twin ARMA — `housecarl_cross_plugin_query type=ARMA where="WorldModel[0].File contains <folder>"`
finds it; the converter mints one that is NOT in the ARMO's Armature list (SkyPatcher attaches it),
so a records-only search misses it.

**Rejected: byte-patching the DLL to exempt slots.** It would work (rewrite the `HasPartOf` helper
to any-bit and widen the 18 masks) but slot 47 — the Campfire backpack slot — is used by 259 armor
records across 32 plugins, so a slot-wide exemption would make ~200 outfit pieces invisible to the
mod. And per [[outfit-wheeler-version-resource-lies]] the author ships no changelog, so the patch
would need redoing blind on every update.

**Why:** the natural assumptions here are both wrong — that a wheel this polished must have a keep
list, and that its JSON is a dead mirror like OES's.
**How to apply:** to keep anything on across a wheel swap, add it to every outfit; never look for a
setting. Re-run the tool whenever the user changes which jewellery they wear.

## 2026-08-23 — THE CHEST NEVER RECEIVES ANYTHING. Auto-stash DESTROYS items.

User reported losing a wig out of inventory on an armor swap ("i would understand it unequipping
the item but i'm completely losing it"). Save forensics settled it:

- **All 45 co-saves/saves in the CS profile (08-22 and 08-23) have ZERO changeforms for
  `OutfitWheeler.esp` (full index 0x42).** The chest ref `0x42005901` is present in the save's
  formIDArray but has never been modified. Scan validated: every changeform resolves (0
  unresolvable, no rtype 3), and 180 OTHER full plugins do have changeforms, so the method works.
  Plugin index verified against rawIDs the mod itself wrote (FurSet 0x65, Ninirim 0x62 — both OK).
- `PrismaOutfitWheel.json` records **`wardrobeContainerFormID: 0`** — no container ever resolved.
- So **"Retrieve" cannot bring a swap-stripped item back** — the chest is empty. Anything auto-stash
  took on a swap is GONE, not stored. Do NOT tell the user to Retrieve it.

Honest limit: I proved the chest never receives items, not the exact fate of the removed item.
Deletion is the reading that fits (a null container arg to RemoveItem deletes), and it matches the
mod's own `LookupForm` formType==0 footgun documented above, but it is not disassembly-proven.

The Stash*/Retrieve* functions in the DLL are all `*Listener(const char*)` — **manual PrismaUI
button handlers** operating on outfit SLOTS/WHEELS, a separate path from the swap-time auto-stash
(`bAutoStashInactive` -> `autoStashEnabled`). Only the manual path carries the guard string
"OutfitWheeler_WardrobeChestRef not found! Make sure OutfitWheeler.esp is enabled." The auto path
has no such guard.

**FIX APPLIED 2026-08-23: `bAutoStashInactive=1` -> `0`** in
`mods\Authoria - MCM and INI Settings\MCM\Settings\OutfitWheeler.ini`. Swap now only UNEQUIPS
non-target pieces; they stay in inventory. Single byte changed, CRLF preserved (sed -i strips CRLF
here - use a binary replace). Backup: `_backups\2026-08-23 - Wheeler autostash off`.
Cost of the fix: outfit pieces now accumulate in inventory (weight matters under Requiem).

Also confirmed this session: **the wig was in only 1 of the 11 wheel outfits** (`a860_Swan`,
`000F68:Tullius Wig 3.esp`, slot 31 Hair, MajorFlags=0 so playable — fully eligible for stripping),
present only in `dreamy gown`. Every other outfit swap therefore took it. OES NG is EXONERATED:
its co-saves hold only Auri + Lucien assignments, and its session log shows no player processing.

Related: [[oes-automatic-mode-eats-inventory]] [[save-file-forensics-for-visual-bugs]]

Related: [[outfit-wheeler-27-wardrobe-esp]], [[oes-permanent-visuals-via-skin]],
[[bodyslide-variant-sets-share-output-paths]]

## 2026-08-23 (b) — ROOT CAUSE: the DLL and the ESP disagree on the chest's FormID

Disassembled the chest resolution helper (one call site, rva 0x1AD30). It tries TWO paths:

1. **EditorID lookup** for `OutfitWheeler_WardrobeChestRef`, then accepts formType 0x3D-0x46
   (reference types). Skyrim does not keep REFR EditorIDs in the runtime map, so this finds nothing.
2. **Hard-coded fallback**: `TESDataHandler::LookupForm(0x800, "OutfitWheeler.esp")`, and if that is
   not formType 0x3D, `LookupForm(0x801, "OutfitWheeler.esp")`. Nothing else.

**But the shipped `OutfitWheeler.esp` places the chest at local FormID 0x5901.** Both paths miss,
`wardrobeContainerFormID` stays 0, and auto-stash hands RemoveItem a null container. Those local IDs
0x800/0x801 are the light-plugin range — the author's DLL expects an ESL and ships a FULL plugin.
This is a plain author bug; the wardrobe is broken out of the box for everyone.
(An earlier guess in this file blamed the ref sitting in the cell's Temporary group. That is true of
the record but is NOT the cause — temporary refs are still in the runtime form table.)

**FIX APPLIED 2026-08-23:** renumbered the chest reference in `OutfitWheeler.esp` from local 0x5901
to **0x0800** — 4 bytes at file offset 0x20F, file size unchanged, record left in the Temporary
group. Verified: houseCARL resolves `000800:OutfitWheeler.esp` as the chest, check_errors clean
(0 dangling, 0 missing masters). Save-safe: no save has ever held a changeform for this plugin.
Backup: `_backups\2026-08-23 - OutfitWheeler chest formid`.
**Reverts on every Outfit Wheeler update** — re-apply after any update (and re-check the DLL's
expected local ID first, since the author may fix it).

`bAutoStashInactive` stays **0** until the user confirms in game that the wheel's manual Stash and
Retrieve actually move items. Only then flip it to 1.

Noted in passing: `OutfitWheeler.esp` also carries a stray CELL override of `Angarvunde03`
(Angarvunde Catacombs) — a dirty edit, currently inert because Lux.esp loads after it and wins.

Related: [[wheeler-rawids-die-on-esl-change]]

## 2026-08-30 — 2.8 broke the chest AGAIN, in a new way (and the plugin is now an ESL)

The 08-23 renumber was overwritten by the 2.8 update, as predicted. Two changes in 2.8's
`OutfitWheeler.esp`:

- **It is now ESL-flagged** (TES4 flags bit 0x200). It was a FULL plugin costing slot 253; it now
  sits at a LIGHT index and gives that full slot back. That flag flip alone shifts every later light
  index, so it invalidates wheel rawIDs — see [[wheeler-rawids-die-on-esl-change]].
- **The author renumbered the records to local 0x000001 (cell) and 0x000002 (chest).**
  **The DLL still hard-codes `LookupForm(0x800)` then `LookupForm(0x801)`** — re-disassembled the
  2.8 resolver at rva 0x1B000 on 08-30, byte-for-byte the same logic as 2.7. So the chest is STILL
  unreachable out of the box, just at a different wrong ID. `wardrobeContainerFormID` stayed 0.

**FIX RE-APPLIED 2026-08-30:** chest REFR renumbered 0x000002 -> **0x000800**, 4 bytes at file
offset 0x20F, size unchanged. houseCARL resolves `000800:OutfitWheeler.esp` as
`OutfitWheeler_WardrobeChestRef`, check_errors clean. Backup:
`_backups6-08-30 - Outfit Wheeler cloud-stash and profile fix`.
0x800 is inside the light range, so this is now the natural ID for the record anyway.

**`bAutoStashInactive` was found back at 1** (the DLL writes the INI itself, so an in-game toggle
re-enables it). Set to 0 again. Until the wardrobe is confirmed working in game, "auto store in
cloud" ON = items destroyed on every swap, because RemoveItem gets a null container.

**Check this on EVERY update:** the flags byte at offset 0x09, the chest's local FormID at 0x20F,
and the DLL's expected ID at rva ~0x1B093 / 0x1B0C1 (`mov edx, 0x800` / `mov edx, 0x801`).

## 2026-08-30 (b) — CORRECTION: the swap RETRIEVES from the chest. A dead chest = "equipping does nothing".

Disassembled `PerformOutfitSwap` properly (it is the unnamed function at rva **0x1B810**, called by
the `EvaluateAndQueueChange` TaskLambda that logs "EXECUTING PerformOutfitSwap"). It resolves the
chest ONCE at 0x1B9E5 into **r14** and then runs five phases:

1. build the target outfit's FormID list (ARMO, playable, not slot-39);
2. collect worn items;
3. **unequip + stash**: for each worn item NOT in the target list, `UnequipObject`, then
   `cmp autoStashEnabled,0 / je` **and `test r14,r14 / je`** before `RemoveItem(..., reason=4,
   otherContainer=r14)`;
4. **RETRIEVE**: `test r14,r14 / je 0x1BE21` — with a chest, read its inventory and `RemoveItem`
   every target-list piece OUT of the chest INTO the player;
5. **equip**: read the PLAYER's inventory and `EquipObject` each target piece found there. A piece
   that is not in the player's inventory is silently skipped.

**So the failure chain the user named is exactly right.** Chest unresolvable -> phase 4 is jumped
-> phase 5 finds nothing on the player -> the wheel equips NOTHING and reports no error. The whole
point of cloud storage is that the pieces are NOT in your inventory, so a dead chest is total
failure, not a degraded mode.

**CORRECTION to the 08-23 section above: auto-stash does NOT destroy items in 2.8.** The
`test r14,r14 / je` at 0x1BC8E guards the RemoveItem, so a null container skips the stash rather
than deleting into it. The earlier "deletion is the reading that fits" was flagged at the time as
not disassembly-proven; it is now disproven for 2.8. Failure mode with a dead chest is inert, not
destructive — pieces just accumulate in inventory.

**`bAutoStashInactive` is back to 1** now that `000800:OutfitWheeler.esp` resolves. Leaving it off
would have been fixing the symptom the user explicitly did not have.

**Diagnostic shortcut for next time:** "outfits save fine but equipping does nothing" + a wheel JSON
with `wardrobeContainerFormID: 0` IS this bug. Check that field first — the mod writes its own
verdict there.

## 2026-09-03 - 3.0 update: chest bug persists, fix offset moved to 0x156; plugin+localID path is ALIVE now

3.0's ESP again ships the chest at local 0x000002 and the DLL still wants 0x800/0x801 (now also tried on a
`PrismaOutfitWheel.esp` name). Renumbered at **file offset 0x156** (the 3.0 ESP is 699 bytes, 1 master).
The rawID-only rule above is OBSOLETE for 3.0: the loader resolves plugin+localID first (compile index at
+0x478 / +0x47a) and uses rawID only as a fallback. Settings INI moved to `SKSE/Plugins/OutfitWheeler.ini`
(`bAutoStashInactive` now under `[AutoSystem]`). Full notes: [[outfit-wheeler-30-update]].
