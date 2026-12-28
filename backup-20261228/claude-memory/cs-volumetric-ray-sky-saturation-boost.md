---
name: cs-volumetric-ray-sky-saturation-boost
description: "NOT THE CAUSE of the exterior colour cast - my 2026-08-22 diagnosis was WRONG and the shader edit was REVERTED. The real cause was Screen Space GI ([[screenspace-gi-exterior-colour-cast]]). Kept only as a code observation: Effects11's volumetric-ray pass really does run lerp(grey, sky, 2.0), a 2x saturation extrapolation, with a negative clamp. Live at stock. Do not re-diagnose from it."
metadata:
  node_type: memory
  type: project
---

**STATUS: DISPROVEN AS A CAUSE. The file is at STOCK. Do not act on this again
without a visible test first.**

2026-08-22 I traced the long-running exterior colour cast to this line in
`Shaders/Effects11/ApplyVolumetricRaysPS.hlsl` (CS AIO 2026.08.19):

    ibl = max(0.0, lerp(dot(ibl, 1.0 / 3.0), ibl, 2.0));

The code reading is still correct as far as it goes: `lerp(a, b, 2.0)` is
EXTRAPOLATION, so the sky colour is pushed to twice its distance from grey before
being added as a haze; and the `max(0.0, ...)` (local edit 2026-08-11) clips the
channels the extrapolation drives negative, which is a hue shift rather than a
fix. The block is guarded by `#if defined(IBL)`, a COMPILE-TIME define with no
runtime `EnableIBL` check inside, so it does run with IBL set to 0.

**But it was NOT what the user was seeing.** They tested and reported: "it was
screenspace gi." I patched this line to `Color::Saturation(ibl, 0.10)` and
REVERTED it the same day; the file now matches
`ApplyVolumetricRaysPS.hlsl.bak-pre-skysat-20260822`, i.e. stock plus the
2026-08-11 clamp. `LOCAL-SHADER-EDITS.md` in the AIO mod folder documents the
other two hand-patched files; this one is no longer among them.

**WHY I GOT IT WRONG — the reusable part.** I had a symptom ("geometry washed,
sky correct"), found a mechanism that could produce it, and shipped the fix
without ever confirming the mechanism was ACTIVE. A plausible mechanism is not a
demonstrated one. Screen Space GI produces the same signature — indirect bounce
lands on geometry and never on the sky — and I had already listed it as a
candidate but chased the shader bug instead because it was more interesting.
When two mechanisms explain one symptom, the cheap in-game toggle settles it in
30 seconds; reading more code does not. See [[never-override-user-diagnosis]].

Related: [[screenspace-gi-exterior-colour-cast]], [[astralite-dawn-dusk-tone-down]],
[[cs-flora-color-investigation]] (the SnowCover `frac(hue*2)` fix, which WAS real
and IS still applied — do not confuse the two).
