---
name: notw-animations-addon-install
description: NotW Animations Addon install - two mods, plugin loads EARLY, and ParallaxGen buries 643 of 721 meshes
metadata:
  type: project
---

Nature of the Wild Lands - Animations Addon (Nexus 148132) installed 2026-08-18. Full
write-up at `C:\1. AUTHORIA\NOTW-ANIMATIONS-INSTALL-NOTES.md`.

Installed as TWO mods, `... - Animations Addon - Plugin` and `... - Animations Addon - Meshes`,
because the meshes must be disabled for any DynDOLOD/TexGen run while the plugin stays on.
FOMOD: Normal sway; both Autumn optionals skipped (their base esps are not in the list).
All three sway ESPs kept at `_tools\mod-install-helpers\notw-animation-sway-variants`.

**Why:** the plugin is a pure wind-parameter retune (CNAM only) that overrides 720 NotW TREE
records whole, so its load position decides whether four existing overrides survive. It sits
directly after `Nature of the Wild Lands.esp` on purpose. Loading it late would silently undo
`Aspens Ablaze.esp` (which points 6 aspens back at the vanilla aspen mesh) and strip the
critterspawn scripts the Synthesis Worldspace output adds to 6 shrubs. Verified winner split:
706 animation plugin / 6 Aspens Ablaze / 6 Synthesis / 2 City Trees.

**How to apply:** the plugin is already ESL-flagged, so it costs no full slot - see
[[authoria-full-plugin-cap]]. The animated meshes do NOT show up until ParallaxGen is re-run:
`Authoria - PG Output` carries 643 of the 721 names at priority 36 and wins them all. Never
raise the Meshes mod above PG Output to force it - PG reads the VFS winner, so it just
oscillates. Never hand-edit the Synthesis output to fix the 5 over-swaying plants; re-run
Synthesis - see [[synthesis-worldspace-overrides-all-land]] and [[tool-output-awareness]].
NotW 3.14 records ask for `spruce_*_winter.nif` but ship only `_winterL`, so Snowier Spruce
Trees was the sole provider of those 14; the animations addon now wins them and keeps the
snowier diffuse but loses the snowier normal. Mod 149165 has an optional
"Snowier Spruce Trees - Animations Addon" patch, not installed.


**Snowier spruce resolved 2026-08-18.** All 14 winter spruces now animated AND carrying the snowier
normal. Two mods, both ABOVE `... Animations Addon - Meshes`: the official optional
`NOTWL - Snowier Spruce Trees - Animations Addon` (mod 149165) covers only the 7 "common" ones -
its meshes are byte-identical in geometry to addon v1.04, so it is NOT stale despite its 2025 date,
it differs only in the normal-map path. The 7 forest/young ones it omits are covered by in-house
`Authoria - Snowier Spruce Animated - Forest and Young`: copies from the addon with
`spruce03_summer_n` -> `spruce03_winter_n`, 2 refs per mesh (the official patch's own pattern),
8 bytes changed per file, size/block-count/block-types/sizes all identical, verified with
_tools/smp-audit/niflib.py (class is `Nif`, not `NifFile`). Re-derive it if the addon updates.
Texture paths live in the shader texture-set blocks, NOT the header string table.

**MO2 zombie again (2026-08-18):** user closed MO2, process stayed alive windowless (empty
MainWindowTitle) and would have overwritten profile writes. Killed it first - same as the
2026-08-17 case. ALWAYS re-check `tasklist` even after the user says MO2 is closed.
