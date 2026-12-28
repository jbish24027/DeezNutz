---
name: picta-astralite-baby-design-20261017
description: "BUILT 2026-10-17, NEVER TESTED IN GAME (as of 10-29): profile 'DEEZ CS NUTZ - PICTA x ASTRALITE' = Astralite dawn/day/dusk colours + fog/mists inside Picta at locked brightness. This is the answer whenever the user misses the 8/20 (Astralite) colours. Lacks Picta lane changes made after 10-17 (10-24 lighting tune, 10-29 wind)."
metadata:
  node_type: memory
  type: project
  originSessionId: 91294a0d-ce03-47eb-8c5f-7425e9bd2ed4
  modified: 2026-10-30T09:55:11.434Z
---

User 10-17: "I really want picta and astralite weathers to have a baby". Picks (AskUserQuestion): from Astralite take ONLY
"Its sky colours" + "Its fog and mists"; live in "A new profile" (copy of DEEZ CS NUTZ - PICTA; Picta lane + HPH untouched).
Second round picks: colour mix **Medium**, fog air **Half strength**, rain/fog/snow **Mix them too**. The build-go question was
answered with a redirect to the friend's visual zip ([[friend-visual-setup-20261016]]) - so NOTHING is built or written yet.

**Key mechanics proven by the 10-17 map workflow (Bottled 1.0.11 = commit 4ca678b):** Picta records are grey (sky 125) and its hue
lives in per-weather E11 colour FILTERS; Astralite's hue lives in its WTHR RECORDS (+ coloured VOLI) with near-neutral Soul Core
filters. ColorFilter(c,F,a)=lerp(c,1,a)*F multiplies, so Astralite records under Picta filters double-tint (muddy blue-violet, near fog
x21). Ambient (DALC) has no E11 colour filter. UseProceduralGradientWeights=true hides SkyLower. ColorFromSun=1 makes the record SUN
colour drive the sunward horizon. Picta's MoT mist statics are dormant (no Picta weather lists them).

**Final design (verified by 3 skeptics):** one hue carrier per channel, re-solved every 15 min through the real chain, luminance locked
within ~0.6% (indep model 0.95%): E11 filters GradientTop/Horizon/Clouds/Fog/DirectLighting ColorFilter + ScatteringColor + GVR
Intensity/ColorFilter (Dawn..Dusk only, 24 routed files, 931 lines); ESL 'Authoria - Patch - Picta x Astralite.esp' (28 WTHR forwarded
from Darkened/Seasonal winners: DALC 3 slots, VOLI links to 11 minted PXA_LAM_* copies, Distant_Mounts rings on 15 weathers via 3
copied RFCT+ARTO, 12 MoT bank statics on 12 weathers); mods 'Authoria - Picta x Astralite - E11' (full fork of the Darkened override +
postpass/lens/DOF ini so editor saves never leak), '... - Root twin' (replaces Picta twin in the baby), '... - Mist assets' (Soul Core
distant_mounts nif/dds + Astralite MistsVolumetric reskin above MoT). Night, interiors, brightness keys, fog distances untouched.
Fog-air VL visibility under fVolumetricLightingIntensity=0.0 unknown -> in-game E11 editor probe picks 'alive' vs 'newly_on' branch.

**Where it lives:** session scratchpad `...91294a0d-.../scratchpad/baby/` - design_final.json (full spec), map_*.json (6 lenses),
design/finalize/ (final2_model.py solver, build_stage2.py, indep_check.py, stage/{alive,newly_on,alive_full,newly_on_full} all VERIFY
PASS). Scratchpad is session-only: if building in a later session, copy it to `_tools\picta-astralite-baby\` first or re-derive.

**BUILT 2026-10-17 ~12:50 (user: "looks good lets make a baby").** Profile `DEEZ CS NUTZ - PICTA x ASTRALITE` (byte copy of PICTA +
3 saves renamed 'PXA - '), mods `Authoria - Picta x Astralite - E11` (branch alive), `... - Root twin` (Picta twin '-' in baby),
`houseCARL - Authoria - Patch - Picta x Astralite` (ESL, 45 records, masters Skyrim/Update/Picta esm/MoT; VOLI 000800-80A, ARTO
80B/80D/80F, RFCT 80C/80E/810), `... - Mist assets`. Census 244/254 full, 0 unresolved; Picta-lane fingerprint 2,392 files 0 changed.
Durable tools + README: `C:\1. AUTHORIA\_tools\picta-astralite-baby\` (design, solver, stage, build scripts). Traps hit: two houseCARL
writes into the same ESL in PARALLEL collide ("Unable to remove the file to be replaced") - always serial; VisualEffectBegin/End are
byte-stored (x/255): 0.4980392 truncates to 126, write 0.49804 for 127. VOLI copies must take the PBR WINNER version (Astralite ENB
overrides DayVL/FogVL_Blue/YellowVL). In-game test owed: VL probe first, then A/B vs PICTA.
**Verified 10-17 by 3 read-only checkers (PASS):** records exact, colours <=0.71% luma, night identical, VFS correct, Picta 0 changes.
Disclosed risks: fog-air VOLI copies carry Astralite phase (0.75) + density (0.85-1.0) the solver ignored -> storms E01/E03/E04 and
snow much hazier than Picta (off-sun haze ~ Picta's god-ray peak); stopgap = per-weather VOL 0. 47 UseSkyLighting interiors (Kaidan
tent, Magpie attic, Labyrinthian maze) pick up the ESL ambient. Fair clock VL up to 1.32x. Safety tools added: build/fork_state.py
(installer refuses --update over in-game E11 saves), build/baby_sync_twin.py; stage manifest moved out of Data.

**REFRESHED 2026-10-29 (user: "update it first", "keep warmth", "bring over fixes we did for everything else").** Profile lists
rebuilt from live PICTA by `build/refresh_profile.py` (byte copy + 4 baby mods at design slots + ESL after Picta Seasonal; diff vs
PICTA = exactly those lines; inis identical; 4,268 mods / 4,204 plugins; newest Picta Tamriel save copied as PXA). Solver + stage
re-run on live Darkened (10-23 warm summer kept: summer DirectLightingColorFilterDay ~1.007/0.948/0.867; 10-24 cloudy lift +
interiors carried; colour lines 17,821 same / 46 moved vs 10-17), indep_check fixed to read the tools folder; installed 22 E11 +
3 twin files. ESL unchanged (record sources untouched since 10-16). Backups: `_backups\2026-10-29 - Picta x Astralite profile
(pre refresh)` + `... E11 + twin (pre refresh)`. Wind ini is shared, already applies. In-game test owed. **Re-run this refresh
after every Picta-lane change** (refresh_profile.py fails if the baby mods aren't parked disabled in the PICTA modlist; then the
README refresh steps 3 + 5).

**10-29 first in-game run: "sky is just grey" day AND night.** E11 sky/night values, twins, routing all = Picta (checked). Mix-only
causes: day VOLI copies (PXA_LAM_DayVL density 0.85, grey custom colour 0.75 contrib; Picta day VOLI density 0) + 12 MoT mist banks
(all hours). TEST 10-29: ESL UNTICKED in plugins.txt (slot kept) + `... - Mist assets` set '-'; backups `*.bak-pre-hazetest-20261029`
in the profile. TEST INVALID: user was in AP start forest (SEVAPstartforest, climate SevSovngardeClimate = only weather
SevSovngardeDark 100%, wind 0) = grey + still trees on ANY profile. ESL + Mist assets RE-ENABLED 10-29 (user's call). The 10-29
morning launch was a new game + Fair (own climate) too, so the mix is STILL untested in Tamriel. Always check the save's worldspace
first for "sky/wind looks wrong" reports.
10-29 PM in Tamriel (WINTER) full mix: "still just bright and hazy, stars barely visible". HAZE TEST 2 (valid location): ESL unticked +
Mist assets '-' again (backups `*.bak-pre-hazetest2-20261029`). Note user's 8/20 reference was SUMMER.
10-30: user "sky is just white"; BUT another session's SkyTimber work restored plugins.txt.snapshot at 03:25 which RE-TICKED the ESL,
so that test may have had haze ON. User refuses to launch PICTA ("I KNOW it was working"). Per user plan ("copy Picta's sky, reapply
colours"): mix now = PICTA exactly: E11 fork '-', mix Root twin '-', Picta Root twin '+', ESL unticked, Mist assets '-'
(backups `*.bak-pre-pictasky-20261030`). Verified enbseries/Root winners + active plugins identical to PICTA. NEXT: user new-game look;
if blue, reapply colours step by step (fork back alone, then decide haze). Watch for other sessions rewriting this profile's lists.

**How to apply:** on the user's go: re-run solve + stage against LIVE Picta files (Picta may have changed), MO2/game closed check before
every write, build per design_final.json build_steps 5-9, then the in-game checklist (VL probe first). Friend findings may change the
interior side of the baby - check [[friend-visual-setup-20261016]] before building.
