---
name: smp-graft-hair-tint-lost-20261018
description: "2026-10-18: SMP hair grafts lost the baked hair colour (hairgraft.py copied the SMP shader's HairTint). Fix INSTALLED 06:49 10-18 for all 4,522 graft heads, in-game check owed; hairgraft.py fixed"
metadata:
  node_type: memory
  type: project
  originSessionId: bf28ba7b-843b-43fc-a0e2-d4cc3a676ce4
  modified: 2026-10-18T10:50:24.593Z
---

User spotted it on Bjorlam (Whiterun carriage driver, `06AE98:CFTO.esp`): hair colour did not match the beard.

**Cause:** `_tools\smp-coverage\hairgraft.py` copied the SMP hair's BSLightingShaderProperty for grafted shapes
(main hair, s31 hairline swaps). For shader type 6 (HairTint) the last 12 bytes are the Hair Tint Color the CK
baked from the record's HairColor. The copy replaced it with the SMP default (0.133 grey, 1.0 white, etc.).
Bjorlam: baked platinum (0.72,0.69,0.63), grafted hair/hairline 0.133 grey. Brows and beards were never affected.

**Fix built:** `_tools\smp-coverage\s40_tint_fix.py <providers.jsonl> <out>` copies each HairTint shape's colour from
the original bake (next provider below the graft mod, loose or BSA) by shape name. All 4,522 graft heads changed,
hair shapes only, each checked byte for byte. 29 heads still differ within the file, all as their original bake
(dremora horns, author choices). Staged: `_staging\smp-grafts-tintfix-20261018` (`install.py` dry run /
`--apply`, refuses while MO2/game run or if a target changed; backs up to `_staging\smp-grafts-pretint-<time>`).
Built against profile 'DEEZ CS NUTZ - PICTA' providers.

**hairgraft.py fixed:** new `bake_hair_tint()`; every copied HairTint shader gets the bake's colour. Tested by
regrafting Bjorlam. The 3DNPC 12 grafts were already installed 06:43 10-18 and are covered by the staged fix.
Related: [[smp-hair-facegen-graft-tool]], [[smp-3dnpc-pass-20261018]], [[brynjolf-beard-untinted]].

**INSTALLED 2026-10-18 06:49** (MO2 + game closed): 4,522 verified, 0 failed. Backup of the old files:
`_staging\smp-grafts-pretint-20261018-0649`. Post-install rescan matches the staged result. In-game check owed.
