# Plan: Buglife swap, Missives Boards Redone, camping and follower updates (11 Nov 2026)

**Status: PLAN ONLY. Nothing is installed. Waiting on the user's answers in section 9.**

Source folder: `C:\Users\User\Downloads\to add to skyrim\` (28 files) plus
`C:\Users\User\Downloads\SkyTimber 196179 0.3.6 ...zip`.
Checked against profile **DEEZ CS NUTZ - AZURITE E11 TEST** (the one MO2 has selected, and the only
one where Fight With Me, SkyTimber and Cinematic Conversation Camera are switched on).
Game version: **1.6.1170**.

Words used here:
- **Plugin** = an .esp file. **Light plugin (ESL)** = a plugin that does not use one of the 254 full slots.
- **Winner** = the plugin whose version of a record the game actually uses.
- **Merge patch** = a small plugin of ours that keeps the winner's data and adds the new mod's change on top.

---

## 1. What each download is, and the verdict

| # | Download | Verdict |
|---|---|---|
| 1 | Lights of the Forest - Buglife (core) v2 | **Install.** Replaces Wings in the Wild. Needs a merge patch. |
| 2 | Buglife - Water v2 | **Install.** No conflicts (all 6 pond spawners are still vanilla). |
| 3 | Buglife NOTWL FULL Patch | **Install.** ~800 placed spawners. Needs the merge patch for 6 trees. |
| 4 | Buglife Waterplants Patch | **Install with a fix.** It asks for `waterplants.esp`; you have `waterplants_lily.esp`. See 3.4. |
| 5 | Buglife Flora Additions Waterplants Patch | **Skip.** Flora Additions - Waterplants is not installed. |
| 6 | Missives Boards Redone 1.2 (+7 add-ons) | **Install, but re-download first.** Main is now 1.2.4. One hard requirement is missing. See section 4. |
| 7 | Missive Boards Redone - JK's Raven Rock | **Install.** Replaces the old JK Raven Rock Missives patch. |
| 8 | Cinematic Conversation Camera 1.5.5 | **Update** from 1.5.0. Two default behaviours change. See 2.6. |
| 9 | Fight With Me 0.6.0 | **Update** from 0.5.0. **Keys must be re-applied.** See 6.1. |
| 10 | SkyTimber 0.3.6 | **Update** from 0.3.5. Same installer choices as before. |
| 11 | SkyTimber Config 0.3.5 | **Your call.** It is a different settings preset, not an update. See 2.5. |
| 12 | Dynamic Terrain Deformation Bloodpool Patch 1.1.0 | **Install.** Your DTD is 1.2, the exact version it needs. |
| 13 | Apocrypha Tentacle Combat 1.2 | **Install.** DLL + tiny light plugin. |
| 14 | Responsive Grounds v3 | **Install.** Installer asks for leaf colours. |
| 15 | SkyLine 1.4 | **Install.** DLL only. |
| 16 | Smooth Lip Sync NG 1.1.0 | **Install.** DLL only. |
| 17 | Every Crumb Counts 1.1.2 | **Install.** DLL only. Needs a places list so fairs and camps keep food. See 6.3. |
| 18 | Every Crumb Counts - Source Code | **Do not install.** It is the author's source. Archive it. |
| 19 | Dynamic Timescale - Remade 1.2.2 | **Install with our own settings.** Defaults fight Requiem's time speed. See 6.4. |
| 20 | Word Travels 1.3.3 | **Install.** 19,638 voice files. Eleonora lines are a separate big job. See 6.5 and section 7. |
| 21 | Time Flies SE 8.2.2 | **Nothing to do.** Byte-for-byte the same as what is installed. |
| 22 | Time Flies - AE Fishing Patch | **Nothing to do.** Same as installed. |

**Plugin slots:** every new plugin is light. **No full slot is used.** Removing Wings in the Wild frees none (its 3 plugins are light too).

---

## 2. Phase 1 - simple installs and updates (no load-order risk)

Order does not matter inside this phase. None of these need a merge patch.

1. **SkyLine** - new mod. Nothing else to do.
2. **Smooth Lip Sync NG** - new mod. Works beside Better Facial Animations (author tested). Has an on/off switch if lips look wrong with DBReV + the conversation camera.
3. **Apocrypha Tentacle Combat** - new mod. `TentacleCombat.esp` is light with 2 new records (a sound and a moving object). Damage stays the vanilla trap damage, capped at 35% of your health per hit. No Requiem record to patch.
4. **DTD Bloodpool Patch** - new mod placed **directly below Dynamic Terrain Deformation SKSE** so its DLL wins. **Remove it when DTD 1.3 comes out** (1.3 has this built in, and the patch only matches 1.2).
5. **SkyTimber 0.3.6** - installer: **Steam/GOG - ESL, English, Campfire, Brushwood Fuel** (same as your 0.3.5). Your `SkyTimber.ini` values are kept; five new wind-felling lines are added, **off by default**.
   - **SkyTimber Config 0.3.5** is a much heavier preset (tree mass 250 -> 20000, hits to fell 3 -> 4, carry length 60 -> 120, and more). **Default: do not apply, keep yours.**
6. **Cinematic Conversation Camera 1.5.5** - update in place. Your `CCC Customized Close Preset` (SD_user.ini) is a separate mod and is not touched. Changes to know:
   - **Auto-filming of NPC-to-NPC talk is now ON by default** (was off). With your follower banter, banter would be filmed whenever you stand still. **Default in this plan: set it back to OFF** (`bFilmScenesAuto=0`), same as today.
   - New: you turn to face the speaker (skipped while seated, mounted or on furniture, so campfire sitting is safe).
   - New: voices stay full volume at any camera distance.
7. **Fight With Me 0.6.0** - see 6.1 (keys).
8. **Responsive Grounds** - see 6.6 (leaf picks and crowd cost).

---

## 3. Phase 2 - Buglife replaces Wings in the Wild

### 3.1 Why it cannot go in as-is
Each Buglife record is a copy of the **original game** record with a critter script added. Loaded late, it would undo:
- **Skyrim 3D Trees** stump meshes,
- **Requiem** harvest ingredients,
- **Dynamic Wind** tree settings (your hard rule: Dynamic Wind owns those),
- your **No Fireflies In Winter** rule (it only covers 5 named spawners today, none of Buglife's).

### 3.2 Taking Wings in the Wild out
- Turn off (not delete): `Wings in the Wild` (3 light plugins + 1 FLM ini) and `Wings in the Wild - Synthesis Setup`.
- In Synthesis, group **Authoria - Output - Synthesis Worldspace**, switch off the **WingsInTheWild-patcher** entry. I can do this in the settings file (configuration only).
- Dependents found by a full scan of every plugin: **only** its own Requiem/Seasonal patch and **Authoria - Output - Synthesis Worldspace.esp**.
- **WARNING: the Synthesis Worldspace output lists Wings in the Wild as a master. After Wings is off, the game must not be started until you have rerun Synthesis.**
- Wings covers 15 trees + 7 plants; Buglife core covers 8 + 8. **Some Wings-only spots will lose critters.** I will list exactly which at build time.

### 3.3 Where the Buglife plugins go
| Plugin | Slot (by neighbour) |
|---|---|
| `Lights of the Forest - Buglife.esp` | Where `Wings in the Wild.esp` sits now |
| `Buglife - Water.esp` | Right after the core |
| `Buglife - NOTWL Patch.esp` | Right after `Nature of the Wild Lands.esp`. It carries copies of 242 map cells, so every later cell/lighting mod must still load after it. This slot changes nothing else. |
| Waterplants patch (re-pointed copy) | Right after `waterplants_lily.esp` |
| `Authoria - Patch - Buglife Merge.esp` (new, ours) | In the Authoria patch block, beside `Authoria - Patch - No Fireflies In Winter.esp` |

**Nothing goes at or below `Authoria - Output - Synthesis Gameplay.esp`.** The author's "put it all at the bottom" advice does not apply to Authoria.

### 3.4 Waterplants patch fix
The patch needs `waterplants.esp`. Your lily mod is `waterplants_lily.esp`. Checked: yours has **566 lilies in 68 cells**, the exact numbers the patch was built for, and the patch uses **no records** from that master. So a copy with the master name changed will work. The original download stays untouched. I will spot-check lily positions before shipping it.

### 3.5 The merge patch (ours, light, override-only)
For the 16 core records and the 6 NOTWL trees (Gildergreen x4, druid oaks x2):
- start from the **current winner** (keeps S3D meshes, Requiem ingredients, Dynamic Wind),
- add Buglife's critter settings. Where Wings and Buglife overlapped, **Buglife's numbers win** (your preference),
- point the script at **AuthoriaCritterSpawnNoWinter** (already in your game; it is the normal critter script plus a season check). **Result: no Buglife bugs in winter.** That is the Seasons step.
- Pond spawners and the placed log/stump/lily spawners get the same winter rule. A few use a second vanilla script variant; those need one or two tiny new winter scripts compiled. Confirmed at build.

### 3.6 Things to watch
- **Firefly lights:** your Firefly Light mod puts a light on every torchbug automatically. Buglife adds a lot of torchbugs (5 per stump/log, 20 on the Gildergreen, ~800 spawners in NOTWL forests). Spawners only run within ~28 m. **Watch fps in dense forest at night.**
- **The Gildergreen Grows:** you run it with its NOTWL patch. The NOTWL FULL patch edits NOTWL's four seasonal Gildergreen trees. I will check which tree record your game actually places. A separate "Buglife Gildergreen Grows NOTWL Patch" exists if it is needed.
- **SkyTimber:** felling a tree that carries a Buglife spawner is untested by anyone. Test item.
- **Optional extra Buglife patches you did not download** (your call): S3D Trees Patch v2, S3D Mountain Flowers Patch, NOTWL Driftwood Patch, Tundra Driftwood 01 Patch, Junipers Patch, Pine 03 Patch (bugs on every pine 03 tree: heavy). All on the same Nexus page.

---

## 4. Phase 3 - Missives Boards Redone (highest-risk item)

### 4.1 Re-download before anything
Your files are v1.2 (5 Nov). Current versions on https://www.nexusmods.com/skyrimspecialedition/mods/182703 :
- **Missives - Boards Redone 1.2.4** (main)
- MBR - CotN Falkreath Patch **1.2.3**, MBR - Solstheim Addon **1.2.2**, MBR - Seasons Patch **1.2.2**, MBR - Immersive Interactions FLM Patch **1.2.2**
- Unchanged, keep yours: Gonzah's CotN Falkreath Addon 1.2, Mihail's Crows And Ravens Addon 1.0, MBR BOS - Grand Solitude Patch 1.1

### 4.2 Missing pieces
- **HARD REQUIREMENT, not installed: "Missives - Quest Edits for Unique Missive Board Mods"** https://www.nexusmods.com/skyrimspecialedition/mods/112095 . Without it the new boards stay empty. It edits the Missives quests, and you already have at least seven plugins that touch those (Missives Voice and Quest Expansion, Headhunter Journal Quest Fix, Requiem - Headhunter + Missives, Authoria Reqtificated Missives, DBVO Fix - Missives, SRC patches, Bounties Redone). **I must look inside it before I can promise a clean result.** Expect an Authoria merge patch here.
- **MBR - CotN Winterhold Patch 1.2.3** (same page). You run CotN Winterhold, and its old Missives patch currently wins the Winterhold board.
- **MBR BOS - Riften Light Removal 1.1** (same page). Lux Orbis wins the two Riften lantern records MBR edits, so the old lantern would clip the new board.

### 4.3 Old patches that must be switched off
The author says these are not needed with the MBR patches, and they would move the new boards wrongly:
`COTN Falkreath - Missives patch.esp`, `COTN Winterhold - Missives Patch.esp`, `Grand Solitude - Missives patch.esp`, `JKs Raven Rock - Missives patch.esp`.
I will scan for anything that depends on them first and show you the list before writing.

### 4.4 Overlaps found (board spots other mods also edit)
| Town | Who else edits the same objects | Plan |
|---|---|---|
| Morthal | ClefJ's Morthal, Lux Orbis ClefJ patch, RU City Trees Morthal (a tree, two nettles, a flower) | Authoria patch + in-game look |
| Whiterun | Witcherun (one shrub) | Authoria patch |
| Solitude | Grand Solitude walls (two objects) | BOS patch you downloaded + check |
| Riften | Lux Orbis (lantern) | Riften Light Removal BOS |
| Falkreath, Winterhold, Raven Rock | old Missives patches | MBR patches replace them |
| Windhelm, Markarth, Dawnstar | none found | nothing |

Also to check at build: `Missives - Bigger Trigger Box` and `Authoria - Patch - Missives Trigger Boxes` were made for the old board object; the new boards are a different object type. And MBR's main plugin carries one **new landscape record**, which is unusual and matters because your Synthesis Worldspace output rewrites all landscape.

### 4.5 Other notes
- The new boards are new records, so the **Witcher Board HD** look only stays on the extra boards (Heartland, Wyrmstooth, Gray Cowl).
- **Seasons:** the author's Seasons patch covers it (seasonal plants on two boards, no snow shader on lanterns).
- **Requiem:** 9 new board containers, no balance values. Nothing to patch.
- **New game required** (author's warning). You test on a new game anyway.

---

## 5. Phase 4 - gameplay mods
See section 6 for Every Crumb Counts, Dynamic Timescale and Word Travels. They install after Phases 1-3 so problems are easy to tell apart.

---

## 6. Camping and follower check (extra thorough, as asked)

### 6.1 Fight With Me 0.6.0 (followers)
- **The new settings file resets three party-order keys to the numpad** (Attack 72, To me 77, Hold back 75). Your numpad is reserved for Spell Hotbar. **Re-apply: battle plan = Home (199), all four party orders = 0, overhead key = 0.**
- Good fix for you: followers no longer draw weapons at every enemy sighting when Auto battle is off.
- New **Skald** role needs "Paths of the Companion" 1.2 (not installed, optional): https://www.nexusmods.com/skyrimspecialedition/mods/196635
- Walk With Me 0.3.1 stays as is. Shared menu themes wait for a future Walk With Me update.
- No plugin, no records. Nothing for Requiem, Seasons, UBE/HIMBO or Eleonora.

### 6.2 SkyTimber 0.3.6 (camp firewood)
- Campfire and Brushwood Fuel recipe plugins are **unchanged** from 0.3.5. Only the main plugin changed (record fixes).
- New optional **wind felling** uses live wind including Dynamic Wind. It is **off**. Leave it off until the rest is tested.

### 6.3 Every Crumb Counts (food for you and followers)
- Tested by its author on **1.6.1170**, your exact version. No plugin, no scripts; it works in memory after Requiem's output loads.
- **Risk for camps and fairs:** any outdoor place without a named location counts as "wilderness" and keeps only 10% of placed food. That would strip **Wanderer's Fair stalls, Holidays/Saturalia stands, Khajiit caravan camps and follower camps** (Kaidan's camp and similar).
- **Fix:** I build a places list (`location_overrides`) for those spots before first launch, then check the mod's log after your first run to catch any I missed.
- **Safe already:** your own items, anything you drop at camp, your houses, merchants, innkeepers, raw meat from hunting, harvestable plants.
- **Followers:** you run SunHelm Follower Needs, so followers eat too. Less loot food means more hunting and buying for the whole party. **Recommended preset: Light** to start (dungeons keep 25%, bandit camps 40%). Default and Harsh are one reinstall away.

### 6.4 Dynamic Timescale - Remade (camping pace)
- All requirements are installed (MCM Helper, Papyrus Extender, Engine Fixes, FormList Manipulator, Skyrim Souls RE). No clashing timescale mod is installed.
- **Requiem sets time speed to 10.** This mod's defaults override that: 6 indoors, 12 outdoors, **24 in the wilderness**, 3 in dialogue.
- **Why that matters for camping:** SunHelm hunger, thirst, tiredness and cold, follower needs, Campfire fuel burn and torches all run on game time. At 24 in the wilderness they drain **2.4x faster than today** while travelling and camping.
- Below 6 the author warns NPCs can stall at doors and on paths. That would hit followers and Walk With Me first.
- **Recommended starting values:** indoors 8, outdoors 10, wilderness 12, combat 6, dialogue 6, crafting 10, autosaves off. I ship these as a small Authoria settings mod so every new game starts with them.
- Time Flies stays; the author lists the two as compatible.

### 6.5 Word Travels (friends and followers)
- **Followers never gossip.** The script skips anyone who is a player teammate or in the follower faction. Kaidan, Inigo, Lucien, Auri, Gore, Remiel, Xelzaz, Val Serano, Flint and Serana all count while travelling with you.
- A **dismissed** follower can act as a friend. They have unique voices, so their lines would be subtitles only. I will check at build whether to exclude them.
- Friends only walk up when one is nearby and you are not in combat, so nothing happens at a wilderness camp.
- Voiced for 12 vanilla voice types. **Voice-type check owed** (install checklist): NPCs you re-voiced with IVBOS may play these lines silent with subtitles.
- It talks in towns and inns, the same places as your banter "not now" rule. Test item.
- Requirements present. "Estates of Skyrim" is optional and not installed.

### 6.6 Responsive Grounds (followers, horses, crowds)
- Every NPC, follower, horse and creature kicks up particles. Your fair loads up to ~211 actors. **I will set a particle cap in its settings** and you check fps at the fair.
- Dynamic Wind, DTD and Rain Splashes (all installed) are its recommended partners.
- Leaf lists are keyed to ground textures. I will check they do not throw leaves on Seasons snow.
- **Installer picks (default in this plan): Riften leaves = Mixed, Green leaves = Mixed.**

---

## 7. Required integration steps per mod

| Mod | Requiem | Seasons | Eleonora voice (DBReV) | HIMBO / UBE |
|---|---|---|---|---|
| Buglife | keep ingredients (merge patch) | winter rule (merge patch) | none: no dialogue | none: nothing worn |
| Missives Boards Redone | nothing to balance; Quest Edits check | author's Seasons patch | none new (boards only); re-check DBVO Fix - Missives after Quest Edits | none |
| Word Travels | none | none | **YES: roughly 1,100 player answers. Big job, own estimate, GENTLE MODE.** | none |
| Tentacle Combat | none (vanilla damage, capped) | none | none | none |
| Dynamic Timescale | overrides Requiem's time speed (our settings) | none | none | none |
| Every Crumb Counts | runtime only, after Requiem output | none | none | none |
| All DLL-only mods | none | none | none | none |

---

## 8. Order of work and rough size

| Phase | What | Size |
|---|---|---|
| 0 | MO2 + game closed, check selected profile, back up the 4 profile files | tiny |
| 1 | Simple installs and updates (section 2) | small |
| 2 | Buglife swap + merge patch + winter scripts | medium |
| 3 | Missives Boards Redone (after you re-download) | **large** |
| 4 | Every Crumb Counts places list, Dynamic Timescale settings, Word Travels install | medium |
| 5 | Eleonora lines for Word Travels | **large, separate OK** |

Before any load-order write I show you the exact slot list for approval. All four profile files are edited together (modlist, plugins, loadorder, plugingroups).

**Tools for you to run afterwards (I never run these):**
1. **Synthesis - required before the first launch** (Wings in the Wild is a master of the Worldspace output).
2. **PGPatcher** - new board meshes should get your PBR textures.
3. **Reqtificator** - not strictly needed by this batch; run it if you want the output fully current.
Not needed: Pandora, BodySlide, DynDOLOD, grass cache.

**Test on a new game:** forest at night (fps, lights, winter = no bugs), each hold's board, the fair food stalls, a night of camping with a follower (needs drain, fire burn time), Home key battle plan, a tree felled near bugs, talking while seated.

---

## 9. Answers needed

1. **Profile:** AZURITE test only, or also DEEEZ NUTTZZZ? (This plan assumes AZURITE.)
2. **Wings in the Wild:** OK that a few Wings-only spots lose critters?
3. **Every Crumb Counts preset:** Light (recommended), Default or Harsh?
4. **Dynamic Timescale values** in 6.4: OK, or your own numbers?
5. **Conversation camera auto-filming of NPC talk:** keep OFF (plan default) or try ON?
6. **SkyTimber Config preset:** keep your settings (plan default) or apply the heavier preset?
7. **Responsive Grounds leaves:** Mixed/Mixed OK?
8. **Word Travels Eleonora lines:** go ahead later with its own estimate, or install unvoiced for now?
9. **Time Flies files:** they match what is installed. Did you mean a different file?
10. **Downloads for you:** MBR main 1.2.4 + updated patches, Quest Edits (112095), CotN Winterhold patch, Riften Light Removal.

---

## 10. Progress and answers (updated 11 Nov, later the same day)

**Phase 1 DONE (AZURITE only, on disk, untested in game):** SkyLine, Smooth Lip Sync NG, Responsive Grounds (Mixed/Mixed), DTD Bloodpool Patch, Fight With Me 0.6.0 (keys re-applied, 0.5.0 off), SkyTimber 0.3.6 (+ SkyParkour patch, as before), Conversation Camera 1.5.5 (auto-film off), Apocrypha Tentacle Combat (`TentacleCombat.esp` after `Whispering Tomes of Apocrypha.esp`). Backups: `C:\1. AUTHORIA\_backups\2026-11-11 - phase1 batch`.
**SkyTimber Config preset APPLIED** on user's say-so (12 values; 0.3.6 defaults backed up as `SkyTimber.ini.036-defaults.bak`).

**Answers from the user:**
1. Profile: **AZURITE only.**
2. Wings in the Wild: **remove; no doubled spawns wanted.**
3. Every Crumb Counts: **gentle/moderate, seasonal** -> Light base + our seasonal build. See `notes/gameplay-and-mods/EVERY-CRUMB-COUNTS-SEASONAL-ASSESSMENT-20261111.md`.
4. Dynamic Timescale: **outdoor travel should feel much faster than anywhere else, but not "eat and sleep every five minutes".** Proposed: indoors 8, towns/outdoors 10, wilderness 20, combat 6 / 8 / 10, dialogue 6, crafting 10. Awaiting OK.
5. SkyTimber preset: **apply** (done).
6. Word Travels Eleonora lines: user asked for an explanation (given in chat). Decision pending.
7. Time Flies: no new file intended; user asked how it works (explained in chat).
8. Buglife extras: **only what is needed.** None of the optional extras are required.

## Phase 3 as built (2026-11-11, AZURITE, untested in game)

- Installed: Quest Edits for Unique Missive Boards 1.1.2, Missives Boards Redone 1.2.4, Solstheim Addon 1.2.2, Seasons Patch 1.2.2, Immersive Interactions FLM 1.2.2, CotN Falkreath Patch 1.2.3 (ESP) + Gonzah addon, BOS patches (CotN Winterhold 1.2.3, Riften Light Removal 1.1, Grand Solitude 1.1), Mihail Crows addon, JK Raven Rock patch.
- Not used: Headhunter Missives Replacer ESP (older than installed Headhunter 1.59), Notes Retexture Darkened patch (plain Notes Retexture installed), Grand Solitude ESP 1.0 (BOS version used).
- `Authoria - Patch - Missives Boards Redone.esp` (light, 168 overrides): 126 quests from SRC_ERS_Missives + 39 from Authoria - Patch - SRC - Headhunter Missives, each with the Quest Edits MissiveBoard alias conditions; plus Winterhold board ref 0094B2:Missives.esp from MBR (the old COTN Winterhold Missives patch must stay on for Authoria - Landscape - Winterhold.esp and would revert the board).
- Unticked: COTN Falkreath - Missives patch.esp, Grand Solitude - Missives patch.esp, JKs Raven Rock - Missives patch.esp.
- Backup: `C:\1. AUTHORIA\_backups\2026-11-11 - phase3 missives boards redone`. Error check: 0 findings on all 8 new plugins.
- Owed: Synthesis rerun, then a new-game look at every board (Morthal and Whiterun for clipping with city mods; Winterhold position).

## Wayfarer camping as built (2026-11-12, AZURITE, untested in game)

User intent: Wayfarer (Nexus 197492) is the main camping system; Campfire stays as a hidden base for it and for the fun tents (Utenlands, Ash Nomad, Khajiit Has Tents, Kaidan tent, Follower Campfire Tents). Nothing retired.
- Installed: Wayfarer framework 3.1 (LazyCamping.dll, Address Library), Campfire Addon 3.0, Ash Nomad Addon 2.3, plus `Authoria - Wayfarer Integration` (FLM ini: LZC_Tub added to Dirt and Blood's Dirty_ListofWaterfalls256 so the tub counts as water).
- Slots: framework + Campfire Addon after `Requiem - Campfire Weapons and Armor Redone.esp`; Ash Nomad Addon after `Ash Nomad - Campfire Addon.esp`. Mods above `Utenlands Nordic Tents - Campfire Addon`. Backup `C:\1. AUTHORIA\_backups\2026-11-12 - wayfarer camping`.
- Verified: fire base is vanilla Campfire01Burning (035F49), already on Campfire heat lists; DLL registers camp tents as Campfire tents (Frostfall shelter); Campfire Addon blanks only Campfire's own 18 fur/leather tent recipes and guts `_Camp_VendorQuest` (wins over Requiem - Campfire, so Campfire vendor stock stops); no LZC_ script name clashes; 0 dangling refs.
- Known limits: grass clearing cannot work (GrassControl.ini Extend-grass-distance + Only-load-from-cache); no Requiem patch needed (kits are MISC, tanning rack recipes); Ash Nomad Addon overrides NPC DLC2SiltStriderMerchant, won by Requiem for the Indifferent until the Reqtificator is rerun.
- Owed: Synthesis, Reqtificator, in-game test (set up camp, Frostfall warmth, tub wash, followers sleep, skill trees via sneak-activate fire).

## Horsepower 1.2.0 -> 1.3.0 (2026-11-12, AZURITE, untested in game)

- Replaced contents of `HorsePower - Modernized Horse Riding` and `HorsePower - Pandora Cache` in place (old copies + profile files in `C:\1. AUTHORIA\_backups\2026-11-12 - horsepower 1.3.0`).
- `Horsepower_Ragdoll.esp` removed from plugins/loadorder/plugingroups: 1.3.0 does ragdoll in the DLL (no dependents).
- New ini defaults taken (grazing, horse attacks on shout key, sprint-jump knock, brake, slope slide all on). New `Horsepower_Feed_DISTR.ini` (SPID spell to horses).
- Checks: 0 dangling refs in Horsepower.esp, Fall Damage and `Authoria - Patch - IHSS - Horsepower.esp`; DLL 1.3.0 uses Address Library; no other enabled mod overwrites its behaviour files.
- Owed: Pandora rerun, in-game ride test.

## Skills of the Wild 2.18 as built (2026-11-12, AZURITE, untested in game)

- Installed: `Skills of the Wild` (SkillsOfTheWild.esp, light, after SunHelmCampfireSkill.esp, group Gameplay - Late Loaders) + `Skills of the Wild - Inventory Injector Patch`. Mods above `Authoria - Wayfarer Integration`. Backups in `C:\1. AUTHORIA\_backups\2026-11-12 - skills of the wild`.
- User choices: compass stays locked until the Wayfarer perk (small compass widget expected to stay; in-game check). Map-item-to-open-map idea = wanted "maybe", offered as a later Authoria add-on.
- Horses: SOTW casts SpeedMult on the ridden horse (-20% with no perk, then +12/24/38/50%). Nexus "Horsepower - SOTW Horse Speed Patch" NOT used (it loses to `Authoria - Patch - Requiem - Horse Power.esp`). That Authoria patch edited: Horse_Sprint_MT ForwardRun/ForwardWalk 800 -> 670 (so ~535 / 670 / ~1000). Jump perk resets fJumpHeightMin to 76 on dismount = the only value in the order, fine.
- Toggle Compass Hotkey patch not used (mod not installed). Vel'dun UI wins Interface/skyui/mapmarkerart.swf over SOTW.
- Requiem: effect magnitudes reviewed (carry +10/20, speed +10/20, 15-30 point 3-minute food buffs, companion buffs); nothing out of line, no patch written. Reqtificator rerun owed.
- Checks: 0 dangling refs; no loose script name clashes (69 pex).
- Eleonora: 8 player lines owed (Let's ride! / Here, have some food! / Hungry? Here, take this! / Who deserves a treat? You do! / Alright, let's go! / How do you feel about the name... / Stay here, I'll be back. / Shoo, shoo! Go away now!). Voice run NOT started.
- 2026-11-12 Eleonora for Skills of the Wild DONE: 8 lines voiced in gentle mode (0 QA flags), wavs in `C:\1. AUTHORIA\Notes and Files\ELEONORA LINES\13 - SKILLS OF THE WILD`, 12 fuz (all with lips) in `mods\Eleonora DBReV\Sound\DBReV\eleonora\SkillsOfTheWild.esp`. Scripts: `tools\eleonora-sotw` (plan.json, mk_script.py, make_voice.py, install_dbrev.py). Not in the public FOMOD.

## Parked items, 2026-11-12

- **Authoria - Regional Maps (built + enabled, AZURITE, untested):** mod `houseCARL - Authoria - Regional Maps`, light plugin `Authoria - Regional Maps.esp` after SkillsOfTheWild.esp. 4 MISC maps (000800 North: Haafingar/Hjaalmarch/Pale/Winterhold; 000801 West: Reach/Whiterun/Falkreath; 000802 East: Eastmarch/Rift; 000803 Solstheim), 150 gold, weight 0.5; quest 000804 (start game enabled, SEQ written) with script `AuthoriaRegionalMaps` (source also in `tools\regional-maps`). On MapMenu open: finds region from the hold location (last known region in wilderness), closes the map and notifies if the region's map is not carried. Other worldspaces open freely. Maps added once at runtime to LItemMiscVendorMiscItems75 (0009AF0A). Known: map flashes open before closing. Backup `_backups\2026-11-12 - regional maps`.
- **Town crier:** user confirms horn, then nothing. Dialogue check on TCWhiterunProclamation clean (93 topics). Whiterun QF trace script now logs "cry N ended after X s" + crier voice type/distance/3D (pex in the houseCARL crier patch mod, old pex kept as .bak-20261112). ~6 s = speech phase skipped; longer = silent playback (audio path). Next: read Papyrus log after the user's next Whiterun test.
- **Word Travels voice (heavy mode, user chose):** `tools\eleonora-wordtravels` (prep.py -> plan.json 1,088 lines, make_voice_heavy.py <shard> 3, merge_manifest.py). Wavs in `Notes and Files\ELEONORA LINES\14 - WORD TRAVELS`. Install target: `mods\Eleonora DBReV\Sound\DBReV\eleonora\WordTravels.esp\dbrev_line_<8 hex>.fuz`.
- Silver-Blood Inn freeze: user has not been back; still parked.
- 2026-11-12 08:20 after the user's tool runs (Pandora 07:34, Synthesis 07:43, Reqtificator 07:50, PGPatcher 08:13): all 165 Missives quests now win with the 15-row board conditions; Requiem for the Indifferent includes the Ash Nomad merchant edit. Word Travels voice INSTALLED: 1,102 fuz (1,088 lines, all with lips) in `mods\Eleonora DBReV\Sound\DBReV\eleonora\WordTravels.esp`. PGPatcher run again unticked `Authoria - PG Output - PBR` and pruned PGPatcher.esp/PG_1.esp; it now also writes PG_2.esp (new in AZURITE; masters include Authoria - Seasons - Angi.esp + PGPatcher.esp). Restore awaiting user OK. (TomatoRim PBR - Northern Roads + Riften Road No Plaza Brick being off = user's own choice 11-12.)

## Updates 2026-11-13 (AZURITE, untested in game)

- Better Facial Animations 4.3.2 -> 6.1.0 Full Sentiment (FOMOD choices: independent GPU route, gpu0 for both models, FaceModel quality, EmotionModel full, vanilla emotions/player/prepare-early/khajiit/argonian/tongue/gaze/logging on, potato off). 12 tuned values carried from the old ini into the new one (sentiment x2, gaze 2, voice emotion 2, female + player brow/eye/cheek strengths). DLL 6.1.0.1 lists 1.6.1170.
- Swimming Extensions 1.0.1 -> 1.1.3; SkyParkour v3 3.5.4 -> 3.6.8 (scripts + Seq removed by design; settings now SKSE Menu, ini in Authoria - MCM and INI Settings still used).
- New: `Swimming Extensions - PCHT Patch` (SwimmingExtensions - PCHT Patch.esp after SwimmingExtensions.esp; overrides SNDR _BreSprint/_BreExhaustion of PC Head Tracking, untouched by the Authoria PCHT patch).
- Backups: `_backups\2026-11-13 - bfa svimex skyparkour` (old mod folders), `_backups\2026-11-13 - swimming pcht patch`. Tool: scratchpad b13_update.py. Pandora rerun owed.

## Sorceress Modular Addon + Skyrim Delirium (2026-11-13, AZURITE only, untested)

- `Ufok Sorceress Attire - Modular Addon` 1.5, Clothing option (Pants + Panty, slot 49). Above `Ufok Sorceress Attire - PBR 4K`.
  `ufokSorceressModular.esp` after `ufokSorceress.esp`; `ufokSorceressModular UBE patch.esp` after `ufokSorceress UBE patch.esp`.
- UBE build (all sliders zero, source + BODYTRI) by `_tools\bodyslide-build\bsbuild.py` into
  `Authoria - Bodyslide Output - UBE\Meshes\!UBE\ufok\TSorceress\pants_*/panty_*` (+ .tri). No 3BA build (main set has none either).
- Requiem: `Authoria - Reqtificated - Sorceress Attire.esp` extended: both pieces Value 60 -> 10, ClothingFeet keyword removed.
- Skirt B NOT installed (it builds to the same `skirt` output, so it replaces the current skirt). User chose to keep the current one.
- `Skyrim Delirium` 2.1.1 (Nexus 196333), DLL only, defaults, above `Precision`. VioLens + JellyFishFP dagger killmove left ticked
  (`Requiem - VioLens.esp` depends on VioLens; Delirium's bNoKillMoves=1 turns killmoves off). Untick only if a killmove still plays.
- Backup: `_backups\2026-11-13 - sorceress modular and delirium`. Owed: Reqtificator, Pandora (from the morning updates), in-game check.
