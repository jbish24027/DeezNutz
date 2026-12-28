---
name: robe-smp-black-necromancer-20261018
description: "2026-10-18 BUILT + INSTALLED: Helga-style cloth physics on the vanilla black mage (warlock) robes + necromancer robes, men/women/UBE women, same look; mod 'Authoria - SMP Black and Necromancer Robes' above the hair grafts in 7 profiles; in-game check owed; REBUILD after any BodySlide/UBE converter/HIMBO change of these meshes"
metadata:
  type: project
---

User 10-18: "build cloth physics into the black mage robes and necromancer robes (men and women), keeping their look".
No SMP version exists anywhere (Nexus SMP necromancer mods are different outfits).

**Build:** `_tools\robe-smp\build_robes.py <out>` + `make_xml.py <out>` + `install.py <staged> [--apply]`. 12 meshes:
warlockrobes(_f) / necromancerrobes(_f) _0/_1 + the two `!UBE` _f pairs. Sources = HIMBO Vanilla Armors (men),
CBBE 3BA Vanilla Outfits Redone - Prebuilt (women's warlock), Authoria - Bodyslide Output - 3BA (women's necro =
a custom corset/split-skirt outfit: only `Skirt01Back`/`Skirt01bFront` rigged), Authoria - UBE Converter Output.
Rig = clothrig.ClothRig `rsk_<col>_<row>`, 12 cols, robes 8 rows (z 72->10) / panels 7 rows, under NPC Pelvis,
same rig in _0 and _1 (fitted on averaged verts); cloth share fades in from pelvis-1 to pelvis-13 (panels: belt-3
to belt-13); arm-weighted verts never get cloth. Colliders = new invisible shader-less `RobeLegColl` (6 rings x 10
around each thigh/calf, weight 1, radii from the HIMBO / 3BA / UBE body; UBE has no foot bone -> extrapolated).
XMLs `meshes\authoria robe smp\robes.xml` + `necromancer skirt f.xml`, Helga numbers from make_xml_v4.
nifrw.py got BSInvMarker/Ni*ExtraData slot maps (backup .bak-20261018). Skin splat check looked right.

**Installed 10-18** (MO2+game closed): 14 files sha256-verified, registered `+` directly above
`Authoria - SMP Hair Grafts` in 7 profiles (backups modlist.txt.bak-robesmp-20261018); wins all 12 paths in PICTA.
Hoods/boots untouched. In-game: robe should sway, not clip legs, sleeves stay on arms. If butt pokes through the
back, add a pelvis collider (Magic Pariah v3 lesson). Related: [[magic-pariah-meadowlark-physics-graft]],
[[nif-block-rewrite-and-reskin-toolkit]], [[smp-3dnpc-pass-20261018]].
