# Follower Banter - plugin design (build step 2, 23 Oct)

## Files (new mod folder `mods\Authoria - Follower Banter`)
- `Authoria - Follower Banter.esp` - FULL plugin (149k records > ESL's 4,096). Master: Skyrim.esm only.
  Every follower form is soft (`Game.GetFormFromFile`): a missing follower mod = their talks never run.
- `Authoria - Follower Banter.bsa` - all voice (~1.55 GB, under 2 GB, one archive).
- `Scripts\FB_Controller.pex`, `FB_PlayerAlias.pex`, `FB_SceneFrag.pex`, `FB_AskTopic.pex` (+ .psc sources).
- `SKSE\Plugins\FollowerBanter\talks.json` - the talk table compiled to a small instruction format (JContainers).
- Slot: PICTA 247/254 full -> 248/254 (census 23 Oct with MO2 closed). Light side unchanged.

## Records (dry run, `build\plan\counts.txt`)
| Type | Count | What |
|---|---|---|
| QUST | 75 | FB_Controller, FB_AskParty, 73 content quests (one per trigger file, `FBQ_<file no>`) |
| SCEN | 9,192 | one scene per talk (`FBS_<talk id>`); 36 ungateable talks dropped |
| DIAL + INFO | 65,030 each | one topic + one line per follower line (`FBT_<talk>_<nn>`), subtitle = script text minus stage directions |
| SNDR | 9,943 | one sound per Luna line (`FBL_<talk>_<nn>`), file `sound\fx\FollowerBanter\Luna\*.xwm` |
| + ask-the-party | ~180 | player topic + follower answers (step 4) |
| **Total** | **~149,450** | |

FormIDs are fixed by `gen_plan.py` (deterministic), so step 3 voice files can be made now:
`sound\voice\Authoria - Follower Banter.esp\<VoiceType>\<quest[:10]>_<topic[:15]>_<INFO 00xxxxxx>_1.fuz`.
VoiceTypes (checked): KaiVoice, HD1GoreVoice, AX_ValVoice, HLIORemiVoice, BPUFXelzazVoice, Inigofollowervoice,
JRLucienVoice, FA01RedcapVoice, DLC1SeranaVoice, MM_AsheVoice.

## Scenes
- Content quest: 11 optional reference aliases (10 followers + player), filled by the controller with `ForceRefTo`
  on load. Quests are NOT start-game-enabled (no .seq needed); the controller starts them.
- One phase per line. Follower line = Dialogue action on that follower's alias. Luna line = Timer action
  (length = her clip) whose phase-start fragment calls the controller, which plays her SNDR on the player
  (the PC Head Tracking method) and shows her line as a notification subtitle ("Luna: ..."). No lip movement for
  her (same as PCHT). All scenes share ONE fragment script (`FB_SceneFrag`, functions Fragment_0..N by phase).
- Actor flags: Death End, Combat End, Dialogue End (talks are disposable). In-fight barks: no Combat End.

## Controller (`FB_Controller` + player alias script)
- OnInit / OnPlayerLoadGame: resolve followers (NPC + unique ref per follower, from the step-1 table), quests,
  globals; fill aliases; load talks.json once.
- **Timer**: `RegisterForSingleUpdate(300)` real seconds. **Poll**: every 60 s for state talks (weather, time,
  location, camp...). **Hooks**: location change, combat end (+8 s), combat start, quest stages, item added,
  book read, craft, shout, dragon soul, sleep, level up, jail, fast travel, mount, transform, kill (SKSE/PO3 events).
- **Pick**: `WorldQuiet()` (74 rules) -> `Free(x)` per follower -> candidates = not played, all speakers Free and
  within 1000 units, right trigger type -> gate check -> random pick -> start scene -> mark played.
- **Gate evaluator**: each gate is compiled to a short instruction list in talks.json. Gate codes (1,757) are
  evaluated at most once per tick and cached. Talks are pre-bucketed by speaker set and trigger, so a tick only
  checks talks that could possibly play.
- **Cooldown** 300 s after any talk ends, even for event talks. **Played bits** and flags/counters in PapyrusUtil
  StorageUtil (saved in the co-save). **Chain safety**: an `after:X` talk unblocks when X has been impossible for
  10 in-game days (TRIGGERS.md section 8).
- **Moment hooks**: 22 standard hooks + ~48 generic "something just became true" checks (talked to an NPC, near
  someone, quest/objective done, stat reached...) cover all but **161 talks**, which need 125 one-off hooks
  (big spell cast, brawl end, boat arrival, 5 drinks in an hour...). Those 161 are PARKED (never play) in the
  first build and listed; they can be switched on later one hook at a time.

## Other integration (AGENTS.md "additions" rules)
- Eleonora: Luna's 9,943 banter lines ARE Eleonora (OmniVoice). The ask-the-party player prompt gets an Eleonora
  DBReV line like Carry Me did.
- HIMBO/UBE, Requiem, Seasons: not applicable - the plugin adds no armour, NPCs, items, spells or world edits.
  (Season talks read the calendar and weather only.)

## Checks before handing over
houseCARL `housecarl_check` dialogue (all 75 quests) + scripts + errors on the off-order plugin; Papyrus compile
clean; record census = plan; every INFO has its .fuz in the BSA listing.
