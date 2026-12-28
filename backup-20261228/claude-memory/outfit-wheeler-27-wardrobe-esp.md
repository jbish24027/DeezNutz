---
name: outfit-wheeler-27-wardrobe-esp
description: "Outfit Wheeler 2.7 (2026-08-18) added its first ESP - a full plugin costing a slot; UI is byte-identical to 2.6, and the new wardrobe physically moves items"
metadata: 
  node_type: memory
  type: project
  originSessionId: 1a7ff499-92cc-44a2-ba11-fc2ba1953595
  modified: 2026-08-18T16:49:21.579Z
---

**Updated 2026-08-18 to 2.7.** Supersedes the 2.6 note in
[[outfit-wheeler-version-resource-lies]] (the DLL still reports a bogus version, so keep diffing).

**The author publishes no changelog for this mod** — 2.7's Nexus changelog is empty. Derive updates by
diffing, which is how the below was established:

- All five PrismaUI interface files are **byte-identical** to 2.6. Only the DLL changed.
- 2.7 adds a wardrobe: `StashAllOutfitsToWardrobe`/`RetrieveAllOutfitsToPlayer`,
  `StashSlotOutfit`/`RetrieveSlotOutfit`, `StashWheelOutfits`/`RetrieveWheelOutfits`, and deleting a
  slot or wheel now returns its items to inventory. `AdaptiveWardrobeManager` already existed in 2.6.

**2.7 ships the mod's first plugin, `OutfitWheeler.esp`, and it is a FULL plugin.** It defines exactly
two records and overrides nothing: `OutfitWheeler_HoldingCell` (a new interior cell) and
`OutfitWheeler_WardrobeChestRef` (a `PlayerHouseChest` placed in it). Clean sweep — 0 dangling refs,
0 missing masters. Enabled, in group `Interface - User Interface`, right after `SpellHotbar.esp`.
Without it the wheel still works; only the wardrobe calls fail.

**Slot cost: 252 → 253 of 254 full slots. One free.** Note the Magpie Manor plan wants 3 free — see
[[magpie-manor-plan]] and [[authoria-full-plugin-cap]].

**It CAN be ESL'd if the slot is needed.** Its records sit outside the light ID range so it needs
compacting first, but compaction should be safe: the DLL has **no hard-coded form ID** for the chest
(searched the binary for the `0x5901` immediate — zero hits) and looks it up by its editor ID string,
which survives compaction. Not done 2026-08-18 because a slot was still free and it means editing a
third-party plugin.

**Interaction to watch:** `Skyrim Outfit Equipment System NG` is enabled and the new wardrobe
**physically moves items out of the player inventory**. If it stashes a piece OES relies on for a
permanent visual, that visual drops. See [[oes-permanent-visuals-via-skin]] and
[[oes-ng-cosave-authoritative]].

**Why:** an empty changelog plus a silently-added full plugin is exactly the shape that eats a scarce
slot unnoticed.
**How to apply:** on every Outfit Wheeler update, diff the files against the backup rather than trusting
the page, and check whether a new plugin appeared.
