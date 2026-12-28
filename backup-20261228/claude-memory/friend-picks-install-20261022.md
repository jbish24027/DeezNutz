---
name: friend-picks-install-20261022
description: "Lewis's recommended picks installed 10-22 in PICTA + HPH (XP ini fix, HMA Lux bed fix, OAR 3.2.1 stack, NPC idles, Animated Poisons, Ride Along 2.0 + 46 Eleonora lines, Underwater Fish); Pandora owed"
metadata:
  node_type: memory
  type: project
  originSessionId: a1586ffc-8b2d-4e13-b3d0-8ad688001b28
  modified: 2026-10-22T08:48:38.237Z
---

Installed 2026-10-22 in PICTA and HPH (user's picks from [[skywim-batch-and-friend-repo-20261012]]):
- `Authoria - Experience INI Fix` (Lewis's corrected Experience.ini, iXPQuestNone=10 per user) above `Authoria - MCM and INI Settings`.
- `Hearthfire Multiple Adoptions - Assorted Patches (Lewis)`: ONLY the USSEP Fixes - Lux esp (after `Lux - USSEP patch.esp`). His Requiem patch skipped: the user's own `Authoria - Patch - Requiem - HMA Expanded.esp` already restores PlayerSleepQuest.
- OAR 3.2.1, Math 1.0.5, Detection 2.1.5, Animation Queue Fix 1.0.2, Paired Animation Improvements 1.0.3 updated in place (backup `_backups\2026-10-22 - oar update`).
- New: `NPC Idle Animations (OAR)` 1.1.0 (guards/bandits), `Animated Poisons Redone` 1.3 (ships a Nemesis_Engine patch -> Pandora needed), `Ride Along - Horse Riding Companion` 2.0 (RideAlong.esp ESL), `Dynamic Underwater Fish - SKSE` 1.1. Plugins after AnimatedMountedCasting.esp.
- Ride Along's 46 player lines voiced in Eleonora (`mods\Eleonora DBReV\Sound\DBReV\eleonora\RideAlong.esp\`), wavs Desktop `ELEONORA LINES\8 - RIDE ALONG`; scripts `_tools\friend-picks-20261022\`.
- Profile backups `*.bak-pre-friendpicks-*-20261022`, `*.bak-pre-npcidles-20261022`.
Owed: user runs Pandora; in-game check incl. Ride Along vs Followers Ride Horses overlap. Friend repo fetch needs `git -c credential.helper=manager` (no global helper set).
