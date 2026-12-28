---
name: val-serano-red-maples
description: "Val Serano maples must stay RED year-round (user choice); red override moved 2026-08-20 to its own mod \"Authoria - Val Serano Red Maples\" after the retint-hub retirement silently reverted them to green summer leaves"
metadata: 
  node_type: memory
  type: project
  originSessionId: b8b3dfe4-8f0f-4cb4-80de-336913482f40
  modified: 2026-08-20T12:08:38.876Z
---

**The user wants Val Serano's red maples RED in every season.** Green trees there = a regression, not a look.

**What happened (2026-08-20 complaint "val serano trees are green again"):** the red override (round 9, dimmed red S x0.70 V x0.62) lived inside `Authoria - RMF Purple Retint`. That hub was disabled in the 2026-08-17 flora pullback and retired permanently on 2026-08-19 ([[cs-flora-color-investigation]]) — which silently retired the maples too. With it gone, `Val Serano - Seasons` (modlist line ~3168) wins the seasonal slots; its `_SUM` is GREEN (H117), and in-game it is summer. Measured: hub red H0 S0.63 V0.14 vs Seasons summer H117 S0.87.

**Why:** bundling unrelated aesthetic choices into one mod couples their fates; retiring the mod for reason A silently reverts choice B.

**How to apply:** aesthetic overrides for DIFFERENT subjects go in SEPARATE mod folders. Fix shipped: `Authoria - Val Serano Red Maples` (3 files, base/_SPR/_SUM byte-identical md5 acde50a7..., copied from the hub; _WIN deliberately left seasonal — USER CONFIRMED 2026-08-20 "winter stays winter, all other seasons leave red"; full provenance in its README.md). Modlist line goes directly ABOVE the disabled `-Authoria - RMF Purple Retint` line in profile DEEZ CS NUTZ (that spot already beats Val Serano - Seasons; lower line = higher priority). Texture paths are `textures/Axarien/Val Serano/items/redmaple/treefloweringbranch02*.dds` — NOT vanilla landscape/trees. Known gap from round 9: TexGen billboards still bake the OLD bright red, so distant LOD is brighter until TexGen+DynDOLOD rerun. Related: [[flora-color-clean-baseline]], [[val-serano-journal-quest-gating]].
