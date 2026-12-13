# Lewis (isJeffu) repo - deep pass picks, 2026-10-30

Repo: `C:\Users\User\Downloads\skywim\Lewis-ARR-Shared` (private, synced to 52d7697, 10-28). His only GitHub repo.
Checked against PICTA + AZURITE profiles. Earlier pass: `FRIEND-CHANGES-PICKS-20261012.md` (same folder).
"Verified" = checked on our side. "His claim" = taken from his notes.
**Big catch: most of his small fixes are described, not shipped.** We rebuild them (each is small) or ask Lewis for the file.

## A. Fixes worth taking (all small, no Requiem/UBE/Seasons/voice work)

| # | Problem | Status | Fix |
|---|---|---|---|
| A1 | **House cats stand frozen**: all 29 cats in mihailhousecat.esp have no AI package. Winterhold + Morthal cats sit where the vanilla rooms used to be (COTN / ClefJ rebuilt them) | Verified (packages, positions). Off-navmesh = his claim | New ESL: give cats a sandbox package, move 2 cats to his coordinates (`Notes for Authoria\Cat and housecarl fix - explanation.txt`). Loads after the Reqtificated cat patch |
| A2 | **Morthal pre-Thane housecarl** placed in the old room | Verified (position unpatched) | Same ESL moves the ref |
| A3 | **"Rough Soap" name has a stray line break** | Verified (name ends in `\n`, nothing overrides) | One-record ESL renaming it |
| A4 | **Heeled boots make flat footsteps**: Helga, Thalmor Investigator, Sand Snake, Arcane Mage, Novice Witch, Blood Horker Pirates (+ UBE versions) | Verified: none are in our heels yaml | Extra SRD yaml with our own FormIDs (his yaml is on hold, not in repo) |
| A5 | **Followers never play drunk animations**: our OAR user.json is player-only, while Follower Needs makes followers drunk | Verified | Extra user.json. **Risk:** his bug report says the drunk state isn't saved, so a follower could sway forever after a load. Needs a save/load test |
| A6 | Doubled staves (4 plain staff meshes) | His claim only; our PBR staves may already replace them | Only if you've seen it |
| A7 | Walk With Me Tether doesn't stick | Setting only (`sMethod = tether`) | Only if you want Tether as the default |

## B. Additions worth considering

| # | Mod | Fit | Work it needs |
|---|---|---|---|
| B1 | **Follower Provisions 1.0.2** (his SKSE DLL): followers cook at pots, buy ingredients from food vendors, share food/gold. Builds on our Sunhelm Follower Needs Hans Edit | Good. **Unfinished: 1.0.2 untested even by him** | Build it ourselves from his source (don't trust his DLL). No records, so no Requiem/UBE/Seasons/voice work. Note: ignores recipe conditions |
| B2 | Rugged Crusader Armor UBE (Nexus 194099, base 191086) | Good quality, in-game tested | Base mod + BodySlide + PGPatcher. HIMBO file on base page. His Requiem patch = steel heavy; choose vs our light/hide outfit convention |
| B3 | Zerofrost Skaal Sentinel UBE (193596, base 192258) | Good quality | BodySlide + PGPatcher, Requiem patch included (light). Check base page for HIMBO |
| B4 | Kestrel Armor + his Requiem FOMOD (in repo) | Good, women only (no HIMBO) | Base 194127 (3BA + UBE optional) |
| B5 | Obi Victorian Attire + his Authoria FOMOD (in repo) | OK, women only | Dresses Astrid + some DB women; our SM_Astrid would change look |
| B6 | Wedding Outfit Commission + his name/value ESL | Small, optional | Adds dialogue, so Eleonora lines owed |
| B7 | M.A.R.A.S + his Authoria patch | Big, your call | Lots of dialogue (Eleonora), overlap with marriage/follower stack |
| B8 | UBE YI Faralda / Fura (his replacer FOMOD) | Your call. Skip his Ysolda (have) and Lydia (clashes with our Lydia work) | Neck-seam check per face |
| - | Experience - AJO | Already planned as HORSE-SC-PLAN pick P14 | - |

## C. Updates he's ahead on

| Mod | Ours | His | Note |
|---|---|---|---|
| SkyPatcher | 7.0.3 | 7.1.3 | Fixes filters being ignored/doubled adds. Our inis may behave differently (more correctly); test after |
| Skyrim Souls RE | 3.1.2 | 3.2.0 | Settings menu + HUD crash guards |
| True Directional Movement | 2.2.7 | 2.3.1 | New "Relaxed" lock-on mode |
| Main Menu Video | 1.3.1 | 1.4.0 | Re-check our menu-music trick after |
| RaceMenu Enhancer | 2.0.2 | 2.1.0 | Check echo-bug notes first |
| Ashe | 1.3.6.0a | 1.3.7 | - |
| Serana Dialogue Add-On | 4.3.2 | 4.4.1 | Already in the SC-horses plan (SDA script fixes need re-check) |

He advises staying on SKSE 2.2.6 + Address Library v11.

## D. Ideas from his Claude skills (for our tooling/notes)
1. **NPC voice-type mismatch check**: if a re-voice or SkyPatcher changes an NPC's voice type, that mod's lines go silent. Add to the dialogue-mod checklist (matters for IVBOS).
2. **"Tools to re-run" table** at the end of every install report (Pandora/Reqtificator/Synthesis/BodySlide/PGPatcher/LOD/SEQ).
3. **Update diff that flags hand-edited files** before overwriting.
4. Gotchas: UBE converter breaks SMP robes (thigh bones + breast weights); BodySlide needs the SMP physics link in ShapeData; Papyrus strings are shared + case-insensitive (MCM page names); Dynamic Armor Variants doesn't merge duplicate variants; 4K AV1 menu videos crash (use H.264).
5. Play-Test Runner (his auto-test harness): good idea, big build. Park it.

## E. Skip / already done
- Done 10-22: Experience INI fix, HMA Lux fix, OAR stack, NPC idles, Animated Poisons, Ride Along, Underwater Fish. Ashe comma bug already fixed by our OAR Config Fixes.
- Skip: Natural Arousal (needs OSL Aroused, not installed), Dawnguard Recruitment Skip (no skip mod), Dialogue Expansion patches (base mods absent), ARR Starter Kit Arkaeus (needs Crusader; would go into our Starting Kit 2 instead), Ashe no-potions patch (taste only), Harkon Unbound patch (no esp shipped, base absent), Val Serano revert (clashes with our Val work), SDA lightning hotfix (SDA 4.4.0 only), Sinister Sovereign (he shelved it), his player-voice lane, his generated outputs, superseded 10-09 UBE gap scan.
