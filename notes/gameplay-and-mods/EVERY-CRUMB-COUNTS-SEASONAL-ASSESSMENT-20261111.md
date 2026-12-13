# Every Crumb Counts - seasonal version: assessment (11 Nov 2026)

**Status: assessment only. Nothing built or installed.** Source read: Every Crumb Counts 1.1.2 (GPL-3.0, ~1,800 lines C++).

## Verdict
**Doable, and a good fit.** It needs our own build of the plugin ("Every Crumb Counts - Authoria Seasonal"). It cannot be done with the settings file alone, because the original has no idea what season it is.

## The user's design (answers 11 Nov)
- Winter scarce, autumn plentiful, spring lean, summer normal.
- Strength: gentle to moderate.
- Applies everywhere **except inns**. Merchants never touched (already true in the original).
- Specific foods follow the season (fresh produce rare in winter; meat, cheese, bread stay).
- Solstheim follows the same season as everywhere else.
- Base preset: gentle, so **Light**.

## How the original works (what the code does)
1. **Placed food** (tables, shelves): decided the moment an area loads. Each item gets a fixed dice roll from its ID and a seed; if the roll is above the "keep rate" for that kind of place, the item is flagged hidden. Nothing is deleted.
2. **Barrels, sacks, crates:** at game start (and on every save load) it raises the "chance of nothing" on food-only loot lists. It remembers the original numbers and can put them back.
3. **Hostile corpses:** at game start it makes poorer copies of food lists and hands them to hostile NPCs.
4. Settings are re-read on every save load.

## What has to change for seasons
| Piece | Change | Difficulty |
|---|---|---|
| Know the season | Ask Seasons of Skyrim (its `GetCurrentSeason` function, which also respects season overrides such as Select Your Season). Fallback: work it out from the calendar month using the same month table as your Seasons settings (Season Type 5). | Small |
| Placed food | Multiply the keep rate by a season factor, per place type, at the moment the area loads. Already the right spot in the code. | Small |
| Specific foods | Extra factor per food group, read from keywords. **Your game already has the groups:** `OCF_AlchFood_Fruit`, `_Vegetable`, `_Meat`, `_Cheese`, `_Bread`, `_Fish`, `_Egg`, plus `VendorItemFoodPreserved` / `VendorItemFoodSalted`. Fully configurable in the settings file. | Small to medium |
| Barrels and corpses | Re-apply the "chance of nothing" with the season factor whenever the season changes (the roll-back code already exists). | Small |
| Season change mid-game | Areas already loaded keep their food until they reload; barrels refill on their normal ~10 day reset. So the change rolls in gradually. No save data needed. | None (by design) |
| Inns | Factor fixed at 1.0. | Trivial |

## Limits to know
- **Hidden food comes back when the season gets richer, and food you left on a shelf can disappear when it gets poorer.** Only items you have not picked up. Items you own, drop or keep in your houses are never touched (unchanged from the original).
- **Per-food rules work on placed food only.** Barrels and corpses get the overall season factor, not per-food rules (their lists mix foods; changing list contents is a much bigger and riskier edit). Could be a later version.
- Foods without an OCF group keyword fall back to the overall season factor. I will list them from the mod's own food census log after the first run.
- Our build must be rebuilt if the author ships an update we want.

## Suggested starting numbers (all in the settings file, easy to tune)
Overall keep-rate factor: **winter x0.75, spring x0.85, summer x1.0, autumn x1.25** (capped at 100%).
Fresh produce (fruit, vegetable): **winter x0.4, spring x0.6, summer x1.0, autumn x1.4**.
Preserved, salted, cheese, bread, cooked meat: **x1.0 all year**.
Barrels/corpses "chance of nothing": winter +10 points, spring +5, summer 0, autumn -10.

## Camping and followers
- Winter trips need more carried food, hunting and cooking; followers eat too (SunHelm Follower Needs). Raw meat from hunting is never reduced.
- Autumn is the stock-up season. Pairs well with faster outdoor time (Dynamic Timescale).
- The fair, caravan camps and follower camps still need the places list from the batch plan, or they lose most food in every season.

## Build plan (if approved)
1. Add a Season module + config keys (`season_factors`, `seasonal_food_groups`) to the 1.1.2 source.
2. Build for 1.6.1170 with the existing C++ toolchain; install as its own mod in place of the stock DLL.
3. Ship the Light preset + seasonal numbers + places list.
4. First run: read the log, fill gaps in food groups and places.
5. Test on a new game in two seasons (season override makes that quick).

**Rough size: medium** (code change is small; most time is build setup, the places list and log-checking after your first run).
