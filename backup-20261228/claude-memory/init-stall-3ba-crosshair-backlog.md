---
name: init-stall-3ba-crosshair-backlog
description: "Recurring new-game stall (no final \"proceed\" popup) = MCM Recorder step for 3BA ($MODNAME, Scroll Lock keys) stuck behind 3BA MCM's OnCrosshairRefChange backlog; NOT the 128 cap once MCM Unlocked is in"
metadata:
  node_type: memory
  type: project
  originSessionId: 6965a7e5-5afd-45ff-b5e9-cdac0763a999
  modified: 2026-11-20T15:59:25.038Z
---

**2026-10-24, first new game on MCM Unlocked 2.1.6:** after RaceMenu the character stood forever, no
"proceed" (finish) popup, no button helps. Papyrus log: Requiem, welcome, Starting Choices, traits,
difficulty all finished; stuck at `_Authoria_Init_MasterSequence` line 112 (MCM Recorder playback,
Authoria_Base) on step `0016_$MODNAME` (3BA keys -> 70 Scroll Lock). 3BA's menu (`mus3baddonmcm`,
Mus3BAddon FE4E2815, registers as "$MODNAME") DID register (137 menus registered, so the cap is gone)
and the recorder FOUND the option (state OPTION_Keymap_P), but froze at McmRecorder_Player line 203
`mcm.GetState()`: a call into the 3BA script object, which had **573 queued OnCrosshairRefChange**
events (handler is one line, `CrossHairRef = ref as Actor`). Five other crosshair scripts had ~550 each
(KInteract, DAK steal label, SimplyKnock, DAK addons, SOS player alias) -> VM starved, "Suspended stack
count over warning threshold" every minute. Vanity cam is not the cause (fAutoVanityModeDelay=9999999).

Same step stalled on 10-14 (low fps), 10-17 (cap), 10-23 (cap). The step lives in Authoria_Base\0016,
Authoria_Easy\0016, Authoria_Hard\0017. Log trail = always check the step name in the stack dump first.
**FIX 2026-10-24 (user's choice):** the 3BA step was REMOVED from all three recordings (moved to
`C:\1. AUTHORIA\_backups\2026-10-24 - init 3BA step removed`; repo copies deleted, uncommitted). The user
sets 3BA's two keys to Scroll Lock by hand in its MCM. Never re-add a 3BA recorder step. User confirmed on a new game 2026-10-24: "went fine".
**2026-11-20:** the six crosshair queues still pile up on every new game, but only WHILE the init MCM Recorder plays (22 -> 239 each, 05:58-06:02); they drain when playback finishes and the dumps stop. Harmless after init; do not blame later lag on it ([[nsr-postures-disabled-stuck-arms-20261025]]).
Related: [[mcm-128-slot-ceiling]], [[mcm-recorder-uses-raw-keys]].
