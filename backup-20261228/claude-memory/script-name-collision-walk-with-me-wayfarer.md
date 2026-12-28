---
name: script-name-collision-walk-with-me-wayfarer
description: "HARD-WON 2026-09-30: two unrelated mods shipped the same Scripts\Wayfarer.pex (Walk With Me's native DLL-bound class vs the Biggie 'Additional Traits' fast-travel trait); the loose-file winner silently breaks the loser. Check loose script-name collisions on every install; fix = rename the NON-native script with an equal-length name and byte-patch its VMAD"
metadata:
  type: project
---

**What happened.** Walk With Me 0.2.5 (Nexus 191283) ships `Scripts\Wayfarer.pex`: a script with only
native functions (RegisterFollower, GetFormationMode ...) that `Wayfarer.dll` binds to by class name
(`AVIWayfarer`, `Wayfarer::FormationController::*`). Additional Traits for Biggie Traits ships its own
`Scripts\Wayfarer.pex`: `extends activemagiceffect`, disables fast travel while the map is open, bound by one
VMAD on MGEF `Traits_Wayfarer` with zero properties. Walk With Me sits higher in the modlist, so its file won
and the trait would have loaded the wrong class and done nothing (no error in MO2, only Papyrus log noise).

**Fix as built:** mod `Biggie Traits - Additional Traits - Wayfarer script rename (Authoria)` directly above
the trait mod in all six profiles. It carries a byte-patched copy of `Biggie Traits - Additional Traits.esp`
(the VMAD wstring `\x08\x00Wayfarer` -> `\x08\x00WayfarBT`, same length so no record-size edits), the pex with
both `Wayfarer` strings (class name + source name) replaced by `WayfarBT`, and the renamed psc. Verified by
re-parsing the pex string table (big-endian u16 lengths, magic FA57C0DE) and the VMAD. No other plugin has the
trait esp as a master, so no override re-carries the old name. The original Wayfarer.pex in the trait mod is
now unreferenced.

**Why:** a loose-file conflict between two `.pex` of the same name is invisible in the plugin layer; MO2 shows
it only as a file conflict among thousands. The DLL-bound class can never be renamed (natives resolve by
class name), so always rename the plain Papyrus one.

**How to apply:** after every install, scan the new mod's `Scripts\*.pex` names against every enabled mod
(the batch-3 conflict scan in the session scratchpad did this: 213 paths vs 4032 mods in seconds). When a
collision is real, pick an equal-length new class name, patch pex + VMAD bytes, ship as an override mod above
the loser, and note it in the ledger. Related: [[batch-install-20260930-batch3]].
