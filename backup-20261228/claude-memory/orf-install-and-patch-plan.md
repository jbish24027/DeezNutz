---
name: orf-install-and-patch-plan
description: "Outfit Recognition Framework - patches BUILT 2026-08-19; install only ORF + my patch mod, skip every downloaded pack"
metadata: 
  node_type: memory
  type: project
  originSessionId: a51f92a9-dc4d-4048-b276-0ba2edcd4eb4
  modified: 2026-08-21T09:48:52.363Z
---

2026-08-19: built the full ORF (Nexus 163502) keyword coverage for the DEEZ CS NUTZ profile.
Mod `Authoria - ORF Patches` = 162 files, 6,210 assignments, 2,821 records, validates clean.
Plan doc `C:\1. AUTHORIA\ORF-INSTALL-AND-PATCH-PLAN.md`; toolchain `C:\1. AUTHORIA\_tools\orf`.
INSTALLED 2026-08-19, enabled in DEEZ CS NUTZ profile ONLY (absent from the other 3 modlists).
LIVE-VERIFIED 2026-08-21 via po3_KeywordItemDistributor.log: all 162 files load, all 33
keywords apply, zero zero-match lines.
EXPORTED for the friend 2026-08-21: `_export-for-friend-orf\` + `Authoria-ORF-Export-20260821.zip`
(66.8 MB, 2543 files) — both mod folders + agent-facing INSTALL-GUIDE.md + plan doc/CSV/template
as reference. Original Nexus archives no longer in downloads/ (cleanup); mod folders are the source.
See [[friend-cs-build-exports]].

**Install only ORF 1.2 + `Authoria - ORF Patches`.** Skip FIBBI, ORF more keywords, MEG,
Ninirim ORF, Cosplay Pack ORF and the Skypatcher optional — all superseded. Of the packs'
264 files only 34 touch a mod present here.

THE RULE (this is the whole design):
ORF decides lines with **WornHasKeyword** — 2,374 of its 2,416 keyword checks. That pools
EVERY equipped piece, so there is no slot concept. Therefore:
- colour + character keywords -> slot-32 outer garments ONLY (a black boot + red dress reads
  as both). The packs break this on 23% of their colour lines.
- shape + coverage keywords -> whichever piece actually IS that thing, any slot. Tagging only
  chest kills Hooded/ShortSkirt/Underwear/Bra/Transparent = 306 conditions, 13% of the mod.

HARD-WON FACTS:
- **Colour cannot be computed from a texture.** Whole-atlas averaging was wrong 3 times in 4
  on dark robes; clustering did not fix it; saturation-weighting let gold trim outvote a navy
  dress. Only unambiguous black/white/grey are safe to automate (93% at high confidence).
  Everything else was assigned by eye from contact sheets.
- **Read the WINNING texture, not the mod's own.** Mage robes here resolve to Robes Retexture
  SE, so they are blue-grey/teal/dark-red, not vanilla. Any author-written patch gets this wrong.
- **Per-item colourways often live in TXST swaps (MO2S), not the mesh.** 279 of 412 Cosplay
  Gala records; ignoring it made all 126 gowns identical.
- **Outfit meshes embed a body mesh** — take the garment diffuse, not femalebody_1.dds.
- FormID addressing, zero-padded, is confirmed working in the live KID log (DynamicFurMorph
  precedent). Use it, because the Reqtificator renames EditorIDs.
- SSE BSA v105 payloads are **LZ4 frame**, not LZ4 block.

TOOLCHAIN (all local, no MCP calls, whole run is seconds):
esp_mesh_map.py (ARMO->ARMA->mesh + MO2S/TXST), mo2_vfs.py (loose-file precedence, matches
houseCARL exactly), bsa.py (v104/v105 reader, 557 archives, 0 failures), map_textures.py,
build_sheets.py, classify_colour.py, record.py, emit_patches.py.

TRAP THAT COST A REDO: review sheets are built from a SORTED flattened list; indexing the
unsorted source attaches every answer to the wrong texture. record.py now resolves through
review_index.json and keys by cell. Also never key a decision store by texture — shared
textures silently drop answers.

Related: [[nothing-below-flat-maps-and-outputs]], [[editorid-keyed-inis-break-on-update]],
[[authoria-full-plugin-cap]], [[plugin-census-wrong-while-mo2-open]].
