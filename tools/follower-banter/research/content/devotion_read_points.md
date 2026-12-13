# Devotion read points for the Auri / faith banter (verified 2026-10-30)

Source: Devotion.esp records (houseCARL) + Devotion's shipped .psc source (`mods\Devotion\Scripts\Source`).
All reads are soft (GetFormFromFile / StorageUtil), so the banter plugin never needs Devotion as a master.

## Globals (usable today with the existing `glob(G)` atom)

| What | Record | Values |
|---|---|---|
| Luna's Devotion race | `PDV_GLO_OriginRace` 02C5C6:Devotion.esp | 0 Nord, 1 Imperial, **2 Breton**, 3 Altmer, **4 Bosmer**, 5 Dunmer, 6 Khajiit, 7 Argonian, 8 Orc, 9 Redguard, -1 unset. Covers UBE races through the Authoria race-map fix. **Use this instead of race checks.** |
| Bosmer path | `PDV_GLO_BosmerPath` 0499D1:Devotion.esp (StateGlobal of quest PDV_StateTrack_BosmerPath 0499C5) | 0 Old Contract, 1 Living Story, 2 Exchange, 3 Bandit Road. Devotion's own getter treats anything else as Living Story; the banter gate should also require `PDV.Bosmer.SetupComplete` (below) so it doesn't fire before Luna has chosen. |
| Active standing tier | `PDV_GLO_ActiveTier` 00945B:Devotion.esp | 0 Distant, 1 Observant, 2 Faithful, 3 Devoted (player-facing words; internal words are None/Seeker/Devoted/Champion). Mirrors the active deity's tier; the "broad lane" (no single focused god) tier is not mirrored here - check in game. |

## StorageUtil values (need ONE new gate atom: an int read from PapyrusUtil StorageUtil on None)

| Key | Meaning |
|---|---|
| `PDV.Breton.Tradition` | 0 Knight's Road, 1 Hidden Art, 2 Green Way. **Authoritative**: the BretonTradition global 0499D4 is never written by the manager. |
| `PDV.Breton.SetupComplete` | 1 once Luna has chosen (Breton). |
| `PDV.Breton.DruidicStanding` | Green Way druidic standing (< 30 = "frayed"). |
| `PDV.Bosmer.SetupComplete` | 1 once Luna has chosen (Bosmer). |
| `PDV.Bosmer.PactBound` / `PDV.Bosmer.LapsedFromPact` | Green Pact bound / lapsed. |
| `PDV.Bosmer.GreenPactPenaltyActive` / `GreenPactViolationCount` | Pact broken recently / how often. |
| `PDV.Bosmer.ApostateDays` | days spent apostate. |

Proposed atom: `sint("key")` -> StorageUtil.GetIntValue(None, key, -1). Controller + compile_gates change only; PapyrusUtil is already in the list.

## Change detection (path-change and piety talks)

Use the existing flag system: e.g. flag `bos_path_living` set on `on(STATE) & glob(0499D1:Devotion.esp) == 1`, cleared when it changes;
`count()` and `polls_since()` then give "just switched to Living Story" and "how many times". Same for each tier band.
Devotion locks path changes for 7 days after a switch (TransitionLockoutDays 7), so switch talks can't spam.
