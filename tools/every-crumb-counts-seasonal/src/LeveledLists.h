// SPDX-License-Identifier: GPL-3.0-or-later
// Every Crumb Counts — Copyright (C) 2026 narziel. See COPYING and THIRD_PARTY_LICENSES.txt.

#pragma once

// Food leveled lists of barrels, sacks and crates, and of hostile NPCs.
//
// For each ordinary container, we walk down its lists to the highest one that only produces food,
// and raise its chance none in memory. A list reached by a merchant chest, shared with too many NPCs,
// tied to a global or excluded by the config is never modified: we then go down to its sub-lists.
// Nothing is written to a plugin.
namespace LeveledLists
{
	// Restores the original values, then applies the current config. Called when data is loaded and
	// on every game load (config read again).
	void Apply();

	// Once when data is loaded (after Apply): creates in-memory copies of the food lists and wires them
	// into the inventory and death item of hostile humanoid NPCs (aggressive or more, except guards and
	// spared factions). "Food only" copies get their chance none raised to corpse_chance_none (updated
	// by Apply on every game load); the originals, used by merchants and peaceful NPCs, do not change.
	// Changing spared_factions needs a game restart.
	void BuildCorpses();

	// After every game load: checks that no form from the save took the ID of a copy (the copies have
	// dynamic FF IDs, like forms created in game).
	void CheckClones();
}
