# In-game fix list 22 Oct 2026 - state

Source: user's test session 22 Oct (list also in Desktop\WHAT TO TEST.txt section I). Profiles: PICTA + HPH.

## Done
- 2. Guard helmet idle: `05-settle-helmet.hkx` (male+female) moved out to
  `mods\NPC Idle Animations (OAR)\_removed (helmet idle)\`.
- 3. Malignis mix: `user.json` beside both NPC Idle Animations OAR submod configs = full config + OAR `Random`
  < 0.5 (Local, reset on loop) -> new guard/bandit idles play ~half the time. Malignis replaces mt_idle,
  the new pack replaces mt_idlelookingb, so they never overrode each other.

## Findings, not fixed
- 1. Ride Along (mod `Ride Along - Horse Riding Companion`, RideAlong.esp ESL FE:1604, DLL internal v0.4.0):
  RideAlong.log: topics found, but "Ride: 0 of 0 lines pass (offset 424 ...)" for all 4 topics at runtime,
  while the plugin has 16 INFOs per topic and nothing overrides them (houseCARL info_order: single plugin).
  Only one copy of the DLL/esp exists. Cause unknown - something in the setup leaves the topics with 0 INFOs
  at runtime. Workaround told to user: K key while mounted. Next: test with a minimal setting (DialogueEnabled),
  check other SKSE dialogue hookers (DBReV, Fuz Ro D-oh, Liita, Dynamic String Distributor), ask on the mod page.
- 4. Faces: Ria / Carlotta / Taarie = GMS (UBE YI GMS) faces from NPC2 output `Authoria - Output - NPC Appearances.esp`
  (mod `Authoria - NPC Merge`). The GMS pack's own skins: Ria's skin uses `CarlottaValentia_SkinTexture`
  (Eidolon\Carlotta Valentia\!UBE\Body\femalebody_1_d.dds) - authored that way in GMS. Facegen provenance clean.
  So the seam is face-vs-body skin tone inside the GMS look. Options for the user: pick another look in NPC2 for
  these three (user runs NPC2), or a patch giving them default UBE skin (test).
- Naked: Taarie's outfit FineClothesOutfit02Variant -> armor `REQ_Cloth_Fine_Body_4` 0F8715 (winner Requiem.esp,
  only Skyrim+Requiem touch it) uses ARMA `FineClothes02VariantAA` with no UBE race -> UBE women naked in it.
  Probably a wider UBE vanilla-outfit coverage gap: sweep every outfit worn by UBE-race women for armors without
  a UBE-race ARMA. Sybille (also naked) not checked yet.

## Still to do (user asked: small fixes 1-9)
5. Balgruuf hair/beard colour mismatch. 6. Static carriage outside Whiterun stables wrong textures.
7. Female priest robes no SMP (vanilla coats SMP was men only). 8. Fair: hated song still plays outside and inside;
stalls don't work; browse via dialogue doesn't work. 9. Marcurio's needs HUD (SunHelm Follower Needs widget?) move left.
Then 10 (big): Clothes of the Northern Folk 3BA + HIMBO + SMP + bard outfits (Lisette).

## Session 2 (22 Oct, afternoon) - results
- 5 Balgruuf: FIXED offline. Mod `Authoria - Balgruuf Beard Fix` (README inside) above TSOS; + PICTA / PICTA x Astralite / HPH,
  - elsewhere; modlist backups `*.bak-pre-balgruuf-20261022`. Cause: beard shape HumanBeardMedium04 baked near-white tint +
  Hvergelmir vanilla-path texture; 0BalgruufBeardHL pointed at a missing beardshort05_hd. Note: TSOS beard textures are
  pre-coloured brown, hair is pale+tinted platinum, so some tone gap is TSOS's authored look.
- 6 Carriage: Whiterun stable cart = ref 0DDDA4 swapped by Snazzy BOS to GM_cartfurnstatic01A_Covered01; the 10-18 Skyking
  fix (`Authoria - Skyking Carriages - Over Outputs`) wins all 22 Snazzy cart meshes, all 81 textures present. Need the
  user's screenshot / words for what still looks wrong. Side find: Snazzy Seasonal Patch inis sit in the mod ROOT, not a
  Seasons\ folder (its own page says MO2 drops the folder) - may not load. Not changed.
- 7 Female priest robes: female priests do NOT wear monk robes at runtime: Senna/Orla -> 000805:ksssl_dbgc.esp outfit,
  Danica -> Younglings patch outfit (SkyPatcher). UBE robe SMP = new rigs on UBE BodySlide meshes with the coat-smp toolkit.
  Sized for the user, not started.
- 8 Fair: barter trace 22 Oct 06:01 again BarterMenu open = TRUE (cheese stall). Topic/vendor data fine. Vanilla
  "What have you got for sale?" = JobMerchant + GetOffersServicesNow + voice; the 10-17 voice fix needs a NEW game. Song:
  per SESSION-STATE the user dislikes sung songs, wants instrumental. Asked user which song + what the stall menu does.
  Side find: Papyrus log floods with `Unbound native function "NSR_IsOn" / NSR_GlobalValue / NSR_DirectorHeartbeat`
  several times a second - some script's DLL is missing. Not investigated.
- 9 Needs HUD: SunHelmFollowerNeeds.json hudAnchorX 0.16 -> 0.02 (backup .bak-pre-hudleft-20261022). Shared by all profiles.
- 1 Ride Along: plugin data fine (TIFC 16/4/16/16, IDs 0x810+, QNAM ok, single provider). Log "offset 424/1655/1AD6/2D0F"
  = the topics' FILE offsets in RideAlong.esp, not IDs. INFO conditions: DialogueEnabled 803==1, teammate OR
  CurrentFollowerFaction, not in RideAlong faction, BackSeatEnabled 809==1, GetIsVoiceType per-voice list (16 lists).
  Cause still unknown; next = report to the author (Clyde, GPL source on Nexus/GitHub) with RideAlong.log.
- 4 Naked UBE women: FOUND. Records are clean (80 vanilla outfit armors all have UBE ARMAs incl. SkyPatcher
  armorAddonsToAdd; 146 UBE meshes present). The CNF Immersive Distribution SkyPatcher layer swaps 6 UBE women into
  CNF outfits with NO UBE ARMA: Taarie (CNFBunadSigdalPurple), Sybille + Alva (CNFValdresSanguine), Endarie
  (CNFVikingSigdalPurple), Viola (CNFVikingTelemarkBurgandy), Illia (CNFVikingNordlandGreyPurple). 8 armors, 5 body.
  Quick fix offered: drop these 6 from zzzClothesOfTheNorthernFolk.ini like the 10 protected NPCs. Scratch data in this
  session's scratchpad (ube_*.jsonl).
- 10 CNF: 387 ARMO / 596 ARMA; 210 female body meshes (139 bunad, 71 viking) + ~385 accessories; no 3BA/HIMBO/UBE
  conversion exists on Nexus (search 22 Oct). Plan + estimate given to user, waiting.
- 4 DONE (user OK): the 6 UBE women removed from CNF zzzClothesOfTheNorthernFolk.ini (5 list entries trimmed, 1 line
  commented). Backup `_backups\2026-10-22 - CNF UBE women out\`. SkyPatcher post-state verified: vanilla/Illia-mod outfits,
  all UBE-covered. Put them back once CNF has UBE versions.
- 8 Fair song DONE: user named it = "The Wanderer's Fair" (sung, about the fair). Stage + outside-show scripts now skip it
  (see mods\Authoria - Fair Companion Guard\README.md). Mod also added to HPH (above The Wanderer's Fair, backup
  modlist.txt.bak-pre-fairsong-20261022). Takes effect on load; no new game needed.
- 1 Ride Along FIXED (22 Oct): RideAlong_DialogueQuest is Start-Game-Enabled but the mod ships NO .seq, so the engine never
  loads its topics' INFOs (= the DLL's "0 of 0 lines"). houseCARL write_seq -> mods\Ride Along - Horse Riding Companion\SEQ\
  RideAlong.seq (0x01000800). Dialogue check now 0 findings. Voice types (Marcurio MaleEvenToned, Aela FemaleCommander)
  are covered by the INFO lists. Best tested on a new game. If the mod updates, re-run write_seq.
- 10 CNF prototype BUILT (Fralia's Hardanger black): see _tools\northern-folk-conversion-plan\SESSION-STATE.md.
- Session 3 (22 Oct evening, user answers via parent):
  - 6 Carriage: screenshot = CFTO Whiterun cart 0BBF69 -> Snazzy 0x02 Covered01 (our Over Outputs mesh). Canvas cover =
    shape 'Burlap', Snazzy's own textures\!!sr\clutter\carts\burlap01.dds (brown-grey, baked hoop lines), untouched by the
    10-18 Skyking graft. Wood = Skyking (10-18). Asked the user what exactly looks wrong (cover vs wood). No change yet.
  - 8 Fair stalls: user says the shop did NOT open although trace v1 said BarterMenu open at 0.5 s. Data checked fine
    (keeper, vendor faction, persistent chest in SkyrimFairSandbox). Sanguine's Trade willingness = recruiting only.
    Trace v2 installed in TEMP mod (logs every menu open/close for 6 s + polls, keeper distance/combat/JobMerchant rank).
    v1 pex kept beside it. Needs one stall activation from the user, then read Papyrus.0.log 'AuthoriaFairTrade:'.
  - 7 Priests: user wants Danica-style gowns instead of SMP. Danica = Caenarvon Cosplay Pack Gala 'Hellene' + armlet +
    wedding sandals + LFA wreath + Magecore mantle + Evg wig (all UBE-covered). Plan shown to user; nothing written.
- 7 Priests DONE (user: "different colors of hellene dress and armlets, with mantles over shoulders"): mod + ESL plugin
  `Authoria - Priestess Gowns` (6 OTFT: Hellene gown + matching armlet + Magecore mantle + wedding sandals) and SkyPatcher
  npc\zzzz. Authoria Priestess Gowns\ (sorts after zzz. Dibella's Grace). Dibella (Senna, Orla, Anwen, Hamal) Faraday pink +
  Adept; Mara (Dinya Balu) Phoenician violet + Apprentice; Divines (Silana, Esta Kailis) Athenian white + Novice; Freir
  Asgardian blue-grey + Expert; Arkay (Alessandra, Helgird, Nura, Helgen priestess) Arabian black + Master; Talos (Jora)
  Golden Order navy + Expert. All pieces UBE + 3BA + elder covered, meshes present. Post-state verified for all 13; Danica
  untouched. PICTA + HPH, plugin after [Caenarvon] Magecore.esp, backups *.bak-pre-priestgowns-20261022.
  Side find: `Authoria - SSE Port - Witchy Lore-Friendly Accessories` has NO meshes (esp only) -> Danica's wreath and all LFA
  items invisible.
- Witchy LFA (user: "witchy accessories never show in game, ophelia works"): CONFIRMED no assets anywhere - not loose,
  not in any mod BSA (scanned all), not in downloads, not on D:. Port note says "original mod supplies assets" but the
  original was never installed. Not on Nexus by that name (likely LoversLab/Patreon). Uses: Danica's wreath (000835) +
  52 Starting Kit recipes (A_SCK_WCH_*). Ophelia crowns (slot 42) lack UBE races (25 vanilla races) -> would also be
  invisible on UBE NPCs; rigid head items, just add the 16 UBE races. Options put to the user; nothing changed.
  -> User (22 Oct): will find the original Witchy LFA download themselves; leave as is. When it arrives: convert its meshes (SE + UBE races), check Danica's wreath + Starting Kit items.
- Witchy LFA FIXED (22 Oct): user supplied Downloads\drive-download-20261022T173406Z-1-001..004.zip (Google Drive dump of
  ~32 Witchy mods). Used ONLY [Witchy] Lore-Friendly Accessories SE.7z (zip 001): its Meshes+Textures (168 files, SE
  format, all skinned to head/neck/hand bones - no body refit) installed as `[Witchy] Lore-Friendly Accessories SE - Assets`
  directly below the SSE Port mod, same +/- in all 9 profiles (backups *.bak-pre-witchyassets-20261022). Its esp NOT used.
  Port esp edited in place: 16 UBE races added to all 52 ARMAs (new master UBE_AllRace.esp, which loads before it in every
  profile); backup `[Witchy] Lore-Friendly Accessories.pre-ube-races-20261022.esp.bak`. Checks: 0 errors, 52/52 ARMA UBE,
  52/52 models + 116/116 textures resolve. Danica's wreath + 52 Starting Kit items should now show.
  -> Witchy zips archived 22 Oct: D:\1. MOD STUFF\1. SKYRIM FILES\armor\Witchy accessories (Google Drive, 22 Oct 2026)\ (4 zips, sizes match, zip test OK). Downloads copies left in place.


## Fralia v4 (22 Oct, late)
User: "skirt basically the same" after v3. Checked: collider tube sits on the legs, faces outward, shape names match
the XML - the wiring was fine; the direction was not. Helga (Fuse00 Helga_Dress.xml, works in this game) uses point LEGS vs
triangle SKIRT with penetration -0.3. v4 XML built with rig_dress.helga_collision() at
_tools\cnf-convert\staged-v4\hardanger dress f.xml. NOT INSTALLED YET: Skyrim + MO2 were running. Install = copy over
mods\Authoria - Northern Folk Prototype - Hardanger Black\meshesuthoria cnf smp\hardanger dress f.xml (back up v3 first).
  -> v4 INSTALLED 22 Oct after user closed game+MO2 (v3 backed up as hardanger dress f.v3-triangle-legs.xml in the v1 backup folder). In-game check owed.

## 22 Oct late: user report
- Carlotta face GOOD (user).
- Carriage screenshot: GM_CartPassengerSTATIC_C (FE17002F, Snazzy BOS) = Furniture\PrisonerCarriage\PrisonerCarriage01Static.nif, winner
  'Authoria - Skyking Carriages - Over Outputs'. Whole wagon bleached white-grey. All textures present; Skyking diffuse is DARK
  (avg ~35-50). 6 of 7 shapes = EnvironmentMap shader, glossiness 80, spec 1, dynamic1pxcubemap_black + _m masks -> CS Dynamic
  Cubemaps reflections = the bleach. Same Skyking material was grafted onto all Animated Carriage + 22 Snazzy carts (10-12/10-18),
  so they likely all read white. Proposed: drop env-mapping on those shapes (keep Skyking d/n) or PBR Markarth wood. Waiting on OK.
- Trees not moving: DynamicWind loads fine (813 tree configs). fMinWindStrength lowered 0.2->0.12 on 10-12 (backup
  DynamicWind.ini.bak-floor-20261012); log shows a weather with 0 vanilla wind -> 0.12. Asked user whether to restore 0.2.
  -> DONE on user OK: shine_off.py set 753 Skyking-wood shader blocks (70 meshes, Over Outputs) to Default; backup
     _backups6-10-22 - carriage shine off. Wind fMinWindStrength back to 0.2 (byte-identical to the 10-12 backup; pre-change copy
     _backups\DynamicWind.ini.pre-min02-20261022). Both unverified in game.
