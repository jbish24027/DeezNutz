---
name: follower-banter-build-20261023
description: Follower banter mod BUILT and enabled in PICTA 23 Oct - where the pipeline lives, rules for rebuilding (append-only FormIDs), what is parked
metadata:
  type: project
---

Built 23 Oct 2026, self-checked and patched 24 Oct (9 fixes incl. a chain-index bug and the missing SEQ), enabled in PICTA only (mod `Authoria - Follower Banter`, plugin right after `Authoria - Carry Me.esp`). Not tested in game yet. Details: D:\1. MOD STUFF\authoria-repo\notes\installs-and-updates\FOLLOWER BANTER - BUILD 2026-10-23.md; pipeline in `_tools\follower-banter\build\` (see SESSION-STATE.md there).

**Rebuild rule:** `gen_plan.py` FormIDs are deterministic and voice .fuz names embed INFO FormIDs — only ever APPEND new records at the end of the plan, never insert, or every voice file name breaks. Stage edits / text edits re-run merge_specs -> gen_plan -> encode_all (resumable) -> write_esp -> compile_gates -> BSArch.

**Why/how to apply:** 480 talks are parked for one-off hooks and ~1,110 wait on state detectors (compile_report.txt lists them); adding a hook = controller code + compile_gates mapping, no plugin change. Gate language: build\GATE-DSL.md. Related: [[follower-banter-mod-project-20261018]], [[carry-me-piggyback-patch-20261023]].

**Lessons (24 Oct):** verify a compiled index against the list the runtime reads, not the list the compiler started from; a Start-Game-Enabled quest needs a .seq (housecarl_write_seq) or it never starts on an existing save; `key` and `busy`-style names collide with Papyrus types/script vars; the ask option must exempt its own menu from WorldQuiet.

**10-24 code pass (main session, evening):** FIXED + recompiled (backup `_backups\2026-10-24 - banter code pass`): (1) stat `Daedric Artifacts Found` -> `Daedric Quests Completed` at the source + rebuilt talks.json; (2) `count("stat:x")` was never readable -> op 45 now uses Game.QueryStat with title-cased names (14 PA talks un-stuck); (3) FollowMask = party membership only, so RebuildCand (8,712-row walk) runs only when the party changes, not every fight/scene/walk-off; (4) op 53 restrained() has no Papyrus getter, stays 0. Sleeping Giant freeze ~11:42: the banter 60-s poll was the last log line before the hang (suggestive, not proof; 13:17 inn entry was fine). 'What does everyone think?' gated GetPlayerTeammate==1 by `Authoria - Patch - Carry Me and Banter - Recruited Only.esp`. Still owed by the banter session: 369 flags / 56 counters read by gates but never set (compile report "undetected states"); several counters map to vanilla stats. Details: `_tools\follower-banter\SESSION-STATE.md` "24 Oct evening".

**25 Oct fair diagnosis (no fix yet; details SESSION-STATE.md "25 Oct 07:47"):** the fair visit that showed no talks was before the
quiet-rule fix install. Still open: (1) arrival talks WF2-4 need `fair_visits`, which nothing counts, WF1 = FALSE; (2) flag rules
whose set starts with on(STATE,...) are never evaluated (ev=1 but no STATE event ever reaches RunFlagDefs(True)) -> 14 flags never
set incl. fair_enter/fair_settling/pp_garrick/pp_horse; (3) fair talks are 60-s poll edges + 300-s cooldown, so a visit needs 5+ min;
(4) 29 of 51 fair talks need an earlier talk played. Fix = count visits on the worldspace edge + poll-mode STATE flags, rebuild + recompile.

**25 Oct fair fix INSTALLED 08:12 (in-game check owed), details SESSION-STATE.md "25 Oct 08:05":** controller now runs flag rules with the
STATE context on every poll (fixes the 14 never-set on(STATE) flags), every flag counts its 0->1 turns (`count("x")`) and stamps
the poll (`polls_since("x")`, op 65, never-reset PollSerial); fair_enter is per-visit, fair_settling = entry poll only, FAIR_FIRST =
count("fair_enter") == 1, WF1 uses the fair gate ref 030044:SkyrimFair.esp. Rebuild lesson: a form first used earlier in compile
order shifts every later form index in talks.json - harmless (reloaded whole each load), but expect a noisy diff.

**2026-11-30 talk trace INSTALLED (user: "add the banter log line").** FB_Controller.StartTalk now logs `[FollowerBanter] talk <id> started` (or `started (fight line)` for barks) once the scene is really playing, and `talk <id> picked but its scene did not start` when sc.Start() fails. Source = stage-20261117-askyield + 2 small edits; stage `_tools\follower-banter\stage-20261130-talktrace`; old pex/psc in `_backups\2026-11-30 - talk trace` (pex MD5 AA0BFF4395...). Compiled with import_dirs=build\stubs. Installed loose into `mods\Authoria - Follower Banter\Scripts` (+ Source). No plugin or data change. Use these lines, not subtitles, to count auto talks from now on.

**2026-11-30 "why no talk" trace TRIED AND REVERTED.** Edits inside TryTalkInner froze the user's 12 Nov save at load (2 of 2). Installed script is back to stage-20261130-talktrace (talk-started lines only), verified by hash and by a clean load. See [[papyrus-edit-live-function-freezes-old-saves]].

**2026-12-01:** whytrace FB_Controller (pex MD5 8F166883, stage-20261130b-whytrace) is installed and proven: logs `[FollowerBanter] poll state|timer: no new talk, <reason>` each poll. Finding: Gore is permanently busy via free.Gore.busy[37] `running(066720:GORE.esp)` (HD1GoreMeet stays running after stage 50/completed). Fix proposed, not applied. Details in [[unattended-game-test-runs]].
