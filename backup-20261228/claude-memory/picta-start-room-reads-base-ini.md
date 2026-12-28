---
name: picta-start-room-reads-base-ini
description: "10-15: 'starting room is so dark again' = the user's 07:18 in-game E11 save cut base-ini ambient/fire/lightsprite; the AP start room has no routed weather so it reads the BASE enbseries.ini InteriorDay values (new game = 8 AM); lighting part undone, water edits kept in user_edits_20261015.json"
metadata:
  node_type: memory
  type: project
  originSessionId: 1315de19-8b3f-4434-b729-4cbaabe73978
  modified: 2026-10-15T21:08:53.908Z
---

The AP starting room (APStartCell, winner `AlternatePerspective - Sev Cut.esp`, unchanged plugin order since 10-01) and the
AP start forest have no routed Picta weather, so Effects 11 uses the BASE `enbseries.ini` of the override mod
`Authoria - Picta 1.1.2 - Darkened to 1.0.1`. A new game starts at GameHour 8, so the room runs on the *InteriorDay* keys.

**10-15 cause:** an in-game E11 editor save at 07:18 (user was outdoors working on water/grass) rewrote base values:
ambient all times 0.35 (interior day 0.97 -> 0.35, unrouted exterior 23 -> 0.35), FIRE 1.19 -> 0.12 with curve 3.51 -> 6.08,
LIGHTSPRITE curves 3.37 -> 4.82. The user had been in the opening at 06:37 with no complaint; nothing else lighting-related
changed between then and the 16:53 launch. Undone 10-15 (game + MO2 closed): those 33 keys back to the 10-14 kept save;
the 07:18 WATER edits (base fresnel/muddiness + A02 waves) kept and captured in `_tools\picta-bridge\user_edits_20261015.json`.
Dry rebuild = live (0 diffs), Root twin synced. Backup `_backups\2026-10-15 - Picta start room light restore`. Launch result owed.

**Second suspect if still dark:** PureDark B20 `mRenderReShadeBeforeUpscaling = true` (flipped by the 10-14 ~16:00 F6 save) is
the same value as the 10-14 13:33 "dark as shit / editor does nothing" session; it was already true at 06:37 10-15, so it is
not what changed today. Flipping it to false puts ReShade on the HUD again (see [[reshade-before-ui-plugin]]).

**How to apply:** any edit to base-ini lighting hits every unrouted place (start room/forest, inns, realms). After an
in-game E11 save, diff the override against the last kept backup before the next launch, and capture keepers into a
`user_edits_*.json`. Related: [[picta-111-update-20261012]], [[upscaler-b14h2-install-20260902]].
