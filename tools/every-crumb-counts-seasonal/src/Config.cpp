// SPDX-License-Identifier: GPL-3.0-or-later
// Every Crumb Counts — Copyright (C) 2026 narziel. See COPYING and THIRD_PARTY_LICENSES.txt.

#include "Config.h"

namespace Config
{
	namespace
	{
		const std::filesystem::path kFile{ "Data/SKSE/Plugins/EveryCrumbCounts/EveryCrumbCounts.json" };

		std::optional<nlohmann::json> ReadJson(const std::filesystem::path& a_path)
		{
			std::ifstream file{ a_path };
			if (!file) {
				logger::warn("Config missing: {} (default values)", a_path.string());
				return std::nullopt;
			}
			try {
				return nlohmann::json::parse(file, nullptr, true, true);  // comments allowed
			} catch (const std::exception& e) {
				logger::error("Invalid config: {} ({}) — default values", a_path.string(), e.what());
				return std::nullopt;
			}
		}

		template <class T>
		void Get(const nlohmann::json& a_json, const char* a_key, T& a_out)
		{
			if (auto it = a_json.find(a_key); it != a_json.end()) {
				try {
					a_out = it->get<T>();
				} catch (const std::exception& e) {
					logger::warn("Key '{}' ignored: {}", a_key, e.what());
				}
			}
		}

		// { "winter": x, "spring": x, "summer": x, "autumn": x } into indexes 1 to 4.
		template <class T>
		void GetSeasonValues(const nlohmann::json& a_json, std::array<T, 5>& a_out)
		{
			if (!a_json.is_object()) {
				return;
			}
			Get(a_json, "winter", a_out[1]);
			Get(a_json, "spring", a_out[2]);
			Get(a_json, "summer", a_out[3]);
			Get(a_json, "autumn", a_out[4]);
		}

		// Chance none: clamped to [0, 100].
		void GetPercent(const nlohmann::json& a_json, const char* a_key, std::uint8_t& a_out)
		{
			std::int32_t value = a_out;
			Get(a_json, a_key, value);
			if (value < 0 || value > 100) {
				logger::warn("Key '{}' outside [0, 100] ({}), clamped", a_key, value);
			}
			a_out = static_cast<std::uint8_t>(std::clamp(value, 0, 100));
		}
	}

	void Load()
	{
		Settings s{};
		if (auto j = ReadJson(kFile)) {
			Get(*j, "log_level", s.logLevel);
			Get(*j, "enabled", s.enabled);
			Get(*j, "seed", s.seed);
			Get(*j, "world", s.world);
			Get(*j, "drinks", s.drinks);
			Get(*j, "drink_sounds", s.drinkSounds);
			Get(*j, "excluded_keywords", s.excludedKeywords);

			// Categories missing from the file keep their default rate.
			std::map<std::string, float> rates;
			Get(*j, "keep_rate_by_location", rates);
			for (auto& [location, value] : rates) {
				if (value < 0.0f || value > 1.0f) {
					logger::warn("Rate '{}' outside [0, 1] ({}), clamped", location, value);
				}
				s.keepRateByLocation[location] = std::clamp(value, 0.0f, 1.0f);
			}

			// When present, the category list fully replaces the default one.
			if (auto it = j->find("location_categories"); it != j->end()) {
				if (it->is_array()) {
					s.locationCategories.clear();
					for (const auto& entry : *it) {
						LocationCategory cat;
						Get(entry, "name", cat.name);
						Get(entry, "keywords", cat.keywords);
						if (cat.name.empty()) {
							logger::warn("Location category without a name ignored");
							continue;
						}
						s.locationCategories.push_back(std::move(cat));
					}
				} else {
					logger::warn("Key 'location_categories' ignored: array expected");
				}
			}
			Get(*j, "food_keywords", s.foodKeywords);

			Get(*j, "containers", s.containers);
			Get(*j, "excluded_lists", s.excludedLists);
			Get(*j, "max_npc_sharing", s.maxNpcSharing);
			Get(*j, "corpses", s.corpses);
			Get(*j, "spared_factions", s.sparedFactions);
			GetPercent(*j, "container_chance_none", s.containerChanceNone);
			GetPercent(*j, "corpse_chance_none", s.corpseChanceNone);
			Get(*j, "location_overrides", s.locationOverrides);
			Get(*j, "excluded_foods", s.excludedFoods);

			// Seasonal extension.
			if (auto it = j->find("seasons"); it != j->end() && it->is_object()) {
				const auto& sj = *it;
				Get(sj, "enabled", s.seasonsEnabled);
				Get(sj, "force_season", s.forceSeason);
				Get(sj, "exempt_categories", s.seasonExempt);
				if (auto k = sj.find("keep_factor"); k != sj.end()) {
					GetSeasonValues(*k, s.seasonKeep);
				}
				if (auto k = sj.find("chance_none_shift"); k != sj.end()) {
					GetSeasonValues(*k, s.seasonChanceShift);
				}
				if (auto g = sj.find("food_groups"); g != sj.end() && g->is_array()) {
					s.seasonFoodGroups.clear();
					for (const auto& entry : *g) {
						SeasonFoodGroup group;
						Get(entry, "name", group.name);
						Get(entry, "keywords", group.keywords);
						if (auto f = entry.find("factor"); f != entry.end()) {
							GetSeasonValues(*f, group.factor);
						}
						if (!group.keywords.empty()) {
							s.seasonFoodGroups.push_back(std::move(group));
						}
					}
				}
			}
			for (auto& value : s.seasonKeep) {
				value = std::clamp(value, 0.0f, 4.0f);
			}
			for (auto& group : s.seasonFoodGroups) {
				for (auto& value : group.factor) {
					value = std::clamp(value, 0.0f, 4.0f);
				}
			}
			for (auto& value : s.seasonChanceShift) {
				value = std::clamp(value, -100, 100);
			}
		}
		settings = std::move(s);

		auto level = spdlog::level::from_str(settings.logLevel);
		if (level == spdlog::level::off && settings.logLevel != "off") {
			logger::warn("Unknown log_level '{}', using 'info'", settings.logLevel);
			level = spdlog::level::info;
		}
		spdlog::set_level(level);
		spdlog::flush_on(level);

		logger::info("Config: enabled={}, seed={}, world={}, containers={}, corpses={}, drinks={}",
			settings.enabled, settings.seed, settings.world, settings.containers, settings.corpses, settings.drinks);
		for (const auto& [location, value] : settings.keepRateByLocation) {
			logger::info("  keep rate '{}' = {:.2f}", location, value);
		}
		for (const auto& cat : settings.locationCategories) {
			if (!settings.keepRateByLocation.contains(cat.name)) {
				logger::warn("Category '{}' has no rate in keep_rate_by_location: nothing will be removed there", cat.name);
			}
		}
		logger::info("  {} location categories, {} food keywords",
			settings.locationCategories.size(), settings.foodKeywords.size());
		logger::info("  containers: {} (chance none {} %, {} excluded lists, max NPC sharing {}) ; corpses: {} spared factions (chance none {} %)",
			settings.containers ? "on" : "off", settings.containerChanceNone, settings.excludedLists.size(),
			settings.maxNpcSharing, settings.sparedFactions.size(), settings.corpseChanceNone);
		for (const auto& [location, category] : settings.locationOverrides) {
			if (!settings.keepRateByLocation.contains(category)) {
				logger::warn("location_overrides: '{}' → category '{}' has no rate: nothing will be removed there", location, category);
			}
		}
		logger::info("  seasons: {}{} ; keep factor winter {:.2f}, spring {:.2f}, summer {:.2f}, autumn {:.2f} ; chance none shift {} {} {} {} ; {} food groups, {} exempt categories",
			settings.seasonsEnabled ? "on" : "off", settings.forceSeason.empty() ? ""s : " (forced: " + settings.forceSeason + ")",
			settings.seasonKeep[1], settings.seasonKeep[2], settings.seasonKeep[3], settings.seasonKeep[4],
			settings.seasonChanceShift[1], settings.seasonChanceShift[2], settings.seasonChanceShift[3], settings.seasonChanceShift[4],
			settings.seasonFoodGroups.size(), settings.seasonExempt.size());
		logger::info("  exceptions: {} location overrides, {} excluded foods, {} excluded keywords, {} drink sounds",
			settings.locationOverrides.size(), settings.excludedFoods.size(), settings.excludedKeywords.size(), settings.drinkSounds.size());
	}

	RE::TESForm* ResolveForm(std::string_view a_ref)
	{
		if (a_ref.empty()) {
			return nullptr;
		}
		const auto sep = a_ref.find('|');
		if (sep == std::string_view::npos) {
			logger::warn("Invalid form reference (expected 'Plugin|0xID'): '{}'", a_ref);
			return nullptr;
		}
		const std::string plugin{ a_ref.substr(0, sep) };
		const std::string idText{ a_ref.substr(sep + 1) };
		RE::FormID        localID = 0;
		try {
			localID = static_cast<RE::FormID>(std::stoul(idText, nullptr, 16));
		} catch (const std::exception&) {
			logger::warn("Invalid form ID: '{}'", a_ref);
			return nullptr;
		}
		auto* dh = RE::TESDataHandler::GetSingleton();
		auto* form = dh ? dh->LookupForm(localID, plugin) : nullptr;
		if (!form) {
			logger::warn("Form not found: '{}' (plugin missing?)", a_ref);
		}
		return form;
	}

	std::string FormLabel(const RE::TESForm* a_form)
	{
		if (!a_form) {
			return "none";
		}
		const auto  id = a_form->GetFormID();
		const auto* file = a_form->GetFile(0);
		if (!file) {
			return std::format("0x{:08X}", id);  // dynamic form (created in game)
		}
		const auto local = file->IsLight() ? id & 0xFFF : id & 0xFFFFFF;
		return std::format("{}|0x{:06X}", file->GetFilename(), local);
	}
}
