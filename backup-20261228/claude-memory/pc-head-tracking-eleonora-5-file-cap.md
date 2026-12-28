---
name: pc-head-tracking-eleonora-5-file-cap
description: "PC Head Tracking v4.8 BYO voice SNDRs list only 01-05.wav (greetings 01-10) per category, so most of the Eleonora PCHT pack's clips (up to 25 per folder) never play; many categories are empty; fix = ESL overriding the 72 SNDRs to list every file; user wants Eleonora (her player Luna's voice) expanded and used in banter (10-18)"
metadata:
  node_type: memory
  type: project
  originSessionId: a1586ffc-8b2d-4e13-b3d0-8ad688001b28
  modified: 2026-10-18T13:54:05.451Z
---

Found 2026-10-18. Mods: `PC Head Tracking - MCM` (v4.8, plugin `PC Head Tracking - MCM.esp`, 72 SNDR records `_Mag*`, `_Com*`, `_Act*`, `_Loc*`, `_Wea*`, `_Menu*`, `_Bre*`, `_Greet*`, `_Event*`) and `Eleonora - PC Head Tracking Voice Type` (484 wavs, no plugin, `sound\fx\PC Head Tracking\<Category>\<Sub>\NN.wav`).

Live winner of every SNDR is the PCHT esp itself and each lists exactly 5 files (Greeting Hello/Goodbye/Random list 10). Eleonora folders hold more: Ready Weapon 25, Bash 18, Block 16, Trap Hit 16, Magic Heal 17, Magic Generic 16, Greeting Random 16, Hello 12, Lockpicking 12... Those extra clips never play. Many folders are empty (Jump, Breath/*, Shield Charge, Blizzard, Cloak, Guard, Necromancy, Ritual, Rune, Soul Trap, Summon, Vampiric Drain, Crafting, Journal, Map, Sleep Wait, Level Up, Training Finish, Eclipse Blast, Power Attack Fatigued) so those events are silent.

User (10-18) wants the Eleonora lines expanded and integrated with the follower banter ([[follower-banter-mod-project-20261018]]); her character is Luna, voiced by Eleonora; OmniVoice clones Eleonora well ([[omnivoice-eleonora-test-20261018]]).

**FIXED 2026-10-18 (user approved):** `houseCARL - Authoria - Patch - PCHT All Eleonora Clips` / `Authoria - Patch - PCHT All Eleonora Clips.esp` (ESL, 45 SNDR overrides, ReplaceAll SoundFiles with every real filename incl. the non-numbered ones; folders with fewer than 5 clips now list only real files, so no silent picks; 27 empty Eleonora folders left unchanged = still silent, to be filled with OmniVoice lines). Placed in all 9 profiles: modlist line directly above `PC Head Tracking - MCM` (disabled in the two Requiem Reforged profiles where PCHT is off), plugin directly after `PC Head Tracking - MCM.esp`, plugingroups `Essential - BugFixes`. Backups `*.bak-pre-pcht-eleonora-20261018`. Verified live winner (_ComDraw 25 files). Build/place scripts: `_tools\follower-banter\pcht\`. Rebuild ops (build_ops.py) whenever new Eleonora clips are added.
