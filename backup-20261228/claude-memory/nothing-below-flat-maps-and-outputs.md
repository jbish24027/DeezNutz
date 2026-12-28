---
name: nothing-below-flat-maps-and-outputs
description: "User directive (2026-08-16) - never leave a new mod or plugin below the FWMF flat-map block or any generated-output block; those must stay last, and anything parked there breaks the game"
metadata: 
  node_type: memory
  type: feedback
  modified: 2026-08-16T13:32:28.107Z
  originSessionId: e3fa08c0-6a6e-4a8e-899c-0159abbcae64
---

**The rule, in the user's words (2026-08-16):** "stop leaving things below flat maps and outputs. that breaks shit."

**Why:** the flat maps (FWMF) and the generated outputs (DynDOLOD, TexGen, xLODGen, grass cache, ParallaxGen, Synthesis, UBE Converter, Bodyslide, Reqtificator) are built FROM everything above them and must stay last. Anything I leave below/after them is (a) invisible to the generator, so its output goes stale for that content, and (b) overrides assets or records the generator already reconciled. FWMF's plugins must load last or the map breaks. Either way the user's game breaks and they have to find and move it by hand. Sibling rules: [[never-run-loot-manual-order]] (I choose the position, deliberately), [[mo2-plugingroups-must-be-updated]] (a plugin insert touches a 4th file), [[stale-duplicate-output-mod-trap]].

**The layout to protect (profile `DEEZ CS NUTZ`, same shape in all 4 profiles).** `modlist.txt` is DESCENDING priority: line 1 = highest = BOTTOM of the MO2 left pane. A separator line comes AFTER its members in the file and sits ABOVE them in the UI. Reading the file top-down as of 2026-08-16:
- line 2 `-Testing_separator` - the very bottom of the UI. Keep it EMPTY. It is not a parking spot.
- lines 3-24 the FWMF paper maps + `Flat World Map Framework (FWMF)`, headed by `-Flat Map World Framework_separator` (25).
- lines 26-36 `Authoria - Dyndolod Output`, `TexGen Output`, `xLodGen Output`, five `Grass Cache` mods, `Authoria - PG Output`, `DynDOLOD TexGen Fixes`, headed by `-Authoria - LOD Outputs_separator` (37).
- further down: `-Authoria - Outputs - NSFW_separator` (Synthesis/Pandora/Bodyslide/xEdit NSFW outputs) and `--- USER CUSTOMIZATION ---_separator` holding `Bodyslide Output - UBE/HIMBO/3BA` and `Authoria - Dummy Plugins`.
- Nothing new goes into, or before (= higher priority than), any of these blocks.

`loadorder.txt` / `plugins.txt` tail (last = loads last): `Authoria - Output - Synthesis Gameplay.esp`, `Synthesis Worldspace`, `UBE Converter 1-3`, `PG_1.esp`, `DynDOLOD.esp`, `Occlusion.esp`, then every `* for FWMF.esp` map plugin, `Water for ENB - Patch - FWMF`, `Lux patch for FWMF.esp`, and `Authoria - Master Patch - FWMF.esp` dead last. Nothing new goes at or after `Authoria - Output - Synthesis Gameplay.esp`.

**How to apply - every time a mod folder or plugin is created, installed, or restored:**
1. Wherever the tool dropped it (houseCARL, an install, a restore), it is NOT placed yet. Move it before reporting done.
2. Mod folder: insert it in the curated section it belongs to, directly above the mod it patches (the way `Authoria - RMF Purple Retint` sits next to Reimagined Mountain Flowers). Same line position in all 4 profiles.
3. Plugin: insert it in the group it belongs to, before the first `Authoria - Output -` plugin, and update the plugingroups file.
4. Verify after the write, do not assume. Lines 1-37 of every modlist.txt must still be exactly the Testing/FWMF/LOD-Outputs block with no new name in it. The tail of every loadorder.txt from `Authoria - Output - Synthesis Gameplay.esp` down must contain no new name.
   `Get-ChildItem "C:\1. AUTHORIA\profiles\*\modlist.txt" | % { $_.Directory.Name; ([IO.File]::ReadAllLines($_.FullName))[0..37] }`
   `Get-ChildItem "C:\1. AUTHORIA\profiles\*\loadorder.txt" | % { $l=[IO.File]::ReadAllLines($_.FullName); $i=[array]::IndexOf($l,'Authoria - Output - Synthesis Gameplay.esp'); $_.Directory.Name; $l[$i..($l.Count-1)] }`
5. Say where it landed in the reply, by neighbour name, so the user can check without opening MO2.

**Known placements that break this rule as of 2026-08-16 (reported to the user; move only where they say):**
- DEEZ CS NUTZ (active): `houseCARL - Authoria - Patch - Lydia PreHC Weight`, `Lydia Weight Runtime`, `Lydia UBE Weight` sit ENABLED inside the USER CUSTOMIZATION outputs block (modlist lines 117-119, between the Bodyslide outputs and Dummy Plugins), and the two Lydia esps load AFTER the Synthesis + UBE Converter outputs (loadorder 4000-4001, just before PG_1.esp). See [[ube-baked-npc-weight-must-match-bake]].
- DEEZ CS NUTZ: `EEK Wall Shelf 01 - Decal Zfight Fix` sits ENABLED inside the LOD Outputs block (line 34, above `Authoria - PG Output`). It was put there on purpose so its mesh beats PG's broken merge, but it is exactly this pattern; the clean fix is the PG re-run it already owes, then delete it. See [[eek-wallshelf-decal-zfight]].
- Parked below the Testing separator (below everything): Main Profile 254 mods, NSFW Profile 199, DEEEZ NUTTZZZ 2 (`Object Manipulation Overhaul` + a stale entry for the deleted folder `houseCARL - Authoria - Bloodskal Blade Not Silver`), CS profile 0. Every parked entry is DISABLED (`-`), so none is live today, but they are dangerous: one accidental enable puts them above the outputs.

**Mechanism to remember:** the four modlists are not in sync (CS 4120 lines, the other three 4054) and the parked blocks in Main/NSFW are alphabetical, which is how MO2 appends mod folders it has never seen when a stale profile is activated - at the highest priority, i.e. below everything. So a mod folder I create while CS is active WILL land below the flat maps in the other three profiles the next time one of them is opened, unless I write its line into all four modlists myself. Placing it in one profile is not placing it.
