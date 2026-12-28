---
name: banner-wind-sound-source
description: "Banner flapping/wind noise = ONE looping descriptor AMBBannerRockCairnLP (044EC5:Skyrim.esm) on 50 banner MSTTs; fixed 2026-09-06 with plugin-free silent-WAV mod 'Authoria - No Banner Wind Sound' placed above Regional Sounds Expansion in all 6 profiles"
metadata:
  type: project
---

2026-09-06, user: "i hate the windy sound coming from banners".

**Source (proven by load-order scan):** every hanging banner that makes the noise carries the same
Looping Sound, `AMBBannerRockCairnLP` (044EC5:Skyrim.esm), on its Movable Static record. 50
objects: vanilla GenericBanner* (12 of 16 colour variants), the rock-cairn cloth strips, Apocrypha,
Bruma, 22 Vigilant banners, JK's Bannered Mare + Castle Volkihar, LotD Stendarr, Wyrmstooth,
ClefJ Fort Dawnguard, Ivy Stendarr. No other cloth-type MSTT carries any other loop. The files
actually played are Regional Sounds Expansion (2.1.0)'s LOOSE `sound\fx\amb\amb_bannerrockcairn_lp.wav`
and `_02_lp.wav` (mono 22050 Hz 16-bit, 7.88 s / 7.0 s).

**Why it is loud:** `Malignis_Essentials.esp` (an animation mod) carries a stray override of the
descriptor that reverts it to vanilla values (attenuation 3.08 dB vs AOS 7.93 / RSE 9, priority
128) and adds a bogus AlternateSoundFor link to its own MALSD_shock_draw. Left alone.

**Fix:** mod folder `Authoria - No Banner Wind Sound` = two silent WAVs at those paths + README.
Must sit one modlist line BEFORE `+Regional Sounds Expansion (2.1.0)` in all SIX profiles
(Main, NSFW, DEEEZ NUTTZZZ, DEEZ CS NUTZ, DEEZ CS NUTZ - PBR, PICTA EXPERIMENT). Placement
script: scratchpad `place_banner_mod.py` (refuses while MO2 runs). A plugin patch on the MSTTs was
rejected: PG_1.esp wins most of them and nothing may load after the outputs
([[nothing-below-flat-maps-and-outputs]]). SkyPatcher has no MSTT/SNDR support.

**Status:** PLACED 2026-09-06 ~11:45 in all six profiles, one line before RSE, enabled (+); backups
`modlist.txt.bak-banner-20260906` beside each. In-game confirmation from the user still pending.
Lesson from the placement: a hung MO2 shutdown (window gone, process idle at 0 CPU, no children)
had to be ended with the user's OK before the write; and ANOTHER interactive session rewrote all
six modlists at 11:39:00 (installing "Crafting Pulls Resources From Containers - LotD ini") while
I was mid-write - always re-read modlists immediately before writing and re-verify after.
