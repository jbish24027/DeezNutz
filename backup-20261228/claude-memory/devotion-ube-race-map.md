---
name: devotion-ube-race-map
description: Devotion locks UBE characters as Imperial unless PDV_RaceMap.json lists UBE races; fix mod built 10-30
metadata:
  node_type: memory
  type: project
  originSessionId: 68ac281d-0ef9-4db6-b214-d30b8a019382
  modified: 2026-10-30T11:23:22.764Z
---

Devotion detects race by vanilla RACE, then `PDV_RaceMap.json`, then RaceCompatibility ActorProxy keywords. UBE races (UBE_AllRace.esp) have none of these, so a UBE character falls back to Imperial permanently (verified 2026-10-30).

Fix built 2026-10-30: mod `Authoria - Patch - Devotion UBE Race Map` (replaces the json: 2 HalfKhajiit + 8 UBE races + vampire forms; Bosmer = 05A1AC/05A1AD -> 4). Must win over `Devotion`; needs a new character. ENABLED in all 9 profiles 10-30 + the new `DEEZ CS NUTZ - AZURITE E11 TEST` (copied from PICTA x Astralite, carried it over), directly above +Devotion (modlist backups in `_backups\2026-10-30 - devotion ube race map modlists`). In-game check owed on a new character (MCM Devotion -> Compatibility).

**Why:** the user's Auri/Bosmer-faith banter plan ([[follower-banter-build-20261023]]) needs Devotion's Bosmer path (0 Old Contract, 1 Living Story, 2 Exchange, 3 Bandit Road). Plan: repo notes/characters-and-voice/FOLLOWER BANTER - AURI AND BOSMER FAITH PLAN 2026-10-30.md.
**How to apply:** if Devotion updates its race map, merge new entries into the fix file. `Devotion - PatchHub` is the Authoria quest-mod patch (no race data), off in PICTA lanes.

**PROVEN 2026-12-11:** Save17 character is `UBE_BretonRace` (save header) and console `getglobalvalue PDV_GLO_OriginRace` = 2 (Breton). Check owed is closed. Race index: 0 Nord, 1 Imperial, 2 Breton, 3 Altmer, 4 Bosmer, 5 Dunmer, 6 Khajiit, 7 Argonian, 8 Orsimer, 9 Redguard.
