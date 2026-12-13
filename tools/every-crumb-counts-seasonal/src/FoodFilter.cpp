// SPDX-License-Identifier: GPL-3.0-or-later
// Every Crumb Counts — Copyright (C) 2026 narziel. See COPYING and THIRD_PARTY_LICENSES.txt.

#include "FoodFilter.h"

#include "Config.h"

namespace FoodFilter
{
	namespace
	{
		std::unordered_set<RE::FormID> excluded;
		std::unordered_set<RE::FormID> drinkSounds;

		// Food for the engine or for the config keywords, before any exclusion.
		bool IsRawFood(const RE::AlchemyItem* a_alch)
		{
			if (a_alch->IsFood()) {
				return true;
			}
			for (const auto& kw : Config::settings.foodKeywords) {
				if (a_alch->HasKeywordString(kw)) {
					return true;
				}
			}
			return false;
		}

		std::string Label(const RE::TESForm* a_form)
		{
			const char* edid = a_form->GetFormEditorID();
			return edid && *edid ? std::format("{} [{}]", edid, Config::FormLabel(a_form)) : Config::FormLabel(a_form);
		}

		bool IsDrink(const RE::AlchemyItem* a_alch)
		{
			const auto* sound = a_alch->data.consumptionSound;
			return sound && drinkSounds.contains(sound->GetFormID());
		}
	}

	void Init()
	{
		excluded.clear();
		for (const auto& ref : Config::settings.excludedFoods) {
			if (auto* form = Config::ResolveForm(ref)) {
				excluded.insert(form->GetFormID());
			}
		}
		drinkSounds.clear();
		for (const auto& ref : Config::settings.drinkSounds) {
			if (auto* form = Config::ResolveForm(ref)) {
				drinkSounds.insert(form->GetFormID());
			}
		}
		logger::info("FoodFilter: {} excluded foods, {} drink sounds, {} excluded keywords{}", excluded.size(), drinkSounds.size(),
			Config::settings.excludedKeywords.size(), Config::settings.drinks ? "" : " ; drinks spared");
	}

	bool IsFood(const RE::TESBoundObject* a_base)
	{
		const auto* alch = a_base ? a_base->As<RE::AlchemyItem>() : nullptr;
		if (!alch || excluded.contains(alch->GetFormID()) || !IsRawFood(alch)) {
			return false;
		}
		for (const auto& kw : Config::settings.excludedKeywords) {
			if (alch->HasKeywordString(kw)) {
				return false;
			}
		}
		return Config::settings.drinks || !IsDrink(alch);
	}

	void Census()
	{
		auto* dh = RE::TESDataHandler::GetSingleton();
		if (!dh) {
			return;
		}

		struct Tally
		{
			std::uint32_t            n{ 0 };
			std::vector<std::string> examples;
		};
		std::map<std::string, Tally>                       keywords;
		std::map<const RE::BGSSoundDescriptorForm*, Tally> sounds;  // nullptr: no sound
		std::uint32_t                                      total = 0;

		auto add = [](Tally& a_tally, const RE::AlchemyItem* a_alch) {
			++a_tally.n;
			const char* name = a_alch->GetName();
			if (a_tally.examples.size() < 5 && name && *name) {
				a_tally.examples.emplace_back(name);
			}
		};

		for (auto* alch : dh->GetFormArray<RE::AlchemyItem>()) {
			if (!alch || !IsRawFood(alch)) {
				continue;
			}
			++total;
			alch->ForEachKeyword([&](RE::BGSKeyword* a_kw) {
				if (a_kw) {
					add(keywords[Label(a_kw)], alch);
				}
				return RE::BSContainer::ForEachResult::kContinue;
			});
			add(sounds[alch->data.consumptionSound], alch);
		}

		auto join = [](const std::vector<std::string>& a_items) {
			std::string out;
			for (const auto& item : a_items) {
				out += out.empty() ? item : ", " + item;
			}
			return out;
		};

		logger::info("[Food] Census: {} food items (before exclusions)", total);
		for (const auto& [sound, t] : sounds) {
			const bool drink = sound && drinkSounds.contains(sound->GetFormID());
			logger::info("[Food] SOUND {}: {} items{} — e.g. {}", sound ? Label(sound) : "none"s, t.n, drink ? " [DRINK]" : "",
				join(t.examples));
		}
		for (const auto& [label, t] : keywords) {
			logger::info("[Food] KEYWORD {}: {} items — e.g. {}", label, t.n, join(t.examples));
		}
	}
}
