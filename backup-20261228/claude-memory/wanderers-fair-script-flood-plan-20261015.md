---
name: wanderers-fair-script-flood-plan-20261015
description: "Fair arrival script flood (2026-10-15): three levers INSTALLED 04:06 (in-game after-check owed) - SkyPatcher strips Requiem's RFTI_NPC_PersistentSpellRescaling from SkyrimFairNPC-keyword NPCs (no-op for them: none has the 7 rescaled spells), OBody plugin blacklist SkyrimFair.esp (matched on first source file), SOS cloak condition HasKeyword SkyrimFairNPC==0 inserted at index 0 of the Authoria SOS Custom Races override. measure.py defines before/after."
metadata:
  type: project
  originSessionId: 183db607-3804-4411-aa39-52912dd24abd
  modified: 2026-10-15T07:57:21.009Z
---

Plan: `C:\1. AUTHORIA\FAIR-SCRIPT-FLOOD-PLAN-20261015.md`. Tools + staged files: `C:\1. AUTHORIA\_tools\fair-script-flood\`
(`measure.py` = the before/after numbers from Papyrus.0.log + Walk With Me + OBody + SOS logs; `install.py` = backup + copy
of the INI and JSON; `staging\SOS\sos_fair_exclusion_ops.json` = the houseCARL in-place op). Status: INSTALLED 2026-10-15 04:06 on the user's OK; verified post-install (layer read, live delta, condition at index 0 Flags 0,
ESL kept, FLSTs identical after master remap); backups in `_backups\2026-10-15 - Fair script flood\`; undo = `install.py --undo`.
OWED: new-game fair visit, then `measure.py --label after`.

**What is true (checked on the live order, not assumed):**
- The Reqtificator stamps `RFTI_NPC_PersistentSpellRescaling` (AD3977:Requiem.esp) on every NPC as a fixed `npcExclusive`
  entry in `Reqtificator\Data\ActorAssignmentRules_Requiem.esp.conf` - no condition, no keyword opt-out. Its script re-adds
  7 perk-scaled spells (REQ_List_PersistentSpellsToReapply); **no fair NPC has any of them**, so stripping it from the fair
  is a pure script-cost removal. SkyPatcher `spellsToRemove` on the winning NPC_ survives Reqtificator reruns.
- Fair NPCs carry exactly 4 Reqtificator abilities (rescaling, CrossbowStagger, ExhaustionController, BaseAttackSpeed) and
  45 perks. `REQ_Trait_MassEffect` (script REQ_MassEffectArmor) lives on 97 RACE records, unreachable per NPC.
- OBody NG plugin blacklist (`blacklistedNpcsPlugin*`) = exact match on the ACTOR's first source file (IsNPCBlacklistedGlobally
  -> GetNthFormLocationName(actor, 0)), so RFTI overriding the NPC_ does not matter. It is checked AFTER npcFormID/npc preset
  lookup. User builds bodies zeroed, so blacklisted actors show the base body.
- SOS NG 3.0.5 has no exclusion config; its cloak's per-NPC effect (0012DD) is won by `Authoria - SOS Custom Races.esp`
  (mod `Authoria - Ostim tweaks and Patches`), 52 OR-flagged race conditions incl. the last one -> a new AND condition must go
  at index 0, not appended. That ESL loads after SkyrimFair.esp in every profile that has it.

**Why:** the 10-14 arrival minute (5-7 fps, cull 70 s late) was 565 Papyrus stack dumps: 213 rescaling + 156 OBody + 53 SOS
instances landing in one second on 213 actors.

**How to apply:** after the OK: close-check MO2/game, `python -I install.py`, then houseCARL apply in_place on
`Authoria - SOS Custom Races.esp` with the ops file (acknowledge=true), verify with skypatcher_layer + a records delta on
0013BE:SkyrimFair.esp + a read of Conditions[0] (Flags must NOT be OR). After-check = `measure.py --label after` on a new
game's logs. Related: [[wanderers-fair-fps-20261014]], [[holidays-wanderers-fair-install]], [[reqtificator-before-dyndolod-authoria]].
