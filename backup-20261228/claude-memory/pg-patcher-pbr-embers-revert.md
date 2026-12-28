---
name: pg-patcher-pbr-embers-revert
description: "2026-08-28: PG Patcher's PBR output made Embers XD embers render white; reverted via mod 'Authoria - Embers XD PBR Revert' above the PG output"
metadata: 
  node_type: memory
  type: project
  originSessionId: 2414245f-266c-4af3-9ed3-5c21dde4bad3
  modified: 2026-08-28T10:56:35.088Z
---

**Symptom (2026-08-28, DEEZ CS NUTZ - PBR profile):** brazier embers in the Blue Palace
courtyard rendered as bright white translucent lumps instead of glowing coals, right after
the first ParallaxGen (PG Patcher) PBR run.

**Cause chain — nothing was broken, it was working as designed and looking wrong.**
`Authoria - PG Output - PBR` overrides Embers XD's meshes and repoints them from
`textures\EmbersHD\*` (glow map in slot 2) to `textures\pbr\embershd\*` + `_rmaos` in slot 5,
using the **Embers XD - PBR** addon (Nexus 186037 v1.0.0, July 2026 — note the user's Embers
XD is 3.2.7). Ruled OUT: CS TruePBR loads fine and logs "All .jsons loaded successfully" with
no errors; the addon declares `emissive: true`; every texture it asks for exists; RMAOS is
sane (roughness 0.93, **metallic 0**, opaque); and the PBR albedo is near-identical to the
original (mean 27.5 vs 27.5). So dark, rough, non-metallic textures render white — it is
TruePBR's shading of that addon in this build, not a wiring or config fault.

**FIX (live): mod `Authoria - Embers XD PBR Revert`**, 109 meshes, 53 MB, inserted
immediately ABOVE `Authoria - PG Output - PBR` in modlist.txt. **Enabled ONLY in
`DEEZ CS NUTZ - PBR`** (the other five profiles run the non-PBR `Authoria - PG Output`, so
it is added disabled there — enabling it would strip parallax from those meshes). Disable the
mod to go back to PBR embers. It survives a PG re-run because it outranks the output.

**HARD-WON, the trap that nearly shipped a regression.** My first build copied from
Embers XD 3.2.6 for every path. WRONG — PG patches the mesh that was *winning*, and for 26
of the 109 paths that was NOT Embers XD: FYX - Campfire Reacts to the Wind - EmbersXD Edition
(13), MIC - Embers XD - ElSopa Anvil Patch (5), MIC - Embers XD Patch (2), FYX - Diverse
Campfires (2), **[[oil-lamp-traps-glow-and-light]] (2)**, Lux (main) - rerun (1), ElSopa
HearthFires Oven Redone Embers XD (1). Restoring Embers XD's copy would have silently
deleted all of them. **Rule: to undo a generated-output override, restore the pre-generator
WINNER (walk modlist priority skipping the output), never the mod you assume authored it.**

**Scope rule used:** match meshes on the PBR addon's OWN texture FILENAMES, not its folders —
`textures\pbr\effects\` is shared with unrelated PBR content and a folder match over-caught
(388 meshes incl. mithril wings and butterfly drawers vs 259 real). Then keep only paths
Embers XD itself provides (81 + 28 of PG's `_pgpatcher_dups`). The other 115 are other mods'
meshes that merely use an ash/coal texture on one shape; their ember bits are still PBR, so
extend here if a forge or hearth turns up wrong.

**`meshes/_pgpatcher_dups/N/...` must be REPLACED, never deleted** — PGPatcher.esp points
references at those paths, so removing them yields missing-mesh markers.

Related: [[pbr-readiness-and-plan]], [[embers-xd-326-cs-migration]],
[[cs-aio-build-update-traps]], [[stale-duplicate-output-mod-trap]],
[[bash-tool-double-backslash-collapse]].
