---
name: essential-stay-down-bleedout-deadlock
description: "Follower stuck in bleedout (Ashe 2026-09-08) = Requiem 'Essential Stay Down' GMSTs + a downed actor whose IsInCombat never clears after the last enemy dies; MFO.log [sense] lines are the per-follower IsInCombat probe; revive = stopcombat or the mod's own Ashe Plug on activate"
metadata:
  type: project
  modified: 2026-09-08
---

**Case (2026-09-08, DEEZ CS NUTZ - PBR, Luna level 2, Loreius Farm poachers):** Ashe went down ~11:17:10,
Kaidan/player finished the last poacher 11:18:10, player combat ended 11:18:15 (CombatMusicFixNG removemusic),
Kaidan's MFO [sense] lines stop 11:18:07 - but Ashe's continue every 3 s with `foes=0` until the game was
closed at 11:23:17, through a fast travel at 11:20:30. She never stood up.

**Why that log line is proof:** MFO `Scheduler.cpp` emits `[sense]` only when `f->IsInCombat()` is true
(and alive/enabled/mfoEnabled); `foes=` counts live, non-lost targets of the follower's own combat group
(`CombatSense.h`); `confidence = 0.6*hp + 0.2*st + 0.2*mg`, x(0.90-0.135*foes) in combat, floor 0.15
(`Confidence.h`) - so confidence ~0.2 with foes=0 means health ~0 = down. MFO.log is therefore a free
per-follower combat-state and health probe; no source is on disk, fetch raw.githubusercontent.com/marthofdoom/MFO.

**The deadlock:** `Requiem - Essential Stay Down` (EssentialStayDown.esp, file from Nexus 42633
"Requiem - small tweaks SE", misc file 2021) injects GMSTs (vanilla exe defaults read from Stock Game
SkyrimSE.exe .data in brackets): fEssentialDeathTime 0 (esm 20 / exe 30), fEssentialDownCombatHealthRegenMult
0.1 (0.75), fEssentialNonCombatHealRateBonus 20 (5), fEssentialHealthPercentReGain 0.01 (0.3),
fEssentialNPCMinimumHealth -500 (-30). Design: down until combat ends, then up in ~1 s. Ashe's HealRate is
the Breton race regen 0.19%/s (Requiem); in combat that is 0.019%/s from as low as -500 HP = hours. So any
downed essential whose IsInCombat stays true after the fight is stuck for practical purposes. NOT PROVEN
whether a downed actor always keeps its combat controller until it recovers (engine) or this was a stale
target; the user's load-test decides: combat state is not saved, so on reload she should stand within
seconds (+20%/s bonus); if she stays down out of combat, look for SetNoBleedoutRecovery.

**Nothing sets NoBleedoutRecovery on her:** scanned all loose pex (146 with bleedout tokens; setters are
SoS, Kaidan's own quest, Astrid, CW, MQ206, Paarthurnax, SKSE actor.pex), Ashe's BSA (763 pex) and the
Ashe-Serana banter BSA. Only `MM_RFMagickaAsheAlias` touches it, and only `SetNoBleedoutRecovery(false)`
inside its revive path.

**Ashe's own revive (MM_RFMagickaAsheAlias.OnActivate):** activate her while `IsBleedingOut()` with an
**Ashe Plug** (MISC 278AAE:Ashe - Fire and Blood.esp, 6 COBJ recipes MM_RecipeAshePlug01-06) in the player's
inventory -> plug consumed, NoBleedoutRecovery(false), health restored to |hp|+15, BleedoutStop idle, revive
scene. Without a plug the activate does nothing. Runtime ids this load order: Ashe ref `942D4A35`, plug
`94278AAE` (index 0x94 = Ashe - Fire and Blood.esp; re-check after any plugin change). `NPC Stuck in
Bleedout Fix` (bleedoutFix.esp) is a player ability -> perk activate entry point that re-activates the actor,
so E on a downed NPC does reach her OnActivate. Console alternative: `prid 942D4A35`, `stopcombat`, wait;
then `resethealth`. Player had no plug and 0 magicka potions in Save40 (base 5 diluted, delta -4... 1 left at
most); Ashe carried only a Resist Fire potion (MFO potprobe).

**Also learned:** `Combat counter incremented to N` in Papyrus.log = that alias script's
OnCombatStateChanged (every 70 combats it drains her magicka -> magicka-potion scene). The ESP's VMAD for
MM_GuzzleAliasScript still lists the OLD script's properties (MM_RFMagickaAsheDrink, MM_AsheIsGivingItem) -
harmless load warnings, present in every session. houseCARL decompile lands in a NEW mods\ folder: use
patch_name=zz_tmp_..., copy the .psc to the scratchpad, rm -rf the folder (done 4x this session, 0 left).

**How to apply:** for any "follower stuck in bleedout" report: MFO.log first (sense lines = in combat),
then Essential Stay Down is the amplifier; give the user the plug/stopcombat route; removing or
re-tuning EssentialStayDown.esp is the user's call. Related: [[mfo-follower-overhaul-install]],
[[ashe-visual-replacer-swap]], [[never-override-user-diagnosis]], [[save-inventory-favorites-parser]].
