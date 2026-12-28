---
name: oes-permanent-visuals-via-skin
description: Kaidan's wig loss is caused by Kaidan - Immersive Features, NOT OES (he isn't even tracked); never Import the on-disk OES JSON
metadata:
  node_type: memory
  type: project
  originSessionId: eb950a1d-0ad1-48b3-af53-cb22f333328b
  modified: 2026-08-23T08:52:18.028Z
---

**SUPERSEDED 2026-08-23 on the tracking question — Kaidan WAS later imported into OES, and has now been removed again.** He held assignment `0x2f9c|0Kaidan.esp` with `currentOutfitName: "Kaidan - base"` and 28 location outfits. The log line `Updated outfit for actor Shackled Prisoner, ID: 2164273052` (= `0x81002F9C`) proved OES was force-dressing him in his full 5-piece base kit *inside the Thalmor prison*. Untracked from all 61 co-saves that carried him on 2026-08-23 (see [[oes-ng-cosave-authoritative]]); his assignment block is parked at `_tools\oes-cosave\kaidan-oes-assignment.json` to restore **after the prison**. Everything below about KIF still holds.

**(original, 2026-08-02) Kaidan is NOT tracked by OES.** `actorOutfitAssignments` holds only Lucien, Auri and the Player; `SkyrimOutfitEquipmentSystemNG.log` contains `Removing actor Kaidan`. So OES was never what stripped his Yasha wig — the real source is **Kaidan - Immersive Features** (KIF): ~90 dialogue fragments that `SetOutfit` through `KaidanChanging` (`B4322D`, an EMPTY outfit) and 11 outfits backed by empty LeveledItems.

**NEVER Import `overwrite\SKSE\Plugins\OutfitEquipmentSystemNGData.json` as it sits.** Import is a whole-document replace against the authoritative co-save. The on-disk file has no Kaidan assignment and no entry at all for **Enora**, a 5th tracked actor the log shows being stripped on a ~2s cadence. Importing it untracks people and destroys co-save-only state. Correct order is always: MCM **Export** first → edit that fresh file → Import.

**OES assignments key on the PlacedNpc reference, not the NPC base.** Kaidan is `0x2f9c|0Kaidan.esp` (KaidanRef), NOT `0x2f9a`. Confirmed via runtime actor ID 1996500892 = 0x77002F9C. Writing the base FormID silently no-ops.

**Self-healing ESP fix that exists for KIF:** its 11 wardrobe outfits each point at an empty LVLI that fragments rebuild with `LeveledItem.Revert()` + `AddForm()`. `Revert()` restores the **ESP-defined base entries**, so a wig written into those base entries reinstalls itself on every wardrobe change.

**Tried and FAILED:** adding the wig ARMA (`000851`) to `VorstagSkinNaked` (`000009:HSFVorstag.esp`). Cause found later: 12 of the wig NIF's 13 shapes carry plain `NiSkinInstance` with **no dismember partitions**, so a skin-ARMA assembly has nothing to place. Rolled back; plugin restored.

**Headpart route costs physics.** A CK facegen bake flattens hair to NPC Head + NPC Spine2 and drops the `NiStringExtraData` SMP binding — proven by `karlach_hair`/`karlach_hair_2` inside Kaidan's own facegen. The wig NIF carries 344 NiNodes + a binding to `Yasha.xml` (275 bones); the bake cannot preserve that.

Other constraints: the wig ARMO is `NonPlayable` (winner HSFVorstag.esp), so it is hidden from the MCM picker by default. It was slot 31 ONLY (any helmet evicted it) until `Kaidan Wig Slot 44 Patch.esp` moved it to slot 44 on 2026-08-17 — which then cost the scalp, see [[armo-reslot-needs-nif-partition]]. OStim already skips wigs via `IsWig()`/`CanUndress()`.

Related: [[oes-ng-cosave-authoritative]], [[lucien-oes-slot32-investigation]]
