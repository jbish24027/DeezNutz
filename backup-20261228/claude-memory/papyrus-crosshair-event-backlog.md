---
name: papyrus-crosshair-event-backlog
description: "Input-to-animation lag = the Papyrus suspended-stack queue sitting at ~500-600 dispatched-but-never-started stacks. Three separate producers measured so far: six OnCrosshairRefChange handlers (09-08), Rite of Arcana's player-alias OnMagicEffectApply (~540, 09-09), Sekiro Combat S _SKII_BlockHitScript.OnHit (598, 09-09). fUpdateBudgetMS/fExtraTaskletBudgetMS raised to 2.4 on the active profile 09-09, untested"
metadata:
  type: project
  modified: 2026-09-09
---

**Symptom:** long delay between pressing a key and the animation starting. Anything that routes
through Papyrus before it sends an animation event waits at the back of the queue.

**Mechanism (proven 09-09):** the stack dumps show 500-600 stacks with **Frame count: 0** and
"Waiting on other stack for call" — events the engine dispatched that have never begun executing.
One handler dominates each dump. The queue is at steady state: it is fed as fast as the default
1.2 ms/frame budget drains it. Measured script latency 112-230 ms.

**Producers measured so far, one per session:**
- 09-08: six `OnCrosshairRefChange` handlers, 25-35 stacks each (DAK addons, DAK Fix, Kaidan,
  SimplyKnock, SOS NG, 3BA config). Every ref the crosshair crosses spawns six stacks.
- 09-09 15:39-15:42: `roa_refaliasscript.OnMagicEffectApply` — 537 / 540 / 478 across three dumps.
  Rite of Arcana's Player alias declares this event, so the engine dispatches a stack for EVERY
  magic effect applied to the player. The empty declarations in the Active/Busy states swallow it
  cheaply but do NOT stop the dispatch — only removing the event from the whole script would.
- 09-09 06:48: `_SKII_BlockHitScript.OnHit` — 598 stacks. Sekiro Combat S timed block, attached to
  the player; the body is heavy (several PlaceAtMe, HasMagicEffect, GetActorValue per hit).

**The dump itself is a second cost:** each "Suspended stack count over threshold" FREEZES the VM
and writes ~6000 lines. Three of those inside three minutes on 09-09. Papyrus logging is ON
(bEnableLogging/bEnableTrace/bLoadDebugInformation=1) on the play profile **DEEZ CS NUTZ - PBR**;
the Main Profile has them off. Turning them off removes the freezes but also the instrument.

**Lever pulled 09-09:** `fUpdateBudgetMS=2.4` + `fExtraTaskletBudgetMS=2.4` added to
`profiles\DEEZ CS NUTZ - PBR\Skyrim.ini` (backup `.bak-papyrusbudget-20260909`). Doubles the drain
rate, costs frame time. NOT yet tested in game. Other profiles untouched.
**How to apply:** the Stack Dump Summary block in Papyrus.0.log is the measurement — the top
Frequency line names the producer. Recheck it after any lever. Decompiles of the three ROA/Sekiro
scripts are in the mod folder `houseCARL - ROA_Diag`.
Related: [[dirt-and-blood-bath-strips-player]], [[verify-yourself-dont-assign-checks]].
