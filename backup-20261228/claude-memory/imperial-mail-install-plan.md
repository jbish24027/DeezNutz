---
name: imperial-mail-install-plan
description: "2026-08-28 DEPLOYED to all 6 profiles - dialogue-only Imperial Mail keeping the Central Office; courtyard patch live and verified"
metadata: 
  node_type: memory
  type: project
  originSessionId: 2414245f-266c-4af3-9ed3-5c21dde4bad3
  modified: 2026-08-28T08:42:26.185Z
---

Imperial Mail (Nexus 21014 v2.22) as a **dialogue/banking install that KEEPS the Solitude
Central Office** (user decision 2026-08-27). Plans at
`C:\1. AUTHORIA\IMPERIAL-MAIL-INSTALL-PLAN.md` (base) and
`C:\1. AUTHORIA\IMPERIAL-MAIL-CENTRAL-OFFICE-PLAN.md` (office patch, has a build log).

**STATUS: DEPLOYED 2026-08-28, all SIX profiles, verified in the live order.** Mod folder
`Imperial Mail - Post and Banking Service` (Main + Bruma, no LotD addon; 148 files,
byte-verified vs archive) + `Authoria - Imperial Mail - Courtyard` (42 records). Load order:
`ImperialMail.esp`, `ImperialMail - Bruma.esp`, patch — immediately before
`Grand Solitude - The Walls of High King Erling.esp`. Post-write verification: all 23 refs
resolve DISABLED, sign 01BBA9 resolves ENABLED, all 4 new refs present, courtyard navmesh
winner STILL `JKs BPT - LOTD patch.esp` (IM now in the chain and losing, as designed), cell
winner still `Occlusion.esp`, zero dangling refs / missing masters. NOT yet play-tested.

`DEEZ CS NUTZ - PBR` (created 2026-08-28) is now the MAIN profile — MO2's selected_profile.
Two backup sets: `.bak-imperialmail-20260828` (pre-everything) and `.bak-preinsert-20260828`
(after the user's PG Patcher/DynDOLOD run, immediately before my write — the one to roll
back to). Full slots after: tightest PICTA 245/254, DEEZ CS NUTZ 244, PBR 242.

**Office looks EMPTY between 20:00 and 08:00 — that is normal, not a bug.** Both Central
Office NPCs (ACHR 01D47C `nh_IMPM_PostmasterGeneral`, Altmer, essential; ACHR 01D47D
`nh_IMPM_PostOfficeAssistant01`, Imperial, essential) are filled by aliases on
`nh_IMPM_MainModHandler` (start-game-enabled + SEQ present) and carry package
`nh_IMPM_PostOfficeWorkersSleep` at TOP priority, schedule **start 20:00 duration 720 min**.
The mod's ONLY two beds are in **IMPMCentralOfficeBasement**, so both go down the trapdoor
overnight and the shop floor is empty. All doors courtyard->office->basement are unlocked
and unowned. Third NPC `nh_IMPM_ParcelNPC` lives in IMPMUtilityCell and is never seen.

Known harmless mod bug: `nh_IMPM_OfficePlayerSafeScript.OnInit()` calls
`GetRef().BlockActivation()` before the alias fills, so the Papyrus log always shows
"Cannot call BlockActivation() on a None object" for alias OfficePlayerSafe. Affects only
the rentable safe's initial activation block, not the NPCs.

**Plugin footprint:** 552 records, only **17** override vanilla (6 worldspace headers,
9 cells, 1 navmesh info map, 1 navmesh). Zero NPC/faction/dialogue/container/leveled
overrides. The 9 cell overrides only ADD 33 refs.

**THE CENTRAL FINDING.** The office walls off the Blue Palace courtyard's arcade with 7
panels + a door bay. The arcade behind stays walkable and holds JK's Blue Palace's **side
entrance** (nav door tri 110), Grand Solitude's bench (Thorwyn Frost-Will sits there daily
12:00-15:00), Immersive Laundry wash lines, BPT statue/benches. The arcade meets the
courtyard at **exactly 2 navmesh edges** and IM blocks BOTH: NW tri120<->tri121 (blocked by
the office door arch), SE tri135<->tri158 (blocked by panel E alone).

**FINAL DESIGN (v6, live).** Disable ONLY panel E `01009E` (reopens the SE opening — the one
opening that matters; it is the only navmesh-backed way in/out of the arcade). **4** backing
panels for the vanilla flat panels A/B/C/D. **1** NavCut box along the wall at the door bay.

**Panel A was disabled then PUT BACK 2026-08-28 after the user saw it in game.** I predicted
an open bay A would read as an ordinary arcade arch. WRONG — the arcade is only ~190u deep
there before the palace brick wall, so it read as an odd sunken alcove with a bench in it.
Lesson: an opened bay only reads as a passage if there is somewhere to pass TO; check the
depth behind it, not just that it is unobstructed. Bay A carries no navmesh either way, so
closing it costs nothing but a longer walk from JK's side door.

**New-record FormIDs are load-bearing for saves and MUST stay stable:**
`03000800` = backing B, `801` = C, `802` = D, `803` = NavCut, `804` = backing A (appended
after the navcut precisely so 800-803 did not shift when A was added back).

**TWO MODEL ERRORS CORRECTED DURING THE BUILD:**
1. Navcut CARVES, it does not delete whole triangles — see [[navcut-carves-not-deletes]].
   This invalidated the earlier "cut tri 120 not tri 121" conclusion. The box must straddle
   the shared edge and span it end to end. Verified by PATH DISTANCE: courtyard->bench goes
   444 -> 3,200 units, and every door stays reachable. Five box sizes all behaved the same.
2. **The door bay must NOT get a backing panel** — it would seal the office door shut.
   IM's arch is NOT a flat sheet: OBND y-span 33, 5 BSTriShapes, 347 tris, kit-derived
   (SMdEtoD02). Only the vanilla `SMdFWalSol02` panels are flat (OBND y-span **1**) and
   see-through from behind. The F/W bay is already double-sided (IM's custom
   OfficeExtWallNoArch back-to-back with a vanilla panel).

**GEOMETRY, re-derived from OBND (not transcribed).** SMdFWalSol02 OBND
(-88,-128,0, 88,-127,256): plane sits 127.5*scale along local -Y, finished face looks back
along local +Y. Rotation convention `x' = lx*cos+ly*sin, y' = -lx*sin+ly*cos`. Backing panel
= same plane, rotZ+180, pivot nudged 2u toward the arcade. Arcade is the **NE** side of the
wall, courtyard the **SW**. Built values: B (-51002.1,101285.9,-8622.7), C
(-50789.0,101072.8), D (-50796.8,100628.0), all rotZ 45, scale 1.5. NavCut: pos
(-51321.5,101396.8,-8608.0), rotZ 46.72, half-extents 130x40x200.

**NavCut record:** REFR, base `000021:Skyrim.esm` CollisionMarker, subrecords in vanilla
order **NAME XPRM XTRI DATA** (136 vanilla examples with no XESP). XPRM 32 bytes =
3 bounds floats (**HALF-extents**), colour 1/1/0, 0.15, type 1 = Box. **XTRI = 49 (0x31) =
L_NAVCUT**, a COLL layer INDEX not a FormID.

**Authoring notes.** IM masters Skyrim.esm + Update.esm, so a patch mastering
`Skyrim.esm, Update.esm, ImperialMail.esp` keeps every IM FormID verbatim (index 2) and
owns index 3. The 23 disabled refs span **9 cells**, but 6 of those are each worldspace's
**PERSISTENT cell** at grid (0,0) — persistent refs (flag 0x400) live there no matter where
they physically are. Only 3 are real exterior cells (037EE2 courtyard, 0003837C + 00038382
Windhelm). Method: parse IM's GRUP tree, prune to branches that carry a target, copy records
VERBATIM, OR in 0x800, inject new refs into cell 037EE2's type-9 temporary group, recompute
GRUP sizes. New records stamped form version 44.

Sign `01BBA9` stays ENABLED: it is ServiceSign[13] and the MCM has no toggle state for index
13 (00-12 and 14-18 only), so its shipped state is permanent. So **21** signs get disabled,
not 22.

**Patch must be a FULL esp** — a `.esl`-EXTENSION file is hoisted above ImperialMail.esp and
every override silently no-ops; a new light plugin also shifts ESL indices
([[wheeler-rawids-die-on-esl-change]]). Inserting ANY plugin EARLY shifts downstream FULL
indices, so **reindex Outfit Wheeler before the first launch either way**.

**Load-order placement (verified 2026-08-28).** ImperialMail.esp + Bruma + the patch go
immediately before `Grand Solitude - The Walls of High King Erling.esp`. Confirmed safe: the
courtyard navmesh winner is `JKs BPT - LOTD patch.esp` and all 8 navmesh contenders except
USSEP/LotD.esm load after that point; the CELL winner is `Occlusion.esp`, later still.
modlist.txt is **highest-priority-FIRST** (outputs at the top, DLCs at the bottom), so
"above SSSO 3 in the MO2 list" = AFTER the SSSO 3 line in the file. plugins.txt is LF;
modlist/loadorder/plugingroups are CRLF. plugingroups.txt is sorted; group at that point is
`Master Files - Visuals`.

Related: [[navcut-carves-not-deletes]], [[mcm-128-slot-ceiling]],
[[esm-overrides-lose-to-any-later-esp]], [[ask-before-batch-load-order-writes]],
[[mo2-plugingroups-must-be-updated]], [[plugin-census-wrong-while-mo2-open]],
[[never-run-loot-manual-order]], [[mo2-files-are-crlf-sed-flattens-them]],
[[hand-written-esp-needs-form-44]], [[bulk-esp-by-verbatim-record-copy]].

**2026-09-03:** the three plugins (ImperialMail.esp, ImperialMail - Bruma.esp, Authoria - Imperial Mail - Courtyard.esp) were moved from the master block to the end of "Quests and Newlands - Misc" (after `A new debt additional options.esp`) in all six profiles; winner-checked, no change (their only shared record is the navmesh map, won by the late Authoria navmesh patch). See [[mo2-plugingroups-must-be-updated]].
