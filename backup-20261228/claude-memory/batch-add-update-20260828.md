---
name: batch-add-update-20260828
description: "2026-08-28 batch: 7 updates + 4 new mods deployed to all 6 profiles; full details in MODS-ADDED-20260828-BATCH.md; the Kaidan Wig Slot 44 archive in Downloads is a pre-ESL-flag copy that must never be reinstalled"
metadata: 
  node_type: memory
  type: project
  originSessionId: bde4d828-41d9-4989-b18e-91f1018496e5
  modified: 2026-08-28T10:05:26.784Z
---

Full write-up: `C:\1. AUTHORIA\MODS-ADDED-20260828-BATCH.md`. Backups in
`_backups\2026-08-28 - batch add-update\`, profile files as `*.bak-batch-20260828`.

Shipped: SkyPatcher 7.0.3, OAR-RaySense 1.2.0, Smooth Terrain 0.6.0, DynamicShader Core/DynamicSnow
v2, Asherana 1.0.10, IDE Jorrvaskr 1.0.3; NEW: IDE Dawnguard and Vigilants, Beam Walking Assist 1.3,
iLluminous Elementals 1.1.4, WiZkiD Diverse Blacksmith Signs 1.2. Full-plugin count unchanged at
**230/254** (both new plugins ESL). No-ops: CRDW 1.1.5, Nirn Necessities PBR, Sonders Wall Leaning.

**`Kaidan Wig Slot 44 Patch.7z` in `C:\Users\User\Downloads` is a trap — never install it.** It is a
re-packaged copy of the houseCARL-generated patch as of 2026-08-15, byte-identical to
`Kaidan Wig Slot 44 Patch.esp.bak-pre-eslflag-20260817`. Installing it reverts the ESL flag and burns
a full plugin slot. This generalises: an archive in Downloads whose name matches one of MY generated
patches is a pre-edit copy, not an upstream release — diff before touching it
([[fomod-install-diff-check]]).

Two live behaviour changes worth remembering, both flagged to the user:
- **Smooth Terrain 0.6.0 is not a bugfix bump.** `fSmoothness` is gone (always 1.0) and the new
  `iSmoothedQuads=3` / `iGradientStep=2` micro-LOD limits full smoothing to a 3-quad radius. 0.2.0
  smoothed every loaded quad. Distant terrain will look different.
- **DynamicSnow v2 added a `DynamicSnow.ini` v1 never shipped**, capping the footprint trail at
  `MaxFootprints=100` (author's default is 400; above ~400 the per-stamp rebuild doubles to ~10 ms).

**Why:** the archive-is-a-copy-of-my-own-patch trap costs a full plugin slot silently, and the two
INI-driven changes will read as "the update broke terrain / footprints" months from now.
**How to apply:** re-read the MODS-ADDED doc before revisiting any of these mods. Related:
[[illuminous-elementals-install]], [[authoria-full-plugin-cap]], [[stale-duplicate-output-mod-trap]],
[[ask-before-batch-load-order-writes]].
