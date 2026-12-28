---
name: effects11-core-swap-20260925
description: "Effects 11 under Bottled runs a PLAIN-TEXT core since 2026-09-25: two authored mods (AMON core ON, NAT core OFF) placed above [NoDelete] Soul Core ENB - Data with Silent Horizons 2 - Data flipped off in the two Soul profiles; Soul's enbseries.ini + weather files stay in charge; how to flip, what was lost, the 'in between' dial recipe, and the verification still owed"
metadata:
  node_type: memory
  type: project
  originSessionId: 44b7cfb5-b3c6-4d20-af39-2729433b285f
  modified: 2026-09-25T22:21:34.197Z
---

Placed 2026-09-25 (user's "go"; backups `modlist.txt.bak-e11core-20260925` in all six profiles; ledger
`MODS-ADDED-20260924-BATCH-BOTTLED-DSFG-GRASS-DTD.md`). Why: Bottled's Effects 11 cannot compile the KIEFX-locked
Silent Horizons core (see [[bottled-shaders-switch-20260924]]); the user chose "swap the filter", wanted a look
between NAT Effect 11 and AMON, and refused any rollback.

**Layout (DEEZ CS NUTZ - PBR and DEEZ CS NUTZ), after launch 3:** `+Authoria - Effects 11 Core - NAT (plain)` /
`-Authoria - Effects 11 Core - AMON (plain)` / `+[NoDelete] Soul Core ENB - Data` / `-[NoDelete] Silent Horizons 2 - Data`.
**HARD-WON (launch 3, 18:02):** Bottled's Effects 11 rejects EVERY sub-folder include under MO2 -
`[ENBEXTENDER] Include path escapes base directory: 'UI/enbUI_Bloom.fxh'` (same for Helper/, Include/, Shaders/) -
the same defect the AIO showed 08-19; most likely the resolver canonicalises the VFS path to the real mod folder
and then judges it outside `Data\enbseries`. So a core is usable only if its effect files are SELF-CONTAINED.
NAT's three are. AMON's four were rebuilt include-free (scratch `stage/AMON-inlined`, 44 + 30 includes pasted in,
`#pragma once` honoured, E11's enbUI_Bloom.fxh shader patch mirrored) and each test-compiled locally with
d3dcompiler_47 as fx_5_0 with 0 errors; the rebuilt files replaced the originals in the AMON mod (originals in
`_backups\2026-09-25 - AMON core inlined\`). AMON is still UNTESTED in-game after the rebuild - flip and launch
deliberately, never on a tired evening. The NAT flip was done by a Monitor that waited for the game + MO2 to exit
and then ran place.py (backups `modlist.txt.bak-e11nat-20260925`).
PICTA EXPERIMENT untouched (own preset); the three non-CS profiles carry both cores disabled at top.
RULE: exactly one Effects 11 Core mod enabled; compare by flipping the two checkboxes. Effects 11 menu saves
land in the ENABLED core's `enbseries\*.fx.ini` (MO2 routes the write to the owning mod).

**Launch 4 (NAT, 18:14): compiled + "Preset loaded" but WASHED OUT.** Cause = Soul's `enbseries.ini` drives the
new chain with SH2-chain values: [EFFECT] EnableAdaptation=false (NAT's enbeffect.fx reads AdaptationMin/Max on
~10 lines), [COLORCORRECTION] Brightness 1.0 vs Bottle's 0.333 for NAT, [ADAPTATION] Min 0.2/Max 0.4/Sens 0.5/
Time 0.2/Force false vs NAT 0.0/0.5/0.4/1.0/true, [BLOOM] amounts ~0.5 vs 0.25. FIX PATTERN: each core mod carries
its OWN `enbseries.ini` = byte copy of Soul's with only the chain keys changed (NAT 16 keys, AMON 13 keys from
AMON's Root ini); it wins over Soul's while the core is enabled, Soul's original untouched, weather files still
Soul's. Menu saves of enbseries.ini now land in the active core's copy. Result of launch 5 not yet known.

**What each core is.** AMON = the four effects of `AMON ENB REBORN` (disabled Root Builder mod on disk, Nexus
99786) + its include tree (Helper, Include, Modular Shaders, Reforged, Setup, Shaders, SMAA, UI) + its ini files
(postpass ini is 4 MB / 116k short lines - normal). It is the ADJUSTABLE chassis: per time of day Brightness,
Contrast, Saturation, ToneMapping Curve, Overbright Dampening + a CC block; Kitsuune Dynamic Bloom 2.2 with
per-TOD bloom Brightness/Contrast/Saturation. NAT = enbeffect/enbbloom/enbadaptation from Bottle's NAT Effect 11
Preset v4 (shaders byte-identical to NAT.ENB III 3.1.1C; Bottle only changed ini values) + the five NATENB_*.png
the effect references; a FIXED look with a 3-flavour TECHNIQUE (Natural / Atmospheric / Balanced Mix = Bottle's
TECHNIQUE=3), nothing else to tune. Neither carries enbseries.ini, `_weatherlist.ini`, `_locationweather.ini` or
weather files: Soul Core's stay (Effects 11 applies [SKY]/[ENVIRONMENT]/fog/rays/particles/rain/water/snow
natively from them). NAT's weather PLUGIN (`NAT-CS.ENB.esp`) and the True Light edit were NOT installed - they
would replace Astralite/Soul weathers and break the seasonal region chain + Helios twins.

**Lost with the SH2 core:** Soul's five `*.fx.ini` (SH2 variable names) and the per-weather
[ENBEFFECT.FX]/[ENBBLOOM.FX]/[ENBEFFECTPOSTPASS.FX] sections inside the 21 Soul weather inis (ignored by the new
cores - harmless). Kept: everything else in enbseries.ini and the weather inis.

**"In between" starting recipe (AMON, in the Effects 11 menu):** bloom Saturation 2.0 -> 1.3, bloom Contrast
1.5 -> 1.2 per TOD; main Saturation Day 1.0 -> 0.95; ToneMapping Curve Day 2.0 -> 1.75. Then taste.

**Verification owed on the next launch:** CommunityShaders.log `[EFFECTS11] Preset loaded from ... settings from ...`,
no `failed to compile`, include resolution warnings (`[ENBEXTENDER] Include ...`) for AMON's Include/Shared,
Modular Shaders and Reforged trees, and the WeatherManager lines. Bottled's include resolver (public dev source)
resolves relative to the including file then enbseries, strips leading slashes, skips missing includes.

Related: [[bottled-shaders-switch-20260924]], [[helios-interior-weather-twins]], [[seasonal-weather-chain]].
