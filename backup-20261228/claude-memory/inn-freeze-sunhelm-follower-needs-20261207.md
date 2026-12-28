---
name: inn-freeze-sunhelm-follower-needs-20261207
description: "Inn-hour \"freeze\" (no crash log) = Sunhelm Follower Needs - Hans Edit (debug-build DLL) crashing in its HUD draw, then CrashLogger deadlocks; user decision on the mod pending"
metadata:
  node_type: memory
  type: project
  originSessionId: 09b4bfa8-77e1-471c-8fa9-e20d3565072e
  modified: 2026-12-07T23:09:38.141Z
---

The game hang in the inn hour (route `rec-inn-long`, seen 12-05 and twice 12-07) is a crash that never finishes. Thread stacks from both 12-07 freezes are identical: main thread, `SKSEMenuFramework` render callback -> `SunHelmFollowerNeeds.dll` -> `MSVCP140D std::locale::_Locimp` -> exception in `std::_Maklocstr` -> CrashLogger's handler calls LoadLibrary and waits on the loader lock, which a starting thread holds while waiting on the debug CRT lock the crashed main thread still owns. Mod `Sunhelm Follower Needs - Hans Edit` (no Nexus id, installed 2026-09-30, DLL links the DEBUG runtimes MSVCP140D/ucrtbased, no source on disk).

Tally on AZURITE profile: mod on = 3 freezes in 7 inn hours; mod off = 0 in 3 hours (12-07 proof, mod list restored after). Later 12-07 run with the mod on again: 1 more freeze in 3 hours (total 4 in 10), same stack. Snapshot `results\20261207-1601-rec-inn-long\freeze.dmp`: access violation reading address 1 in `std::_Maklocstr<unsigned short>` under `time_get::_Getvals` (the day/month-name string pointer is bad while the mod builds a fresh `std::locale` inside its per-frame HUD draw). Not patchable sensibly as a binary; needs a release build or a source fix.

**How to apply:** a hang with no crash log is not "no evidence"; `oneload.ps1` now saves `freeze-stacks.txt` and `freeze.dmp` (cdb -pv) in the run folder, read thread 0 first. Fix choices are the user's: keep the mod off, or get a release build from Hans. Related: [[dcc-vr-slot-fix-20261207]].

**User 12-08:** wants followers to keep needs, does not need the Hans Edit. Hans Edit = fork of Nexus 192664 'SunHelm - Individual Follower Needs' (Wollecss); official v1.6.0 (2026-10-06, file 'SunHelm Individual Follower Needs 1.6.0', NOT the 'Skyrim 1.7' file) is newer and includes the eating animations. Plan: user downloads, I swap it in and rerun inn hours.

**12-08 REBUILD INSTALLED (untested in game):** Hans gives nothing; his fork is not public. User chose: rebuild from the public 1.4.0 source (github.com/Wollecss/SunHelm-Individual-Follower-Needs) + I rewrote the on-screen display (src/Hud.cpp, SKSEMenuFramework AddHudElement, no locale/stream/format in the draw path; reads the Hans json hud* keys). Source + build: D:\1. MOD STUFF\authoria-repo\mods\SunHelm Individual Follower Needs - source 1.4.0 (authoria-build\build-ninja.cmd, build dir D:\Mods\Code\shfn-ninja; 4 compat edits for CommonLibVR ng v13, search 'Authoria build compat'). Mod 'Authoria - SunHelm Follower Needs Rebuild' (DLL md5 3CA0936F, release runtime) enabled above the now-disabled Hans Edit in AZURITE only; adds ESL-flagged SunHelmFollowerNeeds.esp right after SunHelmDiseases.esp in plugins/loadorder/plugingroups (backups _tools\game-test-driver\_backups\20261208-shfn-rebuild). Unused official 1.6.0 unpack sits disabled in mods\SunHelm - Individual Follower Needs. Checks owed: loads, display looks right, inn hours without freeze. Lost vs Nexus 1.6.0: 1.5/1.6 extras (empty bottles back, vampire followers, leave-out button).

**12-08 result:** rebuilt mod ran 3 inn hours (rec-inn-long x3) with 0 freezes, 0 crashes (Hans Edit: 4 freezes in 10). One earlier inn hour crashed 06:41 in TrueHUD ShoutIndicator::SetPercent (SkyrimSE+0FD9E64), follower-needs not on stack, not repeated in 3 h; treat as one-off unless seen again. Results: _tools\game-test-driver\results\day-20261208-C-inn-rebuild.txt.

**Banter side finding 12-08:** talks.json free/Serana busy rule #3 = quest SDA_SleepingQuest (SeranaDialogAddon.esp D29EB8) IsRunning; quest is StartGameEnabled so Serana reads busy always (my reading, not checked in game). Redcap busy #0 = FA01RedcapAniseQ running. Fix offered, user answer owed.

**12-08 afternoon:** 3 more inn hours with the rebuild: 2 OK, 1 CRASHED 14:48 (crash-2026-12-08-14-48-39.log): render thread, shadow pass, SkyrimSE+14F3FAE, faulting instruction is a plain jmp 'writing' 0xD (not possible in software terms, fits [[authoria-machine-instability-14900k]]), object = tail mesh khajiitTailOUT.004 of NPC Vashiira (Ivy Riverwood Overhaul), hdtsmp64 on stack. First time seen. Running total with rebuild: 0 freezes in 6 inn hours + 1 cut-off hour; 2 unrelated one-off crashes (TrueHUD shout meter, Vashiira tail shadow).

**12-09:** user: display 'only shows three followers' = json maxTracked 3 (carried from Hans json; mod max kMaxSlots 10). Set to 10 in the rebuild mod's SunHelmFollowerNeeds.json (backup in _backups\20261208-shfn-rebuild). Verified: log 'tracking up to 10', 6 followers tracked and drawn on Save19. In-game slider 'Followers tracked' does the same.
