---
name: ube-arma-order-skypatcher-append
description: DISPROVEN 10-25 - Carlotta's neck seam was her runtime weight 0 vs a weight-100 facegen head (bake_weight.py, confirmed 10-29); the 10-24 Merchantress removal + zz Authoria UBE First ini are leftovers of this wrong theory; user chose 10-29 to keep both as they are
metadata:
  node_type: memory
  type: project
  originSessionId: 655315ac-8f6b-4906-802e-d155e0f7b274
  modified: 2026-10-24T16:06:38.670Z
---

2026-10-24: Carlotta Valentia (UBE race) showed neck + wrist seams. Her SPID outfit (kco_mct Merchantress, via `Authoria - Modded Outfit Distribution\kco_mct_DISTR.ini`) — user judged it was the 3BA dress showing. All mesh-side neck fixes were verified present (facegen pinned + double-sided, UBE dress pinned, ring gap 0).

**Unproven but acted on:** `Authoria - UBE Master Patch.esp.ini` adds UBE ARMAs with `armorAddonsToAdd` = appended AFTER the original DefaultRace ARMA. If the engine picks the first valid ARMA for UBE races, every such outfit renders 3BA on UBE NPCs.

Fix applied: removed Carlotta from kco_mct_DISTR.ini (back to vanilla merchant dress, whose UBE mesh in `Authoria - SMP Vanilla Coats` meets neck AND wrists with 0 gap), and added `Authoria - UBE Master Patch\SKSE\Plugins\SkyPatcher\armor\zz Authoria UBE First\UBE addons first.ini` (clearArmorAddons then re-add UBE first) for Skyrim.esm|04223C only. Backup `_backups\2026-10-24 - Carlotta UBE dress`. In-game confirm owed.

**How to apply:** if confirmed, the same reorder may be needed for other UBE NPC outfits showing 3BA seams — extend that ini rather than editing the generated master-patch ini. Note the Merchantress UBE dress itself has ~0.9-unit wrist gap (sleeve ends short of the hand) in BOTH versions — a wrist seam is NOT proof of 3BA. See [[ube-neck-seam-fix]].

**2026-10-25 CORRECTION:** Carlotta's neck seam was her RUNTIME WEIGHT 0 (GMS body weights ini) against a head baked at weight 100 -
see [[ube-neck-seam-fix]]. The ARMA-order theory is dead (UBE races have ArmorRace NULL, a 3BA ARMA cannot win there). The
kco_mct Merchantress removal + 'zz Authoria UBE First' ini were based on that theory; harmless, but her Merchantress dress can be
given back (restore the kco_mct_DISTR.ini line from `_backups/2026-10-24 - Carlotta UBE dress`) the weight bake was CONFIRMED in game 10-29; USER DECISION 10-29: keep Carlotta in the vanilla merchant dress and leave the zz Authoria UBE First ini in place. Do not re-ask.
