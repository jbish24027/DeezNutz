---
name: corsican-croptop-firstperson-fix
description: "Crop top fabric-on-skin SOLVED - two defects in the minted UBE ARMAs; the sighting was AlternateTextures Index hitting the body after a mesh-order change; both fixed in place 2026-08-21, test pending; converter re-run regresses both"
metadata: 
  node_type: memory
  type: project
  originSessionId: f8363b50-1437-4f40-86ab-c399e0945f85
  modified: 2026-08-21T10:04:55.838Z
---

Fixed 2026-08-21, two rounds (full record: C:\1. AUTHORIA\CORSICAN-CROPTOP-SKIN-DIAGNOSIS.md).
Architecture: [[ube-outfit-lane-architecture]].

**Defect 1 — THE SIGHTING (third person, variants only):** Crop Top 2-5's color swap is an
AlternateTextures entry addressing a shape BY 3D INDEX. The converter minted Index=1 (correct for
ITS July mesh, body first); the 07-31 hand-remade mesh in "houseCARL - Authoria - Fix - Corsican
Raider UBE Meshes" (which wins) reordered shapes (fabric first) — so since July 31 the fabric TXST
replaced the BODY's texture set: woven fabric smeared over belly/arms/neck by body UVs, face+hands
clean, base crop top unaffected. FIX: Index 1→0 on WorldModel[0] and [1] of
`000BAE/BB4/BBC/BC0:Authoria - Output - UBE Converter.esp`, in place, verified.

**Defect 2 (real but secondary; first person only):** all 5 minted ARMAs' FirstPersonModel still
pointed at the RAW 3BA mesh (tool never repaths MOD5) → CBBE skin on torso/arms in 1st person.
FIX: repointed to the !UBE mesh on `000B89:...Converter 2.esp` + the 4 variants.

**Why / how to apply:**
- The engine resolves AlternateTextures by INDEX (Name is informational). Hand-remaking a
  multi-shape !UBE mesh MUST preserve shape order, or every minted ARMA's swap indices break.
- Both fixes live IN the generated converter ESPs — a converter re-run REGRESSES all 13 field
  edits. Backups: mods\Authoria - UBE Converter Output\*.bak-croptop1stperson-20260821 (pre-BOTH-fixes).
- Debug order that worked: records → winning mesh internals → tri → shader bytes → last session's
  SkyPatcher/skee logs → AlternateTextures index vs winning-mesh shape order.

**Status:** ALL THREE defects fixed 2026-08-21, in-game test of #3 pending. Defect 3 (the
"neck band moving with the head"): the July-31 hand-rebuilt crop-top body had its RENDER-SIDE
packed partition skinning wrong for 650 neck-ring verts (bound to R UpperArm) + ~190 groin verts,
while the legacy NiSkinData block was perfect — so weights/binds/morphs/positions all "verified
clean" for two rounds. Fixed by transplanting the naked UBE body's packed per-vertex skinning
(same mesh, same bone table, same vertex order) into both _0/_1; backups
`*.bak-neckskin-20260821` beside them. This also carries the base body's NECK PIN
([[ube-neck-seam-fix]]) onto the crop-top body — after any base-body re-pin/rebuild, re-pin or
re-transplant the crop-top body too (kit: `_tools/ube-neck-pin`, measure_pin.py for the verdict). Scripts: scratchpad partition_check2.py / skin_transplant.py
(promote to tools\nifcheck).
Audit chip queued for the two RECORD defect classes across all minted UBE ARMAs.
Related: [[ube-converter-run-traps]], [[never-override-user-diagnosis]] (user's "crop top adds
texture to torso skin" was exactly right; first fix attempt targeted the wrong lane).
