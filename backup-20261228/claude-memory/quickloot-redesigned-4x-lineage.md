---
name: quickloot-redesigned-4x-lineage
description: "QuickLoot Redesigned (192433) is a QuickLoot IE 4.x reskin (swf menu version 6, MCM from 4.1.x); the four controller profiles run the 3.4.1 'Downgrade (For Controller)' QLIE (swf version 4), so it is enabled only in the two Reforged profiles - the swf/MCM lineage check method"
metadata:
  node_type: memory
  type: project
  originSessionId: 44b7cfb5-b3c6-4d20-af39-2729433b285f
  modified: 2026-09-24T21:55:03.443Z
---

Installed 2026-09-24 as `QuickLoot Redesigned` but ENABLED only in `Authoria - Requiem Reforged - Main /
NSFW Profile` (QLIE 4.0 beta winners), directly above `Dragonborn Reskin - Quickloot`; DISABLED in PBR,
DEEZ CS NUTZ, PICTA and DEEEZ NUTTZZZ, where `QuickLoot IE - A QuickLoot EE Fork - Downgrade (For
Controller)` = 3.4.1 wins the DLL, scripts and swf (the Dragonborn Downgrade reskin wins the swf).

Why: the reskin's `QuickLootIEMCM.psc` is the upstream 4.1.x script (1896/2042 lines identical to the
4.1.3 tag; only 1249 vs 3.4.1) and its swf reports menu version 6 like every 4.x swf (3.4.1 and the
Dragonborn Downgrade report 4). On the 3.4.1 DLL it would leave 15 dead MCM rows, store modifier keys as
scancodes where 3.4.1 expects an enum, and receive icon fields the 4.x renderer does not draw; the 3.4.1
sanity check only warns for OLDER swfs, so nothing would say so. Its own changes: max lines 1/3/5/7
(default 5, in-save clamp on first MCM open) + an info-column layout option.

**Method that settled it:** decompress the CWS swf, decode the AS2 `getVersion()` constant; diff the
shipped psc against the 3.4.1 / 4.0.0 / 4.1.3 tags; check that the pex calls only natives both DLLs
register (it does). The reason for the user's controller downgrade to 3.4.1 is NOT recorded anywhere -
moving the play profiles to QLIE 4.x (latest 4.1.3 has "improved OII support") is the only route to using
this reskin there, and it reintroduces whatever motivated the downgrade.

Related: [[batch-install-20260924]].
