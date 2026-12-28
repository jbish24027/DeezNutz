---
name: cs-grass-optimizations-limits
description: "CS Grass Optimizations - Mesh LOD needs LOD nifs we don't have, and Grass Render Distance is a cap not an extender"
metadata: 
  node_type: memory
  type: project
  originSessionId: 17f98628-f014-4bde-9ed9-f623c07fe812
  modified: 2026-08-30T08:11:05.424Z
---

Community Shaders AIO "Grass Optimizations" panel, two non-obvious limits found 2026-08-30.

**Enable Mesh LOD does nothing on Authoria.** It swaps distant grass to
`meshes\LOD\Grass\<source-mesh-name>_LOD0.nif` (and optional `_LOD1.nif` for
the far band). Authoria has zero of those files - checked loose across all
mods and inside 569 BSAs. Grass with no LOD mesh keeps its full mesh, so the
setting is harmless but inert. Same applies to Enable Middle LOD and Enable
Far LOD, and to Grass Lighting's Mid/Far LOD Brightness sliders.

**Grass Render Distance is a ceiling, not a range.** CS tooltip: "Any grass
beyond the vanilla range or this range will be removed." Real reach comes from
NGIO `GrassControl.ini`: `Overwrite-grass-distance` + `Overwrite-grass-fade-range`
(28000 + 14000 = 42000 units as of 2026-08-30). Raising the CS number past
that changes nothing.

**Knock-on:** `EdgeFadeStart` is a *fraction of the CS render distance*. With
RenderDistanceOverride at 1000000 and EdgeFadeStart 0.176, the CS edge fade
would start at 176000 units - never reached, so CS never fades grass. NGIO's
own fade range does all the fading. Only matters if we ever want the CS fade.

**Procedural Grass** (CS AIO alpha feature) hides the game's own grass while
enabled. Turned back off 2026-08-30 - looked like plain vanilla grass and
bypassed our grass mods and seasons. Off via BOTH
`Disable at Boot -> ProceduralGrass: true` and `Procedural Grass -> Enabled: false`
in `overwrite\SKSE\Plugins\CommunityShaders\SettingsUser.json`. Re-enabling
needs both flipped plus a restart. See [[cs-aio-build-update-traps]] and
[[cs-settings-not-saving]].
