---
name: authoria-armor-requiem-convention
description: "The load order's own outfit-armor Requiem convention, measured across 234 patched records - derive new armors from THIS table, not from scratch; Clothing type is what permanently protects a cosmetic from the Reqtificator"
metadata: 
  node_type: memory
  type: project
  originSessionId: 4be3c88e-86e3-42d9-a55d-f0a27d19ddb5
  modified: 2026-08-28T14:43:13.858Z
---

`Authoria - Reqtificated - Armor Folder.esp` is where every user-added outfit mod gets its Requiem
balance. Measured 2026-08-28 across its 234 Sera records: **ten buckets, zero variance inside a
bucket.** It matches Requiem's own Light Leather/Hide ladder exactly, so this table IS the
comparable — use it instead of re-deriving.

| slot | type | AR | value | weight | keywords |
|---|---|---|---|---|---|
| 32 body armored | LightArmor | 150 | 100 | 5.0 | ArmorLight `06BBD3` + REQ_ArmorSet_Hide `06BBDD` + ArmorCuirass `06C0EC` + VendorItemArmor `08F959` |
| 33 hands armored | LightArmor | 45 | 30 | 1.5 | …ArmorGauntlets `06C0EF`… |
| 37 feet armored | LightArmor | 45 | 30 | 1.5 | …ArmorBoots `06C0ED`… |
| 32 body cosmetic | Clothing | 0 | 20 | 1.0 | ArmorClothing `06BBE8` + VendorItemClothing `08F95B` + ClothingBody `0A8657` |
| any other slot | Clothing | 0 | 10 | 1.0 | ArmorClothing + VendorItemClothing |

Jewelry slots use ArmorJewelry `06BBE9` + VendorItemJewelry `08F95A` + ClothingRing `10CD09` /
ClothingNecklace `10CD0A` + JewelryExpensive `0A8664`.

**Why Clothing is the load-bearing field.** Read from the source
(`…Reqtificator\Transformers\Armors\ArmorRatingScaling.cs`): the scaler returns early on
`ArmorType.Clothing` and on any record with no armor-PART keyword. Everything else with a part
keyword and `ArmorRating < threshold` (light body 62, feet/hands 18) gets
`AR = AR*3.3 + offset` (66 body, 18 otherwise). So a cosmetic left as LightArmor at AR 5 is
silently rescaled to 34.5; typed Clothing it stays 0 **forever**. This is the fix for outfit mods
that ship accessories on slots 46/52/53/54/58/59/60 with a real rating.

Never hand-stamp `REQ_Armor_Resistance_Ranged_*` or `REQ_Tempering_*` — Reqtificator outputs,
assigned from the SET keyword. (The relief patch carries them only because it was forwarded from
RFTI output.)

**How to measure the convention fresh:** `_tools\mod-install-helpers\armo_read.py` parses ARMO
balance fields straight out of a plugin file (slots, type, AR, value, weight, keywords) — one pass
over the patch beats hundreds of read_record calls. Bucket by (slots, armortype) and read the
table off it.

Ops go in via `bulk_apply into="Authoria - Reqtificated - Armor Folder.esp"` in **~45-op chunks**;
bigger calls hit a transient `IOException: Unable to remove the file to be replaced` (Defender
holding the just-written esp) — **just retry, it is not a real failure**. Related:
[[reqtificator-254-master-cap]], [[bulk-esp-by-verbatim-record-copy]].
