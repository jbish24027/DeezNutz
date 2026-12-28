---
name: hayf-packsaddle-whe-refit
description: HAYF packsaddle girth hung off the belly because the saddle is modelled for the vanilla barrel; refitted to the slimmer Witcher Horse Expansion body
metadata: 
  node_type: memory
  type: project
  originSessionId: 96cccff5-2523-4ada-8e6f-9462bc3ba8c6
  modified: 2026-08-23T11:51:36.059Z
---

2026-08-23. The HAYF packsaddle's girth band visibly ended in mid-air under the horse. Cause: HAYF models its saddle on the **vanilla horse barrel**, but Witcher Horse Expansion replaces every horse body with a **slimmer** one. Measured against the WHE body the HAYF saddle stood ~3 units proud on each side and its girth loop hung ~6 units clear of the belly.

**Calibration trick worth reusing:** WHE ships its own saddle fitted to its own horse. Measuring that saddle's standoff (side +1.9..+2.8, girth 0.7-1.2 *under* the belly) gave an exact target instead of eyeballing it. HAYF after the refit: side +2.6..+3.6, girth 0.6-1.4 under. 

Fix mod: `Authoria - HAYF Packsaddle WHE Fit` (loose meshes, **no plugin**), enabled in all 4 profiles just above `Horses Are Your Friends`. Backups `modlist.txt.bak-pre-hayfsaddlefit-20260823` in every profile. Only the `NordicSaddle` shape in the 3 saddle meshes was touched — scaled 0.915 in X/Z about the horse's back line, Y untouched, so the saddle top stays put while the flaps pull in and the girth rises onto the belly. Every other shape is byte-identical. In-place float rewrite, file sizes unchanged.

**Whole-load-order check that made this safe:** all 18 WHE horse bodies (incl. Shadowmere and every special horse) share one identical barrel, so one refit fits every horse. The fatter Fluffworks horse body meshes still sitting in `MIC - Fluffworks Quality Patch` are **dead** — zero ARMA records point at them; WHE's records own every horse body. Do not refit against those.

Still misfitting on the WHE head/body, NOT touched (separate job): the HAYF **bridle** sinks into the head, and the **flower** saddle's flower clusters sink badly into the rump. See [[hayf-install-and-patch]], [[ask-before-batch-load-order-writes]].

**Superseded 2026-10-17:** the Witcher body is gone ([[sc-horses-switch-plan-20261014]]). The live fit is `Authoria - HAYF Packsaddle SC Fit` (same three nifs, NordicSaddle x 0.821, z 0.946 about 122.5, +2.85, y untouched; side gap +2.4 vs Equestrian's own saddle +2.2, girth closed). The WHE Fit folder stays on disk, switched off.
