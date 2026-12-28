---
name: vindicator-ddv-backpack-install
description: "2026-08-21 batch install (Vindicator, DDV Arcane Fencer, Fuse00 backpack stack, 2 pose mods, SkyUI icons, Dint999 sliders) + Requiem/ORF/BodySlide work; TEST PENDING"
metadata: 
  node_type: memory
  type: project
  originSessionId: 73569e0d-fd36-4d60-93b2-24adea427577
  modified: 2026-08-21T11:20:48.135Z
---

2026-08-21: installed 14 mod folders + 2 authored mods, enabled in DEEZ CS NUTZ only (disabled
entries in the other 3). Profile backups `*.bak-newmods-20260821`. Full data ledger:
`mods\Authoria - Vindicator DDV Backpack - Requiem\PATCH-LEDGER.md`.

- **Vindicator Armor** (Heavy + heel-sounds FOMOD; 3BA+UBE+HIMBO): author shipped it
  Requiem-aware (Orcish set keywords, PerkFists, REQ perk gates) — patch = ×10 the author's own
  modular AR split + Frostfall tags + Orcish Smithing gates. Its CELL override (Castle Dour, hosts
  the crafting-manual REFR) is buried under 40 later plugins — checked, harmless.
- **DDV Arcane Fencer** = MALE outfit (HIMBO; SAM sets unused). Female ARMA models are vanilla
  bandit-gear placeholders BY THE AUTHOR — never "fix" them, and UBE conversion is pointless
  (would mint bandit-mesh ARMAs). Leather-tier light armor + clothing frames; 39 recipes gated
  behind Craftsmanship.
- **Backpack stack**: All Colors ESPFE replaces the original full esp (which gets shadowed — the
  3 Extra Color rars are byte-identical dupes, installed DISABLED). The UBE patch esp carried a
  GHOST override of the original esp's FormID (impossible under the light replacer) — removed
  in place (bak-ghostfix beside it); UBE coverage for all 4 colors rebuilt via 3 minted color
  ARMAs in the Requiem patch (!UBE mesh shape order verified identical, swaps carry by index).
  Carry bonus 100 → 35 per the Reqtificated-Campfire comparable.
- **Patch position rule learned**: a Requiem patch for NEW armor with set keywords goes BEFORE
  RFTI (Late Custom Patches block) so the next Reqtificator run folds tempering/resist over it.
  Post-RFTI is only for patches that must BEAT stale RFTI copies (the Ninirim clothing case).
- **Poses** (Hexed 162, Sonders 125): FNIS-based → user must re-run Pandora. Sonders PhotoMode
  esp works with the installed Photo Mode; PoserHotkeys json is inert (not installed).
- **Dint999 Combined sliders** = multi-body BodySlide REFERENCE pack; its loose femalebody meshes
  and slider sets write the body paths — kept below the Bodyslide Output mods and NEVER in a
  batch-build group.
- ORF: 2 new KID files in [[orf-install-and-patch-plan]]'s mod (FormID-addressed); backpack
  correctly gets none (slot 47). BodySlide: 5 per-body-lane groups, low-heel variants (no Heels
  Fix installed), one member per output path per [[bodyslide-variant-sets-share-output-paths]].
- Census unchanged 240/254 — every plugin in the batch ships light.

**Post-run 2026-08-21**: Reqtificator re-run VERIFIED folded (values kept, resist/tempering added,
armatures intact; backpack untouched by it = patch wins, correct). BodySlide built 4 of 5 groups into
"Authoria - Bodyslide Output - UBE" — **Vindicator HIMBO group NOT built; the set has NO prebuilt
body meshes, so it renders invisible on MALES until that group is built**. The backpack UBE .osp
builds to `!UBE\armor\[UBE]_Fuse00_Backpack\`, NOT the ARMA's prebuilt path — all 4 UBE ARMAs
repointed (in the Requiem patch) to the built path, so the user's UBE-preset build wins and future
rebuilds land right. Vindicator/DDV ARMAs have no FirstPersonModel — Corsican 1st-person trap N/A.

**TEST PENDING** (in-game): armor stats/recipes, backpack colors on UBE, ORF lines in the KID log,
Vindicator HIMBO build owed, Pandora re-run owed.
Related: [[ube-outfit-lane-architecture]], [[authoria-full-plugin-cap]], [[never-run-loot-manual-order]].
