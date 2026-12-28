---
name: auri-faith-banter-20261030
description: "Auri + Devotion faith banter addition - full script WRITTEN 30 Oct (501 talks, files 64-64g), silent build DONE 20 Dec in staging, not installed; in-game proof + marks + voice owed"
metadata:
  node_type: memory
  type: project
  originSessionId: 68ac281d-0ef9-4db6-b214-d30b8a019382
  modified: 2026-10-30T20:28:51.292Z
---

Auri banter addition to the follower banter mod ([[follower-banter-build-20261023]]), approved spine 30 Oct 2026. **Script complete: 501 talks AU1-AU501 + 22 EV-AURI menu lines** in `C:\1. AUTHORIA\Notes and Files\FOLLOWER BANTER SCRIPTS\64 AURI AND THE FAITH.txt` and 64b-64g; trigger sheets in `_tools\follower-banter\triggers\64*.md`. Plan note: repo `notes\characters-and-voice\FOLLOWER BANTER - AURI AND BOSMER FAITH PLAN 2026-10-30.md`.

Key design decisions (don't re-ask): Luna = Bosmer or Breton; Auri prefers Living Story, warm to all paths, never "cured" of her damnation; Luna picks her Devotion path at game start, so Auri is TOLD via a new Auri-only option "About my faith..." (fallback: Auri asks after 2 game days); a path-change talk doubles as the new path's intro (INTRO_* build rule in 64d sheet). Build needs new `sint("key")` StorageUtil gate atom + Auri as speaker (ref 3139C8:018Auri.esp [UNC]). Breton druidic fork global = 0714EC:Devotion.esp. Depends on [[devotion-ube-race-map]].

**Why:** user wants Auri to react to Luna's Devotion path immersively.
**How to apply:** next steps are user marks -> Auri OmniVoice voice tests (GENTLE MODE, ask first) -> append-only build -> in-game test. Auri's own 3 vanilla-Wood-Elf lines still need a UBE race patch (not started). Backups of pre-fix talks: `_tools\follower-banter\_backups\auri-20261030`.

**19 Dec 2026: plan rewritten as v3** (same file; old = `.bak-v2-20261219`). New order: sync sources -> silent build -> unattended in-game proof on a NEW game -> voice -> install. DECIDED 19 Dec, don't re-ask: with no patron god the payoff plays after 7 game days at Faithful. **Step 1 DONE 19 Dec:** specs + `build\scripts` synced, rebuild proven equal to the installed mod (talks.json identical with same form numbering except datahash; 79/79 functions), installed mod untouched, backup `_backups\2026-12-19 - before source sync`. Awaiting user: go-ahead for step 2, and script marks or "use as written" (before voice). Verified: ActiveTier 00945B only follows a patron god, broad worship needs service counts (3/6, caps at Faithful); Auri cannot take index 10/11 (player/target); (sources were behind the installed mod until step 1); 9 of Auri's own player-race lines need UBE races added, not 3 (4 more are Khajiit/Argonian, no UBE version).

**20 Dec 2026: Step 2 DONE (silent build).** Target profile = LUMINA (user: "we will be in new profile lumina"). Work copy `_tools\follower-banter\build-auri`, output `_tools\follower-banter\stage-20261220-auri` (esp, talks.json, 2 pex, `Authoria - Auri UBE Races.esp`). Old talks/records proven unchanged; nothing installed, nothing run in game. Details + rebuild order in the plan note. Owed by user: go-ahead for step 3 (unattended run on a NEW game with Auri recruited), script marks or "use as written" before voice. Install idea: separate mod on only in LUMINA, because the mods folder is shared with AZURITE.
Trap: merge_specs does NOT qualify code names inside `flags`, and a flag that fails to compile is dropped silently; write `code(64::NAME)` there and compare the audit's never-set count (baseline 383).

**20 Dec 2026, later: step 3 PLANNED ONLY** (user: "dont run test just plan"). Full plan in the note: test mod + race patch + test-only helper in LUMINA, 6 runs, ~5 h PC time. Nothing set up or launched; needs a new go-ahead, then an OK per run. Facts: LUMINA never launched yet; `runroute.ps1` hardcodes the AZURITE profile; Breton road is StorageUtil so needs Devotion's `DebugSetBretonTradition`; Auri is recruited by dialogue in cell 018AuriHouse.
User confirmed 20 Dec: LUMINA starts and works -> run 0 skipped, ~4.5 h left. Next: user says "set up step 3" (prep only, no launch).
**20 Dec, step 3 SET UP (nothing launched):** LUMINA has mod `Authoria - Follower Banter - Auri TEST` above the installed banter mod, plus light plugins `Authoria - Auri UBE Races.esp` and `Authoria - Auri TEST helper.esp` after Snazzy_Auri_Items.esp (backup in `_tools\follower-banter\_backups\2026-12-20 - LUMINA before Auri step 3 test`). Helper: `set FBT_Arg to N` then `set FBT_Cmd to C` (codes in the plan note). Runner takes `-Profile LUMINA`; refs.json has @Auri etc. Carry Me Recruited-Only patch overrides the ask topic; Auri's 16 ask lines lack its teammate check, so add it at step 5. Test character must not be named Prisoner (user's own LUMINA save). Next: OK for run 1 (step by step, NoQuit).
