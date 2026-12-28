---
name: expression-strength-global-20261025
description: "Authoria - Fix - Expression Strength Global INSTALLED 2026-10-25, top of all 9 profiles: emotions x1.3, brow/squint/look x1.2 on 976 tri files; untested in game; rebuild needed after new NPC replacers"
metadata:
  node_type: memory
  type: project
  originSessionId: 34e6fec8-72fb-4180-9ea4-8ff8121f64b8
  modified: 2026-12-19T14:02:42.663Z
---

**Installed 2026-10-25:** `Authoria - Fix - Expression Strength Global`, line 2 (highest priority) of all nine
profiles' modlist.txt. 976 .tri files, 763 MB, 20,519 multipliers scaled. Dialogue/Mood/Combat x1.3,
Brow/Squint/Look x1.2; phonemes, blink untouched; eyeball meshes (eyes*/lens*/wetness/shadow) excluded;
UBE Combat* frozen at NCE values. Verified zero stray bytes. **Not yet seen in game.**

Scripts + rebuild recipe: `D:\1. MOD STUFF\authoria-repo\notes\visuals-and-performance\expression-strength-global-20261025\`.
Built on [[tri-morph-multiplier-lever]], scope from [[expression-tri-winner-landscape-20261025]], stacks on
[[ube-expression-strength-fix]].

**Why:** user asked 2026-10-25 for faces to be "more expressive still"; one shared head file does not exist, so
this must cover every winner.
**How to apply:** if a face looks overdone, rescale that morph's float in this mod only. After installing any NPC
replacer that ships its own head/brows/mouth/lashes .tri, re-run the recipe (untick Global first) or that NPC
stays un-boosted. Next step up if still too subtle: raise EMO to 1.5 and check lips/eyelids for clipping.

**12-19 RETUNE:** user said faces "still a bit too strong" on NPCs and Kaidan. Lowered in place to **EMO 1.15 / MOD 1.10** (all 976 files, shared by every profile) with `rescale_in_place.py` in the notes folder; it only rewrites multipliers the first build touched, so the neck freeze survives. `tally_current_factors.py` shows what is installed. In-game check owed. If still too strong, next step is 1.0 (= untick the mod) or ~1.07/1.05. Kaidan's face = `meshes\HSF Vorstag\` paths, covered. The x1.3 figures above are history.

**10-25 NECK TRAP:** this mod's `!UBE/Head/FemaleHead.tri` was built unfrozen and opened every UBE NPC neck while talking. It is now re-frozen with `_tools/ube-neck-pin/freeze_expr_neck.py`. ANY rebuild of this mod must re-run that script on the UBE head tri afterwards. See [[ube-neck-seam-fix]].
