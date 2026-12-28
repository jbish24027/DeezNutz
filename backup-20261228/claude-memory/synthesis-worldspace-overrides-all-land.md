---
name: synthesis-worldspace-overrides-all-land
description: "Authoria - Output - Synthesis Worldspace.esp" (RemoveLandscapeVertexColor patcher) overrides EVERY LAND record with the winner at run time — any new landscape-editing mod is buried/floating until Synthesis is re-run
metadata:
  type: project
---

Found 2026-08-17 while planning Magpie Manor. The Synthesis "Worldspace" group (`tools\Synthesis\PipelineSettings.json`: BlacksmithForgeWater, NoStartingMapMarkers, Z-Floor-Patcher, Skyrim-RemoveLandscapeVertexColor, WingsInTheWild) writes `Authoria - Output - Synthesis Worldspace.esp`, which carries an override of every landscape (LAND) record and many exterior CELLs, copied from the load-order winner when it last ran. It sits in the outputs block, so it beats every mod and hand patch above it.

**Why:** installing a mod that sculpts terrain (player home, road/landscape patch) or authoring a LAND patch has NO visible effect — the stale output re-asserts the old heights → "house buried under terrain / floating road" — until the user re-runs Synthesis (Worldspace group). Rule from AGENTS.md: I never run Synthesis; the user does.
**How to apply:** after any install/patch that touches LAND or exterior CELL records, tell the user Synthesis (Worldspace) must be re-run before judging terrain; never "fix" it by editing the output. Related: [[nothing-below-flat-maps-and-outputs]], [[magpie-manor-plan]].

**09-26 update:** the Blackreach Northern Roads land patch (09-03 09:06) was buried by the 06:04 Synthesis copies for 23 days; the 09-26 rerun carries it (24 cells copied with identical layers and heights, 10 untouched). Synthesis 0.36.6 cannot BUILD inside MO2 (Mo2BuildBlockedException: VFS incompatible with .NET SDK builds): run Synthesis.exe from tools/Synthesis directly once to build, never Run there, then run from MO2. The Synthesis patchers took no DynDOLOD masters on 09-03 or 09-26, so in this list Synthesis may run after DynDOLOD; still check the output masters after every run (see [[reqtificator-before-dyndolod-authoria]]).

**2026-10-15 addendum - map markers too.** The same output carries NoStartingMapMarkers' override of every map marker
REFR that starts Visible (139 records from 22 plugins, incl. the Wanderer's Fair marker): it copies the winner and strips
the Visible flag. So an icon/name/flag edit on a map marker in any hand-authored patch is out-loaded until the user
re-runs the Worldspace group. Write the edit, then say the rerun is owed - never edit the output.

