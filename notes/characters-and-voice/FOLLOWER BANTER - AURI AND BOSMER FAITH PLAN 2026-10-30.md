# Follower Banter: Auri and Luna's faith (PLAN v3, 19 Dec 2026)

**Status:** script finished (501 talks + 22 menu lines, files 64 to 64g). Steps 1 and 2 done: built without voice, in a staging folder. Not voiced, not installed, not tried in game.
**Profile:** LUMINA (user, 20 Dec).
**Next:** step 3 is set up in LUMINA (20 Dec). Run 1 needs the user's OK; it takes over the PC. Decision B (script marks) is still open and is needed before step 4.
Full older version with research and story notes: same file name + `.bak-v2-20261219`.

## What we are making
Auri joins the banter cast as the 11th follower. She reacts to Luna's Devotion path, Luna being a Bosmer or a Breton.
- Auri prefers Living Story, is warm about every path, and is never cured of her damnation.
- Luna tells her through "About my faith...". If never asked, Auri raises it herself after 2 game days.
- All 501 talks stay. Nothing is cut.

## What changed in this version
1. **Build and test silently first, voice last.** The log names each talk as it starts, so the wiring can be proven with subtitles before about 2,615 lines are voiced.
2. **The "piety level" check was wrong.** The number we planned to read only follows a chosen patron god. With broad worship (no patron) it stays at 0, and Devotion's own level stops at Faithful. 74 rows name a level, and the 7 path payoff talks use it too. See decision A.
3. **Auri cannot simply be "follower number 10".** 10 already means Luna and 11 means "target" in the build tools. The controller also has ten-follower limits in about a dozen places.
4. **Rebuilding from today's source files would undo fixes.** See step 1.
5. **The UBE patch for Auri's own lines is bigger than 3 lines.** 13 lines check the player's race, vanilla races only. 9 of them are for races UBE has (2 Wood Elf, 2 Breton, 5 others); the other 4 are Khajiit and Argonian, which UBE does not cover. The third line in the old plan is about a Wood Elf enemy, so it needs no change.

## Decisions for the user
- **A. Payoff without a patron god. DECIDED 19 Dec (user: "Yes, 7 days").** If Luna has no patron, the big payoff talk plays after 7 game days at Faithful. With a patron it plays at Devoted, as written.
- **B. Script marks.** Read the 7 files and mark changes, or say "use as written". Needed before step 4 (voice), not before steps 1 to 3.

## Steps

### 1. Make the source files match what is installed - DONE 19 Dec
**Result:** a full rebuild now gives the same mod as the installed one. Same 8,712 talks and the same rules. All 79 controller functions match. The only data difference is an ID stamp, changed by hand on 8 Dec. The form list is also numbered differently, which is harmless.
The installed mod was not touched. Backup: `_tools\follower-banter\_backups\2026-12-19 - before source sync`.

What was done:
- Copy the two Gore busy-rule fixes (066720 and 7FADBA) into `build\spec\TRIGGERS.json`. They are only in `talk_table.json` today, and a full rebuild regenerates that from the specs.
- Bring the installed `FB_Controller.psc` (10 Dec, stuck-talk watchdog) back into `build\scripts`.
- Rebuild with no new talks and compare with the installed `talks.json`.
- **Done when:** the rebuild matches the installed file, or every difference is explained.

### 2. Build Auri in, with no voice - DONE 20 Dec
**Result:** all 501 talks and her 22 menu lines are built. Staging: `_tools\follower-banter\stage-20261220-auri\`. Work copy of the tools: `_tools\follower-banter\build-auri\` (the old `build\` is unchanged).
- Old mod unchanged: 0 differences in 8,712 old talks, 49 old flags, 265 quiet rules and every busy rule. All 159,379 old records are byte-identical except three on purpose: file header, the "What does everyone think?" topic, and its quest (Auri's slot).
- New record numbers 027692 to 028CEA. Audit: 383 never-set states, the same as before Auri.
- Auri is number 12. New checks: `heard`, `sint`, `nearobj`. New list `priority`: talks that go ahead of ordinary ones.
- Rules played through in a simulator (`sim_auri.py`): all 7 telling talks, all switches between roads, payoffs, level drops and rises. Every switch got its own talk. This found and fixed two doubled-up moments.
- A talk about changing road has no time limit, so a switch made while Auri is away is still noticed later.
- Places not found as exact checks: "forest" = outdoors in Falkreath hold or the Rift; "after looting a dungeon" = outdoors within 6 game hours of a cave or crypt; Roovi has no check, so AU347 plays at camp.
- Race patch: `Authoria - Auri UBE Races.esp` (9 lines, override only, ESL flag).
- **Not proven:** nothing has run in the game. Silent lines need Fuz Ro D'oh, which is on in LUMINA.
- **Rebuild order:** gen_auri_spec -> merge_specs -> gen_plan_add -> compile_gates -> cmp_old -> audit_data -> write_esp 0876BD -> cmp_esp -> make_ube_patch -> sim_auri.

What was planned:
- Add her to the cast (ref 3139C8:018Auri.esp, confirmed). Give her a number that does not clash with Luna, and raise every ten-follower limit.
- Add the `sint("key")` check, the `AU_FAITH` option, the INTRO_* rule, and one `level` check that covers patron and broad worship.
- List her 10 "first meeting" talks (AU262, 283, 298, 313, 329, 344, 358, 372, 386, 400) as meets, so they play first.
- Trap: the controller only rebuilds its saved lists when `datahash` changes, and the build makes that stamp from talk IDs only. Make it cover the whole data file, so an edit to rules alone is noticed too.
- `build\talks.jsonl` and `plan.json` predate Auri. `build_table.py` and `gen_plan.py` must be taught her name before they run.
- Append only: existing record numbers must not move, because voice file names contain them.
- Check each busy rule for Auri's quests: a quest that is always running would silence her for good. This hit Serana and Gore.
- Per-file rate limits are gates, never "quiet all" rules.
- Make the UBE patch for 9 of her player-race lines (override only).
- **Done when:** `audit_data.py` shows no new never-set states, and old talks and record numbers are unchanged.

### 3. Prove it in game, still with no voice - SET UP 20 Dec, runs not started
User on 20 Dec: "dont run test just plan". Nothing was launched, installed or switched on. Needs a clear go-ahead, and an OK before every run.

**What the look-up changed**
- **LUMINA works.** The user started it and got into the game (20 Dec), so run 0 is skipped. Its saves folder was still empty when checked.
- **The test runner is tied to AZURITE.** `runroute.ps1` has that profile name written in. It needs a profile setting.
- **The Breton roads cannot be set from the console.** They sit in script storage. Devotion has its own test functions for both races (`DebugSetBosmerPathState`, `DebugSetBretonTradition`), so a small test-only helper will call those.
- **Auri can be recruited for real.** She waits in her house (cell 018AuriHouse, ref 3139C8). The route is her own talk, ending in "Why not, I could use a traveling companion." That also teaches Luna the summon spell, which is safer than console `moveto` (linked to SkyTimber crashes on followers).
- **"About my faith..." does not wait for the 5 minute pause between talks.** The 7 telling talks can be tested quickly from one save. The other talks need about 6 minutes each.

**3a. Prepare, game closed (no launch)**
1. Back up the LUMINA profile files. Check MO2 and the game are closed before each write.
2. New mod folder `Authoria - Follower Banter - Auri TEST`, on only in LUMINA, above the installed `Authoria - Follower Banter`. It holds the staged esp, talks.json and 2 scripts. Same plugin name, so no new slot, and the old voices still play from the installed mod. The installed folder is not edited.
3. Race patch `Authoria - Auri UBE Races.esp`: slot right after Auri's own plugin group (after `Snazzy_Auri_Items.esp`), in plugins.txt, loadorder.txt and plugingroups.txt together. Never at the bottom.
4. Helper: a small light plugin `Authoria - Auri TEST helper.esp` plus one script, right after the race patch. A console number tells it what to do: set a Bosmer or Breton road, the level, or service counts, and write the result to the log. **Test only, removed afterwards.**
5. Add a profile setting to the test runner and look up fresh IDs for LUMINA.
6. Check with houseCARL: 0 missing masters, staged copy wins, full-plugin count unchanged.

**3a DONE 20 Dec (user: "Set up step 3").** Nothing launched.
- Backup of the 5 LUMINA list files: `_tools\follower-banter\_backups\2026-12-20 - LUMINA before Auri step 3 test`.
- Mod `Authoria - Follower Banter - Auri TEST` (LUMINA modlist line 1019, right above `Authoria - Follower Banter`): staged esp, talks.json, FB_Controller.pex, FB_FaithFrag.pex, race patch, helper plugin + `FBT_AuriTestHelper.pex`, README-TEST.txt.
- Plugins after `Snazzy_Auri_Items.esp` in plugins.txt and loadorder.txt: `Authoria - Auri UBE Races.esp`, then `Authoria - Auri TEST helper.esp`. Both light (ESL), so the full-plugin count is unchanged. plugingroups.txt has both under "Quests and Newlands - Followers".
- Helper commands (console): `set FBT_Arg to N`, then `set FBT_Cmd to C`. 1 Bosmer road, 2 Breton tradition, 3 origin race, 4 piety of the active patron god (0 to 200), 5 Bosmer service count, 6 Green Way, 7 Knightly vow, 8 Hidden Art, 9 patron state, 10 report. Each logs a `[AuriTest]` line. Source: `_tools\follower-banter\auri-test-helper`.
- Runner: `go.ps1 -Route <x> -Profile LUMINA` (backups `*.bak-20261220-profile`). refs.json has `@Auri` 8A3139C8, `@AuriBase`, `@AuriMeetingQuest`, `@AuriControllerQuest`, `@AuriRecruitedGlobal`, `@DevotionManager`, `@FbtHelperQuest`. The older follower IDs are the same as in AZURITE.
- houseCARL: 0 missing masters and 0 broken links in the 3 plugins. The staged esp wins (FBQ_64 present). The only empty script property is `LastTarget` on FB_Controller, which was already empty before Auri.
- **Found:** `Authoria - Patch - Carry Me and Banter - Recruited Only.esp` overrides the "What does everyone think?" topic and adds "is a teammate" to the 160 older answers. Auri's 16 new answers come through (they check speaker = Auri and her state) but lack that teammate check. Harmless once she is recruited. **For step 5:** add the same check to her 16 lines in that patch.
- Device facts: the user has their own LUMINA saves now (`Requiem 6.0.2 - Prisoner.ess` and 2 more). The runner locks them read-only and restores any autosave clash. Test characters must not be named Prisoner.
- Not yet written: the route files for runs 1 to 5. Run 1 (Wood Elf start + recruiting Auri) is built step by step with the game left running, so it is written during that run.

**3b. The runs**
| Run | What happens | Proves | About |
|---|---|---|---|
| 0. First start | SKIPPED: the user confirmed LUMINA works (20 Dec) | - | - |
| 1. Setup | New **UBE Wood Elf** through the normal start-up boxes. Pick the Devotion road there, as the user does. Visit Auri and recruit her by talking. Save 3 times | Devotion sees a UBE Wood Elf (never tested). Auri counts as following | 45 to 60 min |
| 2. Telling Auri | From the save after AU1: set each Bosmer road, ask "About my faith...", reload, next | AU26, AU66, AU93, AU120. The option shows before and is gone after | 40 min |
| 3. Life on the road | Level rises, a road change, going back, a change while Auri waits elsewhere, a payoff, then 2 days skipped without telling her | AU232, AU234, AU209, AU216, AU60, AU26 by itself | 75 min |
| 4. Breton | Same save, race number set to Breton by the helper. Three roads, one payoff | AU15, AU147, AU173, AU190, AU170 | 50 min |
| 5. With the others | Lucien recruited by talking, all three together, "What does everyone think?" on both | AU358, an old talk without Auri, both answers | 50 min |

About 4.5 hours of PC time, split over as many sittings as wanted. Retries would add to that. Run 1 is done step by step with screenshots, because the boxes for a Wood Elf are in a different order from the Nord ones the runner knows.

**Pass list**
- [ ] LUMINA starts and loads with no crash, and no FollowerBanter script errors in the log.
- [ ] Devotion reads the UBE Wood Elf as number 4.
- [ ] Auri is recruited by talking, and the log never calls her "not free" while she stands near Luna doing nothing.
- [ ] All 7 telling talks play when asked, and one plays by itself after 2 game days.
- [ ] Level rise, road change, coming back, and change while away each give their own talk.
- [ ] One payoff with a patron, and one after 7 days at Faithful without a patron.
- [ ] No talk plays twice, and no two moments double up.
- [ ] Subtitles stay up long enough to read without voice.
- [ ] A mixed talk (Auri and Lucien) and an old talk without her both play.
- [ ] Checks stay near the old speed (12 to 22 seconds each).

**Stop rules:** a crash or freeze with banter in the log stops the runs. Anything else is noted and the run is repeated once. A fix goes into `build-auri`, is rebuilt and checked again, and only the affected run is repeated.

**3c. Afterwards**
- Remove the helper and its slot. Switch off the test mod and race patch, unless the user wants to keep the silent version on until step 5. Restore the profile files and compare them with the backup.
- Test saves have their own names and are for tests only. Ask before deleting them. The user's own game must be a fresh one.

**What this cannot prove:** voice, timing with real speech, feel, the rest of the 501 talks one by one, and a real UBE Breton start (race detection for that was proven on 11 Dec). No old-save test: LUMINA has no saves, and AZURITE keeps the old version.

**Done when:** every box above is ticked from the log or a screenshot.

### 4. Voice
- Gentle mode: small batches, low priority, rests, and an OK before every run.
- **Test first:** 3 reference clips and 5 lines, 15 takes. Include her real "Y'ffre" clips for comparison, and a slower take with real pauses, because Remi came out flat and too fast.
- The user picks. Settings go in `chosen_refs.json`.
- **Full run:** about 2,615 lines (Auri 1,120, Luna 515, others 980), about 1.5 to 2 hours with rests. Resumable.
- **Done when:** `audit_voice.py` shows 0 missing.

### 5. Install and finish
- The mods folder is shared by all profiles. To keep AZURITE as it is, install as a separate mod that is on only in LUMINA (ask the user). The race patch needs a plugin slot after `018Auri.esp` and `UBE_AllRace.esp`.
- Check MO2 and the game are closed, back up, install, run one more unattended check.
- The user listens in normal play. Only they can judge voice and feel.

## What to expect in play
The mod starts at most one talk about every 5 to 6 minutes. First meetings go first, so a full party takes about an hour to get through Auri's ten. One playthrough hears only a part of the 501, since Luna walks one path at a time.

## Checked facts
| Thing | Value |
|---|---|
| Luna's race | 02C5C6:Devotion.esp: 2 Breton, 4 Bosmer. **Proven in game 11 Dec** on a UBE Breton. The UBE Bosmer entry is not yet tested |
| Bosmer path | 0499D1: 0 Old Contract, 1 Living Story, 2 Exchange, 3 Bandit Road |
| Breton path | `PDV.Breton.Tradition`: 0 Knight's Road, 1 Hidden Art, 2 Green Way |
| Path chosen | `PDV.Bosmer.SetupComplete`, `PDV.Breton.SetupComplete` |
| Level with a patron | 00945B: 0 Distant to 3 Devoted |
| Level, broad worship (`PDV.PatronState`) | Service count: 3 = Observant, 6 = Faithful. Breton counts: `PDV.Breton.KnightlyVowCount`, `HiddenArtCount`, `GreenWayCount`. Bosmer: `GetBosmerFavorSignalCount()`, keys to be read in step 2 |
| Auri / Thistlefoot | Auri ref 3139C8, base 000D63. Thistlefoot base 0D1701 |
| Places | Falkreath 01676F, Reach 016769, Hjaalmarch 01676E, temple keyword 01CD56, draugr crypt keyword 0130E2, LOTD gallery 1432E2 |
| Spriggan race | 013204 |

**Looked up in step 2:** all found (see step 2 for the three near matches).

## Not applicable
Requiem, HIMBO, UBE outfit conversion and Seasons: dialogue only, no gear, NPCs or world changes. Eleonora: covered by Luna's lines in step 4.
