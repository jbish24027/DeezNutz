---
name: smp-collision-proxy-shader-purple-square
description: "Purple square under the player (or a purple body shell) after a cell change = an SMP collision-only shape carrying a shader with an empty texture set; the UBE Converter mints those (plus a Hidden flag the game drops on reload). Fix = strip the shader, never a texture. Proven on the Mage's Daily shawl 2026-09-06"
metadata:
  type: project
---

**Symptom (user report 2026-09-06):** wearing the Mage's Daily Shawl (UBE lane, mesh
`meshes\!UBE\Mage's Daily Outfit\shawl_0/1.nif` in `Authoria - SMP Restored (...)`), a purple
square appears under the character once they change cell. It is the `VirtualGround` collision
plane (bound radius ~113 at NPC Root, z -6). Purple = a BSLightingShaderProperty whose texture
set is empty.

**Mechanism:** the UBE Converter (pyNifly export) gives EVERY shape a placeholder
BSLightingShaderProperty + BSShaderTextureSet (9 empty slots, sf1 0x2, sf2 0) and sets the
collision-only shapes Hidden (flags 0x8000F). The Hidden flag holds on first equip but is gone
after the outfit is rebuilt on a cell load (which system drops it was not pinned down - IED,
skee morphs and the engine's re-attach were all candidates; the fix does not depend on it).
The mod author's ShapeData / BodySlide 3BA build and the Sons guard cloaks give collision
shapes NO shader property at all and flags 0x8000E - a shape without a shader is never drawn,
so it cannot go purple whatever happens to its flags.

**Fix (installed, MO2 closed):** `strip_collision_shaders.py` (copy in the mod's
`_source - scripts\`, built on `_tools\magic-pariah-mm-rig\nifrw.py`): clear the shader ref on
bodyC / VirtualGround / shawlC / shawlFC / shawlBeltC / shawlF, flags -> 0x8000E, `rebuild()`
drops the 12 orphan blocks (163 -> 151). Verified: every other block byte-identical after
renumbering, strings/xml link/BODYTRI intact, houseCARL census matches the 3BA build. Originals in
`_backups\2026-09-06 - Mage's Daily shawl UBE collision shaders` (sha256 listed).
nifrw's byte-exact identity check FAILS on pyNifly files only because the header's block-type
table is in a different order - compare parsed blocks/strings/roots instead.

**Why:** the converter regenerates these files wholesale on every run, so the trap comes back;
and the same placeholder shader sits on every other converted SMP outfit's collision proxies
(not audited - the user asked only about the shawl).

**How to apply:** "purple square/plane under the character" or "purple ghost body" on a UBE
outfit -> `housecarl_nif_inspect sections=shapes`: a collision-named shape listing tex slots with
no paths is the tell. Strip the shader; do not add a texture, do not rely on the Hidden flag.
Re-run after any converter run, after `nif_reparent.py`. Related: [[ube-outfit-lane-architecture]]
(tool gap 4), [[smp-audit-buried-static]], [[ube-converter-run-traps]],
[[nif-block-rewrite-and-reskin-toolkit]].
