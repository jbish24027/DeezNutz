---
name: accuracy-blocked-on-cif-2
description: "RESOLVED 2026-08-18 - CIF updated to 2.0.4, Accuracy now live as Locational Damage AE's replacement; Archery Locational Damage deliberately kept (it's Arrow Overhaul's whole engine, Accuracy can't touch it)"
metadata: 
  node_type: memory
  type: project
  originSessionId: 1a7ff499-92cc-44a2-ba11-fc2ba1953595
  modified: 2026-08-18T17:22:57.989Z
---

**Superseded the 2026-08-18-morning blocked state.** Core Impact Framework updated 1.2.8 → 2.0.4
(user supplied the archive), `Accuracy (Localized Combat Damage)` is now **enabled** in `DEEZ CS NUTZ`
only (disabled placeholder in the other 3 profiles, same convention as APC/Outfit Wheeler). See
[[apc-archery-stack-map]] for the archery/projectile context this sits inside.

**The user wanted Accuracy to replace BOTH existing locational-damage mods. Only one swap was safe —
verified via a 3-agent parallel audit, not assumption:**

1. **`Locational Damage AE` → disabled in all 4 profiles.** Clean swap, confirmed safe two ways:
   - CIF's biped mapping (`BM_NPCs.json`) keys off **skeleton file path**, not race. The player's
     `00UBE_BretonRace` record points at the standard `skeleton_female.nif` path (UBE reskins the body,
     doesn't swap the skeleton), so it hits CIF's normal human-skeleton mapping entry. Hit-location
     detection works for this character.
   - Feature parity is not 1:1 — Accuracy has no equivalent for LocationalDamageAE's status effects
     (disarm, spell interrupt, knockdown, stagger-causing, magicka/stamina drain, movement/weapon-speed
     debuffs). It only remaps raw per-location damage numbers, but adds its own per-armor-class
     effectiveness modeling LocationalDamageAE never had. User accepted this tradeoff explicitly.

2. **`Archery Locational Damage` → deliberately KEPT enabled, per explicit user choice.** This one is
   NOT a redundant locational-damage mod — it is the **sole trigger path** for Skyrim Arrow Overhaul's
   entire per-arrow-type mechanic set. Verified by resolving all 10 of Arrow Overhaul's named spell
   effects (`ArcheryStagger`, `ArcheryBleeding1/2`, `SilverArrowEffect`, `FalmerArrowEffect`,
   `ArcheryTrickshotKnockoutSpell`, `ArcheryLegFall`, `ArcheryLegInjury`, `ArcheryDisarm`,
   `ArcheryCrescentNeck`) and searching EVERY record type across the whole load order for a reference
   to any of them: **zero hits, anywhere.** AMMO has no script/OnHit/enchantment field in Bethesda's
   schema at all — Arrow Overhaul's arrows are pure data (keywords + description flavor text only).
   The `ArcheryLocationalDamage.ini` (shipped by "Skyrim Arrow Overhaul FOMOD Installer - SPID") +
   `ArcheryLocationalDamage.dll` combo is the only code path that ever casts these spells or implements
   the armor-deflection/bounce mechanic (`Deflect=true` has no Bethesda-record equivalent to fall back
   on). Disabling it would make every arrow type functionally identical — headshots, silver/Falmer/
   hammer effects, leg injuries, disarms, deflection all permanently inert, with Accuracy providing
   only a generic damage-number remap in their place. **Never disable this mod as part of a "consolidate
   locational damage" cleanup** — it isn't a locational-damage mod in the redundant sense, it's Arrow
   Overhaul's engine.

**Accuracy.ini config choices (2026-08-18):** only `[LocalizedDamage:Humanoid]` and
`[LocalizedDamage:Creature]` `bEnableFeatures` flipped false→true — these are what make it actually
apply to enemies (previously only `:Global` was true, which does nothing on its own; every category
needs its own switch). `[LocalizedDamage:Player]` left **false** (author's shipped default, user chose
to keep it — player takes normal damage regardless of hit location) even though the old
LocationalDamageAE applied its multipliers to the player too, so this is a deliberate exposure decrease.
`WeaponModifiers`, `ArmorModifiers` (Humanoid already true by author default), and `ContextModifiers`
sections were left untouched — out of scope for this swap, not evaluated.

**CIF 2.0.4 update verified safe** for both JSON-instruction mods before installing: grepped Sanguine
Symphony's 20 CIF JSONs and Hedgehog In Skyrim's JSON for the specific keys that changed in CIF 2.0.1
(`Global`/`Conditions`/`&Conditions`/`!Conditions`) — zero matches in either mod (Sanguine Symphony uses
its own `Globales` key, unrelated). 2.0.4 is a strict superset of 1.2.8's file set (3 new biped-mapping
JSONs: `BM_Animals`, `BM_Creatures_Dawnguard`, `BM_Creatures_Dragonborn`; nothing removed). Old CIF
1.2.8 backed up to `_backups\Core Impact Framework (CIF).bak-1.2.8-20260818`.

**Why:** the user's request ("use Accuracy over the other locational damage mods") read as one swap but
was actually two very different mods bundled under the same label — telling them apart before acting
was the entire point of the audit.
**How to apply:** if Accuracy ever needs re-tuning or a third locational system gets proposed, re-check
against this entry before touching Archery Locational Damage — the "it's just another locational damage
mod" framing is the trap.
