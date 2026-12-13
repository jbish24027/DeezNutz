# Follower banter - session state (2026-10-21, evening)

Read with: MANIFEST.md, STYLE-GUIDE.md, TRIGGERS.md, research\ (bibles, content, triggers), qa_check.py, dup_scan.py.
Scripts: `C:\1. AUTHORIA\Notes and Files\FOLLOWER BANTER SCRIPTS\` (+ 6 original files on the Desktop). Trigger rows: `triggers\`.

## Where it stands
- WRITING DONE: **9,231 talks**, all QA-clean (only old harmless title repeats left). User OK'd going past 8.5k.
- 10-21 added: the 9 cut-off part-2 files; 60 BEEING FEMALE FAMILY (BF1-100, needs Kaidan = father);
  11c LOTD 3 (LT241-390, Lucien/Remi/Xelzaz); 54b QUEST CROSSTALK 2 (FL201-320); 61 WANDERERS FAIR (WF1-60);
  53b RIVALRY 2 (RV201-300, early stage); 62 SOLSTHEIM BEFORE THE DLC (SL1-60); 63 KAIDANS PEOPLE (KP1-60).
- Edits 10-21: NP6 ("keep a spare" removed), NP9 rewritten (Gore is NOT into Farengar). NP16/NP21 = model Luna humour.
- Invented backstory in 63 for the user to vet (listed in its trigger file): KP17 FIXED 22 Oct (user: Kaidan met the twins fighting a troll; his mod tells that story - banter only refers to it); Tilma's stitched blanket; old sheep "Lady Horker" in Rorikstead; Brynjar left Kaidan with Mralki a winter;
  Xelzaz has heard Aryo's name.
- Each trigger file lists its [unconfirmed] gates - resolve at build time.
- Beeing Female: installed 10-21 (see memory beeing-female-install-20261021 and Notes and Files\BEEING FEMALE PLAN.txt).

## Voice tests BUILT 10-21 (waiting on the user's picks)
- `Notes and Files\BANTER VOICE TESTS\<Speaker>\` for 11 speakers: 3 real reference wavs ("0 - real voice N"), 5 lines
  (calm/funny/emotional/combat/short) x 3 takes, manifest.json; one `READ ME.txt` at the top.
- Reference clips (3 per speaker, 4-10 s, Whisper large-v3-turbo transcripts) saved for the full run in
  `_tools\follower-banter\voice-refs\<Speaker>\ref1-3.wav` + `voice-refs\chosen_refs.json` (wav, text, source file).
  Luna = the 2 Eleonora refs in `_staging\omnivoice-test-20261017\reference`.
- Voice types: Kaidan kaivoice (0Kaidan.bsa), Gore hd1gorevoice (loose), Val ax_valvoice (AX ValSerano.bsa),
  Remiel hlioremivoice (use "Remiel - Cleaned Audio" loose), Xelzaz bpufxelzazvoice, Inigo inigofollowervoice (.xwm),
  Lucien jrlucienvoice, Redcap fa01redcapvoice (loose; enough 4-10 s clips exist), Serana SDA dlc1seranavoice,
  Ashe mm_ashevoice (Ashe - Fire and Blood.bsa).
- Generator: `_tools\follower-banter\voice-refs\scripts\` (gen_tests.py, pick_refs.py, choose.py, test_lines.json, chosen_refs.json).
- Auto-QA: no take ends rising. Remaining "words" flags are Whisper mishearing (owt->out, Ashe->Ash, for->four).
- Spoken text: leading "..." dropped, "..." -> comma, quotes stripped, ALL-CAPS words -> Capitalised.

## User's voice-test picks (22 Oct) -> `_settings` in voice-refs\chosen_refs.json
- Ashe clip 1 | Inigo clip 1 (3 also good) | Lucien mixed: clips 3+2 | Redcap clip 1 | Remiel clips 1+2 |
  Serana clip 1 | Xelzaz clip 2 | Luna: all takes good (user 22 Oct), keep current setup.
- Kaidan: tone of clip 3, pace of clip 2 (clip 2 ran ~18% slower) -> clip 3 at speed ~0.85 (OmniVoice generate(speed=)).
- Val: clip 1, slower - testing speed 0.92 / 0.85.
- Gore: only 04 take 3 (clip 3 seed 42) close - testing clip 3 seeds 42/77 + new clips 4 (cand 13) and 5 (cand 6).
  Clip 4 made 2 rising endings even after reseeding.
- Retest batch: `Notes and Files\BANTER VOICE TESTS\RETEST\` (Val, Gore, Kaidan) + READ ME; made by scripts\retest.py.
  **No full run until the user OKs the retest.**
- **Retest picks (22 Oct, settled):** Val clip 1 speed 0.92 | Kaidan clip 3 speed 0.82 (user: line 01 lost a little
  accent when slowed - check accent early in the full run) | Gore new clip 4 + clip 3 seed 77 (clip 4 alone says
  "bow" right; clip 4 tends to end rising, keep QA reroll). **Full run still needs the user's go-ahead.**

## FULL VOICE RUN STARTED 22 Oct (user: "just go for it")
- Script: `_tools\follower-banter\voice-refs\scripts\run_full.py` (settings from chosen_refs.json `_settings`).
- Output: `D:\BANTER VOICE\<Speaker>\<TALKID>_<nn>.wav` (nn = line number inside the talk), log `done.jsonl` per speaker
  (spoken text, ref, seed, QA). Run log `D:\BANTER VOICE\run.log` (+ run-errors.log, mostly harmless warnings).
- 75,405 lines across 9,231 talks (79 files incl. the 6 original Desktop scripts). Order: Kaidan, Luna, Gore, Val,
  Lucien, Remiel, Inigo, Xelzaz, Redcap, Serana, Ashe. ~1-1.5 s/line -> ~25-35 h total.
- RESUMABLE: rerun the same script; it skips ids already in done.jsonl. PAUSE: create an empty file `D:\BANTER VOICE\STOP`
  (delete it before restarting). Runs as a detached hidden process, not tied to a chat.
  LAUNCH (22 Oct fix): WMI Win32_Process Create with `D:\OmniVoice\.venv\Scripts\pythonw.exe -I <scripts>\launch_full.py`
  (no console; logs to D:\BANTER VOICE\run-<time>.log). Console runs died: "forrtl: error (200): program aborting due
  to window-CLOSE event" (Intel Fortran handler in the numpy/scipy stack). Kaidan finished 22 Oct (10,888).
  launch_full.py also turns off Windows 11 power throttling (EcoQoS) + sets above-normal priority: windowless it ran at
  ~4 s/line on efficiency cores; fixed = ~1.3 s/line (ctypes needs argtypes/restype HANDLE or the calls silently fail).
  Luna prefer_refs changed to [2, 1] 22 Oct: clip 1 first failed QA ~40% (slight rise). KP17 (new troll backstory,
  8 lines) re-voiced 22 Oct: old Kaidan KP17 rows dropped from done.jsonl + wavs deleted; Luna's KP17 come in her pass. Later 22 Oct: KP30, KP31, SL38 removed from scripts (wavs + rows purged); KP37/KP58/KP60 changed -> all their
  rows/wavs purged for re-voice. Scripts now 9,228 talks / 75,378 lines. Recipe: STOP, purge ids by talk prefix, restart.
  23 Oct 06:01: split into TWO parallel workers (launch_full.py args 'Remiel Inigo Xelzaz' and 'Ashe Serana Redcap';
  speakers still run in ORDER within each). Combined ~1.24 s/line vs ~1.55 single (GPU 83%, 11.6 GB). One STOP file stops both.
  23 Oct ~07:00: num_step 10 on the first try, 32 on redos (user: 10 steps sounded almost the same; test in
  Notes and Files\BANTER VOICE TESTS\SPEED TEST). Rows carry "steps". Combined ~0.85 s/line. Redcap flags ~25% either way
  (Whisper mishears his one-word sentences, e.g. too->two).
  23 Oct ~09:55: rebalanced to THREE workers ('Xelzaz' | 'Redcap Serana' | 'Ashe'), ~0.65 s/line combined, 16 GB VRAM.
  Done by then: Kaidan, Luna, Gore, Val, Lucien, Remiel, Inigo.
- **FULL VOICE RUN COMPLETE 23 Oct 12:38.** final_check.py: 75,378 script lines = 75,247 wavs + 131 logged skips
  (stage directions only); 0 missing, 0 stray, 0 leftover temp files. Report D:\BANTER VOICE\final_check.json.
  Listen list: `Notes and Files\BANTER VOICE - LINES TO CHECK.txt` (1,057 lines: 695 "ends rising" after all 4 tries,
  362 "words" with WER>=0.5; Redcap word-only flags left out). Possible next: auto-redo the listen list with more seeds.
  To stop/check the runner, match Name='pythonw.exe' (a CommandLine filter alone matches the checking shell itself).
- Text handling: *Sigh* -> OmniVoice [sigh] tag; other *stage directions* and (asides) removed; 131 lines that are only
  stage directions are logged as skipped. "bow" after the/a/my/... -> phoneme [B OW1] (weapon; the Gore fix).
  Retries up to 4 (alternating preferred clips, seed +100) until QA passes; flagged lines stay in done.jsonl with flags.
- Kaidan's accent in the full run: user checked 22 Oct, "they sound fine, keep going".
- Flagged-lines list DONE 23 Oct (see FULL VOICE RUN COMPLETE).

## Next
1. User reads/marks files.
2. User listens to BANTER VOICE TESTS and picks per speaker; swap refs where a voice is off; then full generation.
3. Plugin build (split ESLs, controller per TRIGGERS.md, resolve [unconfirmed] gates).

## Cost note
A 100-200 talk writer costs very roughly 2-3% of a week.

## PLUGIN BUILD - step 1 DONE 23 Oct (waiting on user's OK before step 2)
- Build folder: `_tools\follower-banter\build\`. Gate language: `GATE-DSL.md`. Helper brief: `AGENT-BRIEF.md`.
- `build_table.py` -> talks.jsonl (9,228 rows = 9,228 script talks, none missing). `draft_rows.py` -> drafts\.
- 9 helper agents wrote `spec\<file>.json` (one per trigger file + TRIGGERS.json: world_quiet 74, free x10, followers +
  VoiceTypes, meets map). My overrides: `spec\zz_FIXUPS.json`. `merge_specs.py` -> **talk_table.json** (the table) +
  merge_report.txt. Codes are namespaced `<file no>::CODE` (own file, then part-1 sibling, then zz/TRIGGERS, then first).
- Result: 7,766 exact, 316 fallback, 1,110 guess, 36 ungateable; 0 parse errors, 0 undefined codes, 2,491 FormIDs all real.
- EDID index of PICTA (290k records): `build\edid_*.jsonl`, `lookup.py`. Extra confirmed ids: known_fids.txt.
- User report: `Notes and Files\FOLLOWER BANTER - GATES REPORT.txt`.
- Findings: SEC strips CC Saints&Seducers stages (10 talks dead); MG05/MG06 swapped in trigger files; Inigo use
  IsPlayerTeammate; BRYNJAR = BrynjarConvo >= 3 (guess); AURORA = 5 Picta aurora weathers; Inigofollowervoice casing.
- Step 4 note: "52 ASK THE PARTY LINES.txt" (170 lines) ALREADY EXISTS - ask user whether to reuse instead of rewriting.
- Generator must implement rule policies listed in merge_report.txt line "rule policies" and the new atoms
  (teammate, scene, pkg, objd/objc, equipped, name, boss, moving, target...).
- 23 Oct step 2 (design) DONE, waiting on user's OK: `build\DESIGN.md`; `gen_plan.py` -> plan\plan.json, voice_jobs.jsonl
  (74,973 jobs; FormIDs fixed/deterministic), counts.txt (149,270 records). User OK'd dropping the 36 ungateable talks.
  PICTA census 23 Oct (MO2 closed): 247/254 full. 161 talks parked (125 one-off hooks). Next: ESP writer + Papyrus.

## BUILT + ENABLED 23 Oct ~17:15 (PICTA only) - waiting on the user's in-game test
- Mod `Authoria - Follower Banter`; full note: D:\1. MOD STUFF\authoria-repo\notes\installs-and-updates\FOLLOWER BANTER - BUILD 2026-10-23.md
- 8,712 live / 480 parked / ~1,110 silent until detectors; ask-party topic live (170 lines voiced, not yet marked by user).
- Test list: Desktop WHAT TO TEST.txt section I. Next ideas: write the parked hooks; user marks 52 ASK lines.
- 24 Oct SELF-CHECK (user asked): found + fixed, then re-copied into the mod folder and re-checked (errors 0, dialogue 0):
  1) chain refs: played(X) used the pre-parking index -> 3,774 of 3,779 pointed at the wrong talk (compile_gates remap_played);
  2) no .seq -> FB_Controller would not start on an existing save (SEQ\ written by housecarl_write_seq);
  3) ask option always answered "not now" (the dialogue menu itself tripped WorldQuiet) -> Quiet(mode 2);
  4) real-time cooldown carried across loads -> silent for a while after load (reset in Boot);
  5) code memo tick collided on first poll; memo/scene-map objects leaked into the co-save every load (tags + datahash);
  6) 8,712-talk map rebuilt every load (~26k calls) -> kept across loads unless talks.json changes;
  7) performance: candidate lists per trigger (rebuilt on party change), item-pickup throttle 1 s, one talk attempt at a time;
  8) 10-game-day chain unblock (TRIGGERS s8) now implemented; played bits keyed by talk id (survive rebuilds);
  9) START answers flagged Goodbye so the talk can begin; head-track never points at an alias outside the scene;
  follower aliases carry No Fill Type like the CK writes. Known trade-off: talks.json (~2.4 MB) is retained by JContainers,
  so each save grows by a few MB. patch script: build\patch_controller.py.


## 24 Oct evening - code pass by the main session (44029392)
Audit of FB_Controller / FB_PlayerAlias / talks.json against Papyrus logs 07:39-13:34. Backup of everything touched:
`_backups\2026-10-24 - banter code pass`. FB_Controller.pex recompiled with houseCARL (compile OK); talks.json rebuilt by
compile_gates.py from the corrected sources (its output differed from the installed file in exactly the 5 expected places,
so the pipeline is in sync with what is installed). datahash is talk-id based, so it did not change: existing saves keep
their candidate lists.
FIXED:
1. `Daedric Artifacts Found` is not a stat (error on every 60-s poll). Real name `Daedric Quests Completed` - fixed in
   triggers\43, spec\43 + 43b, talk_table.json, talks.json. All 23 tracked stat names now verified against SkyrimSE.exe.
2. `count("stat:<name>")` read StorageUtil `fbc_stat:...`, which nothing writes -> the 14 PA stat talks (PA7 23 24 44 67 71
   94 95 96 99 100 107 244 255) could never pass. Controller op 45 now answers `stat:` counters with Game.QueryStat; names
   are title-cased in the script because the compiler lower-cases them (all 11 verified in the exe).
3. ComputeFree: FollowMask was "following AND CommonFree" (3D loaded, within 1000 units, not in combat/scene/sleep), so
   every fight, scene or walk-off changed the mask and re-ran RebuildCand (an 8,712-row JContainers walk), including inside
   AskPrepare while the dialogue menu was open. FollowMask is now the `following` rule alone; FreeMask is unchanged
   (following + CommonFree + not busy). This also makes follows(X) / serana_following mean party membership, as GATE-DSL says.
4. op 53 restrained(A) was never implemented (fell through to 0). Papyrus has no GetRestrained; left at 0 with a comment -
   Kaidan's only restrained moment is before K01 stage 30, outside his following rule anyway.
CHECKED, FINE: op numbers + ArgCount match compile_gates.argc for every op in use; max eval stack depth 13 (array is 48);
every compiled program leaves exactly one value; the Recruited-Only patch conditions AND correctly
([GetIsID OR][GetIsID][GetPlayerTeammate]); FB_AskParty aliases; PO3 skill index map (AV 6..23 -> 0..17); GameMonth/GameDay
globals 36/37; vampire keyword A82BB, werewolf race CDD84; the PO3/JContainers/PapyrusUtil calls used all exist.
NOT FIXED (detector/design work, your call): 369 flag names and 56 counter names are read by gates but never set (the
compile report's "undetected states"). Several counters map 1:1 onto vanilla stats and could be answered like `stat:`
(dragon_souls -> Dragon Souls Collected, shouts_known -> Shouts Learned, locks_picked -> Locks Picked, souls, artifacts...).
`on(ITEM,"book_not_tome")` appears once with a string argument, but K_ITEM fires with an empty string, so it never matches.
SLEEPING GIANT FREEZE (user report, ~11:42): Papyrus.1.log shows the inn cell change at 11:41:59, a second cell change
11:42:03, then the banter 60-s poll at 11:42:05 - its stat error is the LAST line in the log - then nothing. The mod was
doing its poll + inn-entry evaluation at that second: suggestive, not proof. The 13:17 inn entry in the next session did
not freeze. Fix 3 removes the heaviest work from that moment. If it freezes there again: test with the mod unticked.

## 25 Oct - SILENT LINES ROOT CAUSE (voice file names)
- User: Lucien + Remiel silent on "What does everyone think?". Checked: fuz files valid (xWMA 44.1k mono 48 kbps, real audio),
  voice types right, mod + plugin enabled in PICTA, Fuz Ro D'oh installed (that is why silent lines still showed subtitles).
- CAUSE: gen_plan.py cut the QUEST EditorID to 10 chars in voice file names (`fb_askpart_`, `fbq_trigge_`). The game uses the
  FULL quest EditorID (vanilla: dialoguegenericcommanded__0006d93a_1.fuz; Remiel: hlioquestcommentarypart2__...). Only the
  topic part is capped at 15 (our topics are all <= 15). So the 160 ask replies (FB_AskParty) and the 1,831 FBQ_TRIGGERS lines
  were never found; every FBQ_<nn> talk (6-7 char quest) is named correctly and should play.
- FIX: gen_plan.py no longer truncates (backup gen_plan.py.bak-20261025). Correctly named copies staged in
  `D:\BANTER BUILD\fix-20261025-names\stage\sound\voice\...` (160 ask + 1,831 trigger = 1,991 loose .fuz, loose beats BSA).
  To install: MO2 + game closed -> copy stage\sound over the mod's loose sound folder, delete the 160 old fb_askpart_* files.
  The misnamed BSA entries stay as dead weight until the next BSArch repack (re-run gen_plan -> encode_all -> pack).
- INSTALLED 25 Oct (MO2 + game closed): 160 old fb_askpart_* removed, 1,991 renamed loose .fuz copied into the mod's sound folder. Untested in game.

## 25 Oct - "not now" on every ask: quiet-rule fix + debug log (INSTALLED 25 Oct, MO2 + game closed; in-game check owed)
Symptom: "What does everyone think?" always got a NOTNOW line (FB_AskState 0 = WorldQuiet or nobody else free).
Cause found: WorldQuiet rule `running(02ADDA:Dragonborn.esm)` - DLC2RRArrivalScene is Start Game Enabled and only shuts
down at stage 200 (first Raven Rock arrival), so it muted all banter from game start until Solstheim. Changed to
`stage(02ADDA) >= 10 & !done(02ADDA,200)` in spec\10 + 10b and talk_table.json (also the RR first-visit event's
`!running(02ADDA)`). AP_StartCellQ rule checked: fine (APStartCellTrigger stops it on leaving the room). MQ101 rule fine
for non-Helgen AP starts (stage < 3 until Helgen).
Rebuild: compile_gates.py -> talks.json differs from installed in exactly 2 places (quiet[74], one ev). compile_gates now
also writes data\quiet_rules.txt (rule number -> text, plus each follower's busy rules).
FB_Controller.psc: logs "[FollowerBanter] quiet rule #N" when the blocking rule changes (skips 0/1 combat/menu), and one
line per ask: quiet #N / not following / nobody else free + per-follower reason / picked / nothing new.
Staged: _tools\follower-banter\stage-20261025-quietfix (Scripts\FB_Controller.pex + Source psc, SKSE\Plugins\FollowerBanter\
talks.json + quiet_rules.txt). Backup of the pre-fix files: _backups\2026-10-25 - quiet rule fix.
Install (MO2 + game closed): copy the stage folder over mods\Authoria - Follower Banter. Data reloads on every save load.

## 25 Oct 07:47 - fair: why no fair talks (DIAGNOSIS ONLY, nothing changed; session 8da500c5)
- The user's fair visit (Papyrus.0.log 07:32:00-07:34, party Gore + Remiel + Lucien or Xelzaz, "brought 3 companions") was
  BEFORE the quiet-rule fix was installed (07:39): rule 74 (DLC2RRArrivalScene running) still muted everything, fair included.
- Gaps that stay after that fix:
  1. ARRIVAL TALKS DEAD: WF2/WF3/WF4 need count("fair_visits") and nothing increments it (compile report "undetected: fair_visits");
     WF1 (SIGN) compiles to FALSE. So no talk can ever greet the fair.
  2. FLAG-RULE BUG (general): a flagdef whose set starts with on(STATE,...) gets ev=1, but Fire() skips RunFlagDefs(True) for
     K_STATE and poll mode skips ev=1 -> 14 flags can NEVER be set: solst_ext_first, sr_snap_serana, sr_snap_redcap, ashe_on_boat,
     mq7_done, dg_trapped, was_vampire_lord, cw_falsefront_done, stage:1171e9:lucien.esp:15, we_late, pp_garrick, pp_horse,
     fair_enter, fair_settling. 9 talks + WF43/WF46 read them. fair_settling (quiet #266) is therefore inert (never blocks);
     fair_npc_talking (quiet #267) has no flagdef at all -> inert.
  3. TIMING: 45 of the 51 compiled WF talks are 60-s poll edges (NEAR:stall / SONG / NIGHT), 6 are 300-s timer talks; any talk
     starts a 300-s global cooldown. A 2-minute visit = at most 2 checks.
  4. PREREQUISITES: 29 of 51 WF talks need an earlier talk played; nothing has ever played, so 22 are reachable on a first visit.
     By party: Gore+Remiel+Xelzaz -> WF22 (alchemy stall, RX_OK), WF57 (night, after the Remi-Gore intro), WF24 (mage stall, College
     joined); Gore+Remiel+Lucien -> WF57 only (WF35 at the stage needs Xelzaz+Lucien).
- PROPOSED FIX (not done): controller counts fair_visits on the fair-worldspace rising edge and sets fair_settling for the first
  60 s after entry; run on(STATE) flag rules on the poll with edge memory (fixes all 14); rebuild talks.json (datahash is talk-id
  based, unchanged) + recompile FB_Controller; install with MO2 + game closed. Then a fair test needs 5+ minutes near stalls.

## 25 Oct 08:05 - FAIR GAPS FIX built + staged; INSTALLED 08:12 (MO2 + game closed, hashes verified; session 8da500c5)
Pre-fix copies: `_tools\follower-banter\_backups\2026-10-25 - fair gaps fix` (psc, compile_gates.py, talk_table.json, spec 61, data).
1. FB_Controller.psc (compiled with houseCARL, OK): (a) OnUpdate now runs the flag rules once with the STATE context
   (CtxKind = K_STATE, RunFlagDefs(True)) BEFORE the plain poll pass, so set_on rules written as on(STATE) / WS_ENTER /
   OBJ_DONE finally turn on (sticky unless clear_on) - fixes all 14 never-set flags; (b) SetFlag stamps `fbp_<flag>` =
   PollSerial and adds 1 to `fbc_<flag>` on every 0->1, so count("x") = times flag x turned on and new op 65
   polls_since("x") = 60-s polls since it last turned on. PollSerial is a new never-reset counter (PollCount is zeroed by
   AskAnswered, so it could not be used).
2. compile_gates.py: OPS POLLS_SINCE=65 (argc 1), `polls_since` atom, settable(): count()/polls_since() of any flag name
   count as detected. GATE-DSL.md documents the rules.
3. Fair spec + talk_table.json: fair_enter clear_on `!ws(fair)` (on while inside, off outside -> per-visit timestamp and
   count); fair_settling = `flag("fair_enter") & polls_since("fair_enter") < 1` (true only on the entry poll; quiet rule
   #266 logs "quiet rule #266" for that one poll); FAIR_FIRST = count("fair_enter") == 1, FAIR_VISITS>=n likewise; WF1 and
   WF4 gates follow; SIGN = `!ws(fair) & near(030044:SkyrimFair.esp,1500) & count("fair_enter") == 0` (the fair's
   exterior gate ref, persistent, beside the map marker and welcome sign), WF1 event = `on(STATE) & code(SIGN)`.
Rebuild (compile_gates): datahash UNCHANGED (saves keep candidate lists), parked 480 (same), undetected 1110 -> 1106
(fair_visits gone), WF1 no longer compiled to FALSE. The new gate ref entered the form table at index 19918, so every
later form index moved up by one - harmless (talks.json is reloaded whole on each game load and nothing in the co-save
stores form indices); verified: every other difference between the staged and installed talks.json is exactly that +1.
Expected next fair visit: poll 1 inside -> fair_enter on, count 1, settling; poll 2 -> an arrival talk if its gate passes
(WF3 Gore+Remi needs HLIOGoreBanter stage 1; WF2 Redcap+Kaidan needs R1 played); stall / stage / night talks on later polls.
INSTALL (MO2 + game closed): copy `stage-20261025-fairfix\Scripts\FB_Controller.pex`, `Scripts\Source\FB_Controller.psc`,
`SKSE\Plugins\FollowerBanter\talks.json` and `quiet_rules.txt` over `mods\Authoria - Follower Banter`. In-game check owed.
- INSTALLED 25 Oct 08:12: the 4 staged files copied over `mods\Authoria - Follower Banter` (pex, psc, talks.json, quiet_rules.txt), MD5 equal to the stage. Rollback copies of what was installed before: `_backups\2026-10-25 - fair gaps fix\installed-before`. In-game check owed (fair visit 5+ min; Papyrus log should show "quiet rule #266" once on entry).

## 25 Oct 11:20 - "not now" in the inn: three misfiled rate limits (STAGED, install owed: game + MO2 were running)
- User: Lucien kept giving "certain I heard something" (a NOTNOW line) in an inn with Remi + Gore. Papyrus.0.log 11:01-11:16:
  every ask = "not now, quiet rule #264" = `count("in_talks_this_visit") == 0`.
- CAUSE: specs 55 (TV), 57 (IN) and 58 (SR) each wrote a per-file rate limit as kind "quiet", applies "all". compile_gates
  folds every quiet+all rule into the GLOBAL WorldQuiet list, so it muted all banter. Nothing counts in_talks_this_visit,
  so #264 was true from the moment the AP start room closed (rule #8 before that). last_TV and last_SR are never stamped
  either (hours_since = -1), so #262 and #265 were inert, but they had the same mistake.
- FIX: the three rules are now kind "gate" (per file, so only their own talks): TV `(hours_since("last_TV") < 0 |
  hours_since("last_TV") >= 1)`, IN `count("in_talks_this_visit") == 0`, SR `(hours_since("last_SR") < 0 | ... >= 4)`.
  Edited in spec 55/57/58 and talk_table.json (CRLF kept). The < 0 guard is needed because the timers are never stamped;
  so the per-hour / per-visit limits are inert until a controller stamp exists (only the 300-s global cooldown limits them).
- Recompiled: quiet rules 268 -> 265; talks 8712 + parked 480 + codes 1408 + forms 20736 unchanged; datahash unchanged.
  Only change in talks.json: every talk of 55 (131), 57 (114), 58 (85) gained its clause. "Undetected" 1106 -> 1304 is a
  report label (the controller never reads deps); those 198 talks pass thanks to the guard.
- RULE NUMBERS MOVED: fair_settling is now quiet rule #263 (was #266), fair_npc_talking #264. Look numbers up in the NEW
  quiet_rules.txt.
- Staged: `stage-20261025-innfix\SKSE\Plugins\FollowerBanter\talks.json` (md5 97c2d240...) + `quiet_rules.txt` (3f96ab7f...).
  Backups: `_backups\2026-10-25 - inn quiet fix` (spec 55/57/58, talk_table.json, compile_report-before, installed-before).
  INSTALL (MO2 + game closed): copy the stage folder over `mods\Authoria - Follower Banter`. No .pex change; data reloads on
  every save load.
- Lesson: a per-file limit is a GATE, never a "quiet all" rule. Before compiling, check `quiet_rules.txt` for count(),
  hours_since(), played() - a rate limit in the global list mutes everything.
- INSTALLED 25 Oct 11:36 (game + MO2 checked closed): stage talks.json + quiet_rules.txt copied over `mods\Authoria - Follower Banter\SKSE\Plugins\FollowerBanter`, MD5 equal to the stage; the replaced files matched `_backups\2026-10-25 - inn quiet fix\installed-before`. Only copy in mods/overwrite. In-game check owed: ask in the inn, expect a real answer; log should show no "quiet rule #264" on asks.
