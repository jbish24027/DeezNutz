Authoria - Patch - Devotion UBE Race Map (built 2026-10-30)

Replaces Devotion's PDV_RaceMap.json so Devotion recognises the UBE races
(UBE_AllRace.esp) instead of locking a UBE character in as Imperial.
UBE races carry no RaceCompatibility ActorProxy keywords, so the map is the only route.

Keeps Devotion's two shipped HalfKhajiit entries, then adds 8 UBE races + their vampire forms:
Breton 2, Imperial 1, Nord 0, Redguard 9, Dunmer 5, Altmer 3, Bosmer 4, Orc 8.
UBE custom races 01/02 (not playable) are left out.

Must win over the "Devotion" mod in MO2. Needs a new character (Devotion captures race once).
Check in game: MCM -> Devotion -> Compatibility should show "Custom race -> Bosmer (mapped)".
If Devotion ever updates PDV_RaceMap.json, merge its new entries into this file.
