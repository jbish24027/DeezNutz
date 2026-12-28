---
name: serana-hood-spam-and-outfit-lock
description: "Tracker #241 (hood animation spam) + #242 (outfit locked) both come from SDA's 12-second mental-model tick; BOTH FIXED 2026-08-27 (new-game only) - #242 by removing our Haberdashery redirects, #241 by ManageHood=false"
metadata: 
  node_type: memory
  type: project
  originSessionId: fe35a636-b0a7-40a3-8f82-1395951a1ab7
  modified: 2026-08-27T16:19:46.600Z
---

Both bugs live in ONE script: SDA replaces Dawnguard's `dlc1_npcmentalmodelscript` on quest
`DLC1NPCMentalModel` (002B6E:Dawnguard.esm). `SecondsBetweenPeriodicUpdates = 12`. `OnUpdate` ->
`CheckOutfit` -> (at its end) `CheckHood`, then re-arms. **Disabling SDA's outfit feature in dialogue
returns from `CheckOutfit` BEFORE `CheckHood`, so it kills BOTH symptoms in an in-progress save** —
that is the user-side workaround to hand out.

## #241 hood spam — FIXED 2026-08-27 by making the hood WORK (in-game confirmation pending)
`CheckHood` logic (disassembled from the pex in SeranaDialogAddon.bsa):
outdoors + not cured + GameHour 5..19 + worldspace not in SunDamageExceptionList => ShouldWearHood.
Then `if !GetEquippedArmorInSlot(31)` -> `PlayIdle(shfwa_hood_wear)`, `Wait(1.1)`, `EquipItem(Hoodie)`.
**`GetEquippedArmorInSlot` takes the RAW biped slot number 30-61, not a 0-31 index** (proved from
UBE's own `UBE_TNG_53M.psc` calling it with 52/53). So the guard reads biped slot 31 = Hair.

THREE independent, each-sufficient breaks — any one causes the infinite retry:
1. **Universal Serana Hood Patches** (Nexus 152559) strips slot 31 off the hood. Its one SkyPatcher
   line uses SkyPatcher's INDEX numbering (index = slot-30): `bipedSlotsToRemove=1,11,13` = slots
   31/41/43, `bipedSlotsToAdd=12` = slot 42. `housecarl_skypatcher_read 00E6A0:Dawnguard.esm` replays
   it: `Hair, Circlet -> Circlet`. The guard can never pass. PRIMARY CAUSE.
2. **She has no hood in inventory at all.** The hood only ever lived in `DLC1SeranaOutfitHooded`
   (010DD2), and the UBE replacer's outfit ini strips it from there too. SDA never AddItems the hood —
   `Hoodie` is only ever GetItemCount/Equip/IsEquipped/RemoveItem. So EquipItem no-ops.
3. **The replacement ARMA has no UBE race.** `USHPHoodAA` (000800:UniversalSeranaHoodPatches.esp)
   lists 20 vanilla races, no `UBE_AllRace.esp|5A184`. UBE races have `ArmorRace = null`, so there is
   no fallback. Even a successful equip renders nothing.

The mod's OWN Nexus FAQ has this exact open bug: "Q: Serana keeps doing the hood animation! A: I have
not found the offending mod yet." The offender is that patch + SDA. **Its "No Hood" FOMOD option would
NOT fix us** — it is only `clearArmorAddons=true`, which leaves slot 31 on the ARMO but she still has
no hood to equip, so the loop continues.
### FIRST fix, then REVERTED — `ManageHood = false`
Briefly added `ManageHood=false` as a new ScriptBoolProperty on `dlc1_npcmentalmodelscript` in
`Authoria - Haberdashery.esp` (the VMAD carries 51 props and does NOT include this one, so the pex
default TRUE is in force and nothing can turn it off from a plugin). With it false, CheckHood hits
`return None` at instruction 15 before any PlayIdle/EquipItem. **REVERTED the same day** — user decided
they DO want SDA's hood behavior. Recipe kept because it is the clean kill-switch if ever wanted:
`housecarl_bulk_apply` verb=Add, field_path=`VirtualMachineAdapter.Scripts[0].Properties`,
compose={type:'ScriptBoolProperty', fields:{Name:'ManageHood', Flags:'Edited', Data:'false'}}.
Note `set_field` in_place REFUSES a record the target plugin does not already own — use `into=` to add
a new override to an existing houseCARL patch.

### ACTUAL fix 2026-08-27 — make the hood WORK (user goal: keep SDA hood behavior, hair not ruined)
Key measurement that decided the design: `meshes\UniversalSeranaHoodPatches\Hood\hood_1.nif` has ONE
shape, 'Hood', partition 42, and **no hair geometry**. So "Universal Hood with Hair" = an ENLARGED hood
on the circlet slot that leaves your own hair visible underneath — and the mod's page admits "some hairs
may clip". THAT is the "ruined hair". Putting the hood back on slot 31 hides the hair headpart, so it
cannot clip, AND satisfies SDA's guard. The two goals are the same change, not a trade-off.
Three edits, all verified:
1. `armor\zzzz - Authoria Serana Hood\zzzz - Serana Hood Slot 31.ini` in the Serana UBE Face patch mod:
   `filterByArmors=Dawnguard.esm|E6A0:bipedSlotsToAdd=1`. skypatcher_read confirms it replays LAST and
   the final state is `Hair, Circlet`. Folder AND filename both start `zzzz` so it sorts after
   `zzzSeranaUniversalHood.ini` under either filename or full-path ordering.
2. `outfit\zzzz - Authoria Serana Hood\zzzz - Serana Hood In Outfit.ini`:
   `filterByOutfits=Dawnguard.esm|16903:formsToAdd=Dawnguard.esm|E6A0` — she must OWN a hood; SDA only
   equips, never adds, and DELETES it on take-off. Outfit now 9 items (8 UBE + hood).
3. UBE race added to the hood's armature: `AdditionalRaces` += `05A184:UBE_AllRace.esp` on
   `000800:UniversalSeranaHoodPatches.esp`, written as an OVERRIDE into
   `Authoria - Patch - Serana UBE Face.esp` (load order 4058, hood mod is 283, so it wins and survives
   hood-mod updates). SkyPatcher CANNOT do this — it has no ARMA record type. check_errors clean.
Backup folder: `2026-08-27 - Serana hood restore` under `_backups`.
**Keep the Wet and Cold exclusion** — a W&C fur hood would grab the head slots, satisfy SDA's guard
spuriously, and render nothing (WIC hoods are not UBE-converted).
TWO THINGS STILL UNPROVEN IN GAME (do not claim fixed until observed):
(a) SDA RemoveItem-deletes the hood on take-off, so it depends on the outfit re-supplying it. If
    `SetOutfit` re-adds+re-equips every 12s tick, expect a TAKE-OFF animation loop instead — the same
    bug mirrored. Could not settle this statically.
(b) Hair-hiding is assumed to key off the ARMO's slot-31 occupancy, not the ARMA's (the ARMA stays
    slot 42 to match its mesh partition). If hair still clips, that assumption is wrong.

## Hood DISTRIBUTION exclusion — Wet and Cold, 2026-08-27
User rule: **Serana must be excluded from ANYTHING that gives her a hood** — any hood hides or clips
her UBE hair. Wet and Cold's Gear module is the only framework in this list that hands hoods to NPCs.
`_wetequipcold.psc ChooseHood()` does `AddItem`+`EquipItem`, gated on `!targ.GetWornForm(0x00000002)`
(slot 31 empty) — and slot 31 is ALWAYS empty on her because her UBE hair is a head PART, not armor.
The same slot-31 emptiness that breaks SDA's hood check also makes W&C think she needs a hood.
The ONLY grant path is SPID (grep proved no `AddSpell` of the gear spells outside `_WetNPCSPID_Script`),
so one exclusion covers cold hoods, rain hoods, cloaks, gloves, face covers and goggles.
FIX: added `-0x2B6C~Dawnguard.esm` to the FORM-filter section of the single line in
`Authoria - Papyrus - Wet and Cold Optimized\WetAndColdSPIDPatch_DISTR.ini` (that line already excluded
Danica, same shape). SPID form filters: `-` = exclude, always AND, comma-separated. That file is **LF,
not CRLF**. Backup folder: `2026-08-27 - Serana W&C hood exclusion` under `_backups`.

**Hood-render gate on her (measured, reusable):** `00UBE_NordRace.ArmorRace = null`, so an ARMA must
list `05A184:UBE_AllRace.esp` explicitly or it renders NOTHING on her. 158 hood ARMAs in this list do.
Winter Is Coming hoods (`1nivHood*`, what W&C's cold list feeds on) were NOT UBE-converted, so W&C's
hoods would equip-but-not-render on her. TRAP: the UBE converter ini is **FormID-keyed**, so grepping
it for an EditorID like `1nivHood` proves nothing — query ARMA `references=[05A184]` +
`editorid_contains=` instead.
UNRESOLVED: a user screenshot shows a fur-lined hood actually RENDERING on her, which means it has a
UBE-valid armature — so it is NOT a W&C/WIC hood, NOT the Serana hood, and NOT hood geometry inside the
Wine Duchess cloak (`!UBE\OriSerana\Armor\Cloak_1.nif` inspected: shapes Cloak_Star/Cloak_Button/
Cloak_Main + 2 collision shapes, zero head geometry — hypothesis tested and FAILED). Identify it with
`prid 02002B74` + `showinventory` before chasing further.

### 2026-08-27 (b) — hood SWAPPED to Obi's Hood&Steel (user picked it; the vanilla one clashed)
In-game test PASSED first: hood raised once, no animation loop, hair returned intact on take-off. So
both unknowns from the earlier fix are now settled — the outfit DOES re-supply the hood quietly (no
take-off loop), and hair-hiding DOES key off the ARMO's slot-31 occupancy.
The vanilla hood just looked wrong (brown leather/fur, from **Faction Armors and Weapons Retexture SE**
which wins `textures\dlc01\clothes\vampire\hood_d.dds`) against the wine-red outfit. Measured and
confirmed for the record: the UBE Serana replacer ships NO headwear (9 ARMO = 8 pieces + skin, 16
meshes), and the Wine Duchess set itself has none either. There was never a matching hood to recover.
INSTALLED Nexus 136388 "Obi's Hood and Steel Armor" as 2 mods, all 5 profiles, matching the existing
`Obi's <name> 3BA` / `Obi's <name> UBE` convention:
  `Obi's Hood and Steel Armor 3BA` (main, 53 files) + `Obi's Hood and Steel Armor UBE` (patch, 14 files).
  3BA bodyslide archive deliberately SKIPPED (Serana is UBE-lane).
Why this hood needed no patching from us: it already carries biped slots 31+41 (guard passes AND hair
hidden), its UBE armature `0_H&S_Hood_UBE` already lists `05A184` among 16 UBE races, and it already has
ArmorLight + REQ_ArmorSet_Leather + ArmorHelmet. **Both plugins were ALREADY ESL-flagged by the author** —
zero cost against the 254 full cap; don't re-flag them.
Per user "only the hood": all 6 ConstructibleObject recipes stripped in place (12 records remain, 6 ARMO
+ 6 ARMA; the 5 unused pieces stay inert and uncraftable).
Wiring: SDA `Hoodie` property (quest 002B6E, Scripts[0].Properties[12]) repointed to `000D63:Obi's
Hood&Steel.esp` in `Authoria - Haberdashery.esp` (gained that plugin as a master; it loads 708 vs
Haberdashery 4040, so ordering was already correct — NO re-sort, and never LOOT). Outfit ini now adds
`Obi's Hood&Steel.esp|D63` instead of the vanilla hood. The slot-31 ini was DELETED and the USHPHoodAA
race override REMOVED from the Serana patch (both moot; the removal also pruned a needless master).
**`Universal Serana Hood Patches` is now completely inert for her** — candidate for removal.
*** OPEN: the UBE hood mesh must be BUILT in BodySlide (group `Obi_H&S_UBE`, output
`Meshes\!UBE\Obicnii\HoodandSteel`). asset_status confirms `meshes\!UBE\Obicnii\HoodandSteel\Hood_1.nif`
is ABSENT right now, so until the user builds it the hood equips INVISIBLE. I cannot build it (never
launch MO2/BodySlide). ***
Backups: `2026-08-27 - Obi Hood install` under `_backups`.
MO2 registration method that worked (4 files x 5 profiles, all-or-nothing pre-flight, script in
scratchpad `register_obihood.py`): modlist.txt / loadorder.txt / plugins.txt / **plugingroups.txt**
(flat alphabetical `plugin|group`; main -> "Gameplay - Armors and Weapons", UBE patch -> "Visuals -
Character Visuals"). **TRAP: plugins.txt is LF in DEEZ CS NUTZ + PICTA EXPERIMENT but CRLF in the other
three profiles**, while modlist/loadorder/plugingroups are CRLF everywhere — preserve per FILE, not per
profile.

Same tick, separate noise: `SneakingBug()` Disable/Enable's Serana every 12s while the player sneaks
out of combat, printing "Serana refreshed." Looks similar, is not the hood bug.

## #242 outfit locked — FIXED 2026-08-27
SDA's outfit system = `SDA_OutfitController` on quest `SDA_MainDialogue` (05DFE1:SeranaDialogAddon.esp):
3 wardrobe chests (Home/Town/Adventure) -> FormList -> `LeveledItem.Revert()+AddForm()` -> Outfit.
`CheckOutfit` re-decides by LOCATION every 12s and re-applies, overriding anything the player equips;
when the relevant list is empty it falls back to the `DLC1SeranaOutfit` property.
Global `SDA_DefaultOutfit` (63012B) is a TOGGLE, not a latch: topic 63012D (condition ==0) sets it to 1,
and its follow-on INFO 02E102 (PreviousDialog=63012D, no conditions, no spoken line) sets it back to 0.

CAUSE: `Authoria - Haberdashery.esp` wins BOTH SDA quests and repointed three outfit properties to its
own `SeranaCustomOutfitFull` (000810, a 4-piece Twilight Princess set) — including
`SDA_OutfitController.AdventureOutfit`, which SDA ships pointing at its own `SDA_OutfitAdventure`
(verified by reading `plugin=SeranaDialogAddon.esp`). Plus SkyPatcher line 69 of
`Authoria - Haberdashery.ini` forced her base `outfitDefault` to the same outfit every game load.

FIX APPLIED (user chose "remove our redirects entirely", MO2 closed, backups in
`_backups\2026-08-27 - Serana outfit redirect removal`):
1. ini line 69 commented out (CRLF preserved via a Python byte replace — `sed -i` flattens these files).
2. `DLC1NPCMentalModel` script prop `DLC1SeranaOutfit` -> `016903:Dawnguard.esm`.
3. `SDA_OutfitController.SeranaDefaultOutfit` -> `016903:Dawnguard.esm`.
4. `SDA_OutfitController.AdventureOutfit` -> `EF275B:SeranaDialogAddon.esp`.
All three plugin edits done IN PLACE via `housecarl_set_field target=... in_place=true`; file size and
masters unchanged, `check_errors` clean. She now wears the UBE replacer's 8-piece Wine Duchess set,
because the UBE ini had already written those pieces into `DLC1SeranaOutfit` and our redirect was the
only reason they never showed. Outfit 000810 is now unreferenced but left in place.
**Script-property parts are new-game only**; the ini part applies on next load in any save.

Gotcha worth keeping: two of our own layers were fighting over her and Haberdashery silently won, so the
UBE replacer's whole outfit feature was dead. Related: [[serana-ube-multiform-bald-dark-face]],
[[ied-race-filter-vs-ube-races]], [[ube-outfit-lane-architecture]], [[mo2-files-are-crlf-sed-flattens-them]],
[[ask-before-batch-load-order-writes]]
