# Claude handoff — 21 October 2026

This is the current state. Historical notes contain superseded instructions; do not repeat completed audits or treat old “not installed” statements as current.

## Immediate next step: test the installed Gore correction

User started a NEW save, left the start room, and went straight to the fair without recruiting anyone. Three Gores appeared (two looked older), one spoke about Coldharbour; all three subsequently followed the player to Solitude after leaving the fair.

Screenshot confirmed HD1GoreCH1: base 0316AE:Gore - Vigilant.esp, reference 0316B1:Gore - Vigilant.esp (runtime 260316AE/260316B1). The other two correspond to CH2/CH3 by evidence and count, but were not individually console-confirmed.

Cause identified in records and script:
- SkyrimFairCompanions (070000:SkyrimFair.esp) accepts player teammates OR CurrentFollowerFaction members, alive and not waiting.
- HD1GoreVigilant (00704E:Gore - Vigilant.esp) starts with the game. Its CH1/CH2/CH3 aliases add CurrentFollowerFaction, despite base NPC rank -1. A rank-only fix would miss this runtime addition.
- BringCompanions moves selected actors on BOTH fair entrance and exit. Log recorded bringing three companions.

INSTALLED: Authoria - Fair Companion Guard, enabled in profile DEEZ CS NUTZ - PICTA immediately above The Wanderer's Fair in reverse-priority modlist.txt. Only Scripts/SkyrimFairAudioScript.pex is overridden. Source mod intact; no plugin order changes.
- AuthoriaFairTravelAllowed requires IsPlayerTeammate for references 0316B1/B2/B3:Gore - Vigilant.esp. Gore's recruitment controller explicitly sets teammate state. Other actors retain existing behavior.
- Compilation passed; original source comparison confirmed only guard/helper additions. houseCARL confirmed override wins. Enabled entry and installed hash rechecked 21 October.
- SHA256: 1A305E6DDE42572B472540E7D0F928FD4960719002476ADA60E580801B8B375D
- Source and README: C:\1. AUTHORIA\_staging\fair-companion-fix\
- Backup: C:\1. AUTHORIA\_backups\20261020-174810 - Fair companion guard\ (profile and original PEX).
- Limitation: excluded Gores may still occupy the six companion-finder slots. This is a targeted travel fix, not a redesigned finder.

User was given this recovery command FOR THEIR FRESH TEST SAVE:
    cqf SkyrimFairAudioQuest AuthoriaRestoreGores
It manually returns the three original references to editor locations, skipping missing, dead, or recruited actors. It does NOT run automatically and does not change stages, factions, inventory, or enabled state. Save separately first; pre-fair save is preferable when available. Do not generalize this recovery to progressed Vigilant saves.

NOT YET VERIFIED IN GAME: recovery command and prevention on entry/exit. User has not reported running the command or testing the installed correction. Next ask for outcome, not more discovery. No Synthesis or Reqtificator needed.

## Fair shops and music remain unresolved

User tried several stalls; both Browse and spoken sale options failed. They do not remember stall names. Belethor barter works. Do not keep requesting stall names or repeat the completed static audit.

TEMP logger remains enabled: Authoria - Fair Barter Trace - TEMP, overriding SkyrimFairStallCounter.pex. It changes logging only. Backup: _backups/20261020-142742 - Fair barter trace/modlist.txt. Remove/disable after diagnosis with closed-process check; do not restore an old whole modlist over newer changes.

20 October 17:30:33 trace: counter 7B000D4C resolved keeper 7B0013CF, alive and loaded; ShowBarterMenu called and returned; BarterMenu open after 0.5 seconds = TRUE. User has NOT confirmed visible stock or successful trading. Ask whether menu was usable, blank, or flashed closed. This trace is not proof of a repaired shop. Saved excerpt: _staging/fair-trace-result-20261020.txt.

Completed checks: 59 counter/keeper links valid; 59 NPC vendor factions/template flags checked; 33 vendor factions and persistent stocked chests valid. Earlier generic-voice list fix still wins (female 201 / male 214). Script backlog observed, not proven cause. Details: FAIR-STAMINA-DIAGNOSIS.md and _staging/fair-*.jsonl.

Music preference: instrumental, no sung words; user dislikes the song, not reported audio corruption. No replacement installed. Optional existing console switch: set SkyrimFairAudioMusicEnabled to 0 (restore 1). No evidence user used it. SongLengths2 and stage choreography depend on timing; do not blindly replace with a differently sized audio file. Fiddle is only a candidate, not verified instrumental.

## Other work — preserve status

- Stamina wheel removal confirmed working. Stamina regeneration issue explicitly DEFERRED by user. Do not investigate or request tests unless reopened.
- Arghus robe SMP confirmed working. No repair needed.
- Northern Folk audit DONE: 126 NPCs, 49 assigned outfits, 74 ARMO, 103 ARMA, 234 required mesh paths present. Ysolda only explicit race/model compatibility failure; static passes do not prove runtime clothing. Read DISTRIBUTION-AUDIT.md before any queries.
- Ysolda UBE race lacks compatible CNF addon; competing Helga distribution also exists. Proposed existing Helga UBE fix not installed.
- Fralia/CNF: 3BA conversion with OBody morphs and loose Helga-like cloth movement requested. ALL 3BA output winners must use SMP variants. Applicable HIMBO/UBE integrations required.
- Eldawyn female monk robe lacks SMP rig/link; repair pending. Do not conflate with working male Arghus robe.
- Preserve Kreiste Publican/merchant and unique NPC outfits; enrich accessories/capes instead of replacing everything with CNF. Cultural Bards requested with actual cloth SMP.
- Bell Wild West requested for Hulda and Valga Vinicia. Local FSMP 3.5.0 versus Bell 3BA v1.1 author's <=2.5.1 requirement needs a targeted trial/repair, not global downgrade. UBE conversion exists. Not installed by this work.
- Replace disliked pointed-collar male CNF jackets in Rift/Falkreath/Reach only after exact visual identification.
- Muiri/Olfina faces good: preserve. Olfrid hair/beard mismatch, distant gray SKIN, Lydia pre-thanedom voice remain pending.
- Starting-room lanterns: _tools/start-room-lighting-investigation.md. Sev Cut CELL 000002, not APStartCell. Red/blue illumination issue unresolved; no fix installed.
- Nexus 195244 is UBE YI GMS face overhaul, not Kreiste clothing. Regular main recommended provisionally; no blanket replacement or install performed. Detailed historical evidence retained.

Master scope: MASTER-PLAN.md; outfit conversion: PLAN.md; other issues: OTHER-ISSUES-PLAN.md. These plans may contain older status wording: this handoff takes precedence. Historical state retained alongside this file for deeper evidence.

## Rules and working preferences

Read root AGENTS.md. Actual profile used by this work is DEEZ CS NUTZ - PICTA; generic workspace text naming DEEEZ NUTTZZZ is stale for these changes. Instance C:\1. AUTHORIA.

Never run Synthesis, Reqtificator, or LOOT. Verify Skyrim and MO2 closed immediately before writes to mods/, profiles/, or ModOrganizer.ini. Fixed plugin order; edit plugins/loadorder in lockstep only if needed; Authoria Outputs stays terminal. Preserve original Dint masters and generated-output separation.

Estimate substantial new work and WAIT for approval; approved scope need not be re-approved. No numeric daily cap set. Short updates, normal model for routine work, scripts for computation, no repeated broad audits. No agent delegation unless expressly authorized. Current repair is script-only: no added content requiring voice/body/Requiem/Seasons integration.

This handoff update changed documentation only. Do not claim any runtime test passed without the user's report or logs.
## Update 21 Oct (Claude, afternoon)
- User ran PGPatcher, then Reqtificator, then Synthesis on 21 Oct. PGPatcher displaced RftI/PG_1/PG_2/DynDOLOD/Occlusion to the bottom and dropped 6 plugingroups lines; both restored (backups 20261021-112926 and the plugingroups restore). After every generator run: check loadorder tail AND plugingroups.
- Muiri and Ysolda faces CONFIRMED GOOD by the user. Do not re-ask.
- New user requests pending: pick faces from UBE YI GMS (57 NPCs; 22 already have chosen faces, 35 come from the NPC merge); Lisette (Markarth bard, Breton) new Cultural Bards outfit; review friend's GitHub (needs user sign-in to fetch).
- 21 Oct (user away): removed the 10 protected NPCs (Ysolda, Kerah, Orgnar, Thoring, Dagur, Camilla, Muiri, Nenya, Aslfur, Jorleif) from mods/CNF - Immersive Distribution/.../zzzClothesOfTheNorthernFolk.ini (backup _backups/<stamp> - CNF protected outfits). SkyPatcher post-state verified: Camilla Haberdashery, Muiri LDD white, Nenya steward; Ysolda/Kerah/Orgnar fall to their SPID outfits at runtime.
- Bottled 1.0.18 still contains the Data\enbseries refusal -> still breaks Picta.
- Choices handed to the user in Desktop "WHILE YOU WERE AWAY.txt": Lisette Cultural Bards outfit (+ user must download the 3BA conversion 133265), GMS face picks (35 candidates), friend's GitHub sign-in, new-download picks.

## Update 22 Oct (Claude, evening) - PROTOTYPE BUILT (Fralia, CNFVikingHardangerBlack)
- Mod `Authoria - Northern Folk Prototype - Hardanger Black` (README inside) + `Authoria - CNF Prototype - UBE.esp` (ESL).
  Dress + knitted boots: 3BA women (with .tri morphs), UBE women (with .tri), HIMBO men (with .tri); headscarf UBE races.
  Cloth physics on the women's dress (3BA + UBE) via robe-smp recipe. Men's tunic: no SMP yet.
- Done WITHOUT BodySlide or the UBE converter (both are the user's tools): own conform pipeline in `_tools\cnf-convert`
  (BodySlide's Vanilla To CBBE / HIMBO VAL references, 3BA + HIMBO + UBE slider data written as .tri, DayOnly's
  3BA->UBE move learned from 965 existing 3BA/UBE pairs). No BodySlide projects (.osp) were written yet.
- Checks: renders (scratchpad r2/r3/r4/r5.png), deep clipping flat under big sliders, plugin 0 errors, SkyPatcher
  post-state attaches all 3 UBE addons, all meshes parse and win in PICTA.
- OWED: in-game check on Fralia (walk/run/sit/stairs, OBody presets), feel of the skirt; then decide the batch.
- NOTE: the 6 UBE women are still OUT of the CNF distribution (removed 22 Oct); only this outfit has UBE versions.

## 22 Oct (Claude, main session) - user in-game feedback for the CNF session
- Fralia (Hardanger Black prototype): "dress is good but skirt is behind invisible legs" - legs not rendering under the skirt. Screenshot: C:\1. AUTHORIA\Stock Game\SkyrimSE 2026-10-22 10-36-19_986.png. Fralia also still GREY at distance (ScreenShot353.png / ScreenShot354.png in Stock Game).
- Main session did today: UBE race lashes fix (all non-Nord UBE races), GMS weight SkyPatcher, Sybille new outfit (Magecore robe via SkyPatcher - she is out of CNF), 24 GMS facegen heads neck-pinned. NSR.dll does not load on 1.6.1170 (legacy Query-only DLL) - explains the NSR_* unbound natives you saw.
- v2 22 Oct: user saw the skirt "behind invisible legs" -> legs kept (ankle to mid-thigh, LEGS_TOP 52), hip surface
  clearing + ray-test cull (_tools\cnf-convert\visible.py, extreme.py), leg-ring margin 0.8. Re-check owed in game.

## 2026-10-22 note from session b9a87f9f (leg colliders)
- User report: Fralia's skirt passed straight through her legs (no collision). Cause: RobeLegColl was a per-vertex-shape (sparse spheres); cloth slipped between them.
- Fixed: RobeLegColl is now `per-triangle-shape` in hardanger dress f.xml, necromancer skirt f.xml, robes.xml (backups `_backups\2026-10-22 - leg collider per-triangle`).
- Generators updated to match: `_tools\robe-smp\make_xml.py` (lines 25/30) and `_tools\cnf-convert\rig_dress.py` (line 33 now looks for per-triangle-shape). Cloth shapes stay per-vertex. Backups `.bak-20261022`.
- Not yet re-tested in game.
- v3 22 Oct: "skirt swishing through legs, NO collision" -> cause: leg rings and skirt were BOTH per-vertex shapes (SMP
  never collides point vs point). Leg rings now a per-triangle tube (robe-smp make_xml changed 11:20 by the main session
  for the robes), skirt per-vertex, ring margin 0.8. XML only. Re-check owed in game.

## 23 Oct (main session b9a87f9f) - Fralia skirt now CLINGS to her legs (user report)
- Hardanger dress f.xml only: RobeLegColl (per-vertex rings) margin 1.2 -> 0.6. Skirt per-triangle setup untouched.
  Backup `_backups\2026-10-23 - Fralia skirt cling`. rig_dress.py NOT changed (CNF session owns it) - carry 0.6 into it if it holds.
- 23 Oct later: STILL clinging/sticking. Flipped Fralia's dress to the robe pairing: RobeLegColl per-TRIANGLE (margin 1.0, penetration 1.0),
  skirt BlackSmithTorso per-VERTEX (margin 0.2, penetration -0.3 removed). Backup `...v2-before-flip`. If it holds, rig_dress.py must stop flipping.
- 23 Oct later: STILL clinging/sticking. Flipped Fralia's dress to the robe pairing: RobeLegColl per-TRIANGLE (margin 1.0, penetration 1.0),
  skirt BlackSmithTorso per-VERTEX (margin 0.2, penetration -0.3 removed). Backup `...v2-before-flip`. If it holds, rig_dress.py must stop flipping.

## 23 Oct (main session 44029392) - Hardanger Black physics REPLACED (guard feel) - read before touching rig_dress.py
- User: "do northern folk as well. [Nexus 195650 Hold Guard / Militiaman SMP patch] the physics in this are how most things should
  behave including mens outfits - all in output not bodyslide projects". Fralia's dress clung through four collider tries.
- Rebuilt with the coat-smp skill's skirt builder + its new 'guard' preset: designs `_tools\coat-smp\designs\guard_cnf_hardanger.py`
  (women f3 + fu, source = this prototype's own meshes, old rsk_* rig folded into the pelvis, RobeLegColl dropped, one-sided
  front/side/back leg colliders from the BodySlide-output bodies) and `guard_cnf_hardanger_m.py` (men's tunic, first SMP).
- Output goes into `Authoria - SMP Vanilla Coats` (modlist line 9), which OUTRANKS the prototype: the prototype's dress nifs, .tri
  and `hardanger dress f.xml` are now shadowed/unused. The .tri morph files are rebuilt for the new shapes (`_tools\coat-smp\retri.py`).
- If rig_dress.py / convert_* re-run: the new output stays hidden until `rebuild.py designs\guard_cnf_hardanger*.py` + `retri.py`
  are run on it. For the CNF batch: use this builder + phys='guard', not robe-smp. Prototype mod files were NOT edited.

## 24 Oct (session 2d4046c8) - MEN's Northern Folk cloth physics INSTALLED (guard feel)
- User: "the jacket from NORTHERN FOLKS THAT IS ASSIGNED" (Olfrid) -> "do physics for all 19 men's Northern Folk cuts". Scope = the
  men's meshes CNF - Immersive Distribution actually assigns (61 men, 41 meshes, 20 cuts). 8 bunad cuts are waist jackets with nothing
  hanging -> no physics. 11 cuts / 26 meshes rigged, all verify ALL OK, installed into `Authoria - SMP Vanilla Coats` (78 new files,
  wins in PICTA / HPH / DEEEZ). Sources = the ORIGINAL CNF meshes (no HIMBO conversion yet) - a later HIMBO conversion is SHADOWED by
  these: rebuild through the designs.
- Designs: `_tools\coat-smp\designs\cnf_men.py` (coat builder, 24 meshes: Bunad Telemark / Valdres / Romerike long-sleeve coats,
  Viking Nordland / Beltestakk / Sigdal / Romerike / Setesdal / Hardanger redblack tunics) + `make_cnf_skirt_designs.py` -> `designs\cnf\*.py`
  (skirt builder + HIMBO legs: Viking Valdres robe, Viking Telemark). Stage `designs\stage\cnfm`, install `_tools\coat-smp\install_cnfm.py`.
- Viking Setesdal / Telemark men's shapes sit 52-120 units off the body (identity global-to-skin): smpkit `SKIN_FIX_SKELETON` (opt-in).
- In-game check owed (Olfrid first).

## 25 Oct (session 540c3861) - WOMEN's Northern Folk cloth physics INSTALLED (guard feel), 3BA + UBE
- User: Tekla (Markarth) walked past in a static long dress -> her CNF outfit CNFBunadVeldresForest (Forest Valdres bunad) had no
  physics; only Hardanger Black had ever been done for women. User: "build guard-feel SMP for every Northern Folk women's dress the
  CNF distribution assigns (3BA + UBE), Tekla's Valdres bunad first".
- Scope = the 46 women's body meshes the CNF SkyPatcher outfits (zzzClothesOfTheNorthernFolk.ini + CNFGrandSolitude.ini, 48 outfits)
  hand to women; Hardanger black already done -> 45 dresses. List: _tools/coat-smp/designs/cnf_women_meshes.json.
- Pipeline: `_tools/cnf-convert/convert_women_batch.py` (convert_f3ba + convert_ube per dress -> stage-women/, 45 ok 0 failed) ->
  `_tools/coat-smp/designs/make_cnf_women_designs.py` (survey + make_women_designs rules -> designs/cnfw/CW<stem>_3|_U.py, 90 designs,
  all BlackSmitTorso / merchantdress03 skirts, belt 72, legs from the BodySlide-output bodies) -> rebuild.py (90/90 ALL OK) ->
  retri.py (90 .tri; find_tri now looks beside a staged source) -> install_cnfw.py (360 files, wins 360/360 in PICTA / HPH / DEEEZ).
- UBE lane records: 45 UBE ARMAs (AuthCNF_UBE_AA_*, 000803-00082F) created IN PLACE in `Authoria - CNF Prototype - UBE.esp` + 45
  armorAddonsToAdd lines appended to its SkyPatcher ini (backup _backups/2026-10-25 - CNF women UBE addons). Post-state verified on
  BunadValdres_forest (2 armatures). NOTE: the 6 UBE women are still OUT of the CNF distribution, so no NPC wears the UBE lane yet;
  the SkyPatcher append order question ([[ube-arma-order-skypatcher-append]]) applies when they return.
- Owed: in-game check on Tekla (walk / sit / stairs), then any other CNF woman. Render of the pilot: designs/out/CWBunad_Valdres_forest_3_f_pose.png.
