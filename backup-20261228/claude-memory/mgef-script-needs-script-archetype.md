---
name: mgef-script-needs-script-archetype
description: PROVEN root cause - a Papyrus script on a MagicEffect only runs when Archetype.Type = Script; any other archetype makes the script silently never fire
metadata:
  type: reference
---

Cost three failed in-game test rounds on 2026-08-21 before it was proven.

**A MagicEffect's attached VMAD script does NOT run unless `Archetype.Type = Script`.** With
`ValueModifier` (or presumably any other archetype) the effect applies normally, the script is
loaded fine, and `OnEffectStart` NEVER fires. There is NO error: no Papyrus log line, no
"Cannot open store for class", nothing. It is indistinguishable from "the mod is not installed".

**The proof** (both independent, both local - do not re-derive from theory):
- `Authoria_WashRadiusEffect` (000800:Authoria - Patch - Dirt and Blood Tweaks.esp), the Wash
  Followers power that demonstrably works in this load order, is `Archetype.Type = Script`,
  ActorValue None, flags `Recover, NoHitEvent, NoDuration, NoMagnitude, NoArea, FXPersist`.
  Copy that shape for any script-only effect.
- RaceMenu's `.skse` co-save is a direct oracle for overlay work: it contained
  `actors\character\overlays\default.dds` plus SFO/RX overlay paths (so the overlay system was
  live and writing) while `mzin` / `DirtFX` occurred ZERO times - i.e. the script had never run.

**Why:** silent failure. Three rounds were spent fixing real-but-secondary bugs (node case,
free-slot test, key stack, GetIsID) because nothing in the log pointed at the archetype.
**How to apply:** when authoring ANY MagicEffect whose purpose is to run a script, set the
archetype to Script at creation time (houseCARL: `field_path:"Archetype"`, verb Set, compose
`{type:"MagicEffectArchetype", ctor_args:["Script"], fields:{ActorValue:"None"}}` - Type is a
discriminator and cannot be Set directly). Then trace at the TOP of OnEffectStart, before any
guard, so the log proves the event fired at all.
Diagnostic order that finally worked, reuse it: Papyrus log -> .ess plugin list (is it loaded)
-> .skse co-save (did the asset-level work happen) -> compare against a KNOWN-WORKING record of
the same kind already in the load order. Related: [[racemenu-overlay-scripting-rules]],
[[getisid-player-never-matches]], [[player-dirt-overlay-bridge]].
