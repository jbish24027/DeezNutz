---
name: smp-graft-double-hair-fair-20261016
description: "HARD-WON 2026-10-16: 'double hair' on grafted NPCs (seen on Wanderer's Fair women) = the vanilla hairline cap left in the bake showing under the Vanilla Hair Remake SMP hair; the remake hair must be paired with the remake hairline (hairline12.nif etc.); fix = swap the hairline shape too (s30/s31/s32), 4,268 grafts"
metadata:
  type: project
---

**Symptom (user, 10-16):** fair women "had the static vanilla hair under the SMP remake of the vanilla hair".
Not two meshes from the engine or FSMP: every check (bake, live records post-SkyPatcher, VHR model tree, FSMP
log, engine head-part matcher 0x3BC400 = reject-whole-bake on a miss, FSMP source merge = NiNodes only) was single.

**Cause:** s13 grafted only the HAIR shape. Vanilla-style bakes also carry the hair's extra part, the HAIRLINE
(HairLineFemaleNord12 etc., a full inner hair layer with the hair texture, not just a cap). The live hairline
models are Vanilla Hair Remake's remakes (`character assets\hair\...\hairline12.nif`, winners: "Vanilla Hair
Remake Unlocked - patches" 2,872 / "Vanilla hair remake SMP" 1,396), shaped for the remake hair. The bake kept
the OLD vanilla hairline (e.g. 216 verts vs VHR 195), so under the open, moving remake strands the static vanilla
inner layer shows = "vanilla hair under the SMP hair". Nearest-vertex distance did NOT reveal it (0.74 both);
only the user's eye did.

**Fix (scratchpad s30_hairline_map.py -> staging/hairline_jobs.json; s31_hairline_swap.py -> staging/hairline/;
s32_install_hairlines.py --apply, MO2 + game closed):** hairgraft.graft(bake, out, [{name: hairline EID,
hair: live hairline model, companion: True, keep_bake_alpha: False}]) - static shape, bake textures kept,
partitions 31/41 -> 131/141. 4,412 grafts have a hairline extra part; 4,268 differ from the live model; 144
already match; 16 vanilla-BSA hairlines + 13 missing models + 16 unreadable long paths + 3 bakes without the
shape are left as-is. INSTALLED 2026-10-16 07:02 (MO2 + game closed, 4,268 files, 0 failures, all still tagged); old files parked at
`_staging\smp-grafts-prehairline-20261016-0702`. In-game check owed: the vanilla layer under the remake hair should be gone.
Separately, another session parked the 31 KS-style grafts with two physics-skinned hair copies (hair + HL) on 10-16 05:56
(`_staging\smp-grafts-parked-20261016-doubled-shape`, third head-load crash 05:30 Fralia), so 4,510 grafts remain installed.

**How to apply:** any future hair graft must swap EVERY extra part of the hair record (hairline, HL companions)
to the matching pack's piece, not just the main shape. Add this to s13's plan(). Related:
[[smp-hair-facegen-graft-tool]], [[smp-graft-crash-2-doubled-hair-shape]], [[fsmp-facegen-model-bones-must-match-graft]].
