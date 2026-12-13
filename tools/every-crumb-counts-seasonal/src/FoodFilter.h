// SPDX-License-Identifier: GPL-3.0-or-later
// Every Crumb Counts — Copyright (C) 2026 narziel. See COPYING and THIRD_PARTY_LICENSES.txt.

#pragma once

// Is it food? Decided on the base object only (not on the reference).
namespace FoodFilter
{
	// Resolves the config exclusions (called after Config::Load).
	void Init();

	// AlchemyItem with the "food" flag (kFoodItem, poisons excluded by the engine) or one of the
	// config food keywords, minus: excluded_foods, excluded_keywords, and drinks (consumption sound
	// in drink_sounds) when drinks is false.
	bool IsFood(const RE::TESBoundObject* a_base);

	// Census when data is loaded: consumption sounds and keywords of food items, to choose the drink
	// sounds and the keywords to exclude (raw meat…).
	void Census();
}
