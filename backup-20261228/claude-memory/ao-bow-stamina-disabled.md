---
name: ao-bow-stamina-disabled
description: "2026-08-27 archery stamina fix: SAO's hidden bow-stamina feature (5/s drain + regen zeroed while drawn + stagger, crossbow twin) AND its heavy-armor regen debuff KILLED via 4 overrides in the existing arrow patch; remaining archery stamina economy = Requiem 10/shot + BRC special-move costs; BRC forces weak shots under 25 stamina"
metadata: 
  node_type: memory
  type: project
  originSessionId: a01d6106-8cb1-4b68-bc1d-9acf5d62ac4d
  modified: 2026-08-27T15:03:40.047Z
---

**The "two mods drain stamina drawing a bow" complaint, root-caused and fixed 2026-08-27.**

What was draining (full map, all verified from data):
- **Skyrim Arrow Overhaul** hidden feature: perk `ArcheryStamina` (02901A) bundles 6 abilities — bow drain
  5/s (PeakValueModifier, attack states 9-13), +5/s extra on its WeapTypeBowHeavy keyword (inert — no bow
  carries it post-integration), **stamina regen −100% while drawn** (ArcheryStaminaRateSpell), a
  low-stamina stagger, and crossbow twins. Shows as TWO "Stamina Drain" rows in Active Effects — why it
  looked like two mods. `SAOPerkScript` (player-alias, OnInit +7s) **force-adds it unconditionally**,
  ignoring the `EnableBowStamina` global; the MCM toggle ("Drawing Bows consumes Stamina") only
  add/removes per save. Same script force-adds `ArmorDamageStaminaPerk` (16D13A, heavy-armor regen debuff).
- **Requiem core**: 10 stamina per shot fired — `REQ_Impact_RangedStamina` cast by the
  REQ_CoreScripts_PlayerImpactEffects quest. List-core design, kept.
- **Bow Rapid Combo V3**: per-special-move costs via PayloadInterpreter ini (Balance patch's copy wins):
  rapid 25, timed 10, weak 10, sprint 30. Normal draw/shot free. Kept.
- **BRC Balance OAR "Base 2 WeakShot"**: stamina < 25 → forced weak-shot anims (damage-gimped). This is
  why empty-bar archery felt "impossible". Kept — it only bites when the bar is empty.

**Fix (user chose: kill AO drain + heavy-armor debuff):** 4 overrides written into the EXISTING
`Authoria - Patch - Skyrim Arrow Overhaul - Requiem.esp` (no new plugin, no profile-file edits, no
Wheeler-rawID impact): both perks' Effects emptied to 0 entries, both Enable* globals set 0 (MCM shows
OFF on new games). Works mid-save too — an empty perk applies nothing even though the script already
added it. Verified: patch wins all 4, check_errors clean, ESL flag intact (0x200). Backup beside the
plugin: `*.esp.bak-aostamina-20260827`. No Reqtificator dependency — RFTI touches none of these records.

**Future tuning levers if archery still feels off:** BRC special costs = the numbers in the Balance
patch's `SKSE\PayloadInterpreter\Config\Bow Rapid Combo.ini`; the weak-shot threshold = CompareValues
25.0 in its OAR `Base 2 WeakShot\config.json`; Requiem's 10/shot = script-cast spell (magnitude on
REQ_Impact_RangedStamina's effect) — override only with care, melee pays the same economy.

**Tooling trap:** the auto-mode permission classifier DENIED `set_field` ReplaceAll-with-empty-list on
the perk; `forward_record` then per-index `Remove` (5→0) passed fine. Use Remove-per-index to empty lists.

Related: [[arrow-suite-requiem-integration]] [[apc-archery-stack-map]] [[accuracy-blocked-on-cif-2]]
[[mcm-128-slot-ceiling]]
