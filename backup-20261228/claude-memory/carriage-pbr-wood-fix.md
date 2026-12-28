---
name: carriage-pbr-wood-fix
description: "Mixed PBR/non-PBR look on EVERY carriage (2026-10-12): PG Patcher left two wood materials non-PBR (farmhouse woodwall01, Riften canal planks) because no PBR source exists; fixed by 'Authoria - Carriage PBR Wood Fix' (33 shapes in 12 meshes re-pointed at the mesh's own Markarth PBR wood), placed directly above the PG output; must be deleted after any PG rerun that has those PBR sources"
metadata:
  node_type: memory
  type: project
  originSessionId: bfa2cbaf-5c9d-44a0-8690-0c57d3df9199
  modified: 2026-10-12T13:43:13.847Z
---

**RETIRED 2026-10-12:** disabled in all 8 profiles (folder kept) - replaced by `Authoria - Skyking Carriages - Over Outputs`, see [[animated-carriage-update-20261012]].

**What:** `C:\1. AUTHORIA\mods\Authoria - Carriage PBR Wood Fix` (built 2026-10-12, README inside). In the 2026-08-28 PG output every
carriage mesh (8 Witcher-horse `clutter\vicn\cart\carriage*.nif` incl. `_shadow`, 3 vanilla `furniture\prisonercarriage\*.nif`, the
`_pgpatcher_dups\1` static) kept two non-PBR materials next to PBR ones: `architecture\farmhouse\woodwall01` (Parallax type) and
`architecture\riften\riftencanalplanks01` (EnvMap + dynamic cubemap). No PBR version of either exists in the instance and no pbrnifpatcher
json names them, so PG could not convert them; under the PBR renderer they read light and flat ("doesn't even look like wood").
The fix replaces those shapes' shader-property + texture-set blocks IN PLACE with a byte copy of the same mesh's `PrisonerCarriage:2`
material (`pbr\architecture\markarth\mrkwood01` d/n/p/rmaos, SLSF2 bit 23 PBR flag, gloss 0.04), keeping each shape's vertex-colour bit.
Script: session scratchpad `s15_carriage_fix.py` on the `nifrw.py` toolkit ([[nif-block-rewrite-and-reskin-toolkit]]); the vanilla
carriage nifs need the file's own block-type table order to round-trip byte-exact (nifrw rewrites it first-use; `tobytes_ordered`).

**Placement:** directly above `Authoria - PG Output - PBR`, between it and `Authoria - Embers XD PBR Revert`, in all 8 modlists;
enabled in PICTA / Preset Studio / PBR, disabled elsewhere (same precedent as [[pg-patcher-pbr-embers-revert]]).

**How to apply:** when PG Patcher is rerun ([[pgpatcher-wipes-previous-output]]) either install PBR farmhouse + Riften wood sources
first and then DELETE this mod, or rebuild it from the new output with the script (the donor shape name is `PrisonerCarriage:2`).
The Snazzy Diverse Carriages statics (`GM_PrisonerCarriage01Static_A-D`) are entirely non-PBR and consistent; left alone.
