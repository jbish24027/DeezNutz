---
name: batch-install-20260925-sorceress-hearth-ucfu
description: "Batch 2 of 2026-09-25: Ufok Sorceress Attire (191276) as Clothing lane with native UBE lane + Skirt Fix + PBR 4K and a per-outfit Requiem economy patch; High Quality Hearth PBR 1.2 (190237) above the 1.1 mod; Upper Class Furniture Upgrade 4k (192991) above The Royal Seat - AIO. BodySlide builds + PGPatcher rerun owed by the user; nothing launched"
metadata:
  node_type: memory
  type: project
  originSessionId: 44b7cfb5-b3c6-4d20-af39-2729433b285f
  modified: 2026-09-25T18:23:49.561Z
---

Ledger: `C:\1. AUTHORIA\MODS-ADDED-20260925-BATCH2-SORCERESS-HEARTH-UCFU.md`. Profile backups
`*.bak-batch2-20260925` / `*.bak-batch2b-20260925`; extras in `_backups\2026-09-25 - Sorceress Attire batch\`.
Tools reused from the 09-24 batch (`place.py`, `write_meta.py`, `install_batch2.py`, `winners_b2.py` in the
session scratchpad).

**Ufok Sorceress Attire (Nexus 191276).** Four archives -> four folders stacked directly above `Shanoa Armor -
UBE`: `- PBR 4K` (PBR profile only) / `- Skirt Fix` / `- UBE` / main. Decisions: the CLOTHING plugin lane
(mage outfit; Clothing type is what keeps a cosmetic away from the Reqtificator's rating scaler); only the 3BA
BodySlide set (the CBBE set writes the same `meshes\ufok\TSorceress` outputs); the UBE archive is a NATIVE UBE
lane - six `*_UBE` ARMAs on the 00UBE_* races, world models under `meshes\!UBE\Ufok\TSorceress`, ARMO overrides
adding them - exactly the converter's architecture, so nothing to mint. Its slider set outputs to
`meshes\!UBE\ufok\TSorceress`; both skirts share `meshes\Ufok\TSorceress\Skirt.xml` (Skirt Fix 1.31 = corrected
bone list; FSMP 3.5.0.0 installed). Plugins: `ufokSorceress.esp` after `Shanoa Armor.esp` (Gameplay - Armors and
Weapons), `ufokSorceress UBE patch.esp` after `Shanoa Armor UBE patch.esp` (Visuals - Character Visuals).

**Per-outfit Requiem patch pattern (confirmed from `Authoria - Reqtificated - Helga Armor.esp`):** ESL, masters
= outfit esp + its UBE patch, group `Authoria - Reqtificated`, plugin placed after the previous per-outfit patch
(`Authoria - Reqtificated - Shanoa Armor.esp`, before Requiem for the Indifferent). Built with houseCARL:
`housecarl_forward` the ARMOs FROM THE UBE PATCH (so the UBE armatures survive - forwarding from the base esp
would delete them and make the outfit invisible on UBE actors), then `housecarl_apply into=` for value/weight
(body 20/1, other slots 10/1) and keyword fixes (gloves ClothingFeet -> ClothingHands, skirt drops
ClothingFeet). The author's UBE patch has the converter's first-person gap (its `_UBE` ARMAs point
FirstPersonModel at the vanilla-lane `Ufok\TSorceress\body_1.nif` / `hands_1.nif` = 3BA skin in first
person), so the two ARMAs with first-person models (SorceressAttireAA_UBE, SorceressGlovesAA_UBE) were
forwarded into the same patch and repointed to the `!UBE\...` meshes - UBE_AllRace.esp became a master.
houseCARL writes a NEW patch WITHOUT the ESL flag - set bit 0x200 at TES4 offset 8 by hand (override-only,
safe); a later `into=` rewrite KEPT the flag (verified 09-25), so flip once and re-check after any rewrite. Folder `houseCARL - Authoria - Reqtificated - Sorceress Attire` above
`houseCARL - Authoria - Reqtificated - Armor Folder`. RftI masters 225/254 before this batch.

**High Quality Hearth PBR 1.2 (190237 file 804396):** ships only textures/pbr + jsons + meshes that reference
the 1.1 texture NAMES, so the 1.1 non-PBR mod (file 798107) must stay enabled directly below. 03.nif is
byte-identical to 1.1; 02.nif is new and stays shadowed by `Authoria - PG Output - PBR` (patched Assorted Mesh
Fixes copy) until the user re-runs PGPatcher. PBR profile only. No emissive shapes -> the embers-white issue
cannot hit it. Non-PBR 1.2 exists on Nexus (804395), not installed.

**Upper Class Furniture Upgrade 4k (192991 file 810306):** placed above `The Royal Seat - AIO` (which ships
upperbench01-03 + upperchair01), so the new benches win; swap the two lines to give the benches back. Still
outranked: `Rally's Jorrvaskr Carpetry` (jarl-table cloth), `Lux (main) - rerun` (uppertable01custom01), and in
the PBR profile 11 patched copies in the PG output until the rerun. FURN/CONT records still point at the vanilla
model paths (no repointing). Enabled in all six.

**Why:** the user attached the six archives. **How to apply:** the user must build both BodySlide groups
("Ufok Sorceress Attire 3BA" -> `Authoria - Bodyslide Output - 3BA`, "UfokTravelingSorceress UBE 2.0" ->
`Authoria - Bodyslide Output - UBE`) and re-run PGPatcher for the PBR profile; first wear = check neck/wrist
seams on the UBE lane (vertex parity with the installed UBE 2.0 body was not measured).

Related: [[batch-install-20260924]], [[ube-outfit-lane-architecture]], [[authoria-armor-requiem-convention]],
[[bodyslide-variant-sets-share-output-paths]], [[pg-patcher-pbr-embers-revert]].
