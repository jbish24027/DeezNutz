# Follower Banter - built and enabled 23 Oct 2026 (PICTA only)

**Mod:** `mods\Authoria - Follower Banter` (enabled in `DEEZ CS NUTZ - PICTA` only; mod list right above
`houseCARL - Authoria - Carry Me`, plugin right after `Authoria - Carry Me.esp`, group "Quests and Newlands - Followers").
Profile backups: `*.bak-pre-banter-20261023`. Full slots 247 -> 248/254.

**Contents**
- `Authoria - Follower Banter.esp` - FULL plugin, master Skyrim.esm only, 159,388 records: 75 QUST (controller,
  ask-party, 73 content quests = one per trigger file), 9,192 SCEN, 65,031 DIAL, 65,190 INFO, 9,943 SNDR + 9,943 SOUN
  (Luna's lines), 3 GLOB, 1 DLBR. Written by `_tools\follower-banter\build\write_esp.py` (layouts copied from vanilla
  / HLIORemi / Carry Me / PCHT records).
- `Authoria - Follower Banter.bsa` (1.65 GB, follower .fuz with lips) + `... - Textures.bsa` (219 MB, Luna .xwm).
- Scripts: FB_Controller (gate interpreter, quiet/free, pick, Luna lines, ask-party), FB_PlayerAlias (hooks),
  FB_SceneFrag (shared phase fragments), FB_AskFrag. Sources in `Scripts\Source`.
- `SKSE\Plugins\FollowerBanter\talks.json` - compiled gates (JContainers).
- Eleonora DBReV pack: 160 `dbrev_line_*.fuz` for the ask-party prompt + dialogue_ref.txt lines.

**Pipeline (rerun in this order):** `build_table.py` -> helpers' `spec\*.json` + `zz_FIXUPS.json` -> `merge_specs.py`
(talk_table.json) -> `gen_plan.py` (FormIDs; new records are only ever APPENDED so voice file names stay valid) ->
`encode_all.py` (resumable; re-encodes any re-voiced wav) -> `write_esp.py 0876BD` -> `compile_gates.py` ->
BSArch pack (D:\BANTER BUILD\data and data_fx) -> copy into the mod folder (MO2 closed).

**Numbers:** 8,712 talks live; 480 parked (one-off moment hooks not written: sight, near, item:<kind>, rented room,
bard song...); ~1,110 live but silent until a state detector exists (Beeing Female father, market stall, etc.);
36 ungateable talks dropped (user OK).

**Checks 23 Oct:** houseCARL errors 0, dialogue 0 findings (927 topics), scripts: 3 runtime-set properties only.
Not yet tested in game.

## Self-check 24 Oct (before any in-game test)
Nine fixes, all re-checked clean (houseCARL errors 0, dialogue 0 across 927 topics, scripts compile): the chain
reference index bug (3,774 wrong `after` links), the missing SEQ for the Start-Game-Enabled controller, the ask option
blocked by its own dialogue menu, cooldown carried across loads, memo-tick collision, JContainers retention leak,
per-load scene-map rebuild, candidate lists + item-pickup throttle for performance, 10-day chain unblock, Goodbye on
START answers, head-track targets, alias No-Fill-Type flag. Details: `_tools\follower-banter\SESSION-STATE.md`.
Trade-off kept: talks.json is retained by JContainers, so every save carries it (a few MB).


## Code pass 24 Oct evening (main session)
Four fixes, recompiled + re-installed, backup `_backups\2026-10-24 - banter code pass`: the misspelled tracked stat
("Daedric Artifacts Found" -> "Daedric Quests Completed", fixed at the source and rebuilt), `count("stat:...")` never
readable (14 talks could not fire; now answered by Game.QueryStat), candidate lists rebuilt on every fight/scene/walk-off
(FollowMask = party membership only now), restrained(A) documented as unimplementable. Full list and the freeze timeline:
`_tools\follower-banter\SESSION-STATE.md`, section "24 Oct evening".

**25 Oct 11:20 - "not now" in inns (staged, install owed):** every ask said "not now" because three per-file rate limits
(travel, inns, survival) were written as "quiet" rules for all talks, and the compiler made them global mutes. The inn one
was always true, so it muted everything. All three are now gates on their own talks only. Recompiled; only those 330 talks'
gates changed. Staged in `_tools\follower-banter\stage-20261025-innfix`; install with the game and MO2 closed. The fair's
entry rule is now quiet rule #263. Details: SESSION-STATE.md, section "25 Oct 11:20".
INSTALLED 25 Oct 11:36 with the game and MO2 closed; hashes verified. In-game check owed.
