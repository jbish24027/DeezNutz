---
name: helmet-toggle-dav-stuck-slot31
description: "Wigs stop rendering = Helmet Toggle 2 left a HT_HiddenHelmetHairOnlyPlayer DAV override stuck on the player; it blanks EVERY biped slot 31 item. Lives in the SKSE co-save, survives reloads. Tool: _tools\dav-cosave\dav_cosave.py"
metadata:
  node_type: memory
  type: project
---

**Symptom (user, 2026-09-06, Luna):** "my wigs won't show". Trigger they gave: equipped a cloak
after leaving Riverwood Trader, it "did the helmet disappear thing", then took the cloak off.

**Cause.** Helmet Toggle 2 hides headgear through **Dynamic Armor Variants**, not by unequipping.
`ApplyVariant(player, "HT_HiddenHelmetHairOnlyPlayer")` -> DAV's
`Helmet Toggle 2.json` maps that variant to `replaceBySlot { "31": "Helmet Toggle 2.esp|844" }`
(an invisible mesh) + `overrideHead: showAll`. It is **slot-based, not item-based**, so while it is
applied ANY armor on biped slot 31 renders as nothing. Wigs are slot 31. HT's KID
`HT_IgnoreHeadgear|Armor|*Wig` does NOT protect them - that keyword only stops HT *managing* an
item, it does not exempt it from an already-applied slot replacement.

**Why it stuck.** `HT_PlayerAlias.OnObjectUnequipped` sets `iTypeOfHelmet = -1` when the unequipped
item has `ArmorHelmet / ClothingHead / **ClothingBody** / ClothingCirclet / HT_ArmorHelmetAlt /
HT_ArmorHood / HT_ArmorMask`. **A cloak carries ClothingBody.** Taking the cloak off wipes the
state machine but never calls `ResetHiddenVariant`, and reset is keyed on the *remembered armor*
(`ResetVariant(actor, fArrayEquippedHeadgear[i])`), so the override is orphaned. Helmet Toggle
never calls `ResetAllVariants` anywhere and has no MCM reset - it cannot recover on its own.

**It persists.** DAV serialises to the SKSE co-save (`DynamicArmorManager.Serialization.cpp`), so
reloading does NOT clear it.

## Where it lives / how to read it

Co-save plugin chunk **`FVAA` / `OVAA`**, plain JSON, no checksum:
`{"overrides":[{"actor":20,"variants":["HT_HiddenHelmetHairOnlyPlayer"]}]}` - actor 20 = 0x14 =
the player. A clean save reads `{"overrides":null}`. Fastest triage is just
`grep -a HT_Hidden *.skse` across `profiles\<profile>\saves`.

## Tool

`_tools\dav-cosave\dav_cosave.py` (written 2026-09-06):
`scan <saves-dir|file>` prints the DAV JSON per save;
`clear <dir> --actor 20 --variant NAME [--apply]` drops one override, dry-run by default,
`.bak-pre-dav-<ts>` per file. Refuses any co-save whose plugin walk misses EOF, and before writing
verifies the rewrite re-walks to EOF, plugin+chunk counts are unchanged, no unrelated plugin length
moved, the size delta equals the cut, and the JSON reads back. Empty list is written as `null` to
match DAV's own output byte-shape. Co-save layout notes in [[oes-ng-cosave-authoritative]] -
header is **20 bytes** here (magic, formatVersion, skseVersion, runtimeVersion, numPlugins).

**Applied 2026-09-06:** Save17 + Save18 cleared, -55 bytes each. Every other save in the profile
was already clean, incl. Save16 taken inside Riverwood Trader minutes earlier - which dates the
break to exactly the cloak the user named.

**In-game recovery without touching files:** hotkey **Y** (`HT_ManageHelmet`, keycode 21) while
wearing something on slot 31. `iTypeOfHelmet` is -1 so ManageHelmet rebuilds the worn array and the
show branch calls `ResetHiddenVariant`. Not guaranteed - it only resets entries the rebuild finds.

**Live HT settings** (`mods\Authoria - MCM and INI Settings\MCM\Settings\Helmet Toggle 2.ini`):
Helmet/Hood/Mask/Hat/Hotkey/Location/ParentLocation/Interiors/Dialogue/Combat/Unequip all = 1, so
HT is firing on nearly every event. Riverwood is a safe location (`HT_SafeLocations` FLM has
LocTypeTown, LocTypeStore, LocTypeCity, LocTypeDwelling, LocTypeInn), which is why it hid there.

**Durable guard, if it recurs:** give the wig the `HT_IgnoreHeadgear` keyword via KID so HT never
picks it up as index 1 (slot 31). Needs the specific wig's EditorID.

## "Failed to parse serialized data" in DynamicArmorVariants.log is BENIGN (verified 2026-09-06)

DAV's `Serialize` writes `{"overrides":null}` when the override map is empty, but its
`Deserialize` only accepts an array: disasm at `DynamicArmorManager::Deserialize` runs
`parse -> isObject -> ["overrides"] -> isArray`, and `null` fails the `isArray` test, so it falls
straight into the `Failed to parse serialized data` log line and returns. **It fires on every
clean load** and changes nothing - `Revert()` (a `clear()` on the map at `this+0xA8`) has already
run. Do not chase this line, and do not read it as a damaged co-save.

A chunk written by `dav_cosave.py clear` is **byte-identical** to one DAV writes itself:
plugin `FVAA` len 30, chunk `OVAA` ver 1 len 18, body `{"overrides":null}`. Verified against
untouched DAV-written saves. `SKSEPlugin_Load` sets unique ID `0x41415646` = `FVAA`, and registers
Save, Load AND Revert callbacks - so a pause-menu load is enough to drop a stuck override; no full
game restart needed.

Related: [[never-override-user-diagnosis]] (the user's cloak account was exactly right),
[[oes-permanent-visuals-via-skin]], [[ube-outfit-lane-architecture]].
