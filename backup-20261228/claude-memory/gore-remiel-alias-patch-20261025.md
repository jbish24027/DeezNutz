---
name: gore-remiel-alias-patch-20261025
description: "Gore 1.8.25 Remiel bear-trap scene: Gore fills Remi aliases only on game load. v1 UniqueActor + v2 ForcedReference both FAILED in-game (Gore used non-Remi line). v3 10-25 script Authoria_GoreRemiAliasFill FAILED 11-01 (never ran: RunOnce quests get OnInit only at game start); v4 BUILT 11-02 = poll until running, in-game check owed"
metadata:
  node_type: memory
  type: project
  originSessionId: 4659a046-f636-4e43-8a2a-0fa0aa636cde
  modified: 2026-11-03T08:43:44.401Z
---

Symptom 10-25: with Remiel following, Gore's bear-trap Remiel option did not work (first: staring; after v2: Gore just used his solo lines, Remi never joined).
Cause (upstream design, Gore 1.8.25): HD1GoreModInteractions ForceRefTo's Remiel into HD1GoreMeet alias 10 and
HD1GoreFollowerScenes alias 1 ONLY in OnPlayerLoadGame, and ForceRefTo is a no-op on a stopped quest.
The Remi line is INFO 540914 ("Great... Wait. Who is that?") in topic HD1GoreMeet1END, first in order; conditions
Gore subject + Meet stage<20 + alias 10 GetInFaction CurrentFollowerFaction. Its OnBegin starts FollowerScenes, OnEnd starts scene HD1GoreIntroSceneRemi.
Remi's follower system (HLIORemiFollower alias 0) adds CurrentFollowerFaction, so the faction side is fine -> alias empty.

v1 UniqueActor (FAILED; Remiel has 2 refs 033226 real + 316F65 marker room). v2 ForcedReference 033226 (FAILED in new game 10-25 10:47-11:15, patch was in place).
v3 (10-25 afternoon): script Authoria_GoreRemiAliasFill (extends Quest; OnInit -> 0.25 s update -> if IsRunning ForceRefTo + Debug.Trace
"[Authoria_GoreRemiAliasFill] <quest> Remi alias = ..., follower rank = ...") attached to both quests (FollowerScenes got a new VMAD).
ForcedReference kept too. .pex in mod Scripts\, .psc in Source\Scripts\. Backup `*.bak-scriptfill-20261025` (v2), older `.bak-forcedref`, `.bak-goreremi`.
Mod `houseCARL - Authoria - Patch - Gore Remiel Aliases`, PICTA + HPH. Test from a save BEFORE the trap; then grep Papyrus.0.log for Authoria_GoreRemiAliasFill.
Workaround: save + reload while they stare.
**v3 FAILED 11-01 (AZURITE, new game, meeting ~12:50):** zero Authoria_GoreRemiAliasFill lines in Papyrus.0.log (trace works, patch wins both quests, alias IDs 10 / 1 correct).
Cause: both quests are RunOnce -> not reset on start -> OnInit fires only at game start while stopped -> script returns. **v4 CONFIRMED 11-03:** log shows both aliases filled at the meeting (03:32/03:33) and the user saw Gore recognise Remi.
**v4 BUILT 11-02:** OnInit traces "waiting for quest start", polls every 1 s until IsRunning -> ForceRefTo + trace, stops (or stops if IsCompleted). Compiled into the same mod's Scripts\; v3 kept as `*.bak-v3-20261102`. No plugin change. In-game check owed: new game, grep Papyrus.0.log for Authoria_GoreRemiAliasFill (expect 2 "waiting" lines at start, then "Remi alias =" at the meeting).
Related: [[gore-vigilant-follow-fix-20261024]]
