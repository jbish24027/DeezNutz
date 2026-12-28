---
name: cs-water-transparency-muddiness
description: "Water transparency in the CS build is Effects 11 [WATER] Muddiness in enbseries.ini - not Unified Water, not Water Effects, and there is no CS slider for it"
metadata:
  type: reference
---

Three separate things touch water in this setup. Only one changes how see-through it is.

- **Effects 11 `[WATER] Muddiness`** in `mods\[NoDelete] Soul Core ENB - Data\enbseries.ini`.
  THIS is transparency. `Water.hlsl` line ~949:
  `shallowColor = lerp(shallowColor * refractionColor, ShallowColor, WaterMuddiness)`.
  1.0 = flat opaque tint, 0.0 = the scene behind the water shows through fully.
  It also multiplies `distanceMul.y` (line ~924), so lowering it ALSO slows the
  fade to DeepColor with depth. Two effects from one number.
- **Unified Water** (CS beta feature) has only SSS + sun-specular keys. No transparency.
- **Water Effects** (CS feature) is underwater distortion/blur only. No transparency.
- **WATR plugin records** carry the shallow/deep colours themselves. Data-side, separate lever.

`Muddiness` is a bare key (confirmed in the DLL string table) - no Dawn/Day/Night suffixes,
no per-weather override. The 21 weather inis' `[WATER]` blocks carry only
`WavesAmplitude*` and `Brightness*`, and `IgnoreWeatherSystem=true` is set anyway,
so the base ini is the single source.

**`MuddinessInterior` in the preset is almost certainly inert** - the DLL string table has
only `Muddiness`, and the `ENBSettings` struct has one `WaterMuddiness` float plus three
unused pads. Same shape as the dead fire keys, see [[effects11-fire-uses-prefixed-ini-keys]].

Tunable live: CS menu > Effects 11 > left column > Main tab > WATER. "Save & Apply"
writes back to this same ini.

2026-08-28: set 0.88 -> 0.75 on user request ("a bit more transparent").
Backup `_backups\2026-08-28 - E11 water muddiness 0.88 to 0.75\`.

Related: [[effects11-menu-layout]], [[mirele-missing-water-cs-unified-water]]
