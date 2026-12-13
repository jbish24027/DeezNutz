// SPDX-License-Identifier: GPL-3.0-or-later
// Every Crumb Counts — Copyright (C) 2026 narziel. See COPYING and THIRD_PARTY_LICENSES.txt.

#pragma once

// Settings read when data is loaded (kDataLoaded) and again on every game load.
// File: Data/SKSE/Plugins/EveryCrumbCounts/EveryCrumbCounts.json. Missing key: default value below.
namespace Config
{
	// Location category: a location belongs to it if it has one of these keywords (EditorID).
	struct LocationCategory
	{
		std::string              name;  // key of keepRateByLocation
		std::vector<std::string> keywords;
	};

	// Seasonal extension: foods with one of these keywords use their own factor per season
	// (index 1 winter, 2 spring, 3 summer, 4 autumn; index 0 unused).
	struct SeasonFoodGroup
	{
		std::string              name;
		std::vector<std::string> keywords;
		std::array<float, 5>     factor{ 1.0f, 1.0f, 1.0f, 1.0f, 1.0f };
	};

	struct Settings
	{
		// Seasonal extension (Authoria build). Factors multiply keep_rate_by_location; shifts are added
		// to the chance none values. Index 1 winter, 2 spring, 3 summer, 4 autumn.
		bool                         seasonsEnabled{ true };
		std::string                  forceSeason;  // "winter", "spring", "summer", "autumn": for testing
		std::array<float, 5>         seasonKeep{ 1.0f, 0.75f, 0.85f, 1.0f, 1.25f };
		std::array<int, 5>           seasonChanceShift{ 0, 10, 5, 0, -10 };
		std::vector<std::string>     seasonExempt{ "inn", "store", "player_house" };
		std::vector<SeasonFoodGroup> seasonFoodGroups;

		std::string   logLevel{ "info" };
		bool          enabled{ true };
		std::uint32_t seed{ 1337 };  // seed of the deterministic roll (keep or remove)

		// Food placed in the world (WorldFood).
		bool world{ true };

		// Drinks: handled like food if true, never touched if false. A drink is a food item whose
		// consumption sound is in drinkSounds ("Plugin.esp|0xLOCALID").
		// Sound checked with the [Food] census: meads, wines, rum, Colovian brandy.
		bool                     drinks{ true };
		std::vector<std::string> drinkSounds{ "Skyrim.esm|0x0B6435" };

		// Food items with one of these keywords (EditorID) are never touched. VendorItemFoodRaw: raw
		// meat and other raw animal products (36 items in the census); hunting must stay the source.
		std::vector<std::string> excludedKeywords{ "VendorItemFoodRaw" };

		// Share of placed food that stays, per location category (0 = all removed, 1 = none removed).
		std::map<std::string, float> keepRateByLocation{
			{ "city", 1.0f },
			{ "inn", 1.0f },
			{ "store", 1.0f },
			{ "house", 1.0f },
			{ "player_house", 1.0f },
			{ "barracks", 1.0f },
			{ "farm", 0.8f },
			{ "hunter_camp", 0.6f },
			{ "wilderness", 0.1f },
			{ "dungeon", 0.0f },
			{ "bandit_camp", 0.15f },
			{ "unknown", 1.0f },
		};

		// Order = priority when one location has keywords from several categories.
		std::vector<LocationCategory> locationCategories{
			{ "player_house", { "LocTypePlayerHouse" } },
			{ "inn", { "LocTypeInn" } },
			{ "store", { "LocTypeStore" } },
			{ "farm", { "LocTypeFarm" } },
			{ "bandit_camp", { "LocTypeBanditCamp" } },
			{ "hunter_camp", {} },
			{ "barracks", { "LocTypeBarracks", "LocTypeCastle", "LocTypeMilitaryCamp" } },
			{ "dungeon", { "LocTypeDungeon", "LocTypeCave", "LocTypeNordicRuin", "LocTypeDraugrCrypt",
							 "LocTypeDwarvenAutomatons", "LocTypeFalmerHive", "LocTypeAnimalDen", "LocTypeMine",
							 "LocTypeVampireLair", "LocTypeWarlockLair", "LocTypeHagravenNest", "LocTypeForswornCamp",
							 "LocTypeGiantCamp", "LocTypeDragonLair", "LocTypeMilitaryFort", "LocTypeClearable" } },
			{ "house", { "LocTypeDwelling", "LocTypeHouse" } },
			{ "city", { "LocTypeCity", "LocTypeTown", "LocTypeSettlement", "LocTypeHabitation" } },
		};

		// Keywords that make an AlchemyItem a food item even without the "food" flag.
		std::vector<std::string> foodKeywords{ "VendorItemFood" };

		// Barrels, sacks, crates: lists chosen automatically (LeveledLists), chance none raised to
		// containerChanceNone. Never a list used by a merchant chest.
		bool                     containers{ true };
		std::vector<std::string> excludedLists;      // "Plugin.esp|0xLOCALID": never modified
		std::uint32_t            maxNpcSharing{ 5 };  // above this, the list is left to the corpse copies
		// Corpses: poor copies of the food lists, given only to hostile NPCs.
		bool                     corpses{ true };   // read at launch: switching it to true needs a game restart
		std::vector<std::string> sparedFactions;    // "Plugin.esp|0xLOCALID": their members keep their lists
		std::uint8_t             containerChanceNone{ 85 };
		std::uint8_t             corpseChanceNone{ 75 };

		// Classification fixes: "Plugin.esp|0xLOCALID" of a cell or a location (LCTN) → category.
		// A location also applies to its child locations.
		// Dayspring Canyon (Fort Dawnguard and its approach) has no location keyword: without this, the
		// food that faction hall mods place around the fort counts as wilderness.
		std::map<std::string, std::string> locationOverrides{
			{ "Dawnguard.esm|0x004C1F", "barracks" },
		};

		std::vector<std::string> excludedFoods;  // "Plugin.esp|0xLOCALID"
	};

	inline Settings settings{};

	void Load();

	// Resolves a form reference "Plugin.esp|0xLOCALID" (local ID, without the load order index).
	// Returns nullptr (and logs) if the text is invalid or the form is missing.
	RE::TESForm* ResolveForm(std::string_view a_ref);

	// Reverse of ResolveForm, for logs: "Plugin.esp|0xLOCALID".
	std::string FormLabel(const RE::TESForm* a_form);
}
