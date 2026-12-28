---
name: door-activation-dead-whiterun-interiors
description: "Load door does nothing while followers stay talkable - twice (09-13 Jorrvaskr Living Quarters, 09-15/16 Temple of Kynareth), both right after entering a Whiterun interior with followers and a dialogue; survives reload. File side exhausted 09-16: NOT the SAO arrow patch (pulled, recurred), NOT a saved global, NOT Everdamned's activation filter, NOT a blocked door ref, no Papyrus backlog, Padborn camera idle. Door activation is perk-owned: II AR_AnimPerk entry 0 -> AnimimationsReborn_Fragments (FPI's copy wins the VFS) -> in 1st person defers to FPI's FP_AnimPerk, in 3rd person AR_QuestScript.fOpen (Integration Patch copy wins) which always ends in Activate. Awaiting the user's in-game A/B"
metadata:
  type: project
  modified: 2026-09-16
---

**Symptom (user, twice):** "selecting the door does nothing, I can talk to followers". 2026-09-13 ~06:20 in
Jorrvaskr Living Quarters (Save58/59/60, Luna L6); 2026-09-15 15:28 -> 09-16 05:00 in the Temple of
Kynareth (Save79, Luna L7; reload at 05:00 did not clear it). Both times: entered the interior with
followers, a dialogue with a follower right after, then the exit door. Doors had worked minutes earlier
(Bee and Barb exit, temple entry). Logs of the failing sessions are copied to
`_backups\2026-09-16 - door-issue logs\`.

**Ruled out from files (09-16):**
- The SAO no-quiver arrow patch (pulled 09-13 for this exact test; issue recurred with it still pulled).
- Saved globals: II (AR_doors=1, AR_SkyrimSouls=1, AR_ThirdPerson=0), FPI (FP_AnimTrigger=0,
  FP_FollowerDoingFavor=0), DAK (DynamicActivationKey=0, DAKLock=0), SimplyKnock - identical in working and
  stuck saves (`save_globals.py` diff of S58/S59/S62/S78/S79).
- Everdamned "Devour" perk (missing PRKF__061557DF fragment is a real but unrelated defect): its
  FilterActivation entries need the Fleder beast race + a target carrying ED_Mechanics_Keyword_CanDevour.
- Door ref state: the temple door 000166C7 gained only an EMPTY game-only extra list in Save79 - the same
  signature dozens of used furniture/door refs carry; the Jorrvaskr saves show no ref changes at all.
- Papyrus: no stack dumps, no II/FPI errors, dialogue menu opened AND closed both times (KInteract trace).
- Padborn camera block: log shows zero block/redirect events in the 09-16 session (it logs the first 20).
- "Actor is chewing" in the log is NPC_ChewScript (Vanilla Eating Animation Fixes) on an NPC, not the player.

**How a door activation actually runs on this list (verified from the winning files):**
- II's AR_AnimPerk (winner: Authoria - Reqtificated - Biggie Traits.esp) entry 0 = ReplaceDefault + RunImmediately
  on any target not in AR_Interact_MissiveBoard while the DAK global is 0 -> Fragment_0 of
  AnimimationsReborn_Fragments. The VFS winner of that script is **First Person Interactions'** copy
  (modlist line 800 beats II Animated Actions 826).
- Fragment_0: `If CheckForFPInteractions(2) Return` - in FIRST person (graph var i1stPerson==1) with an
  unlocked door and FP_EnableOpenDoors=1 it returns WITHOUT activating and relies on FPI's own perk.
  FPI's FP_AnimPerk (winner: Homeowner FPI Patch.esp, 16 entries vs 19) door entry needs: not sitting, not
  mounted, not beast race, i1stPerson==1, FP_FollowerDoingFavor==0; target unlocked Door, not ladder, not in
  FP_DoorIgnoreList (5 player-home doors). Its OpenDoors() silently returns if a MessageBoxMenu is open
  (Skyrim Souls keeps that menu unpaused) or a first-person door animation is already flagged.
- In THIRD person: AR_QuestScript.fOpen - the winning copy is the **Integration Patch's** (modlist 822);
  every branch, including the busy/bisDoingFavor-blocked Else, ends in akTargetRef.Activate(). Only a
  locked Simply-Knock door returns early.
- Followers are talkable regardless: ffriend's final Else branch always activates the NPC.

**Open leads needing the game (user runs, I read logs after):** does the II reach animation play on the
dead door; first person (zoom-in) vs third; other doors/containers in the same cell; II MCM "Open Doors/
Containers" off; BTPS off. Related: [[arrow-suite-requiem-integration]], [[padborn-dll-source-and-build]],
[[papyrus-crosshair-event-backlog]], [[save-file-forensics-for-visual-bugs]], [[never-launch-mo2-or-game]].

**09-16 addendum (user: the II reach animation did NOT play on the dead door).** The AO_OpenDoor event IS in
the Pandora output (mt_behavior, 09-09), so II's animated door branch never ran. II's door entry only
applies when: DAK global==0, AR_doors==1, not swimming, IsIdlePlaying==0, IsWeaponMagicOut==0, not mounted,
GetSitting==0, not beast race; target = Door/Container. If any player-state test fails II steps aside and
vanilla activation runs - and the engine refuses load doors while the player is in a sit/furniture state
(invisible, SAVED with the game, NPC talk still works) = top candidate. Second: Dynamic Activation Key
(DLL NG edition): its keys are LB (controller key 274) AND RB (modifier 275, also Simple Power Attack and
Wheeler next-wheel; LB also opens the Wheeler). While its global reads 1, DAK_KnockPerk (target condition
= only GetSleeping==0, fragment = the Books script) ReplaceDefaults EVERY non-actor activation -> doors do
nothing; a release swallowed by a wheel/menu leaves it stuck until the next clean press. Does not explain
"followers still talk" (DAK_FollowerPerk would open their inventory). Third: BTPS ActivateHook. Setup was
unchanged between Save79 and the 09-16 launch (no plugin missing, no mod edits).
