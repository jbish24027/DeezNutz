---
name: color-strength-not-tone
description: "HARD RULE from 2026-08-20 dawn patch: when the user says a color cast is too strong, change AMPLITUDE ONLY - hue AND LUMINANCE locked (desaturate toward the equal-luminance grey, NEVER hold the max channel: that brightens dark colors, round-3 revert); 'tone it down' means WEAKER, not a different color"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: b8b3dfe4-8f0f-4cb4-80de-336913482f40
  modified: 2026-08-20T18:55:49.792Z
---

**When the user complains a color/cast is too strong, the fix is amplitude, not color.**

**Why:** 2026-08-20, Astralite dawn patch round 1: user chose "tone it down" for pink/purple mornings. I halved saturation AND added a warm nudge (R x1.06 / B x0.94) AND a Day-quadrant red formula. Verdict: "now its fucking red. I didn't want the tone changed I wanted the strength changed. the purpleish hue is okay." A hue they complain about may still be a hue they LIKE - they want less of it, not a replacement.

**How to apply:**
- Strength dial = saturation/chroma multiplier ONLY. Hue and brightness stay identical.
- **"Brightness identical" means LUMINANCE, not the max channel.** Round 3 (Solstheim, 2026-08-20) held the max channel fixed while desaturating; on DEEP dark reds that BRIGHTENS (+50-85% luminance) and the user read it as "redder"/"worse" — REVERTED same day. On light pastels (mainland round 2) the two are indistinguishable, which is why the bug hid. Correct transform for any darkness: c' = L + (c - L) * k with L = Rec.709 luminance (round 4, ledger in the patch mod).
- A number like "25% would be good" = the TARGET strength (x0.25), not a reduction percentage.
- Warm nudges, hue rotations, channel formulas = TONE changes; ship them only when the user explicitly asks for a different color.
- Scope discipline follows the complaint's TIME AND REACH, verified against the data. Mainland: "mornings too purple" = dawn/dusk wash only, sky kept. Solstheim: "red stays during the overcast day, the tinting mechanism hugely reduced" = the WHOLE weather color surface at all four times (sky, clouds, both fogs, sunlight, sun, ambient) — because the census proved the day red lived in the sky/cloud/sunlight layer round 3 never touched. Find where the complained-about color actually lives before choosing scope.
- Same lesson family as [[never-override-explicit-choices]]; see [[astralite-dawn-dusk-tone-down]] for the concrete patches.
