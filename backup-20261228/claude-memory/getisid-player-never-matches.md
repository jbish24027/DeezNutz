---
name: getisid-player-never-matches
description: HARD-WON: a GetIsID Player condition on a magic effect never matches the player in Authoria; use a keyword gate or player-only spells instead
metadata:
  type: reference
---

Proven in-game 2026-08-21, cost a whole test cycle. A magic-effect condition
`GetIsID == Player (000007:Skyrim.esm)` **does not match the player** in this load order,
in either direction:
- An effect gated `GetIsID Player == 1` never applies to the player (its script never runs -
  zero Papyrus traces, and no "Cannot open store" error either: the effect simply never starts).
- The SAME effect gated `GetIsID Player == 0` still applies to the player.

The parameter was NOT the problem: `000007:Skyrim.esm` really is the Player NPC_ record
(verified by reading it - its Name field is even the character's name). RunOnType was Subject,
RunOnTypeIndex -1, same as a sibling condition on the same record that works.

**What DOES work on the same records:** `HasKeyword <race keyword> == 1` with RunOnType Subject -
race keywords propagate to actors, and UBE's own `UBE_BodyRace` gate is proven live.

**Why:** every failure here is silent - no error, no log line, the effect just never starts, so
it reads as "the mod did nothing" and sends you back to the plugin, which is fine.
**How to apply:** never use GetIsID to mean "is the player" in a magic-effect condition here.
Prefer, in order: (1) find out whether the spell is player-only already and drop the test -
Dirt and Blood's `Dirty_Spell_Dirt1..4` are PlayerRef-only, NPCs use `Dirty_Spell_DirtForNPCs`;
(2) a keyword condition; (3) an `akTarget != Game.GetPlayer()` guard inside the script.
Verify a plugin is actually loaded by parsing the .ess plugin list (regular + light) rather than
assuming. Related: [[player-dirt-overlay-bridge]], [[racemenu-overlay-scripting-rules]].
