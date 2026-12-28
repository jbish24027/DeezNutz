---
name: dcc-vr-slot-fix-20261207
description: Dynamic Combat Collision 1.4.3 DLL calls Actor virtuals through VR slot numbers on SE/AE; it destroyed CurrentFollowerFaction + CurrentHireling in memory (root cause of the Darklight NSR crash and the More Informative Console crash on Illia). Patched DLL mod in AZURITE only.
metadata:
  node_type: memory
  type: project
  originSessionId: 09b4bfa8-77e1-471c-8fa9-e20d3565072e
  modified: 2026-12-07T11:05:02.461Z
---

**Root cause found 2026-12-07** of the destroyed-faction crashes ([[nsr-faction-lookup-crash-fix-20261204]]): `Dynamic Combat Collision` 1.4.3 (Nexus 189119, DLL md5 6bbd61af) uses VR vtable slots on this AE 1.6.1170 game: IsDead 0x9A (SE/AE 0x99, 11 sites), IsInCombat 0xE4 (0xE3, 1 site), IsInFaction 0xFA (0xF9, 6 sites). Slot 0xFA on SE/AE is ForEachPerk, which treats the faction as a visitor and runs its destructor, so `CurrentFollowerFaction` 05C84E and `CurrentHireling` 0BD738 become dead objects (vtable SkyrimSE+17662C8) the first time DCC checks a non-teammate actor with perks (dead witch at Darklight Tower). Anything that then calls a virtual on them crashes (NSR faction name scan, More Informative Console on an NPC in that faction).

**Fix:** mod `Authoria - Patch - Dynamic Combat Collision VR Slot Fix` (patched DLL md5 f01ff363, 18 displacements moved to SE/AE slots), enabled directly above `Dynamic Combat Collision` in the AZURITE E11 TEST profile only. Build script `_tools\dcc-vr-slot-fix\dccpatch.py` (asserts the source md5). Proof run 12-07: both factions alive at the tower, `prid 4B22E` no crash. Other profiles still have the unpatched DLL. Rebuild or drop if DCC updates. Not checked: whether the Nexus non-VR main file is itself built wrong or the VR file was installed (archive not on disk).

**How I found it (reusable):** read-only memory probes with cdb `-pv` (`_tools\game-test-driver\factprobe2.ps1/.cdb` walks TESDataHandler formArrays via Address Library id 400269 = SkyrimSE+20F6320); hardware watchpoints do NOT work (game threads hidden from debugger, single-step kills the game); instead `facttrap.ps1` marks the object's memory page read-only with VirtualProtectEx so the first write becomes an access violation that CrashLoggerSSE logs with the full call stack (expect neighbour false positives on the same page). SkyrimSE.exe on disk is encrypted; disassemble from memory only. MO2 re-sorts 8 lines of plugins.txt/loadorder.txt on every launch (Embers XD.esm / Vibrant weapons.esl / SkyrimWaterInertia.esl move above the Lux Via Markarth esps); that is MO2, not damage.
