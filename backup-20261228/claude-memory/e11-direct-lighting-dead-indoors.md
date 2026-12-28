---
name: e11-direct-lighting-dead-indoors
description: "PROVEN 10-15 from Bottled source: Effects 11 Direct Lighting rows (intensity/curve/desat/filter) only scale the SUN; interiors get no sun unless the cell has ShowSky + UseSkyLighting + the Sunlight Shadows flag (CS Interior Sun gate). Helios gives 868 interiors only ShowSky + UsesSkyLighting, so the Interior Day/Night direct rows are dead in every inn; the editor still shows them with no warning"
metadata:
  node_type: memory
  type: reference
  originSessionId: eb734906-d1ee-4346-a0a6-dd795c74b58d
  modified: 2026-10-15T21:45:57.292Z
---

User 10-15, in an inn (Helios twin weather, no weather file -> base ini InteriorDay): "the direct lighting
Effects 11 sliders don't do anything" / "feels like I can't actually use a lot of the sliders". They were right.

**Mechanism (Bottled source at the 10-10 commit that matches the installed DLL):** `Effects11::OverrideWeather`
applies DirectLightingCurve/Desaturation/ColorFilter/Intensity to `sky->skyColor[kSunlight]` only, from the
`Sky::UpdateColors` hook. CS Interior Sun hooks `TES::GetWorldSpace` in the lighting code and hands interiors a
fake NoSky worldspace unless the cell has ShowSky + UseSkyLighting + `CellFlagExt::kSunlightShadows`, so the sun
does not light the room. Helios's Luma cell JSONs set only `ShowSky` + `UsesSkyLighting` (no sunlight-shadows
flag) -> no sun indoors -> Direct Lighting rows inert. The ENVIRONMENT section is not flagged exterior-only (ambient
and point light do work indoors), so the editor shows the direct rows with Interior periods and no warning.

**What works indoors:** Ambient Lighting Intensity (hook on SetDirectionalAmbientColors; proven by the 10-15 dark
start room, see [[picta-start-room-reads-base-ini]]) and Point Lighting Intensity/Curve (candles, fires, lanterns).
Outdoors Direct Lighting works, but edits land in the CURRENT weather's file only.

**How to apply:** for interior brightness, steer the user to ambient + point light. Making the sun reach Helios
interiors would need the Sunlight Shadows flag added per cell (big visual change, leak risk) - never without asking.
