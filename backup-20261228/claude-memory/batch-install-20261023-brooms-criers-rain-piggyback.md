---
name: batch-install-20261023-brooms-criers-rain-piggyback
description: "2026-10-23 evening batch in PICTA: Immersive Magic Brooms (Xtudo tweaks, tomes sold by the 9 mage vendors, brooms + flying books in Mirele), Skyrim Town Criers 1.7.0 (bard outfit, 28 new scenes / 112 OmniVoice-cloned cries), Rain Splashes SKSE; PiggybackRide + Piggyback 1.2.2 installed and enabled (Pandora owed); Reqtificator + in-game checks owed"
metadata:
  node_type: memory
  type: project
  originSessionId: ea953b93-c8ad-4e59-83d1-7511b3e96c8c
  modified: 2026-11-20T15:59:28.132Z
---

Full as-built: `D:\1. MOD STUFF\authoria-repo\notes\installs-and-updates\PLAN-20261023-BROOMS-CRIERS-RAIN-PIGGYBACK.md`.
Tools: `_tools\town-criers-20261023\` (content.py holds every new cry; gen_voice.py / build_fuz.py = the voice pipeline).
Profile backups `*.bak-brooms-criers-20261023`. All new plugins light; PICTA still 249/254.

**Decisions:** Xtudo's "My Tweaks" broom esp is the winner (world tomes removed, tomes now sold by Farengar, Sybille,
Wylandriah, Madena, Wuunferth, Falion, Calcelmo, Urag, Neloth at 200/100 gold, Novice Conjuration, cost 50/25). No LOTD
vendor can sell tomes (fossil / fate-card / excluded lists) - "in LOTD" is the museum brooms from the LOTD patch. The Mirele
patch loads BEFORE Lux - Mirele and the bridge fix on purpose: houseCARL hosts child refs under a LEAN parent CELL, so a
late-loading REFR patch would revert Lux lighting ([[cell-container-patch-clobbers-lighting]]). Criers wear LOTD
`DBMBardOutfit01` (UBE ARMA + HIMBO mesh already existed) and are class Bard; no player prompts, so no Eleonora work.

**Crier scene recipe that works in houseCARL create:** DialogTopic (Category/Subtype Scene, Quest = the city proclamation
quest) + INFOs (A: GetRandomPercent < 50, B: PreviousDialog = A) + Scene (Actors[0] DeathEnd/CombatEnd/DialoguePause,
3 phases, actions: Dialog idx1 phase2 + TCTravelPackage idx3 phase2 + TCTravelPackageInitial idx4 phase0 +
TCTravelPackageHorn idx5 phase1 + Timer 6s idx6 phase1), then apply Add on the QUST
`VirtualMachineAdapter.Scripts[0].Properties[1].Objects` (SceneArray). Scene-level conditions gate Holidays
(`_WetHolidayIsHoliday`) and Rovan (`rms_ActiveStallCount`). Compact to ESL BEFORE naming voice files (type-group
renumber). Voice file name = `<QuestEditorID full>_<TopicEditorID cut to 25 minus quest length>_00<6hex>_<n>.fuz` (see
[[voice-file-quest-edid-not-truncated]]). **10-25:** the 112 cries shipped with 15-char topics and were silent; renamed to `TCWhiterunProclamation_ATC_...` / `TCRiftenProclamation_ATC_R_...`, build_fuz.py fixed; in-game listen owed.

**Horn-but-no-cry fix 2026-10-25:** user: Whiterun crier blows horn, no subtitle, walks off (stood close; Fuz Ro D'oh in, voice files valid). Only structural difference found: the 28 houseCARL-created scenes lacked the CK layout every other SCEN in the order has (no FNAM, no NAM0 in phases/actions, ONE NEXT per phase instead of two, no VNAM). houseCARL apply can't write an empty Phases[].Unused2 (2nd NEXT), so `_scratch fix_scen.py` byte-patched all 28 to match towncriers.esp exactly; backup `.esp.bak-scenfix-20261025` in the mod folder. Not proven to be THE cause (original-mod scenes were already fine); in-game listen owed. Lesson: diff any houseCARL-made SCEN against a CK-made sibling at byte level.

**Recheck 2026-11-11 (still unsolved):** after the scene fix the user reported "crier just standing around" (AZURITE, new game, 10-30). Statically clean: SEQ correct (06-indexed), day sandbox 8-20, idle trigger INFO 6-20 + GetIsID, trigger quest priority 0, no log errors beyond the load line. Untested theory: the blank idle trigger fires again during the horn package (AllowIdleChatter) and restarts the scene before the speech phase. Built guarded + traced scripts (4 QF + 4 TIF, `[AuthoriaTC]` Debug.Trace lines; guard ignores a trigger while a cry plays, 120 s stuck timeout) - compiled OK, STAGED in `_tools\town-criers-20261023\crier-trace-stage-20261111` (Scripts + Source\Scripts), INSTALLED 11-11 into the houseCARL crier patch mod (Scripts + Source\Scripts; patch outranks Skyrim Town Criers so its .pex win; the open MO2 that day was the Fallout instance D:\Fallen World - check process Path, not just name). Next: user plays near a crier, read `[AuthoriaTC]` lines in Papyrus.0.log.

**Trace result 11-11 08:47 (user: "still not crying", Whiterun, new game):** 4 idle triggers 20-31 s apart, each "started cry N ... playing=TRUE" (cries 5, 28, 17, 1 = mod's own AND ours), never "trigger ignored" -> the restart theory is DEAD: each scene starts, and has already ended by the next trigger. Also re-verified: scene 00000D record normal, INFO 000007 no conditions, Tabelle (TCTabelle, winner Requiem for the Indifferent) voice FemaleDarkElf, fuz files present (852). Unknown: whether the Dialog phase runs silently or is skipped. Next idea: per-phase trace (SCEN phase fragments) + ask the user whether the horn plays.

**Log check 11-18:** the 11-13/11-14 logs hold only the start-up lines (`started cry N ... questRunning=False` for all 4 cities + the expected "parent quest was not running" error, and a start-up `ended after ~31 s ... dist=3.4e38 3d=False` line = late first OnUpdate, meaningless). No visit to a crier in those sessions, so no new evidence; do not re-chase these lines. Missives "Failed to Start Quest" lines in Falkreath are mixed with many successful starts and the same quest starts in one session and fails in the next -> not a board fault.

**Trace 11-20 06:53-06:55 (Whiterun, new game, player 508 units away, crier 3D loaded):** 4 cries (32, 32, 6, 13) each started within 1 s of the idle trigger and ran 10.8-14.1 s (horn alone = 6 s), so the speech phase now takes time. Whether the user HEARD it is not yet asked/answered.

**Owed:** Reqtificator (chests + crier NPCs; `Requiem for the Indifferent.esp` wins the chests until then), UBE converter
re-run for the two women, Pandora (PiggybackRide needs it; Piggyback 1.2.2 DLL verified, 11 natives paired); Reqtificator only with Authoria - Dyndolod Output unticked (first attempt stopped on DynDOLOD.esm unsorted masters after MO2 re-sorted the master block); in-game:
Mirele broom/book spots (positions chosen blind from chair/shelf coordinates), a crier per city, listen to the new cries
(`Notes and Files\TOWN CRIER LINES\`).

**First-cry fix 2026-10-24:** the mod's idle-line fragment starts the proclamation quest and sets stage 0 at once, so the
start-up stage's Scene.Start() fails ("parent quest was not running") and the first cry per city per save is lost (Papyrus
log proves it; crier then just sandboxes). Patch now flags the 4 proclamation quests StartGameEnabled + ships
`SEQ\Authoria - Patch - Skyrim Town Criers.seq`. One harmless log line per load is expected. Lesson: never start a scene
from a start-up stage fragment ([[vmad-empty-array-fails-to-initialise]] for the other VMAD trap).

Related: [[batch-install-20261023-tomato-wct-skytimber-towers]], [[omnivoice-eleonora-test-20261018]],
[[compact-plugin-renumbers-by-type-group]], [[nothing-below-flat-maps-and-outputs]].
