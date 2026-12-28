---
name: hayf-install-and-patch
description: HAYF Lite installed + integration patch built; Witcher horses work via engine conditions; patch must be re-verified if RFTI or NPC Appearances regenerate
metadata: 
  node_type: memory
  type: project
  originSessionId: 892c0dba-6259-4206-be89-5062055f994e
  modified: 2026-08-14T17:52:51.016Z
---

Installed 2026-08-14: "Horses Are Your Friends" (Nexus 157424) v1.2.3, **Lite/ESPFE Original variant** (masters CC Wild Horses). Mod folder `Horses Are Your Friends`, plugin `HorsesAreYourFriends_Lite.esp` right after `Wild Horses - Dialogues.esp`, all 4 profiles ([[mo2-plugingroups-must-be-updated]] four-files done, group "Quests and Newlands - Line Expansions"). Backups: `*.bak-pre-hayf-20260814` beside every profile file. Voice + facegen inside its BSAs are keyed to the exact name `horsesareyourfriends_lite.esp` — **never rename the plugin**. Plugin cap unaffected (light); full count stays 253/254 ([[authoria-full-plugin-cap]]).

Integration patch: `Authoria - Patch - Horses Are Your Friends.esp` (ESPFE, own mod folder + SEQ for the stables quest, loads **absolute last**, group "Authoria - Outputs"). Contents (8 overrides, all verified winners):
- Arivanya `014127:Skyrim.esm` = NPC-Appearances winner + HAYF pkgs `000A51` front / `000A53` end, vanilla `01BC38` dropped (HAYF's design).
- 3 BYOH player horses `00F9A8/010FBB/010FBE:HearthFires.esm` = RFTI winner + HAYF pkg `000AC8` (HAYFWHStayAtCurrentLocation) at index 0.
- Vanilla `stables` quest `068D73` = HAYF's version forwarded verbatim (it equals Requiem's + `000AC8` in the 5 stable-horse aliases).
- 3 Arivanya schedule packages = HAYF winner + AI Overhaul InterruptFlags restored (65278/65278/65270).

**Why:** without the patch, HAYF's AI packages were dead — RFTI and the appearance output override those NPCs. **Rebuild/re-verify the patch whenever RFTI or `Authoria - Output - NPC Appearances.esp` is regenerated** — it embeds copies of their record bodies.

Witcher Horse Expansion needs **no eligibility patch**: all WHE horses are vanilla HorseRace; HAYF gates on `GetPlayersLastRiddenHorse`/`IsPlayersLastRiddenMount` + `PlayerHorseFaction`, and `pu_addfaction01script` adds that faction dynamically on cell-attach. By design only the named fetch-horse dialogue (vanilla + CC mounts) excludes WHE horses; the generic "call the last horse I dismounted" covers them. Hotkeys verified safe: 0 input-API hits across all 310 pex scripts; HAYF ships no DLL/MCM ([[smp-cloaks-groups-and-coverage]] unrelated). HAYF packsaddles = slot 45; WHE skins = 30/60 — no slot clash.

SADDLE FIX 2026-08-14 (vanishing saddles on owned horses): WHE horses wear naked skins + saddle as an EQUIPPED outfit item; Horse Whistle Key makes the 3 vanilla saddles PLAYABLE (its crafting feature — load-bearing, do not revert), and playable equipped saddles get stripped from player horses at runtime. Fix in the HAYF patch: 3 new NonPlayable clone ARMOs (`Authoria_HorseSaddleWorn` 000800, `...ShadowmereWorn` 000801, `...ImperialWorn` 000802 — vanilla shape: HorseRace, slot 45, Clothing, flags 4) and the 3 vanilla saddle OUTFITS (060798/109C3E/0409BC) re-pointed at the clones. HWK's playable 060797/109C3D/040975 untouched. Already-spawned horses need console `resetinventory` once. If a HAYF-dialogue-equipped saddle ever reverts to the standard clone on reload, that's the outfit re-eval fight — iterate then.

CC `Horse Whisperer` quest override in HAYF is content-identical to [[authoria-hotfix-delta-backup]]-era `Authoria - Papyrus - Base Misnatch - CC Wild Horses.esp` winner — no conflict. Reqtificator re-ran 2026-08-14 and was VERIFIED: new RFTI covers HAYF's NPCs/containers (Glonjar, Thogull, saddle dogs, barrels), patch still wins all 8 records, and patch-vs-new-RFTI diffs show zero drift (horses differ only by the intended `000AC8` package; Arivanya's Requiem perk/effect layer identical). In-game testing still pending.

**2026-10-17 - the stripper identified.** The runtime saddle removal is Horse Whistle Key's `eeeHorseSpellScript.CheckSaddle()`
(outfit != naked AND exactly one part AND part has `ArmorHorseSaddle` -> SetOutfit(naked) + AddItem(saddle)); re-equip lives in
`OnItemAdded` behind the `Saddles` global, and the user's settings keep `bSaddles = 0`, so horses end up bare. The NonPlayable
keyword-less clones work because the keyword test fails on them. Planned fix: gate CheckSaddle on the toggle (see
[[sc-horses-switch-plan-20261014]]). Thogull's skin uses the vanilla body path with vanilla-UV textures - re-point when the body
mesh changes.

**2026-10-17 SC Horses switch changed this patch** ([[sc-horses-switch-plan-20261014]]): Witcher master gone; the 3 BYOH NoRespawn horses re-pointed to SC skins (00F9A8 -> 08650E, 010FBB -> 08650F, 010FBE -> 08650D); the 060798 HorseSaddleOutfit override REMOVED so Equestrian's 3-part saddle outfit wins. The August stripping is now stopped at the source by `Authoria - Papyrus - Horse Whistle Key Saddle Gate` (CheckSaddle gated on the HWK Saddles toggle, user has it 0). Thogull's skin and the follower saddle AA moved to the post-output `Authoria - Patch - Equestrian.esp`, which needs the same re-verify after RftI / NPC Appearances regenerate.
