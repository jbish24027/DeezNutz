---
name: fomod-install-diff-check
description: "After installing from a multi-option FOMOD, diff the archive's asset files against what landed on disk — shared assets get silently dropped"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 6f16c99f-f4bb-4631-b527-e315caecbba1
  modified: 2026-07-28T21:08:21.012Z
---

When installing an Authoria mod from a multi-option FOMOD archive, always diff the
archive's asset file list (meshes/textures/skse) against the installed mod folders
afterwards. Picking option folders by hand reliably drops **shared** assets that sit
outside any single option but are referenced by the facegen of the option you took.

**Why:** this failure is silent — the install reports success, the plugin loads, and the
break only shows up in-game as an untextured or dark-faced NPC. It bit three times in the
2026-07-27/28 session: `subs` mode stripping the `textures` folder level (Tullius),
`wrap` mode leaving a plugin buried under an extra nesting level (Ave's INPC Jewelry),
and The Younglings RS-Children FOMOD dropping 8 `ranaline\eyes` textures that the Kidmer
patch meshes reference plus the 3DNPC children facegen. See [[mo2-plugingroups-must-be-updated]]
for the sibling "the install looked fine but a 4th file was never touched" trap.

**How to apply:** list the archive with `7z l -slt` (switches BEFORE `--`; add `-r` for
recursive *filename* filters, and note `-i!` patterns need `-r` too), normalise away the
FOMOD wrapper prefix, keep only real files (read the `Attributes` line — DAR/OAR/facegen
use `<plugin>.esp` as a *folder* name), then set-difference against every mod folder the
archive fed. Investigate anything left over that is NOT clearly another option's content.
Cross-check the survivors by reading texture paths straight out of the facegen NIFs and
running `housecarl_asset_status` on them — ABSENT is the proof.

**Restore a missing mod whole; do not reconstruct it from its assets.** Chasing the 3DNPC
children's blackface (2026-07-28) I twice tried to fix it with facegen files alone to avoid
making the user re-run the Reqtificator — first from the wrong source, then facegen-only from
the right one. Both failed. Blackface is not purely a mesh problem: the NPC RECORD carries
`TintLayers` (the layer INDEX matters, not just the colour) and `TextureLighting`, and a
converted child needs Index=24 / `206,205,204` where the unconverted one has Index=2 /
`97,83,73`. No facegen can override that. Only the patch ESP fixes it. When diagnosing
appearance bugs, read the record's TintLayers/TextureLighting/HeadParts side by side against
a KNOWN-GOOD NPC of the same kind before touching any asset — the working example is the
fastest oracle. And when the fix implies a patcher re-run, say so and let the user run it
(never run Reqtificator/Synthesis for them — see [[never-override-explicit-choices]]).
