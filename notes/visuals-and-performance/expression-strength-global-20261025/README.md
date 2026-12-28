# Authoria - Fix - Expression Strength Global

Built 2026-10-25. Makes every face in the list more expressive.

## What it does

Each expression morph in a Skyrim `.tri` file carries one float multiplier. This mod ships copies
of every expression `.tri` that wins in the Authoria profiles with those multipliers raised:

| Morph group | Factor | Notes |
|---|---|---|
| Dialogue*, Mood*, Combat* (emotions) | **1.15x** (was 1.3x until 2026-12-19) | the part you see in conversation and idle moods |
| Brow*, Squint*, Look* (modifiers) | **1.10x** (was 1.2x until 2026-12-19) | brows, squint, eyelid gaze-follow |
| Phonemes (Aah, BMP, Eh, ...) | 1.0x | lip-sync left alone, boosting it over-articulates speech |
| BlinkLeft / BlinkRight | 1.0x | boosting pushes eyelids through the eyeball |
| CombatAnger / CombatShout on UBE heads | 1.0x | keeps "UBE - No Combat Expressions" intent (0 / 0.35x) |

Eyeball meshes (eyes*, lens*, eyewetness, eye shadow) are **not included**: their Look morphs move the
eyeball itself and would change where people appear to look. Lashes are included.

Only the 4-byte multiplier per morph changed. Vertices, triangles, UVs, names and all int16 deltas
are byte-for-byte copies of the source. Verified: 976 files, 20,519 multipliers, zero stray bytes.

## Coverage

Expression files are not shared in this list: NPC replacers (True Sons, Men of Skyrim, High Poly
Head, Argonian and Khajiit overhauls, dozens of single-NPC replacers) each ship their own copies.
This mod covers the winning file for every path across all nine profiles (no path has different
winners between profiles). Source mod per file: `_boost_manifest.csv`.

Stacks on top of `Authoria - Fix - UBE Expression Strength` (its boosted files were the source for
the UBE paths, so those get both).

## Load order

Must be at the **very top** of the mod list (highest priority) so it wins over every replacer.
No plugin, no scripts, no save data.

## Tuning / reverting

Untick the mod to revert everything. To change a single morph, scale its float again; builder and
verifier live in the authoria-repo notes for this date.

## When to rebuild

After installing a new NPC replacer that ships its own head `.tri` files, that NPC will not be boosted
until the builder is re-run against the new winners list.

## Rebuild recipe (scripts in this folder)

1. Close MO2 and the game.
2. `scan_all_profiles.py` → writes `union.json` (winning expression tri per path, all profiles; prints CONFLICT lines if profiles disagree).
3. `build_boost.py` → writes the mod into `stage/` next to the scripts (set EMO / MOD factors at the top). Reads sources from the live `mods` folder, so remove the installed Global mod from the scan or it will boost its own output twice: easiest is to untick it in every profile before step 2.
4. `verify.py` → must print `bad 0 unexpected ratios 0`.
5. Replace `mods\Authoria - Fix - Expression Strength Global` with the staged folder; the modlist entries already exist.

## 2026-12-19 retune

User found faces a bit too strong (NPCs and Kaidan). Factors lowered in place to 1.15x / 1.10x with `rescale_in_place.py` (edits only the multipliers the first build touched, so the UBE neck freeze is kept). `tally_current_factors.py` prints the factors currently installed. To go lower again, change EMO / MOD at the top of `rescale_in_place.py` and its 1.3 / 1.2 match values to the current ones.
