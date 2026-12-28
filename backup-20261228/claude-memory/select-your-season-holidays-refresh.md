---
name: select-your-season-holidays-refresh
description: "HARD-WON 2026-10-13: no Holidays decorations anywhere on a new game = Select Your Season moved the date without telling Holidays; FIXED with a rebuilt SYS MCM script that calls Holidays' CheckDate"
metadata:
  node_type: memory
  type: project
  originSessionId: 133ea3c3-2449-44be-a97e-02f9a1ab9460
  modified: 2026-10-13T17:33:00.590Z
---

**Symptom (10-13, new Picta save, New Year's Eve):** no Holidays lanterns in ANY city. Not the floating-lantern
patch (it hides only 123 tree-hung refs; Solitude has 162 Holidays lanterns).

**Cause:** Holidays (`_HolidayQuestScript`) runs `CheckDate()` at game start (saw default Last Seed 17 -> all
decoration markers off), then only on its daily `RegisterForSingleUpdateGameTime(25 - hour)` (~1 AM) or when its own
MCM closes. Select Your Season (a stripped copy of Holidays' date code) sets GameMonth/GameDay on MCM close and never
tells Holidays. Also: Holidays disables ALL decorations while CWObj stage 1 is done and 255 is not (player joined a
Civil War side) - not the cause here, but the other "no decorations" trap. Decoration markers: `_WetHGenericDecMarker`
0079B9 and `_WetHSaturaliaDecMarker` 007F1C (Holidays.esp), Saturalia+Generic on Dec 17 - Jan 7.

**In-game fix:** open and close the Holidays MCM (ApplySettings -> CheckDate), or wait past 1 AM.

**Permanent fix (user pick "Patch it"):** mod `houseCARL - Authoria - Fix - Select Your Season tells Holidays`
(all 8 profiles, directly above `+Select Your Season`) ships a rebuilt `selectyourseasonskyuiconfig.pex`: ApplySettings
ends with GetFormFromFile(0xF059, "Holidays.esp") as _HolidayQuestScript -> CheckDate(). Rebuild of the untouched
source matched the shipped pex (122 strings, same code size). SkyUI ships no .psc: compiled against stand-ins in the
session scratchpad `sysfix\stubs\SKI_QuestBase.psc` + `SKI_ConfigBase.psc` (SDK 5.x signatures) - reuse that trick for
any SkyUI MCM rebuild. Backup: `_backups\2026-10-13 - Danica gown + SYS Holidays fix + SSS off`. Not yet seen in game.

Harmless log noise: SYSQuest's player alias carries `_HolidayPlayerAlias` with an unbound `_WetHolidayQuest`.
Related: [[holidays-wanderers-fair-install]].
