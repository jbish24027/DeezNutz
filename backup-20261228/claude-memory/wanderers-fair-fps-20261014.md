---
name: wanderers-fair-fps-20261014
description: "Fair fps (2026-10-14): IN-GAME CHECK 16:05 = one bad minute on arrival (5-7 fps, 213 Requiem RFTI_NPC_PersistentSpellRescaling instances + SOS + OBody flood Papyrus, cull 70 s late), then 25.5 fps = same as the rest of the session (flat 26 real everywhere); grass is NOT a cause (no cache = no grass); cost = 211 actors on arrival + dense scene + 3BA crowd. APPLIED: fair 2.0.1.3 + rebuilt fair patch (cull capped 3000 u, Reseat skipped, furniture-height ability excluded) + 7 more -SkyrimFairNPC SPID lines; Reqtificator rerun owed; the fair patch MUST be rebuilt after every fair update"
metadata:
  node_type: memory
  type: project
  originSessionId: 35577e0a-6804-467b-92d6-5366d0c7976f
  modified: 2026-10-14T14:52:44.325Z
---

Full write-up: `C:\1. AUTHORIA\FAIR-FPS-20261014.md`.

**Grass:** Only-load-from-cache=true and zero SkyrimFairWorld cache files = no grass at the fair, 0 ms. A bake adds cost; it is a
looks fix only and rides along with the owed full regen ([[grass-cache-july-stale-regen-needed]]; the fair is already in the list).

**Real costs:** 211 actors in high process on every arrival (Walk With Me log), ~140 after SkyrimFairCrowdCull runs; Solitude 48-80.
The cull is a 0.5 s Papyrus poll, so the after-load pause keeps all on. Scene ~2,780 objects in 4 cells, 196 paper lanterns = 23% of
static triangles, 3BA outfits 80-128k tris. Lights (125, none shadowed) and missing LOD cost nothing. No fps capture exists.

**Applied 10-14 (user picks):** fair 2.0.1.3 installed (Fairgoer NPCs with baked faces replace the 144 adult visitors at the same spots,
passport quest, Reseat guard; the cull's Actors/Dancers/Sitters became Actors2/Dancers2/Sitters2 - same Table, same crowd size).
`Authoria - Patch - Wanderers Fair - No Reseat.esp` rebuilt on the 2.0.1.3 QUST 0014BD (Table capped 3000 u + movers bonus,
SeatLayoutVersion 0) + SPEL 00080B HeightSizeFix with HasKeyword SkyrimFairNPC == 0; masters Skyrim/SkyrimFair/HeightSizeFix.
Builder: session 35577e0a scratchpad `build\build_patch.py` (+ verify_patch.py). SPID: 14 lines in 13 files now carry -SkyrimFairNPC.
Expected ~91 actors on average (82 people) vs ~140; stage area still ~130 (lever left: SkyrimFairCrowdLayers). New game only.

**Rule:** a 2.0.1.2-era copy of quest 0014BD over 2.0.1.3 empties Actors2 (cull off, no dancers, passport broken). After ANY fair update,
rebuild the fair patch from the new quest record and get the Reqtificator rerun (RFTI holds every fair NPC_; stale copies desync facegen).
**Reqtificator rerun DONE 10-14 11:27** (PICTA, SUCCESS, 231 masters): all 225 fair NPC_ won by RFTI, facegen sweep 0 findings,
Claudius Nord + passport package, patch still wins QUST 0014BD + SPEL 00080B. In-game check of the fair (new game) pending.

Related: [[holidays-wanderers-fair-install]], [[picta-bottled-first-session-findings-20261001]], [[npc-headpart-facegen-must-match]].

**In-game check 10-14 16:05 (new game, PICTA):** arrival 16:05:40 -> ~16:06:50 at 5-7 fps (game thread 114-194 ms/frame + 565 Papyrus
stack dumps in that minute). The flood is Requiem's `RFTI_NPC_PersistentSpellRescaling` ability (Reqtificator-stamped on every NPC;
`OnEffectStart Frequency: 213` = one per fair actor; remove/re-add every persistent spell with 1 ms waits) + SOS per-actor setup + OBody.
The cull sat behind it and fired 70 s late ("155 switched"); 66-70 actors after (cap works). Steady fair fps 25.4-25.6 = the session's
flat ~26 real fps everywhere (1% low = avg: something paces/caps real frames; render native 4K DLAA + NR + FG since this morning, vs
DLSS Quality 1440p on the 10-01 visits). Facegen is cheap (85 x 512 DXT5). Levers NOT applied: keep fair NPCs out of the Requiem
rescaling ability / SOS / OBody at arrival, or accept the bad minute. Section appended to `FAIR-FPS-20261014.md`.

**10-15 ~04:57 (new game, after the three fair script fixes + Synthesis Worldspace rerun + DLAA restore): HARD HANG at the load
into the fair.** Papyrus ends 04:56:50 "player changed cells", last presented frame 04:57:09, then nothing: no Walk With Me 213
spike, no fair arrival scripts, no CrashLogger log, no WER event, no dump, no driver reset. The user never got inside. Yesterday's
entry kept presenting (5-7 fps for 70 s); today presenting stopped. Not isolated: candidates are the three new fair fixes (session
local_53e6470e) and the rebuilt Worldspace output; one retry, then split by disabling the fixes, is the next step. Budget rule applies.

