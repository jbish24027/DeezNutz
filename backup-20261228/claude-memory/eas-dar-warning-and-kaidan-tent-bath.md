---
name: eas-dar-warning-and-kaidan-tent-bath
description: "EAS \"DAR installation may have failed\" pops when a placeholder eating clip plays without a replacement (not a missing DAR); Kaidan's tent bath is blocked by Dirt and Blood's water-required check"
metadata: 
  node_type: memory
  type: project
  originSessionId: f404a337-2dfa-44a0-9c7f-f7a0d6cff019
  modified: 2026-09-13T19:19:46.664Z
---

Diagnosed 2026-09-13 (Luna, DEEZ CS NUTZ - PBR, Kaidan's Tent save).

**EAS warning.** Eating Animations and Sounds' placeholder clips (EAS_Standing/Chair/TablewareChair/TablewareStool, male+female)
carry a Payload Interpreter event that casts the debug spell whose notification reads "The DAR installation may have failed".
The placeholder only plays when OAR does NOT swap in a real clip. Every EAS DAR folder (1998-2097) has one condition: an active
effect carrying the aa_EAAS keyword. All folders and placeholders are won by EAS itself (no override), and OAR loads fine. So the
warning means that food's eating effect was not on the player when the clip started, NOT a broken DAR/OAR install. Not yet pinned:
which food, and whether she was sitting/riding/first person.

**Kaidan tent bath.** The tent's bath barrel (TentBathWater, ref "Bathwater" in KaiTentCell) has no script. The bath is Dirt and
Blood's wash (our Wash Together script, then Dirty_CleaningYoSelf). Both check: combat, weapon drawn, soap (global 0x82D = 1),
then water (global 0x86A = 1): Wade in Water spells OR a nearby object in the four waterfall formlists. The tent barrel is in none,
so the message is "Stand in shallow water first." Luna had 3 Braidwood Inn soaps. FormListManipulator.dll loads, so an FLM ini
adding TentBathWater to Dirty_ListofWaterfalls256 would fix both checks (the 256 list searches 312 units from 256 above the player).
Offered 09-13; not applied yet.

**Why:** "error" at a bath and "DAR error" while eating both look like broken installs and are not.
**How to apply:** for the EAS warning ask which food and what pose first; for "can't bathe here" check the water/soap gates before
blaming a mod. Related: [[dirt-and-blood-bath-strips-player]].
