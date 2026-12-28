---
name: companions-giant-requiem-scaling
description: The Take Up Arms giant is Requiem-scaled to level 30 with level-30 armour skills while every other giant is level 70 - it has 4000 HP but almost no damage resistance, which is why it melts
metadata:
  node_type: memory
  type: project
---

`C00GiantForWhiterunBattle` (`0C97D1:Skyrim.esm`), placed as `C00GiantREF` (`0C97D2`), is the giant
Aela/Farkas/Ria fight outside Whiterun. Winner is `Requiem for the Indifferent.esp` (Reqtificator).

Measured 2026-08-30 against `EncGiant02` (`030437`), which is what every ordinary giant is:

| | C00 giant | ordinary giant |
|---|---|---|
| Level | 30 | 70 |
| One-handed / two-handed | 24 / 25 | 72 / 73 |
| Block | 18 | 50 |
| Light armor / heavy armor | 18 / 12 | 50 / 28 |
| Race base health + offset | 1000 + 3000 = 4000 | 250 + 1000 = 1250 |
| Race unarmed damage | 2 | 60 |
| Race attack DamageMult | 0.1 | normal |

It carries 3x a real giant's health but a level-30 armour profile, and its race
(`C00GiantOutsideWhiterunRace`, `0CAE13`) lands attacks at a tenth damage. Requiem built it as a
training dummy on purpose. **Health is not the weak stat - damage resistance is.**

**Nexus "Tougher Companions Giant" (mod 60502) is useless here.** It is one full RACE override of
`0CAE13` setting health 100 -> 1000, which Requiem already sets. After Requiem it strips Requiem's
2 keywords, 2 abilities and rewritten attack data; before Requiem it does nothing.

**Fix shipped 2026-08-30:** mod `Authoria - Requiem - Companions Giant`, one SkyPatcher line at
`SKSE/Plugins/SkyPatcher/npc/Authoria - Companions Giant/Skyrim.esm.ini`:
`filterByNpcs=Skyrim.esm|0C97D1:changeStats=healthMult=2` (user chose health-only). Runtime, so it
survives a Reqtificator rerun and costs no plugin slot. Verified 0 conflicts via
`housecarl_skypatcher_layer`. If it still dies fast, the next dial is `changeSkills=block=50,
lightarmor=50,heavyarmor=28` - the armour gap, not more HP.

Related: [[reqtificator-254-master-cap]], [[requiem-npc-add-never-replace-spells-perks]],
[[authoria-full-plugin-cap]], [[tool-output-awareness]].
