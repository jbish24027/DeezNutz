---
name: lucien-helgen-timing-patch-20261025
description: "Lucien's Helgen/dragon comments were gated only on MQ102 stages, so they fired under Alternate Perspective before Helgen burned; 4 INFOs now also require MQ101 stage 1000 done (patched into Authoria - Lucien Traveler Outfit.esp, 2026-10-25)"
metadata:
  node_type: memory
  type: project
  originSessionId: 6bb7c2b5-8c8b-4ee8-9c65-7e7c2cb210d2
  modified: 2026-10-25T09:25:21.097Z
---

Lucien (Lucien.esp) comments on Helgen's destruction using only MQ102 "Before the Storm" stage checks. Under Alternate Perspective (AP) that fires before the player has done Helgen.

**What was done (2026-10-25):** added `GetStageDone(MQ101 03372B:Skyrim.esm, 1000) == 1` (AND) to four INFOs: 00FB48 (hello "warn the Jarl"), 00AA3D (opening "what did you see"), 00FB46 (idle at Helgen "thing that destroyed this place"), 00FB4C (Dragonsreach arrival). Written with housecarl_apply `into=` the existing houseCARL patch **Authoria - Lucien Traveler Outfit.esp** (mod folder "houseCARL - Authoria - Lucien Traveler Outfit", plugins.txt slot ~3672) to avoid a new plugin slot. In-game confirmation owed.

**Why MQ101 1000:** every AP path that destroys Helgen (APMQ101Controller.destroyHelgen, APSkipIntro.PrepHelgen, vanilla attack, APS_MQSkip) ends with MQ101 reaching 1000 / CompleteQuest; nothing in AP's start sets it early. Still unknown what bumps MQ102 to >=10/30 before Helgen in the user's AP game.

**How to apply:** other followers with "Helgen"/dragon lines gated on MQ102 only (e.g. Inigo, Kaidan) can get the same condition the same way. Related: [[major-changes-before-playthrough-ignore-current-save]].
