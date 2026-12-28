---
name: armo-reslot-needs-nif-partition
description: Re-slotting an ARMO/ARMA silently deletes only the shapes that carry a dismember partition — the NIF partition must move to the new slot too
metadata: 
  node_type: memory
  type: project
  originSessionId: 716d6cd0-17cf-45d9-879d-7c8acac09b56
  modified: 2026-08-23T08:51:58.146Z
---

Moving an armor to a different biped slot needs **three** edits, not two: the ARMO
`BodyTemplate.FirstPersonFlags`, the ARMA `BodyTemplate.FirstPersonFlags`, **and** the NIF's
`BSDismemberSkinInstance` body-part id. A shape only draws when its partition corresponds to a slot
the item actually occupies.

**Why:** the failure is partial and silent, so it never reads as a re-slot bug. Shapes with a plain
`NiSkinInstance` carry no partition and can never be culled — they keep rendering. Only the
partitioned shapes vanish. You get a mesh that is *mostly* there, which looks like a missing texture,
a bad bake, or a hidden flag, and sends you hunting in the wrong layer.

**Proven case — Kaidan's Yasha wig (2026-08-23).** `Kaidan Wig Slot 44 Patch.esp` (2026-08-17) moved
`_Fuse00_Yasha_WIG_Armo` / `_Fuse00_Yasha_WIG_Arma` from `Hair`(31) to slot 44, so a helmet would
stop evicting the wig. The mesh was left alone. Of the wig's 13 shapes, **12 carry plain
`NiSkinInstance`** and one — `_Fuse00_Yasha_ScalpMale` — carried partition `31`. Result: all the
hair rendered, the scalp cap alone was culled. Reported as "Kaidan is missing his scalp".
Fixed with `housecarl_nif_set set_partition 31 -> 44`, in place in
`Authoria - Kaidan Visual Replacer`; backup `Yasha WIG Male.nif.bak-pre-slot44-partition-20260823`.

**How to apply:** after any slot change, run `housecarl_nif_inspect sections=partitions` on the
worn mesh and confirm every partition matches the new slot. When a mod is "mostly rendering",
count the partitioned shapes first — that set is exactly the set that can disappear. The same
12-of-13 unpartitioned fact is why the earlier skin-ARMA wig attempt had nothing to place, so this
mesh's partition layout has now bitten twice.

Also worth knowing: in Kaidan's facegen, `karlach_hair` and `karlach_hair_2` are flagged Hidden
(`0x8000F`, bit 0x1) while `karlach_scalp` is left visible — that is deliberate, so the wig is his
only hair. Do not "fix" those flags.

Related: [[oes-permanent-visuals-via-skin]], [[two-light-systems-check-mesh-first]],
[[nothing-below-flat-maps-and-outputs]]
