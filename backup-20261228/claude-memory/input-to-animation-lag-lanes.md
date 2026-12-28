---
name: input-to-animation-lag-lanes
description: "Button-to-animation lag on the pad has FOUR owners, sorted by button: any button = frame pipeline (FG + ~20-30 real fps + driver render queue, MaxFrameLatency unset); dodge = sprint-tap fires on RELEASE by design (0.25 s window); script-driven actions = Papyrus queue; attacks = moveset windup + Bear -20% speed, no input delay. Fresh-context pass 2026-09-10"
metadata:
  type: project
  modified: 2026-09-10
---

**Re-examined 2026-09-10** after the Papyrus-only answer of 09-09 ([[papyrus-crosshair-event-backlog]]).
The user never said WHICH button; the lanes differ, so ask or test by lane.

**Lane 1 - every button: the frame pipeline.** PBR profile runs native 4K DLAA + NR at ~20-32 real
fps, GPU-bound, with PureDark Dynamic MFG targeting 60 ([[upscaler-b14h2-install-20260902]] - the
ACCEPTED config, ask before touching). Real input rate is the base fps; FG holds a frame back on top.
SSEDisplayTweaks `MaxFrameLatency = 0` (driver default, queue up to 3 frames when GPU-bound); the
swapchain flags 0x802 confirm no latency-waitable object. PureDark exposes NO Reflex/latency key (DLL
strings checked), but ships sl.reflex.dll + sl.pcl.dll, so the NVIDIA overlay's PC-latency stat WORKS
here - that is the measurement. Live A/B: F3 (ImGui key 574) toggles FG in-game, no file change.
Levers, all "ask first": NVCP Low Latency Mode Ultra (user side), DisplayTweaks MaxFrameLatency=1,
or more base fps (conflicts with the accepted 4K/NR choice).

**Lane 2 - dodge: fires on release by design.** Winning TK Dodge RE config is Padborn's copy:
`bEnableSprintDodge = 1`, `iDodgeKey = -1`, `SprintingPressDuration = 0.25`. Dodge = tap B (Sprint,
pad mask 0x2000); the plugin cannot know tap vs hold until release, so the roll starts when the button
comes UP (<0.25 s). Only fix is a dedicated dodge button (iDodgeKey accepts pad codes 266-281).
Padborn's own hold-wait router (holdSeconds 0.6) is gated on `OStimBridge::SceneActive()` - it adds
NOTHING outside OStim scenes. Padborn sprint rescue is disabled by config.

**Lane 3 - script-driven actions** (bath key, Gather, anything Papyrus before SendAnimationEvent):
the suspended-stack queue, see [[papyrus-crosshair-event-backlog]]. Budget 2.4 ms set 09-09, untested.

**Lane 4 - attacks: no input-side delay.** Engine sends attackStart on button DOWN; MCO does not hook
input; Simple Power Attack is MCO-mode on mouse 5 (pad uses vanilla hold, fInitialPowerAttackDelay
untouched = 0.3). What is felt is the moveset's own anticipation (Nolvus packs: 1.4-3.8 s mean
attack, [[stances-ng-bear-wolf-hawk-identity]]) times Bear's -20% attack speed.

**Not the cause:** Pandora output is current (09-09 08:29, after the stance packs); Animation Queue
Fix loaded; OAR parse 30-70 ms per project; BDI's 801 "Fail to Inject PIE" warnings are load-time
sub-graph noise (MCO transition graphs), not per-input.
