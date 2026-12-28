---
name: effects11-procedural-sun-no-size
description: Effects 11 sky lives in the CLOUD keys, and an ENB preset's base ini is the fallback for every unrouted weather
metadata:
  type: project
---

**Corrected 2026-08-25.** An earlier version of this note claimed Effects 11 does not implement
`[PROCEDURALSUN] Size`. **That was wrong.** `Size` IS parsed — its string is pooled with an
unrelated Light Editor UI label, so a locality scan around the `PROCEDURALSUN` literal misses it.
Never conclude "key absent" from a neighbourhood scan of the binary; check the whole string table.

`ScaleForPerverts`, `StarsCurve`, `EnableAnimatedStars`, every `*HDRWeighting`, `FixBlackCrush`,
`EnableCloudsEdge`, the whole `[RAYS]` section, and **`AmbientLightingIntensity`** are genuinely
dead — present at a registration site but never applied. `DirectLightingIntensity` IS applied.

**The procedural sun cannot cause a white sky.** `Sky.hlsl` gates it on the `IsSun` permutation
flag, so it only ever writes the sun billboard's own pixels. It never touches the dome.

**Two things that actually matter for a white/hueless sky here:**

1. **Picta-style presets paint the sky with CLOUDS, not the dome.** A full-dome fog veil plus a
   painted panorama covers the sky to the zenith, so `CloudsIntensity` / `CloudsDesaturation` /
   `CloudsColorFilter` ARE the sky. `CloudsDesaturation=1.0` removes hue mathematically — that
   alone produces "zero blue at any time of day".
2. **The base `enbseries.ini` is the fallback for every weather with no per-weather file in force,
   and in Picta's case the WHOLE FILE is a placeholder** — it diverges from the author's real
   per-weather values by 4x or more in ~25 sections. `[VOLUMETRICFOG]` day intensity 40.0 against
   an authored 1.25, opacity 25x, hue stripped to grey; `[SKY]` clouds the same shape. Night slots
   are sane, which is why night looks fine and only daylight blows out.
   Diagnose which file is in force by finding a key whose base and per-weather values predict
   different symptoms — stars are ideal (base 5.0 vs per-weather 100.0).
   When repairing a base like this: fix only the broken time slots, and **only ever reduce** —
   some authored values are far HIGHER than the base (`SkyColorAmountDay` is 100.0 vs 1.0) and
   blindly "restoring authored" makes it worse.

Weather records are the other half: Picta's sky stops are flat grey `125,125,125` and its night
stars are `1,1,1`, both expecting large ENB multipliers. See [[picta-swap-assessment]] and
[[effects11-fire-uses-prefixed-ini-keys]] for the same class of preset/renderer mismatch.
