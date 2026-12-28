---
name: dirt-and-blood-bath-strips-player
description: "Dirt and Blood's bath strips every worn slot into Clothing[] and re-equips after the animation when 'Unequip Clothes When Bathing' is ON; starts only from the Wash Together key (N) or soap, never from water alone. NOT the user's 2026-09-05 'outfits change in water' report - the toggle was ON in Enora's saves too (save globals proved it) and the user rejected it; setting left ON"
metadata: 
  node_type: memory
  type: project
  originSessionId: 787c4fb1-e820-46f6-8b8e-61aebb5fb47c
  modified: 2026-09-05T13:31:34.597Z
---

**Mechanism (Papyrus-proven 2026-09-05, Luna, 08:23:52 stack dump):** `Dirty_CleaningYoSelf.OnEffectStart` (WadeInWater
branch) -> tweaked `Dirty_BathingQuest.PlayBatheAnimation(player)` -> `DryCustom`, with `Clothing[]` holding the worn
pieces. With global `Dirty_WashingAutomaticClothes` (0x853 in the ESL-flagged D&B esp) == 1 it UnequipItems weapons, torch,
shield and every armor in slots 30-62 (skipping `Dirty_ListofIgnoredItems` = wigs), plays the wash, then EquipItems them
back. The dirt driver logs "stage 1 -> 0 ... cleared (clean)" as the bath finishes.

**How a bath starts (all user-initiated):** spell `Dirty_CleanYoSelf` (0x82F) cast by `Authoria_WashRadiusTogether` =
"Wash Together" hotkey (49 = N, RegisterForKey in the tweak MCM); "Wash Followers" (40 = apostrophe) casts only on
followers; soap use (`Dirty_SoapCleaning` OnEquipped / `Dirty_NewSoapMethod`). `Dirty_Swimming` only removes dirt spells.
"Water Required For Bathing"=ON means a bath can only happen IN water, so it looks water-triggered but never is.

**User correction 2026-09-05: "dirt and blood never did this before" -> not the cause of the water report.** Verified with
`_tools\save-forensics\save_globals.py`: 0x853 == 1.0 in Luna's saves AND in Enora's (08-23 .ess.bak and the level-10
Enora save in DEEEZ NUTTZZZ), so the undress behaviour is identical to what they always had. I had set
`washingautomaticToggle` to 0 in both `SKSE/Plugins/DirtAndBlood/UserSettings.json` copies; RESTORED to 1 the same day
(backups in `_backups/2026-09-05 - Dirt and Blood undress off/`). The user's own diagnosis is Outfit Wheeler - see
[[outfit-wheeler-30-auto-system-inert]].

**Settings plumbing (still true):** the JSON is read by the tweak's `Dirty_Quest_MCM.LoadUserSettings` only at
`OnConfigInit` (new game, 10 s wait) or MCM Maintenance -> "Load user settings"; OnGameReload does not re-read it. Two
copies exist and `Authoria - Controller Configs` (modlist line 113) beats `Authoria - MCM and INI Settings` (line 200); they
differ (Wash Followers hotkey 40 vs 27, dirt/blood indexes, BathAnimStyle). Padborn's D-pad Left hold taps key 27, so the
non-winning copy's 27 must never become the winner.

**Why:** the trigger looks like water because the mod gates bathing on standing in water. **How to apply:** for any
"clothes come off in water" report, first ask whether a wash key or soap was used; never present the bath as the cause of a
symptom the user says is new. Related: [[oes-automatic-mode-eats-inventory]].

**2026-10-24 - animated undress added (user: "just body and boots").** Tweak's `Dirty_BathingQuest.PlayBatheAnimation` now, when ShouldAnimateBathing and IEA is installed, plays IEA's `unequipcuirass` (2.5s) then `unequipboots` (3.5s) before stripping, for player AND bathing NPCs, storing both in Clothing[2]/[7] for re-equip. IEA's own player undress globals stay 0 (so inventory unequips don't animate). Compile imports: tweak Source, D&B DVE Source, PapyrusUtil Source\Scripts, PO3 Papyrus Extender Source\scripts, SKSE, CK vanilla. Backup `_backups\2026-10-24 - bath undress anims`. Not in the DeezNutz repo. Untested in game.
