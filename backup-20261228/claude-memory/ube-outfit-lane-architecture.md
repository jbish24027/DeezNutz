---
name: ube-outfit-lane-architecture
description: How UBE actors get outfits - raw-path meshes are the vanilla-race lane BY DESIGN; UBE lane = !UBE meshes + minted ARMAs + SkyPatcher; no ArmorRace fallback; judge nothing by the raw mesh
metadata: 
  node_type: memory
  type: project
  originSessionId: f8363b50-1437-4f40-86ab-c399e0945f85
  modified: 2026-08-22T16:09:23.461Z
---

The load order runs TWO parallel outfit lanes (built 2026-07 by the user's custom converter
`tools\CBBE to UBE\Authoria-DaysTool.exe`, run logs in `_tools\ube-ninirim-run*.log`):

1. **Vanilla-race lane**: original ARMAs + meshes at ORIGINAL paths (e.g. from "Authoria -
   Bodyslide Output - NSFW") with 3BA bodies + vanilla femalebody paths (= BnP CBBE skin).
   Correct as-is — NEVER "fix" a raw-path mesh for being 3BA.
2. **UBE lane**: converted meshes at `meshes\!UBE\<orig path>` (mods "Authoria - UBE Converter
   Output", "... - Ninirim", hand-fixes in "houseCARL - Authoria - Fix - * UBE Meshes") + minted
   `*_UBE` ARMAs (UBE races only) in `Authoria - Output - UBE Converter[ /2/3].esp` + SkyPatcher
   `armorAddonsToAdd` INIs in the converter output mod.

**Why no double-render**: UBE races (00UBE_*Race) have **ArmorRace = null** — only ARMAs
explicitly listing the UBE race render on UBE actors; vanilla-race ARMAs never apply to them.
An outfit with NO minted ARMA renders nothing (invisible) on UBE actors, not a 3BA body.

**RIGID items need NO conversion — just add the UBE races to the ORIGINAL ARMA.** A mesh with no
skin (no bones, no partitions, e.g. `weapons\Arrows\Quiver\*QuiverAA.nif` — BSFadeNode + one
BSTriShape) has no body shape to fit, so minting a `*_UBE` ARMA + `!UBE` mesh is wasted work: the
ONLY thing stopping it rendering is the race gate. Proved 2026-08-22 — Skyrim Arrow Overhaul's
quivers were invisible on the player for exactly this reason (arrows still showed: AMMO is not
race-gated). Fixed by adding the 16 `00UBE_*Race` forms to all 16 `Quiver*AA` ARMAs' AdditionalRaces
(49 races each) in `Authoria - Patch - Skyrim Arrow Overhaul - Requiem.esp`, which already won them.
Check `housecarl_nif_inspect sections=bones,partitions` FIRST — empty means take this cheap lane.
SkyPatcher CANNOT do this: its armor patcher has no ARMA-race operation (verified against the
bundled grammar), so it must be a plugin edit.

**How to apply:** debugging a UBE outfit = check the MINTED ARMA + the `!UBE` mesh + the
SkyPatcher line + last session's SkyPatcher.log, in that order. The UBE body is 'BaseShape',
29298 verts, `Textures\!UBE\Body\` paths, Skin Tint sf1 0x82600303 — compare suspect bodies
against `!UBE\Body\femalebody_tangent_1.nif`. Shape flags 0xE (0x80000 clear) are UBE-normal.
Skinned SSE meshes store verts in NiSkinPartition (BSTriShape reads 0 — not corruption). THE RENDERER
SKINS FROM THE PACKED PER-VERTEX BONE INDICES/WEIGHTS IN NiSkinPartition, NOT from NiSkinData — a
hand-rebuilt mesh can have a perfect NiSkinData and wrong render skinning (crop top: neck ring on
R UpperArm). Always decode the packed skinning and diff against a known-good twin. The base body's
neck ring reads Spine2=1.0/Head=0 in the packed data — that is the NECK PIN ([[ube-neck-seam-fix]],
kit `_tools/ube-neck-pin`, `measure_pin.py` = verdict), NOT 'by design'; every body-included UBE
outfit needs the same pin, and a transplant from the base body carries it over;
`tools\nifcheck\nifdump.py` decodes shaders, my skinpart parser pattern is in [[corsican-croptop-firstperson-fix]].

**Tool gaps (all regress on re-run — the tool regenerates ESPs + xmls wholesale):**
1. Repaths WORLD models only — minted ARMAs inherit RAW first-person model paths (MOD5);
   body-included sources then show CBBE skin in FIRST person ([[corsican-croptop-firstperson-fix]]).
2. AlternateTextures indices are authored against the tool's OWN mesh — a hand-remade winning mesh
   with a different shape order silently re-targets the swap (the crop-top fabric-on-body bug).
3. Strips `VirtualGround` from converted SMP xmls (its dangling-shape cleanup doesn't know it's an
   FSMP magic name needing no mesh shape) — converted cloth loses floor collision. Restored for the
   Corsican skirt 2026-08-21 (xml .bak beside it); check any other converted SMP xml the same way.
4. Mints a placeholder BSLightingShaderProperty (EMPTY texture set) on EVERY shape, including SMP
   collision-only proxies, and hides those with flags 0x8000F; the Hidden flag is dropped on a cell
   reload and the proxy draws PURPLE (Mage's Daily shawl VirtualGround = purple square under the
   player, 2026-09-06). Fix = strip the shader ([[smp-collision-proxy-shader-purple-square]]).
Otherwise the converter's SMP handling is GOOD: Corsican skirt kept its full nested cloth-bone rig
(NOT flattened), geometry untouched, xml link re-pathed — and it cleaned real typo bones from the
xml. The "converter flattens node trees" trap ([[smp-audit-buried-static]]) did not hit this mesh.
Related: [[ube-converter-run-traps]], [[serana-ube-multiform-bald-dark-face]].
