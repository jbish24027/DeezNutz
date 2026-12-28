---
name: nsr-papyrus-late-figure-is-its-own-loop
description: "NSR.log \"Papyrus running N s late\" (13-22 s) is NSR's own heartbeat loop, not a slow script engine; checked 2026-12-07 with DumpPapyrusStacks"
metadata:
  node_type: memory
  type: project
  originSessionId: 09b4bfa8-77e1-471c-8fa9-e20d3565072e
  modified: 2026-12-07T15:12:56.460Z
---

NSR.log prints "Papyrus running 13-22 s late on average" all hour on the AZURITE profile. Checked 2026-12-07 (route `rec-dps`, three `DumpPapyrusStacks` listings 10 min into an outdoor recruited save): only 6-12 scripts running, mostly `Utility.Wait`, including NSR's own `NSR_PlayerAliasScript.DogsBark/PartFour`. Follower Banter's 85 s poll timer was on time in the same hours. So the figure measures NSR's own loop (script calls `NSR_DirectorHeartbeat(afExpected)` after its own long waits), not the whole script engine.

**Why:** I chased this as "late scripts" for days. The load-time stack dump (273-330 `AX_ValQuestAliasScript.OnMagicEffectApply` stacks, fed by Stealth Kill Detection Fix's cloak, SOS setup, HeightSizeFix, IDE Hearthfire) is a harmless burst at load; the handler is three global reads and it is gone in steady state.

**How to apply:** do not treat the NSR lateness line as proof of script lag. To check real lag, use `console DumpPapyrusStacks` mid-run (route `_tools\game-test-driver\routes\rec-dps.route.txt`) or the banter poll spacing.
