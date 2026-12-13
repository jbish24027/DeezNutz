// SPDX-License-Identifier: GPL-3.0-or-later
// Every Crumb Counts — Copyright (C) 2026 narziel. See COPYING and THIRD_PARTY_LICENSES.txt.

#pragma once

// Puts a cell in a location category (key of keep_rate_by_location).
namespace LocationRules
{
	struct Result
	{
		std::string      category;                    // "city", "dungeon", "wilderness", "unknown"…
		RE::BGSLocation* location{ nullptr };         // location of the cell (the most precise one)
		RE::BGSLocation* decidingLocation{ nullptr };  // location whose keyword (or override) decided
		std::string      decidingKeyword;
		std::string      chain;                       // chain of locations and their keywords, for the log
	};

	// Resolves location_overrides (called after Config::Load).
	void Init();

	// Cell or location in location_overrides: that category. Otherwise, the first location of the chain
	// (from the most precise to its parents) with a keyword of a category; within one location, the
	// order of the categories in the config decides. No match: "wilderness" outside, "unknown" inside.
	Result Classify(RE::TESObjectCELL* a_cell);

	// Readable name of a location: "Name [plugin|0xID]".
	std::string Describe(const RE::BGSLocation* a_loc);
}
