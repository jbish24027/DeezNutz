# Follower Banter - full check and fixes, 12 Nov 2026

Installed 12 Nov (Skyrim + Authoria MO2 verified closed). Not yet tested in game.
Stage: `C:\1. AUTHORIA\_tools\follower-banter\stage-20261112-fullpass`
Backup of what was installed before: `C:\1. AUTHORIA\_tools\follower-banter\_backups\2026-11-12 - full pass`
Changed in the mod: `FB_Controller.pex`, `FB_PlayerAlias.pex` (+ sources), `talks.json`. Plugin and BSAs untouched.

## What was checked
- All four scripts read in full.
- `build\audit_data.py` (new): every gate/event/quiet/free program decodes cleanly; 8,712 talks all have a scene
  and a speaker mask; trigger kinds vs what the scripts fire; states read vs states set. Report: `build\data\audit_report.txt`.
- `build\audit_voice.py` (new): 65,030 lines + 160 ask lines all have a .fuz; 9,943 Luna sounds all present; no orphans.
- Papyrus logs 30 Oct - 6 Nov: no banter script errors.

## Bugs fixed
1. **Events collided with the poll.** `Fire()` overwrote the shared context (CtxKind etc.) while the 60 s poll was
   mid-walk, then got dropped by the Busy guard. Result: lost event talks, and the poll's "just became true" memory
   was reset so old states could fire again as new. Now one lock (`Acquire()`) around every pass: poll, events, ask.
   Waits up to 20 s, max 3 waiters, stale lock stolen after 120 s.
2. **Serana and Ashe were always "following".** Their rule used `vmvar()`, which the compiler parks as TRUE.
   Now `teammate(Serana)` / `teammate(Ashe)` (both follow scripts call SetPlayerTeammate true/false; checked Ashe's
   decompiled MM_AsheMentalModelScript). Source edited in `spec\TRIGGERS.json` and `talk_table.json`.
3. **Gore** also counts while he is a teammate (escort phase).
4. **"What does everyone think?"**: resting answer is NOTHING NEW; NOT NOW only on a real quiet rule; elapsed
   seconds in the log (11 Nov). Recruited-only check on all 160 lines (11 Nov, patch plugin).
5. **Triggers with talks but no source**: SPELL (7 talks, new OnSpellCast), JAILOUT (9, stats Days Jailed /
   Jail Escapes), BOUNTY (1, stat Total Lifetime Bounty).
6. **Pacing memories nothing kept**: `last_<file>` (TV 262 talks, SR 170), `last_talk`, `<file>_talks_this_visit`
   (IN 114), `tv_hold_talks_this_entry` (31), `hold_entry_new` (6). These gates always passed, so travel/survival/inn
   talks were not rate-limited as written.
7. **Built-in states now set**: `ostim_scene` (quiet rule #7 never worked), `weapon_drawn`, `mounted_<follower>`
   (17 talks), `slept_at_camp`, `last_player_combat`, `last_ride`, `first_talk_day` flag.
8. Poll stamp key moved from `fbp_` (shared with played bits) to `fbq_`. Play-flags re-stamp their time each play.
9. New log line `slow poll: x s` when a poll takes over 5 s.

## Second pass, same day: combat moments + enemy classes (INSTALLED, untested)
Stage `stage-20261112b-moments`; backup `_backups\2026-11-12b - before moments`; patch script `build\patch_20261112b.py`.
- **Enemy classes.** 135 fight talks named a class nothing defined (boss, icewraith, centurion, bear, wolf, draugrboss...).
  Added 24 race classes in `compile_gates.py` CLASSES, 17 name-told classes (new data key `nameclasses`, matched on the
  enemy's display name) and `boss` (level >= player + 5, or a named-rank class). 6 tags still unknown
  (4 FormIDs passed as strings: WS237, CC79, PY321, KL289; `innocent` x2).
- **Combat moments.** `moment:*` flags are now set from the 3 s combat loop (`CombatTick`), kills (`KillMoments`) and
  player spell casts; cleared at the next fight's start (`CombatBegin`). A new moment gets its own bark chance 45 s
  after the last bark (normal bark gap stays 120 s). Covered: ambush, water, dark, retreat, last (+survived 20 s),
  phase, phase_second_wind, highground, hardfight, combat_lasted_60, player_below_half/quarter, ward, lightning,
  frenzy, master/expert casts, goes_invisible, summons, ward up, hagraven/wispmother target, 2 witches, wisp copies,
  in_the_cold, block_/knockdown_/fear_<follower>, back-to-back pairs, kill steals, lucien kill/summon/fire/frost,
  serana drain, kaidan_was_hit, briarheart died, 2 ice wraiths, Val's kill next to Kaidan.
- My own readings, not the writers': ambush = fight starts with weapons away; retreat = player under 30% with 2+ foes;
  dark = light level under 25; back-to-back = within 220 units facing 130+ degrees apart.
- **Not detectable without hit events (about 24 talks stay silent):** spell/fire misses, friendly hits, arrow hits,
  traps, enemy shout / swarm / steam / animal call, cliff, 2 archers.

## Third pass, same day: SPEED + ask priority + Lucien (INSTALLED, untested)
Stage `stage-20261112c-speed`; backup `_backups\2026-11-12c - before speed pass`; patch script `build\patch_20261112c.py`;
data step `build\opt_pass.py` (runs inside `compile_gates.py`). Changed in the mod: `FB_Controller.pex` (+ source), `talks.json`.

**What the 12 Nov play log showed (08:29-10:17):** user confirmed the NOT NOW lines are gone, but polls took 23-74 s
(`slow poll`), so the lock was held nearly all the time: 4 of 5 asks logged `controller busy` and were never judged.
The one ask that ran saw only Remi (Lucien not counted as following). Remi + Lucien never played their intro.
Measured cost: roughly 12 ms per program step; a full quiet pass (1,473 steps) alone was about 17 s.

**Changes**
- Programs stop early: `A & B` skips B when A is false (new ops 115/116), cheapest part first. Checked by simulation:
  15,008 programs give the same answer before and after; quiet split matches in 400 random worlds.
- Quiet rules: 39 "live" rules run every pass. 222 "story" rules (quest stages, 233 quests) are cached: running quests
  are re-read every poll, the rest in a rolling 1 s slice; one full read happens during the load (Boot).
- Party: following + busy lists are read by the poll and cached; each pass only does the live checks.
- STATE talks: walked by distinct condition (2,394 distinct for 4,888 talks), 1.5 s per poll, resuming where it stopped.
  With a big party a state can take a few polls to be noticed.
- TIMER talks and ask searches: first passing talk from a random start, time-limited (was: judge every talk).
- Ask: the poll keeps 2 ready answers per follower (`AskFill`); the ask re-checks them. The ask sets `AskWaiting`,
  which makes every time-limited poll loop stop, so the ask gets the lock quickly.
- Player place (location chain, cell, worldspace, interior) read once per pass.
- Event flag rules are skipped when the current event kind cannot move them.
- Lucien counts as following when he is a teammate too (same fix as Gore).
- Log: `slow poll` now prints at 3 s with a breakdown (stats / quiet / party / talks / ask pool); ask lines print
  seconds and `ready` (pre-picked) or `searched`.

**Trade-offs (my choices):** a quest that newly starts is noticed by the quiet rules within a few polls, not instantly;
a just-dismissed follower can still count for up to a minute; talk picks are "first that passes" instead of evenly random.

## Fourth pass, same day: intros go first (INSTALLED, untested)
Stage `stage-20261112d-intro`; backup `_backups\2026-11-12d - before intro first`. Changed: `FB_Controller.pex` (+ source), `talks.json`.
User: "an intro between them should happen without me having to ask."
- **Cause:** the 27 first-meeting talks (`meets` in `talk_table.json`, e.g. B10 = Remi + Lucien) were ordinary TIMER talks
  with gate `true`: tried only every 5th poll, as one random pick among every timer talk the party can play (301 for
  Remi + Lucien). An intro could take hours. This was true before the speed pass too.
- **Fix:** new data key `meet` (talk indices). `MeetPick()` runs at the top of every 60 s STATE pass: an unplayed intro
  whose speakers are all free plays before anything else. Its own gate/condition still applies (camp-only intros C3, R1,
  R8, AS7 still wait for camp), and so do quiet rules and the 5-minute gap after another talk. Log: `intro first: <id>`.
- Not changed (my choice): other talks between a pair are not held back until their intro has played, except where
  the writers already asked for that (`code(MEETS)`).

## Still open (not fixed)
- About 430 state names are still read but never set. Biggest groups: `moment:*` combat moments (115 uses),
  `ms_run:*` Missives (45), `worn:*` armour sets (35), `lt_*` LOTD timers, `bf_*` Beeing Female, misc counters
  (`we_count`, `qdone`, `bestiary`, `artifacts`, `dragons_killed`). Each needs its own detector.
- 480 parked talks waiting on one-off hooks (`compile_report.txt`).
- Speed: 265 quiet rules are evaluated on every poll and every ask. Read the new timings before optimising.
- Unknown: whether the engine picks the ask INFO at menu open or at click.
- 36 Creation Club plugins the talks reference are not active in AZURITE (those talks simply never match).

## Compile note
OStim's own `OActor.psc` drags in SkyUI sources. Compile with `import_dirs=build\stubs` (one-function stub, never shipped).
