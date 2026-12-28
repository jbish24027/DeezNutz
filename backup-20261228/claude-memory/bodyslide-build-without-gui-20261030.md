---
name: bodyslide-build-without-gui-20261030
description: "User delegated BodySlide builds to me 10-30; _tools\\bodyslide-build builds sets without the GUI (proven vs BodySlide output); Reborn 3BA+HIMBO built, PGPatcher rerun owed"
metadata:
  node_type: memory
  type: project
  originSessionId: 19ec7e77-fc7c-4d19-8dfd-10b9d76764b9
  modified: 2026-10-30T19:13:28.144Z
---

On 2026-10-30 the user said "you do the bodyslide you have the skills now" for the Sons of Skyrim SMP Reborn packs. This is an
explicit delegation for BodySlide BUILDS; it overrides [[mo2-hosted-tools-are-theirs-to-run]] for that job (I still never open the
BodySlide window - I run `C:\1. AUTHORIA\_tools\bodyslide-build`, see its README).

**Method (proven):** BodySlide output at "- Zeroed Sliders -" = source NIF + each slider's own default (small -> `_0`, big -> `_1`),
vertex positions patched inside NiSkinPartition (skinned SSE shapes keep verts there, BSTriShape holds 0), BODYTRI
NiStringExtraData appended, `.tri` = raw OSD diffs per slider (quantised int16, entries that round to zero dropped, shapes sorted,
morphs in .osp order, indices ascending). Matched a real BodySlide output: positions identical, tri within 0.0001. Normals not
recalculated. The user's BodySlide config: preset "- Zeroed Sliders -", BuildMorphs true.

**Why:** the user gave the go-ahead; the build is deterministic so a script is faster and checkable.
**How to apply:** for any further BodySlide job, read the .osp, run bsbuild.py into a scratch dir, verify with verify_all.py, then
install as NEW output mod folders above "Authoria - Bodyslide Output - HIMBO"/"3BA" for ONE profile. Check whether
"Authoria - PG Output - PBR" shadows the new NIFs (it did: 146 files) - PGPatcher rerun is then owed, and the user should not play
in between (new .tri + old meshes). Unsupported: UV sliders, zaps, non-local data, other presets.

State 10-30: 73 sets (37 women's 3BA, 36 men's HIMBO) built + installed in AZURITE E11 TEST only; UBE copies of the 3BA sets still
owed. See [[batch-install-20261030-azurite-e11-test]].

**UBE copies (10-30, same day):** `convert_ube_smp.py` converts the Reborn 3BA SMP meshes to the !UBE lane (37 meshes, verified,
installed as "Sons Of Skyrim SMP Reborn - UBE Output", AZURITE profile only, untested in game). Traps: proxy shapes have no shader
(emit shader_from=None or nifly cannot open the file); a fixed body clearance pushed pants through skirts - keep the author's own
clearance over the 3BA body. The 16 pieces without Master Patch ARMAs (4 Stormcloak armors + 12 cloaks) DID have UBE ARMAs in the
old "Authoria - Output - UBE Converter(.esp / 2.esp)" plugins, wired by SkyPatcher, but with the plain 3BA path (my first scan only
searched "!UBE" paths - check ALL ARMAs for a mesh name before saying none exist). 10-30 fix: new ESL "Authoria - UBE Sons Reborn Paths.esp"
overrides those 19 ARMAs to "!UBE\" + path (no duplicate armatures); enabled in AZURITE profile only, inside the Outputs block after
"Authoria - UBE records only Patch.esp". Untested in game.
**PG status (10-30 15:25):** user ran PGPatcher 15:01 + Reqtificator 15:07; all 146 PG copies match the new meshes. User had unticked PG
Output - PBR, MO2 pruned PGPatcher.esp/PG_1.esp from ALL THREE plugin files (plugingroups too); restored with user OK via
`_tools\bodyslide-build\restore_pg.py` (slot = after the plugin that preceded it in the pre-run backup). Next: in-game check.

