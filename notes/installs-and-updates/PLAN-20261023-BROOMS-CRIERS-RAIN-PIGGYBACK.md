# Batch 2026-10-23 (evening): Immersive Magic Brooms, Skyrim Town Criers, Rain Splashes, PiggybackRide

Profile written: `DEEZ CS NUTZ - PICTA` (the selected profile). Every new mod folder is also registered DISABLED in the other eight profiles so nothing drops below the outputs. Backups: `profiles\*\*.bak-brooms-criers-20261023`.
Every new plugin is ESL-flagged. PICTA stays at **249 / 254** full plugins.

## Installed (mods\)

| Mod folder | Source | Where (modlist neighbour) | Plugin and load-order anchor |
|---|---|---|---|
| Immersive Magic Brooms | 74847 v2.0 | above Immersive Flying Books | FA03MagicBroom.esp after `ImmersiveFlyingBooks - JKEEKArcadia Patch.esp` (group Visuals - Cities and Towns) |
| Immersive Magic Brooms - My Tweaks by Xtudo | 171369 | above the base | replaces FA03MagicBroom.esp: no world tomes except Hall of Attainment, no hover name, USSEP carry-overs |
| Immersive Magic Brooms - HPP patch by Xtudo | 171369 | above the tweaks | high-poly broom mesh (works without High Poly Project) |
| Immersive Magic Brooms - LOTD patch by Xtudo | 171369 | above the HPP patch | FA03LOTDBroomPatch.esp after FA03MagicBroom.esp: brooms in the museum and on the Dev Aveza |
| Rain Splashes SKSE | 186404 v1.1.1 (DLL 1.2.0, Address Library) | above Wet and Cold SE | no plugin |
| Skyrim Town Criers | 156867 v1.7.0 | above A new Debt Alternate Routes (Quests - Vanilla expansions) | towncriers.esp after `Unmasking Sybille.esp` |
| Skyrim Town Criers - Alternate Start | 156867 v1.2.0 | above the criers | `towncriers - alternate perspective.esp` after towncriers.esp (blocks dragon/Helgen cries until the main quest starts) |
| Skyrim Town Criers - HPH | Highpolyfication - Misc 174600 v2.1, criers folder only | above the AP patch | `towncriers - HPH.esp` after the AP patch. None of the other 32 Highpolyfication targets are installed. |
| PiggybackRide | 194011 v4 (3.0.0) | above Piggyback, above Offset Movement Animation (ENABLED later the same evening) | PiggyBackRide.esp (light) after `Precision.esp`, group Essential - BugFixes. Needs a Pandora run. |
| Piggyback | 186556 v1.2.2 | below PiggybackRide | SKSE DLL (Address Library) + Piggyback.pex; pairing check: all 11 natives load. |

Skipped: Sweeping Organizes Stuff patch (SOS is not installed). The original LOTD broom patch (archive 04) is superseded by Xtudo's.

## Patches written (houseCARL, all light)

1. **`Authoria - Patch - Requiem - Immersive Magic Brooms.esp`** (folder `houseCARL - ...` above the IDE Dawnguard Vigilants patch folder; plugin right after `Authoria - Master Patch - Container Merge.esp`, group Authoria - Master Patches, the same slot pattern as the Everdamned Requiem patch - it has to beat the Container Merge or the vendor tomes are lost).
   Requiem (Magic Redone, Novice Conjuration): Animate Magic Broom BaseCost 50 / ManualCostCalc / ChargeTime 0.25 / HalfCostPerk REQ_Conjuration_Mastery_000; Deanimate 25 (no comparable exists, half of Animate, stated assumption); both MGEF MinimumSkillLevel 0; tomes 200 / 100 gold (utility-summon band). Comparables read live: Conjure Spirit Wolf 100, Bound Dagger 100, Conjure Swarm 50.
   Tomes added (1 each, Add on the live winner) to the Requiem vendor chests of Farengar, Sybille, Wylandriah, Madena, Wuunferth, Falion, Calcelmo, Urag and Neloth. **No LOTD vendor can sell tomes** (Darnette = fossils only, Varicio = fate cards only, the Explorer's Guild quartermaster excludes the VendorItemsSpells list), so "in LOTD" = the museum brooms from the LOTD patch. `Requiem for the Indifferent.esp` currently wins those chests: the additions show after the Reqtificator re-run.
2. **`Authoria - Patch - Mirele - Brooms and Flying Books.esp`** (after `Sonders_Mirele_Bismath_BathxEVG_Addon.esp`, group Quests and Newlands - Houses). Two sweeping brooms (Parlor 300,-171,-16 and Arcane Vault 1600,3600,256) and three Apocrypha flying books at scale 0.6 (Parlor above the seating group, Vault, Bedroom). The CELL parents are lean hosts, so the plugin deliberately loads BEFORE `Lux - Mirele Bismath Reborn.esp` and the bridge fix; verified Lux still wins all three cells' lighting. **Positions are unseen: in-game check owed** (a broom stuck in furniture = move it).
3. **`Authoria - Patch - Skyrim Town Criers.esp`** (after `towncriers - HPH.esp`, group Quests - Vanilla expansions; masters incl. Holidays.esp and RovanMarketStall.esp).
   - 4 criers: DefaultOutfit = LOTD `DBMBardOutfit01` (Bard Tunic + boots; HIMBO male mesh from the LOTD 3BA/HIMBO patch, UBE female ARMA `DBMBardTunic01_UBE` + `!UBE` mesh already exist), Class = Bard on Varen, Irgnar, Tabelle (Amara already was). Requiem: named non-combatants, fixed low levels kept, nothing else touched (Reqtificator stamps the RFTI set). HPH heads preserved (patch builds on the HPH winner; facegen check clean).
   - 27 new scenes + 1 test scene = 28 (7 per city) with 56 lines x 2 responses = **112 new cries** (all voiced, all with lips, 0 QA flags) wired into each city's `SceneArray` quest property. Topics per city: Wanderer's Fair (gate is west of Whiterun on the Rorikstead road), Holidays (scene gated on `_WetHolidayIsHoliday == 1`), Mage Towers of Skyrim, Dark Watchtowers, Dragonborn Gallery, Bards College / Bards Reborn, Rovan's stall (gated on `rms_ActiveStallCount >= 1`), Bruma / Pale Pass. Topic EditorIDs are `ATC_<City>_<Topic>` (<= 15 chars so the voice file name is safe).
   - Dialogue validator: 0 findings in the new records (the 5 warnings are the mod's own curly quotes).
   - Voices: OmniVoice cloning each crier's own ElevenLabs voice (reference clips decoded from the mod's fuz: `_tools\town-criers-20261023\refs.json`), 3 takes per line, Whisper/pitch QA picks; encoded with xWMAEncode + FaceFXWrapper lips + BmlFuzEncode into `mods\houseCARL - Authoria - Patch - Skyrim Town Criers\Sound\Voice\Authoria - Patch - Skyrim Town Criers.esp\<VoiceType>\<Quest>_<Topic>_00<id>_<n>.fuz`. Listening copies: `Notes and Files\TOWN CRIER LINES\`.

Scripts kept in `_tools\town-criers-20261023\` (content.py = the lines, gen_voice.py, build_fuz.py, prep_refs.py, place_*.py).

## Integration checklist

- Eleonora / DBReV: criers have **no player prompts** (0 INFOs with a prompt) - nothing to voice.
- HIMBO / UBE: Bard Tunic covered in both lanes (see above). The UBE Converter output still needs its usual re-run so the two women pick up the UBE race/ARMA like other NPCs.
- Requiem: brooms (magic + vendor placement) and criers (NPC) patched; broom actor itself is an invulnerable level-1 non-combatant, left alone.
- Seasons: not applicable (interiors, NPCs, city markers).

## Owed (user runs)

Reqtificator (vendor chests + crier NPCs), then the usual chain already owed from the morning batch. Pandora (PiggybackRide + Offset Movement Animation). In-game: Mirele broom/book spots, a crier in each city (outfit, a new cry), buy the broom tome from a court wizard.

## Reqtificator note (same evening)
The user's first Reqtificator attempt stopped on "DynDOLOD.esm has unsorted masters". MO2 had re-sorted the master block on launch (masters-first enforcement; it also pushed the Green Den / Snazzy esps out of the master block to the head of the normal block). Per the standing rule the Reqtificator runs with `Authoria - Dyndolod Output` UNTICKED anyway (DynDOLOD is regenerated last), which also removes the complaint.

## First-cry fix (2026-10-24)
In-game clip of Tabelle idling in the Whiterun market; Papyrus log at 08:33:21 (and Riften 08:49:23): `cannot start scene because its parent quest was not running` from the mod's own quest fragment. Cause: the crier's idle line starts the proclamation quest and sets stage 0 in one go; the start-up stage starts a scene before the quest is flagged running, so the FIRST cry per city per save is lost and the crier goes back to sandboxing (idle chatter timer 10-20 s). Not caused by the patch (quest override delta = SceneArray only; the 28 new scenes match originals field for field).
Fix: `Authoria - Patch - Skyrim Town Criers.esp` now flags the four proclamation quests StartGameEnabled (+ AllowRepeatedStages kept) and ships `SEQ\Authoria - Patch - Skyrim Town Criers.seq` (4 quests) so they start on loading the existing save. Expect one harmless "parent quest was not running" log line per load. Plugin still ESL. Holiday / Rovan-stall scenes stay scene-level gated: a pick on the wrong day is one silently skipped cry (2 in 40).
