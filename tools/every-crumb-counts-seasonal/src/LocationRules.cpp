// SPDX-License-Identifier: GPL-3.0-or-later
// Every Crumb Counts — Copyright (C) 2026 narziel. See COPYING and THIRD_PARTY_LICENSES.txt.

#include "LocationRules.h"

#include "Config.h"

namespace LocationRules
{
	namespace
	{
		using Config::FormLabel;

		// Resolved location_overrides: FormID of a cell or a location → category.
		std::unordered_map<RE::FormID, std::string> overrides;

		// Category of a location from its own keywords (not its parents').
		const Config::LocationCategory* Match(const RE::BGSLocation* a_loc, std::string& a_keyword)
		{
			for (const auto& cat : Config::settings.locationCategories) {
				for (const auto& kw : cat.keywords) {
					if (a_loc->HasKeywordString(kw)) {
						a_keyword = kw;
						return &cat;
					}
				}
			}
			return nullptr;
		}
	}

	void Init()
	{
		overrides.clear();
		for (const auto& [ref, category] : Config::settings.locationOverrides) {
			auto* form = Config::ResolveForm(ref);
			if (!form) {
				continue;
			}
			if (!form->Is(RE::FormType::Cell) && !form->Is(RE::FormType::Location) && !form->Is(RE::FormType::WorldSpace)) {
				logger::warn("location_overrides: '{}' is not a cell, a location or a world space", ref);
				continue;
			}
			overrides.emplace(form->GetFormID(), category);
		}
		if (!overrides.empty()) {
			logger::info("LocationRules: {} location overrides resolved", overrides.size());
		}
	}

	std::string Describe(const RE::BGSLocation* a_loc)
	{
		if (!a_loc) {
			return "no location";
		}
		const char* name = a_loc->GetName();
		return std::format("{} [{}]", name && *name ? name : "(no name)", FormLabel(a_loc));
	}

	Result Classify(RE::TESObjectCELL* a_cell)
	{
		Result result;
		result.location = a_cell->GetLocation();
		if (auto it = overrides.find(a_cell->GetFormID()); it != overrides.end()) {
			result.category = it->second;
			result.decidingKeyword = "location_overrides (cell)";
		}

		// Safety net against a parent chain looped by a mod.
		std::uint32_t depth = 0;
		for (auto* loc = result.location; loc && depth < 16; loc = loc->parentLoc, ++depth) {
			std::string kws;
			loc->ForEachKeyword([&](RE::BGSKeyword* a_kw) {
				if (a_kw) {
					if (!kws.empty()) {
						kws += ", ";
					}
					const char* edid = a_kw->GetFormEditorID();
					kws += edid && *edid ? edid : FormLabel(a_kw);
				}
				return RE::BSContainer::ForEachResult::kContinue;
			});
			if (!result.chain.empty()) {
				result.chain += " > ";
			}
			result.chain += std::format("{} {{{}}}", Describe(loc), kws);

			if (!result.decidingLocation && result.category.empty()) {
				if (auto it = overrides.find(loc->GetFormID()); it != overrides.end()) {
					result.category = it->second;
					result.decidingKeyword = "location_overrides";
					result.decidingLocation = loc;
				} else if (const auto* cat = Match(loc, result.decidingKeyword)) {
					result.category = cat->name;
					result.decidingLocation = loc;
				}
			}
		}

		// Authoria build: a world space can be named in location_overrides (used when its cells have
		// no location at all, like a fairground world). Cells and locations still win over it.
		if (result.category.empty() && !a_cell->IsInteriorCell()) {
			if (const auto* world = a_cell->GetRuntimeData().worldSpace) {
				if (auto it = overrides.find(world->GetFormID()); it != overrides.end()) {
					result.category = it->second;
					result.decidingKeyword = "location_overrides (world space)";
				}
			}
		}

		if (result.category.empty()) {
			result.category = a_cell->IsInteriorCell() ? "unknown" : "wilderness";
		}
		return result;
	}
}
