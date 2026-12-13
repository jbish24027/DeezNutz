// SPDX-License-Identifier: GPL-3.0-or-later
// Every Crumb Counts — Copyright (C) 2026 narziel. See COPYING and THIRD_PARTY_LICENSES.txt.
// Seasonal extension (Authoria build, 2026-11-11): reads the current season from Seasons of Skyrim
// and scales the keep rates and chance none values with it.

#pragma once

namespace Season
{
	// 0 = none/unknown (neutral: every factor is 1), 1 = winter, 2 = spring, 3 = summer, 4 = autumn.
	// Same numbering as SeasonsOfSkyrim.psc.

	// Reads po3_SeasonsOfSkyrim.ini (season type and month table) for the calendar fallback.
	void Init();

	// A save is about to load: neutral until the game is running again.
	void OnPreLoad();

	// A game is running (new game or save loaded): start asking for the season.
	void OnGameStart();

	// Cheap, throttled: asks Seasons of Skyrim again and re-applies the lists if the season changed.
	void Poll();

	int         Current();
	const char* Name(int a_season);

	// Multiplier of the keep rate for one placed food item in a location category.
	float Factor(const std::string& a_category, const RE::AlchemyItem* a_food);

	// Points added to container_chance_none and corpse_chance_none.
	int ChanceShift();
}
