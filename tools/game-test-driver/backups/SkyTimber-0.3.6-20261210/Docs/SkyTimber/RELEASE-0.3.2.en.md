# SkyTimber 0.3.2 — experimental release candidate

The normal settings menu now includes Show corner notifications. Turning it
off immediately hides SkyTimber progress, warning and control-tip corner
messages. Interaction prompts and feedback stay visible; log entries and
menu status remain available. Use Save settings to retain the choice for the
next launch. The INI option is [Tree] ShowNotifications=0/1, enabled by default.
No co-save, recipe or ESP record changes are introduced.

The previous patch added direct support for Skyrim LE NIF stream 83 models, including
Trees of Feallan 1.1, by converting a private parsed copy to SSE geometry.
Closed overlapping wood sections are united before capping. Open, branching
and self-intersecting contours remain protected. Source models are never
rewritten. The shared Steam/GOG DLL, ESL/full ESP choices and separate VR
backend are retained. Sound and model assets, ESP records and co-save format are unchanged.
The notification option adds two translated UI strings. Support still depends on each model and cut height.

## Installation choices

- **Steam/GOG — ESL:** the shared DLL plus `SkyTimber.esp` with the ESL flag.
  This frees a full plugin slot. All 1035 new records already fit `0x800–0xC0A`;
  no FormIDs are compacted or renumbered. The header stays 1.70. No expanded-ESL
  or BEES requirement is introduced on the supported flat game versions.
- **Steam/GOG — full ESP:** the same shared DLL and record data with the ESL
  flag unset. Use this to retain the plugin type used by an existing save.
- **Skyrim VR — full ESP:** a separate VR DLL with HIGGS support and the menu
  focus fix. This choice does not introduce an ESL support dependency for VR.

All choices keep the filename `SkyTimber.esp`; do not rename it to `.esl`.
Choose English, Portuguese (Brazil) or Russian in the following installer step.
Only one DLL and one ESP are installed. Existing optional patch selection is
preserved. Install with Skyrim closed and keep only one SkyTimber copy enabled.

## Requirements

| Game executable | Minimum matching SKSE | Address Library |
| --- | --- | --- |
| Steam 1.5.97 | 2.0.20 | SE, for 1.5.97 |
| Steam 1.6.640 | 2.2.3 | AE, for 1.6.640 |
| Steam 1.6.1170 | 2.2.6 | AE, for 1.6.1170 |
| GOG 1.6.1179 | 2.2.6 GOG | GOG, for 1.6.1179 |
| Steam 1.7.99 | 2.3.0 | for 1.7.99, format 5 |
| Steam 1.7.104 | 2.3.1 | for 1.7.104, format 5 |
| VR 1.4.15 | SKSEVR 2.0.12 | VR Address Library |

Steam/GOG also require compatible Precision and SKSE Menu Framework builds,
including their dependencies, and the Microsoft Visual C++ x64 runtime.
VR uses HIGGS and a VR-compatible SKSE Menu Framework; PLANCK is recommended.
Flat Precision and Grab And Throw are not required by the VR backend.
Woodcutting Tweaks is optional. Without it collecting suitable pieces gives
firewood directly; the supported Tree Log recipe produces six firewood.

## Existing saves and validation

Keep the same ESP type for an existing save until a full-to-light migration
has been tested in Skyrim. Choose ESL for a new game or a save that has never
loaded SkyTimber. Back up the matching ESS/SKSE pair before any testing; never
load and overwrite an old save with the mod temporarily disabled. A preserved
local FormID alone is not proof that engine save changes and other SKSE plugins
will migrate correctly. There is no save-format change in SkyTimber itself.

The unified DLL is built with CommonLibSSE-NG 14.0.1, SE and AE enabled and VR
disabled. VR uses its separate existing SDK/backend. Binary Query checks cover
the supported game versions and SKSE minimums. Loader tests exercise SE/AE/VR
dispatch and format readers; the 640/104 fixtures are synthetic and do not
verify real engine offsets. The ESL audit checks record limits, unchanged
FormIDs and owned sound links. FOMOD selections and Vortex's .NET XML boundary
are checked offline. These checks do not prove native gameplay compatibility.
**Neither the 0.3.2 DLLs nor the ESL migration have been tested in Skyrim.**

Settings remain configurable. For cleanup and respawn timers, zero disables
the corresponding timer. Corresponding source and dependency notices are supplied.

For Russian menu text, SKSE Menu Framework needs EnableCyrillic=true and a
PrimaryFont with Cyrillic glyphs. A Scaleform SWF font replacement alone does
not guarantee Cyrillic in the framework. Custom TTF/OTF fonts can be placed
in SKSE/Plugins/Fonts and selected by filename; restart to load newly added
fonts. No global framework INI or system font is shipped by SkyTimber.
