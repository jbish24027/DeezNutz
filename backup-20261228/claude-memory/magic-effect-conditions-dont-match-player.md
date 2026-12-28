---
name: magic-effect-conditions-dont-match-player
description: PROVEN - magic-effect conditions (HasKeyword, GetIsID) with RunOnType=Subject do not resolve on the PLAYER in Authoria; gate in Papyrus or remove the gate
metadata:
  type: reference
---

Proven 2026-08-22 after seven in-game rounds. On the PLAYER, a magic-effect condition evaluated
with RunOnType=Subject comes back "no match" for BOTH functions tested:
- `GetIsID == Player (000007)` - an effect gated ==1 never applies to the player; gated ==0 it does.
- `HasKeyword <race keyword> == 1` - same inversion: Dirt and Blood's vanilla dirt effect, gated
  `HasKeyword UBE_BodyRace == 0` (non-UBE actors ONLY), drew on a UBE-race player, while the UBE
  effect gated ==1 did not. Proof by elimination: the UBE effect had already been removed from the
  spell, so the only shader left in it was the vanilla one, and it was visibly drawing.

Papyrus is NOT affected - `Race.HasKeyword(kw)` on the same character returns TRUE every poll
(logged). So the data is right; the CONDITION SYSTEM is what fails to see it here.

**Why:** it fails silently and inverts, so an effect you gated ON is skipped and the one you gated
OFF runs - which reads as "the mod did nothing" while the old visual persists. Cost four rounds
before it was isolated (it hid behind a second, independent bug: a script on an MGEF needs
Archetype=Script, see [[mgef-script-needs-script-archetype]]).
**How to apply:** never gate anything player-facing on a magic-effect condition in this load
order. Instead: (1) check whether the spell is already player-only and drop the gate entirely -
Dirt and Blood's Dirty_Spell_Dirt1..4 are PlayerRef-only, so their effect lists were made
conditionless; (2) gate in Papyrus (Race.HasKeyword / Game.GetPlayer()); (3) drive visuals from a
quest-alias poll rather than a magic effect. Related: [[getisid-player-never-matches]],
[[player-dirt-overlay-bridge]], [[racemenu-overlay-scripting-rules]].
