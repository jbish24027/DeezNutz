---
name: batch-install-20260930-batch3
description: "Batch 3 of 2026-09-30: Ice is Slick, Walk With Me 0.2.5 + Command Gestures, Sunhelm Follower Needs (Hans edit), Follower Idles, UBE YI Preset Hub, Voiced Books of Skyrim + IVBOS (female narrator), Bottled Shaders 1.0.0 -> 1.0.4, plus the Wayfarer script-rename fix. Pandora rerun (GP Offset Movement Animation + Follower Idles FNIS list) owed by the user; FIRST LAUNCH UNTESTED"
metadata:
  node_type: memory
  type: project
  originSessionId: 44b7cfb5-b3c6-4d20-af39-2729433b285f
  modified: 2026-09-30T14:29:34.293Z
---

Ledger: `C:\1. AUTHORIA\MODS-ADDED-20260930-BATCH3-WWM-IVBOS-BOTTLED104.md`. Backups: profile files
`*.bak-batch3-20260930` (+ `*.bak-batch3fix-20260930`, `*.bak-batch3-wayfarerfix-20260930`), pre-state copy
`_backups\2026-09-30 - Batch3 pre-state`, Bottled 1.0.0 folder `_backups\2026-09-30 - Bottled 1.0.0 pre-1.0.4`.
Tools: `place.py` / `write_meta.py` / `batch3\install_batch3.py` in the session scratchpad.

**Placement decisions (all six profiles, all enabled):** Ice is Slick above SkyParkour v3; Walk With Me and its
Command Gestures above `Offset Movement Animation- Modders Resource` (the 7 GPMAOffsetAnimation.hkx must win);
Sunhelm Follower Needs above the SunHelm compatibility patches; Follower Idles above Kaidan 2; UBE YI PRESET HUB
above Anita - UBE Face Preset; Voiced Books of Skyrim (parts 1+2 merged) above Dragonborn Voice Over, IVBOS main
above it, IVBOS Mod Patches above that (IVBOS must overwrite VBoS, loose inis and BSAs alike). Plugins:
`Wayfarer.esp` (light) last in Quests and Newlands - Followers (anchor differs per profile: the Flint banter esp
exists only in the three CS/PICTA profiles); `FollowerIdles.esp` (FULL, cannot be light: max FormID 0x182F) after
Use Special Markers.esp in -- Animations --; `Voiced Books of Skyrim.esp` after Bloodrush.esp in Audio - Core with
the 13 IVBOS dummy light esps after it (BSAs load by plugin order, so IVBOS must come later).

**IVBOS FOMOD choices:** female narrator (Vampira), USSEP installed, The Choice Is Yours NOT installed, patches
for 3DNPC, Quest Patch, DAc0da, Vigilant, Glenmoril, Unslaad, Follower Patch; Beyond Reach skipped (not
installed). The FOMOD XML is UTF-16; every `*_VBOS.ini` goes to the Data root.

**Traps met:** `place.py` logs `plugin SKIP (anchor missing ...)` and still exits 0 in a dry run. Grep for
SKIP; never filter the dry-run output to insert/plugin lines only (that hid Wayfarer's skip in three profiles
until VERIFY failed). `write_meta.py` ran its CLI body on import until guarded. Same-named `Wayfarer.pex`
collision with the Biggie Additional Traits mod: [[script-name-collision-walk-with-me-wayfarer]]. Multi-heredoc
Bash commands with apostrophes in the bodies died at parse time: write memories with the Write tool.

**Full-plugin census after (same method as the Holidays ledger of the same morning):** Main 200, NSFW 209,
DEEEZ 233, CS 243, PBR 245, PICTA 246 of 254. This batch cost exactly 1 per profile (FollowerIdles.esp).

**Owed by the user:** Pandora rerun with "GP Offset Movement Animation" ticked (Command Gestures' Nemesis
patch); Follower Idles' FNIS list is picked up automatically. Then the first Bottled 1.0.4 launch (settings
ritual in [[bottled-shaders-switch-20260924]]). Related: [[batch-install-20260924]],
[[batch-install-20260925-sorceress-hearth-ucfu]].
