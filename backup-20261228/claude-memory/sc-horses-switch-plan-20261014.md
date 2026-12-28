---
name: sc-horses-switch-plan-20261014
description: "SC Horses switch BUILT 2026-10-17 (plan 10-14, file C:\\1. AUTHORIA\\HORSE-SC-PLAN.md section 0): live in PICTA + Preset Studio, 245/242 full; Requiem input patch sits right before RftI; Pandora/Synthesis/Reqtificator + in-game checks owed; MCM Bridge, batch and DBReV not done"
metadata:
  node_type: memory
  type: project
  originSessionId: b9a87f9f-844d-48e6-97f9-91a42cb52bda
  modified: 2026-10-14T15:04:56.147Z
---

**Plan file:** `C:\1. AUTHORIA\HORSE-SC-PLAN.md` (rewritten 2026-10-14; picks P1-P6 at the top). Archives in
`C:\Users\User\Downloads\sc horses\` (13). Extracted plugins + `espscan.json` in session b9a87f9f's scratchpad
(`sc_plugins\`, `tools\espscan.py` = standalone plugin scanner, `tools\nifbounds.py` = NIF header/bounds reader).

**Hard facts that shape the build (verified with houseCARL, not assumed):**
- Horse race (0131FD): 7 touchers, winner `Authoria - Master Patch - Races Merge.esp` (Requiem stats + HorsePower
  ragdoll flags). SC's esp and HorsePower's own "SC skeleton patch" only set the male skeleton; either one winning
  would wipe Requiem's values. Fix = new light `Authoria - Patch - SC Horses - Races.esp` after the master patches
  (Horse race + Bruma CYRHorseRace from their master-patch copies + SC skeleton; cart horse race = SC's).
- Equestrian.esp: FULL, 401 new records (ids past the light range, cannot be flagged); 0 player dialogue lines;
  carries a 46 KB Tamriel WRLD override + 1 CELL (must be forwarded from winners before enabling - Picta climate);
  overrides Riverwood Trader / Solitude stables / Gunmar vendor chests (hand-merge) + a QA chest (drop); puts 10
  vanilla horses on FoxRace - LHBH fixes 6, the 3 caravan horses + smuggler horse stay foxes (our patch fixes).
- SC_HorseReplacer.esp: override-only (9 ARMA + 2 RACE) shipped full -> flag light. Its 9 meshes are **LE format
  (BS 83)**; Equestrian's 126, the carriage patch's 28 and the rest are SE (BS 100). SSE NIF Optimizer is not on
  disk (pick P1). SC skeleton = vanilla bone names (59 strings) vs XPMSSE horse skeleton (201).
- AC SC patch = the same 16 cart activators as `Authoria - Patch - Animated Carriage - Witcher x ACTYE.esp` ->
  rebuild as SC x ACTYE; Skyking Over-Outputs meshes rebuilt from the SC patch's 24 carriage NIFs (skyking_ac.py).
- Witcher dependents (17 plugins, header parse): 7 third-party patches (all light), Reqtificated Witcher Horses /
  CC Wild Horses Reqtificated / Reqtificated Kaidan / HAYF patch (rebuild), PG_1.esp (PBR output: 1 WHE record ->
  remove in place), Synthesis Gameplay (20 WHE spell-tome overrides -> strip interim), RftI (references only).
  Witcher Horses 2.0.esp is LIGHT, so WHE out + Equestrian in = +1 full slot (PICTA 245/254, Preset Studio 242).
- Kiai: `Authoria - Reqtificated - Kaidan.esp` wins with WornArmor = BWB Witcher skin -> re-point to the recolor.
- Gore's Count Fleet: only GORE.esp + RftI touch it; the Equestrian-flavour Gore patch is clean.
- Gesture Animation Remix is NPC-only (base rule excludes the player) -> no clash with DBReV player gestures or
  Walk With Me command gestures.

**DBReV switch (184221, 1.5.2):** plays DBVO 1.0 packs unchanged (1.4.6 matches edited lines -> the 26 light
"DBVO Fix" plugins keep working); out = `Dragonborn Voice Over` (DBVO.esp is FULL, frees a slot) +
`Vel'dun UI - DBVO Dialogue Patch`; the next dialoguemenu.swf provider is Vel'dun UI's own (verified). Needs
Address Library (v11 ok), JContainers, SkyUI. CEE integration needs CEE 2.3.0 (user on 2.2.1) + Audio Util.
Friend's lane (same base) = PC Head Tracking + Multi Voice Packs + Crash On Save Fix + Audio Util + DBReV +
Player Character Gestures (OAR) + Gesture Bridge; the gesture pair is already in the skywim folder (10-13).

**MCM:** user's call 10-14 = MCM Bridge goes in (needs 1.2.0 + its MCMRecorder beta patch, FLICK 1.6.0 frontend;
Authoria MCM Recorder Fix retired; init sequence rebuilt without `RebuildMcmRegistrations`; Slot Trim retired) - see
[[mcm-128-slot-ceiling]]. The cap no longer gates FEC / Word Travels / DBReV / Followers Ride Horses.

**How to apply:** execute only after the user's picks; both PICTA and Preset Studio; MO2 closed; whole-order
missing-master check after the Witcher block goes inactive. The 47 new skywim archives (since the 10-12
catalogue) were catalogued into `C:\1. AUTHORIA\SKYWIM-CATALOG-NEW-20261014.md` (full) and decided in section 8 of the plan
(picks P7-P12: FEC and Word Travels cost an MCM each, Mage Towers needs LOD, NSR packs wait for P15, Wargenie snow
config touches the locked visuals, Dark Watchtowers lacks its main file; Pandora owed by Ashe 1.3.7 / SDA 4.4.1 / Svimex /
WWM gestures; SDA 4.4.1 needs the two Authoria SDA script fixes re-validated). Related: [[skywim-batch-and-friend-repo-20261012]], [[animated-carriage-update-20261012]],
[[eleonora-dbvo-coverage-audit]], [[master-dependent-scan-and-verify]], [[authoria-full-plugin-cap]],
[[mcm-128-slot-ceiling]], [[nothing-below-flat-maps-and-outputs]].

**10-14 afternoon - user's decisions and downloads.** Downloaded (browser, `C:\Users\User\Downloads`): MCM Bridge 1.2.0 +
MCMRecorder Patch beta, DBReV 1.5.2, Audio Util 0.9.29, CEE 2.3.0, SKSE Menu Framework 3.18, SSE NIF Optimizer 3.2.1,
SC Horses Wild Horses CC Patch, Animated Mounted Casting 2.22, Followers Ride Horses 1.1.2 (+ its Named Horses
SkyPatcher file - NOT to be used, it renames vanilla horses over Equestrian's names). MO2 + the game were RUNNING at
14:5x (user testing) - writes wait. **Rule: Followers Ride Horses must never touch followers with their own horses**
("no lucien, inigo, kaidan, or any of the followers with their own horses"). Mechanism = FRH's own
`FRH_FollowerExclude` keyword via an Authoria SPID file to JRLucien, Inigounique, 00Kaidan, HD1Gore (+HD1CampGore
+ Gore Vigilant copies), AX_ValSerano, DLC1Serana (+ SeranaMultiformNG copies), HLIORemi, 018Auri. Own-horse scan
(NPC_ with HorseRace by defining plugin): Lucien, Kaidan, Gore, Val Serano (2), SDA Serana (2), Remiel; Inigo has
no horse record (script-spawned); Auri rides a deer.

**10-15: DBReV PARKED by the user** - "the DBReV we don't want to do yet until I make the pack for my eleonora lines."
Dragonborn Voice Over + Vel'dun DBVO patch + Eleonora pack stay as they are; DBReV 1.5.2, Audio Util, CEE 2.3.0 and
the DBReV gesture pair stay downloaded, uninstalled. Section 4 of the plan is the ready recipe for later. MCM Bridge,
the horse switch, Followers Ride Horses, AMC and SMF 3.18 are unaffected. Slot math without the DBVO removal: PICTA
245/254 after the horse switch.

**10-15 voice scope:** "the only thing we need to do for voice during this switch is make sure we make a topic file for making DBVO lines" - same lines serve DBReV later (DBVO 1.0 packs play unchanged). Job = one Eleonora pipeline run after the installs (winners.py -> gen2.py), topic files in the Voice Pack Maker format; sources: Followers Ride Horses (2), Word Travels, Ashe/SDA/banter deltas; horse mods add none.

**10-15 picks answered:** P6 dead horse retextures = YES but HAYF stays whole ("keep HAYF saddlepacks, or we patch HAYF and
Equestrian" -> packsaddle refit + HAYF/Equestrian outfit merge in plan 3.5); P7 FEC = YES; P8 Word Travels = YES; P9 Mage
Towers = YES, and **the user raised the LOD run themselves: "we can run full lods after we do all the file changes from
these files and my friend's github"** (so a full LOD run is their scheduled step after this batch + the friend-repo items -
it may appear in plans/action lists as THEIR step). P10 NSR packs / P11 Wargenie snow / P12 Dark Watchtowers unanswered ->
wait / out / skipped. Mage Towers: light core (1,117 records, no NPCs/scripts/MCM), overrides Tamriel + 10 exterior cells
(forward headers), 14 new navmeshes; take NOTWL + Water for ENB Shades + The Cause patches, skip the WHE one.

**10-15 picks 11-13:** NSR + voice packs PARKED (my call on "whatever is smartest": the NSR main page 194339 returns
"mod not found" on 10-15 - hidden or removed - only the voice-pack page 194714 is live). Wargenie's Lazy Snow Cover
Config stays OUT (user asked what it changes: all six SnowCover jsons - seasonal altitude snow line, grass/tree tint,
PBR snow textures, steeper-slope snow, double blend, object/weather fades vs Bottled's weather-only snow; it would stack
on Seasonal Landscapes + Picta seasons). Dark Watchtowers Dark Version = YES (user was right: Dark vs Grim is the
choice; both need YAR, installed; all 12 YU meshes resolve to YAR; light plugin, 921 refs, 37 cell overrides + Tamriel
WRLD -> forward headers; all 37 cells are Northern Roads cells -> per-site placement check before enabling).

**10-17 refamiliarise:** 48 archives added to skywim since 10-14 catalogued -> `C:\1. AUTHORIA\SKYWIM-CATALOG-NEW2-20261017.md`,
plan section 10. Instance: slots unchanged (244/241), horse block +4 modlist lines, Terrain Fit patch rebuilt 10-15 (bridge
crowns, other session), Upscaler B20 live, Bottled still 1.0.11 (1.0.14/15 downloaded - visuals lane, not this plan; its
SnowCover jsons are hand-edited and unchanged upstream). Supersessions: Ride Along V2.0 (640 records, 46 player lines,
4 seats + road travel, needs PapyrusUtil), Fight With Me 0.3.0 (potions removed, FX fallback EDM Redux missing), Word
Travels 1.3.1, Hitch Hunter 1.2.0, Underwater Fish 1.1 (json schema changed), FasterNGIO 1.6 tool update (tools/FasterNGIO,
user runs). Global Particle Normaliser = 1.5.97-only DLL, OUT. New picks P14 AJO (3,355 records, 6 WRLD + 21 CELL
overrides, 67 unique player lines, 3 MCMs; recommend own step), P15 Atmospheric Sheet Eradicator (BOS sinks 8 fog
sheets; visuals), P16 Cat Carry (key overlap with II pet-the-cats), P17 Disease Widget (check Requiem diseases), P18
FollowerParaglide + Piggyback (ONE(Plus) unproven), P19 Pet Everything (3 FULL patches; recommend no), P20 public
Authoria list files (8 GB; instance runs its own converter/body lane - ask what for), P21 Requiem Foods and Ingestibles
Matter (31 light plugins; own step if yes).

**10-17 HAYF / horse-systems compatibility check (plan 3.12):** the August "vanishing saddle" stripper is Horse Whistle Key's
`eeeHorseSpellScript.CheckSaddle()` - ONE-part outfit + saddle keyword -> naked outfit + saddle to inventory; re-equip only in
OnItemAdded gated by the Saddles toggle, and the user's `Horse Whistle Key.ini` has `bSaddles = 0` -> bare horse. HWK's KID
tags everything with Equestrian's `ArmorHorseSaddle` keyword (126/139 saddles). Equestrian's 11 one-part outfits (5 hold
horses, Frost, Smiles, courier, Penitus, Dawnguard, test) would all go naked; the 3-part random outfit is safe (NumParts==1
test). Fix chosen: gate CheckSaddle on the toggle (tiny Papyrus mod), fallback = 11 keyword-less NonPlayable twins.
Thogull = vanilla horse.nif path + HAYF vanilla-UV textures + vanilla mane -> would be vanilla-shaped and bald on SC: give him
SkinHorse (vanilla brown, SC-re-pointed) and re-point HAYFFollowerHorseSaddleAA to the vanilla saddle AA. Barrel half-width
(bind pose, saddle band): vanilla 29.2 / WHE 25.1 / SC 22.8; back 121.4 / 122.4 / 124.1 -> packsaddle refit ~0.91 of the WHE
fit, calibrate vs Equestrian's saddle.nif. Equestrian overrides Geimund/Horm/Katla/Cedran (adds merchant factions) -> forward
winners + factions, after the NPC Appearances output. Vanilla saddles = HWK playable + Requiem + Reqtificated HWK + RftI +
Equestrian -> merged. HWK's script already special-cases Followers Ride Horses' spell. Measurement tools:
scratchpad tools/horsewidth2.py (LE NiTriShapeData reader + nifparse for SE).

**10-17 BUILT (horse switch only; user: "Horse switch build", then "Yes, apply it").** Live in PICTA + Preset Studio; the other 7 profiles (9 exist, incl. the new PICTA x ASTRALITE) carry every new line switched off and keep Witcher. Backups: `_backups\2026-10-17 - sc horses switch - *` (pre-placement, placement 2, plugins, skyking, temp-window). Census after: PICTA 245/254, Preset Studio 242/254; whole-order missing masters 0 and no late-loading master in either profile; no active plugin names any of the 300 Witcher-only asset paths (scanner self-tested on the Witcher esp: 332 hits).
- Non-obvious facts found while building: the "fox race bug" is NOT a bug (those NPCs are templated with the Traits flag, so they inherit the template's race). The SC skeleton differs from the XPMSSE horse skeleton by up to 9 units, so the races patch sets BOTH skeleton slots (SC's own esp only set male). MQ101 horses need nothing (LHBH reverts them, Requiem wins).
- The Requiem input patch `Authoria - Reqtificated - Equestrian.esp` sits DIRECTLY BEFORE the Reqtificator output, not in the old Witcher Requiem slot: its records' pre-RftI winners load late (Reqtificated LOTD chest, Container Merge, TSOS, MOS, Bruma master patch). Until the user reruns the Reqtificator, RftI still wins those 19 records with the old values (Bruma skins, stable-hand factions, chest saddles, saddle ground models); RftI adds ArmorLight (06BBD3) to saddles itself.
- Post-output `Authoria - Patch - Equestrian.esp` (after the HAYF patch): Katla (NPC Appearances body + merchant factions), Thogull skin, follower saddle AA. Re-verify after any RftI / NPC Appearances regeneration, like the HAYF patch.
- RftI, Synthesis Gameplay and PG_1 were cleaned in place (only their Witcher links); the user's own reruns replace them.
- Owed: user runs Pandora (Animated Mounted Casting; the two horse behaviour files still come from the old Pandora output), then the Reqtificator, THEN Synthesis (Synthesis outputs load after RftI and read it; RftI worst-case masters after the switch = 245/254), then the in-game list in plan section 9 step 5. Sections 6 (MCM Bridge), 8 and 10 (batch archives) and the DBReV switch are NOT done.

**10-18 after the user's Pandora / Reqtificator / Synthesis runs:** all verified clean (RftI 233 masters, carries all 19 Equestrian inputs; AMC integrated in the Pandora output; Synthesis clean). MO2 warned "SC_HorseReplacer.esp (form 43)": fixed by stamping form 44 into the header + all 11 records (12 bytes; ARMA/RACE layouts are identical at 43 and 44, two skeptic agents agreed). Reinstalling SC Horses undoes BOTH the stamp and the ESL flag. Katla in the post-output Equestrian patch had lost all 45 Requiem perks + 4 spells (body came from NPC Appearances): perks/spells copied from RftI. Backups: `_backups\2026-10-18 - sc horses form44 and katla`. Found, NOT fixed (pre-existing, outside the horse job): RftI has DynDOLOD.esm as a master (also in the 10-14 build); NPC Appearances output loads after RftI and wipes Requiem perks from ~285 NPCs it wins.

**10-18 batch INSTALLED (user yes):** guards (HIMBO auto-fit by Claude, LotD displays), UBE YI Ysolda (+patch before RftI; bake stale until the user's Reqtificator run), Muiri outfit, Lifecast 1.4 + MeridianUI + race filter + DSD race names, UBE 2.9.10 (new folders above old; old converter inis trimmed; BodySlide OutputDataPath -> "Authoria - Bodyslide Output - UBE - My Builds"; 6 clashing files held back in _staging\ube-2.9.10-held-back), Auto Combat (K, starts OFF) + Claude-built Authoria - Auto Combat Dodge, Fluid Motion Pathing (bSwing off), FreeClimb (DPadDown+Y / LT), Wheel of Stamina (TrueHUD stamina bar off via override folder), Shadow Fixes; Follower Parkour off. Plan file C:\1. AUTHORIA\BATCH-20261018-PLAN.md; backups _backups\2026-10-18 - batch placement. Census 244/241 (the fork switched DBVO -> DBReV the same day). Owed: user Reqtificator then Synthesis; then Claude re-checks Ysolda facegen.

**10-18 Lifecast REMOVED by the user** ("too many issues"): Lifecast, MeridianUI, Authoria - Lifecast Race Filter and Authoria - Lifecast Race Names (DSD) switched off in PICTA + Preset Studio (folders kept on disk; backup _backups\2026-10-18 - lifecast removal). RaceMenu is back to normal.

**10-18 afternoon:** Whiterun city grass parked (48 WhiterunWorld*.cgid from the Smooth 10-15 cache -> _backups\2026-10-18 - Whiterun city grass parked; GrassCacheHelperNG ForceGrassWorlds emptied) - the 10-15 bake had added city grass on the under-ground layer = "floating". Future FasterNGIO bakes: untick cities; cache is keyed to the 10-15 plugin slots (full rebake later). Wheel of Stamina 1.1 installed, ring 568573 / exhausted AB2B2F (Dragonborn Reskin TrueHUD palette). Muiri DF Edit (HDT) + light patch placed after the Muiri Outfit patch (textures moved to her own folder); user must remove her NITHI pick in NPC Plugin Chooser 2, regenerate, then run the Reqtificator; then check NPC Merge no longer ships her 01406B facegen. "Switch Camera During Dialogue" found switched OFF after the morning placement (not by me) while its plugin is still starred - MO2 drops it on launch.
