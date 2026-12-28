---
name: picta-friend-package-20260930
description: "The friend's 'Picta - Authoria Fixes - 2026-09-30.zip' (Downloads; 160 files, manifest clean) = a full Picta rollout on the sibling list ARR OSTIM on REAL ENB, his lane OFF since 09-13: 28 ESL patches + 1 FULL Realm Weathers, 25 tuned profiles, 11 per-worldspace lists, 5 placeholder-fix textures, 34 notes. 15 patches have masters here, 12 do not, Realm Weathers needs a rebuild (2 masters absent), the LOD-water patch is NOT needed here; his lists flatten with 34 per-worldspace conflicts (Solstheim remap lost, realm overrides via _locationweather.ini); every profile needs the E11 adaptation + scattering cut. Not installed."
metadata:
  node_type: memory
  type: project
  originSessionId: e4556cce-f5d1-44c7-8bc9-e39b38c252f1
  modified: 2026-09-30T19:01:18.972Z
---

Extracted read-only to the 09-30 session scratchpad (`scratchpad\friend\`, needs the `\\?\` long-path
prefix - the deep scratchpad path exceeds 260 chars and plain `os.path.exists` lies). Nothing copied into
the instance. Full breakdown in `C:\1. AUTHORIA\PICTA-DLSS5NR-PLAN-20260930.md` section 5.

- **Usable as shipped (masters active here, all ESL-flagged override-only):** Bruma, Wyrmstooth, Coldharbour
  (Vigilant), Soul Cairn Climate Fix (after `Picta - Weathers of Skyrim.esp`), Apocrypha, Siege at Icemoth,
  LOTD, Sovngarde Volumetric Restore, Unslaad, Olenveld ring fix (misnamed "Upper Dome Test"), Storm Rain
  Cloud Layer Fix (list-wide, decision), Glenmoril + Frozen Heart (he keeps them DISABLED - pocket-realm
  fog rollback).
- **Absent mods, cannot load:** Beyond Reach, Fat Skyrim, Coven of Crones, Echoes of the Vale, Aethernautics,
  Clockwork, Heart of the Mountain, King of the Murkmire, Sigil of the Fallen, Unveiling the Abstruse,
  Legacy of Orsinium, Wheels of Lull.
- **`Picta - Realm Weathers.esp`** (FULL, 13 masters, new WTHR at local 800/802/803/810 - free in our
  masked census) needs `TheDrezktharHorror.esp` and `Skyrim Extended Cut - Saints and Seducers.esp`,
  neither active here -> houseCARL rebuild of the records whose masters we have. Keep it FULL.
- **Not needed here:** `Picta - Water for ENB LOD Patch.esp` - on our PICTA order the FWMF tail wins every
  worldspace Picta touches (Tamriel/Solstheim LOD water from `Water for ENB - Patch - FWMF for Fantasy Paper
  Maps.esp`, checked 09-30). His `Worldspace Climate Restore - FWMF.esp`: our own FWMF master patch drops
  Vigilant's climate link too, but nothing may load below it -> forward the field inside our patch.
- **Assets:** our `[NoDelete] Picta - Assets 4K` has the SAME five 131,220-byte magenta placeholders in
  `textures\picta\sky\Cloudy_Windy\Cloud_Panorama_11..15.dds` (the archived 4K pack's defect); his five
  2K originals fix it -> a small override mod above the 4K pack.
- **Lists under Effects 11 (one global list):** MERGE, never drop his 502-section list over ours (it removes six
  live mappings and re-maps five); 0 disagreements where both route; 246 new IDs append cleanly under unique names; 34 IDs differ per worldspace = Solstheim's biome remap of Rift/Snow-Tundra natives (must keep
  the Tamriel mapping; Solstheim needs duplicated records to get its own look), realm overrides of shared
  natives (Soul Cairn, Apocrypha, Coldharbour, Deadlands, Desert, Whitehorn, Baelmore -> `_locationweather.ini`
  per worldspace + fake IDs, cells need a Location), main-quest storm routing (dropped). 8 dead entries.
- **His 24 profiles** (18 realms, 6 vanilla fallbacks) are Picta natives tuned on real ENB -> re-apply his
  delta vs the stock native onto OUR live (August-repaired) copy of that native, then the scattering cut.
  `enbeffect.fx.ini` dither OFF (5.0 -> 1.0) applies as-is.
- **Profile-state he needed:** untick `Beyond Skyrim Bruma - Universal Weather Compatibility.esp` (fights
  the Bruma patch) and `Authoria - Patch - Remove Interior Fog - Lux.esp` (pitch-black Picta interiors);
  both active in our PICTA profile.
- **His rules worth keeping:** keep Picta unchanged (restore what it dropped, never re-grade what it
  authored; scope counts); masked IDs collide across plugins; the modded-realm ring bug = cloud layers
  on Picta's panorama meshes (all-off bisect proved it; not sky statics); never ESL-flag Realm Weathers;
  his user parked KR2 Deadlands quads, the 1-LSB residual, SI water seam, Sovngarde violet, sandstorm cast.

**Why:** the user asked for the friend's fixes to be folded into the Picta plan; half applies, and the
ENB-shaped routing has to be re-expressed for Effects 11 rather than copied.

**How to apply:** plan doc 5.5, only after launch A1 is green; one mod folder per patch, four profile
files in lockstep, houseCARL master/late-master check. Related: [[bottled-sh2-extender-bridge]],
[[e11-weather-ids-masked-locationweather]], [[picta-swap-assessment]], [[nothing-below-flat-maps-and-outputs]].
