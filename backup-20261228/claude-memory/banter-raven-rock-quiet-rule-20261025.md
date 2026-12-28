---
name: banter-raven-rock-quiet-rule-20261025
description: "Banter muted everywhere = WorldQuiet rule running(DLC2RRArrivalScene), a start-game quest that runs until Raven Rock; fix + debug log INSTALLED 10-25"
metadata:
  node_type: memory
  type: project
  originSessionId: 7d823538-a082-4f83-86f6-df3dc5e00bee
  modified: 2026-10-25T11:39:49.400Z
---

25 Oct 2026: every "What does everyone think?" got a "not now" line, and no auto banter played. Cause: WorldQuiet rule `running(02ADDA:Dragonborn.esm)`. DLC2RRArrivalScene is Start Game Enabled and only shuts down at stage 200 (first arrival at Raven Rock), so banter was muted from game start. Fixed to `stage >= 10 & !done(200)`. Also added Papyrus log lines naming the blocking rule (look the number up in `SKSE\Plugins\FollowerBanter\quiet_rules.txt`). INSTALLED 25 Oct into `mods\Authoria - Follower Banter` (staging copy kept in `_tools\follower-banter\stage-20261025-quietfix`; old .pex in `_backups\2026-10-25 - quiet rule fix`). In-game check owed.

**Why:** a `running(X)` gate on a Start Game Enabled quest is true for the whole game until the quest's shutdown stage.

**How to apply:** when writing banter gates, check the quest's StartGameEnabled flag and shutdown stage before using running(); prefer stage ranges. Related: [[follower-banter-build-20261023]], [[voice-file-quest-edid-not-truncated]].

**Second cause, same day (25 Oct 11:20): "not now" in an inn = quiet rule #264 `count("in_talks_this_visit") == 0`.** Specs 55/57/58 wrote per-file rate limits as kind "quiet", applies "all"; compile_gates folds every quiet+all rule into the GLOBAL WorldQuiet list, so the inn limit (always true, nothing counts it) muted every talk. All three changed to kind "gate" with a never-stamped guard (`hours_since(x) < 0 | ...`). STAGED in `_tools\follower-banter\stage-20261025-innfix` (talks.json + quiet_rules.txt only); INSTALLED 25 Oct 11:36, hashes verified; in-game check owed. Quiet rules renumbered: fair_settling is now #263. **How to apply:** a limit for one file's talks is a gate, never a "quiet all" rule; grep quiet_rules.txt for count/hours_since/played before every install.
