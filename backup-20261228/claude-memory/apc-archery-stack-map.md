---
name: apc-archery-stack-map
description: Accurate Projectile Collision installed 2026-08-18; how the archery/locational-damage stack fits together and the one gameplay consequence to expect
metadata: 
  node_type: memory
  type: project
  originSessionId: 1a7ff499-92cc-44a2-ba11-fc2ba1953595
  modified: 2026-08-18T16:48:35.923Z
---

**Installed 2026-08-18, live in `DEEZ CS NUTZ`:** Accurate Projectile Collision 2.0.0 (DLL only, no
plugin), sitting above `Precision - Accurate Melee Collisions` in the Gameplay - Frameworks block.
Disabled in the other three profiles. Details: `C:\1. AUTHORIA\MODS-ADDED-20260818-APC-ACCURACY-WHEELER.md`.

**How the pieces actually connect (verified, not assumed):**
- APC 2.0 does **not** hook arrow collision itself. It registers a Precision **collision-layer setup**
  callback plus a filter-comparison callback via **Precision API v4**. Precision 2.0.4 is the newest
  build that exists and already serves v4 (its log shows an InterfaceVersion 4 request).
- Core Impact Framework hooks `ArrowCollision`/`MissileCollision` at vtable index 190. That is a
  *different stage* from APC's Havok filter callback, so they chain. Not a conflict — do not "fix" it.
- Scanned all 351 SKSE DLLs in `mods\`: only **Parrying RPG** and **SCAR V2** touch the Precision API,
  and **nothing** else registers a layer-setup callback. APC owns that surface.
- Smooth Arrow Trails and Fixes corrects the arrow's *own* collision box after landing. Unrelated
  surface, same author, no overlap.

**Two locational-damage systems were already running before APC** (pre-existing, not caused by it):
`Archery Locational Damage` 2.1.5 driven by the large config Skyrim Arrow Overhaul ships, and
`Locational Damage AE` 1.2.1 with projectile damage on. Both resolve the body part from where the
arrow landed, so APC improves their input rather than fighting them.

**The Arrow Overhaul config is 100% keyword-driven** — it branches on `ArrowBodkin`/`ArrowBroadhead`/
`ArrowCrescent`/`ArrowHammer`/`ArrowNormal` and on the armour covering the hit node. Verified the
Requiem patching did **not** strip those: 101 arrow records carry them, the Authoria Arrow Overhaul
Requiem patch wins 95, and iron/steel/daedric winners carry the Requiem armour-piercing tier **and**
the Arrow Overhaul arrow type together. If archery ever goes inert, re-check this first — a Requiem or
Reqtificator override that drops the arrow-type keyword silently kills the whole config.

**Consequence to expect in game:** arrows now hit arms and legs they used to fly through, and the
Arrow Overhaul config gives most arrow types **zero damage + a bounce** against heavy armour on limbs,
helmets and cuirasses. So archery vs heavily armoured enemies gets weaker and shot placement matters.
If it feels too harsh the lever is the Arrow Overhaul config's limb multipliers, **not** APC.

**Accuracy (Localized Combat Damage) 1.0.0 is installed but DISABLED everywhere.** It hard-gates on
Core Impact Framework **2.0.3+** and the installed framework is 1.2.8, so it refuses to load. See
[[accuracy-blocked-on-cif-2]].

**Why:** the user asked for a thorough archery check before this went in; redoing the DLL scan and the
keyword verification costs a lot of calls.
**How to apply:** treat the CIF/APC hook overlap and the two stacked locational-damage mods as known
and deliberate. Related: [[arrow-suite-requiem-integration]], [[authoria-full-plugin-cap]],
[[nothing-below-flat-maps-and-outputs]].
