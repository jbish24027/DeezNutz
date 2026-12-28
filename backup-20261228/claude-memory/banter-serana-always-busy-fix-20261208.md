---
name: banter-serana-always-busy-fix-20261208
description: "Follower Banter - Serana was permanently \"busy\" via Start-Game-Enabled SDA quests; fixed 12-08 by data edit; plus test-runner pop-up trap and a one-off boot hang"
metadata:
  node_type: memory
  type: project
  originSessionId: 09b4bfa8-77e1-471c-8fa9-e20d3565072e
  modified: 2026-12-08T18:08:36.194Z
---

**Fixed 2026-12-08 (user: "yes continue with fixes").** Serana never spoke in Follower Banter: 5 of her busy rules were `running(<quest>)` on SeranaDialogAddon quests that are Start-Game-Enabled (SDA_SleepingQuest D29EB8, SDA_SeranaRomance01/02/03/08 = A2D564, A37773, A3777F, B2A83E), so always true. Removed them. Proven in game: Serana reads "free", talks SE1 and SE4 played in a 25 min watch.

**How it was applied:** direct edit of installed `mods\Authoria - Follower Banter\SKSE\Plugins\FollowerBanter\talks.json` (Python json load/dump with `ensure_ascii=False, separators=(",",":")` round-trips byte-identical) + new `datahash`; same 5 lines dropped from `_tools\follower-banter\build\talk_table.json` and `build\spec\TRIGGERS.json`; installed `quiet_rules.txt` renumbered (Serana rules now 0-13). Backup: `_tools\follower-banter\_backups\2026-12-08 - serana busy fix`. No script change. (`build\data\talks.json` was stale until 12-19, when the sources were synced and rebuilt to match the installed mod.)

**Why:** `running()` only means "scene in progress" for RunOnce quests; all 57 busy quests were checked, only Serana's were SGE.

**How to apply:** when adding a `running(Q)` busy rule, check Q is not Start-Game-Enabled. Left alone: Redcap busy #0 = FA01RedcapAniseQ running (deliberate per table note; user not yet asked to change); Serana rules on 28C431 and 7D84D4 are globals fed to `running()` so never fire (inert).

**Test-runner trap:** on the Serana+Redcap save (Save23, Dimhollow) the Ashe and Serana Banter Patch shows a message box a few minutes in; unattended it holds "quiet rule #1" (dialogue menu) forever. Use route `serana-redcap2` (has `dismiss` every ~2 min).

**One-off boot hang 12-08 11:14:** FB_Controller.boot stuck 23 min in `PlayerRef.IsInFaction(9A2BB9:Kaidan - Immersive Features.esp)` (Atom line 1508); only occurrence in all recorded runs, 4 later loads fine. Not fixed (script edit = old-save risk, see [[papyrus-edit-live-function-freezes-old-saves]]). Related: [[follower-banter-build-20261023]], [[unattended-game-test-runs]].
