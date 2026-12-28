---
name: picta-bottled-first-session-findings-20261001
description: "First in-game session of shipped Picta on Bottled 1.0.4 (2026-10-01), five symptoms diagnosed by a 10-agent pass: blue/violet rain = Bottled's rain path only switches on when enbseries\\enbraindrops.png exists (Picta ships a raindrop NORMAL map as the SPGD texture for ENB's UseOriginalTexture); dark sepia Wanderer's Fair = its own climate plays 4 vanilla tundra weather IDs that are unrouted because Picta's shipped fallback [WEATHER001] (109 vanilla IDs) points at a dead path and my generated list dropped it; 'no sun in sunny Riverwood' = it was Picta's dry storm 1A0009 (Tamriel climate default at chance 100) and Modern Wait Menu shows a sunny icon for EVERY Picta weather; night-dark midday storm = Picta's shipped storm values applied literally (cloud shadows 1.0, ambient 0.5, near-black dense fog); fps = the native-4K chain (NR + FSR3 FG + ReShade = 22-24 ms, ceiling ~45 real fps), Picta itself costs 0-2 ms. Fixes proposed, none applied yet."
metadata:
  node_type: memory
  type: project
  originSessionId: e4556cce-f5d1-44c7-8bc9-e39b38c252f1
  modified: 2026-10-01T13:05:37.286Z
---

Session 2026-10-01 08:25-08:46, profile `DEEZ CS NUTZ - PICTA`. Full agent output:
`...\tasks\wcx2x7yv7.output` (session temp); digests in the scratchpad `wf2_*.txt`.

**Rain (proven from source + files).** All 25 Picta rain SPGDs name `Picta\Effects\Raindrop_Normal.dds`
(64x64 single-drop tangent normal map, opaque alpha, 1x1 atlas). Real ENB ([RAIN] UseOriginalTexture=true)
uses the game's rain texture as a refraction normal. Bottled HAS an ENB-style rain branch (Particle.hlsl
EnableRain: refracts the dynamic cubemap, applies MotionStretch / MotionTransparency) but
`Effects11::LoadRaindropTexture` only loads `<enbseries>\enbraindrops.png` and `IsRainEnabled()` needs it;
UseOriginalTexture is not read. Without the file the stock particle shader paints the normal map's RGB
at full alpha and full-velocity stretch. Fix = one-file mod `enbseries\enbraindrops.png` = lossless PNG
of Picta's own DDS top mip (staged: scratchpad `diag_rain\staged\`). Success line:
"[Effects11] Loaded raindrop texture". Side effect: every rain weather (NAT etc.) switches to the
refractive drop. Bottled ignores [RAIN] Brightness / Bluriness / RefractionFactor.

**Unrouted vanilla weathers / the fair.** Picta's shipped root `_weatherlist.ini` [WEATHER001] is a
GLOBAL FALLBACK for 109 vanilla weather IDs with a dead FileName (1.0.0 layout). The friend repointed it
to `01_Skyrim/04_Whiterun_Tundra/02_Lightly_Cloudy.ini` on real ENB ("every unlisted modded worldspace
was black"). My generated list was built from `01_Skyrim.ini` only and dropped it. `SkyrimFairWorld`
(SkyrimFair.esp 000A16) has parent Tamriel with UseMapData only, no regions, own climate 000A15 listing
10A243 / 10A240 / 10E1EE / 10E1ED (winners Mists of Tamriel + NAT-ENB) -> base ini (no exposure
compensation, DirectLightingCurve 3 on a brown sunlight record) = near-black sky, brown clouds.
Fixes: append a uniquely named section routing those four IDs to the Whiterun tundra lightly-cloudy ini
(do NOT paste all 109 IDs before a masked-ID collision check); better, an ESL patch overriding the fair's
CLMT with Picta tundra weathers 1A0091-1A0096 (Picta profile only: Picta esm master).

**Sun.** Not broken. Clouds draw after the sun; Picta's overcast/rain/snow/storm panoramas (weather
classes 06-10 in every region) are ~95% opaque domes, and Bottled's Procedural Sun also attenuates by
cloud occlusion. `Picta - Weathers of Skyrim.esp` sets Tamriel climate 000812's ONLY default weather to
the Falkreath dry storm 1A0009 at chance 100; Helios's exit handler re-applies the outgoing weather on
the first interior exit of a new game -> storm. Modern Wait Menu accepts only flags 1..8; every Picta
weather also sets SkyStaticsAlwaysVisible (0x10) -> "Could not get Weather classification, returning 0"
-> Pleasant/sunny icon in ALL Picta weathers. `LumaUtil.log` records SetWeatherInstant calls (the only
log with weather IDs). Helios has no twins for Picta weathers (interiors fall back to Helios_SkyrimFog).

**Dark storm.** Shipped storm files: [CLOUDSHADOWS] Amount 1.0 (clear 0.3), AmbientLightingIntensityDay 0.5
(LIVE on Bottled 1.0.4 - the August "dead" finding is obsolete), fog colour 5/50 grey x curve 1.5 x blue
filter, FogAmountMultiplier 7.5 (50% fog at 36 m), sky-IBL fill collapses under a dark dome.
[SKYLIGHTING] AmbientMinLevel (0.45) is not read; Bottled uses MinDiffuseVisibility 0.10. Adaptation and
tonemap are encrypted, so the on-screen result is not modelled. Order: fix rain first (bright streaks may
drag exposure), re-look, A/B in the editor unsaved (rain off / cloud shadows 0.8 / fog colour curve 1.0),
then a two-file trial override (cloud shadows 0.8, fog colour curve 1.0) only with approval.

**FPS.** Fixed chain at native 4K = 22-24 ms (menu 41.5 real fps on both lanes; ceiling ~45). FSR3 FG
through DSFG costs ~9 ms (measured focused vs unfocused: the FG path is bypassed when the window loses
focus, so unfocused numbers flatter the game). Picta vs PBR at the start forest: 0 to +2 ms; only two
honoured [EFFECT] keys differ (EnablePostPassShader, EnableVolumetricRays ~1-1.5 ms in sunlit exteriors).
Riverwood 23, Sleeping Giant Inn 20, Honningbrew rain 21, fair 18-26 focused. A 70 s stall at 4.9 fps on
entering the fair's second cell: GPU wait 100%, logs silent, cause undetermined (VRAM over-commit
suspected). Effects 11 is off while a full-screen menu is open. Nothing improves until the upscaling
stage (DLSS Quality + XeFG 2x) is built; projections only.

**Why:** the user called the session's fps, fair, rain and sun "awful"; these are the causes so the next
steps do not re-diagnose. **How to apply:** fixes need the user's go (problem report = assessment first).
Related: [[picta-lane-profile-and-shipped-rebuild-20260930]], [[bottled-sh2-extender-bridge]],
[[e11-weather-ids-masked-locationweather]], [[fps-budget-4k-pbr-profile-20260926]],
[[holidays-wanderers-fair-install]], [[helios-interior-weather-twins]].

## Session 2 (2026-10-01 10:40-11:06, fps stage live) - verified by a 5+3 agent pass

User: "FPS is better but not great. looks like no NR. clouds are fixed, rain is fixed, the fair FPS is ass and
NPCs keep disappearing and reappearing". Clouds and rain fixes CONFIRMED by the user.
- LOG CLOCK TRAP (cost me a wrong first report): in OptiScaler.log the "Frame count jumped" warning fires on
  every SECOND real frame (only while FG is idle), and the "DLSS-NR GPU window: 256 samples" line is written
  once per ~601 NR runs (256 = averaging window only). Real fps = rise of `_frameCount` per second (Bottled's
  frameID, +1 per real frame). With FG on the warning stops: use the "WndProc is not subclassed" marker
  (every 600 presents = ~300 real frames) or the NR line.
- Real fps in play (FG doubling on screen): start forest 39, Riverwood 31-32, inn ~24, fair 24-25. Session 1
  (DSFG, native 4K): 33 / 22-25 / 22 / 19.5. FG switches off in every pause/menu/load by design
  (`frameGenerationAllowInMenus` false); "Pause Menu After Load Screens" pauses after every load, so most of
  the session was paused. XeFG delivered 2 presents per real frame (1.994 measured); max interpolations = 1.
- NR ran and composited on EVERY frame at full strength, but pre-SR at 2560x1440 on the linear scene buffer,
  before DLSS and before Picta's bloom/adaptation/tonemap/postpass; DSFG ran it on the finished 4K picture.
  `FinishedPicture=true` is REFUSED on this DX11-bridge + DX12-swapchain setup (fork Evaluate.cpp, also in
  v0.9.33) and would switch NR off. `RunBeforeSR=false` is a supported post-DLSS route (result copied back to
  Bottled's output). Real keys: `Compare = 2` (mid-screen wipe, left clean / right NR), `ToggleKey`,
  `DebugView`, `DeferredDLSS`. NR cost 4.1-4.7 ms at 1440p; 4K is unmeasured (~9-10.6 ms by pixel ratio).
  The proxy re-saves its OptiScaler.ini at FG context creation each launch (edits made with the game closed
  survive, reformatted to "Key = value"); the ini is all CRLF.
- ReShade's only runtime is on the D3D12 swap chain created inside XeFG start-up, i.e. AFTER frame generation:
  its 13 effects run on every presented frame (twice per real frame) and also over the HUD. Its depth effects
  (SSDO_Plus, PCGI_One, MagicDOF) almost certainly get no scene depth there (unproven; F7 > Add-ons > Generic
  Depth shows it). `LoadReshade` placement is undocumented.
- FAIR POPPING = upstream script fault, PROVEN: SkyrimFairAudioScript.Reseat() (gated by
  seatLayoutDone(0) < SeatLayoutVersion(4, quest property index 99), done-flag set only on its last line)
  disables/enables the 39 Sitters; SkyrimFairCrowdCull on the SAME quest re-registers the quest for OnUpdate
  every 0.5 s and Form.psc says updates reach every script on the form, so Reseat is re-entered (21 passes
  s2, 35 s1) and never finishes. Walk With Me high-actor count swings by exactly 39. 506/875 "cannot be
  rotated" errors are 25 chairs (headings already correct on a new game). Fix candidate A1: quest override
  with SeatLayoutVersion 0 (houseCARL SetAtIndex compose ScriptIntProperty; plain Set is refused); new games
  only; show/music code then runs for the first time and has no re-entry guard either (watch for doubled
  "song N playing"). Fallback A2: recompiled script with a whole-OnUpdate busy guard. Second, by-design
  pop-in: the cull switches unseen visitors with no fade (globals SkyrimFairCrowdCulling 1, CrowdLayers 3).
- Fair arrival: ~4.4 real fps (228 ms frames) from arrival through the after-load pause (48 s s2, 69 s s1);
  starts BEFORE the pause menu opens; cause UNKNOWN (not FG, not NR, not VRAM-shaped). Stack dumps are
  harmless (<1 s, OBody 150 / Wet and Cold 41 / SOS 17 per-NPC events).
- Session ended by window close, no crash. Weathers: inn Helios_SkyrimCloudy (unrouted, base ini), Riverwood
  Picta light rain 1A0007.
Digests: scratchpad wf4_digest.txt (investigations), wf5_digest.txt (verification), s2\ and s2v\ folders.
