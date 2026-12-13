// SPDX-License-Identifier: GPL-3.0-or-later
// Every Crumb Counts — Copyright (C) 2026 narziel. See COPYING and THIRD_PARTY_LICENSES.txt.

#include "LeveledLists.h"

#include "Season.h"

#include "Config.h"
#include "FoodFilter.h"

namespace LeveledLists
{
	namespace
	{
		constexpr std::uint32_t kMaxDepth = 16;  // safety net against a list that contains itself

		std::string Label(const RE::TESForm* a_form)
		{
			const char* edid = a_form->GetFormEditorID();
			return edid && *edid ? std::format("{} [{}]", edid, Config::FormLabel(a_form)) : Config::FormLabel(a_form);
		}

		std::string ContainerName(const RE::TESObjectCONT* a_cont)
		{
			const char* name = a_cont->GetName();
			return std::format("{} {}", name && *name ? name : "(no name)", Label(a_cont));
		}

		RE::TESLevItem* AsList(RE::TESForm* a_form)
		{
			return a_form ? a_form->As<RE::TESLevItem>() : nullptr;
		}

		bool IsFoodEntry(RE::TESForm* a_form)
		{
			auto* obj = a_form ? a_form->As<RE::TESBoundObject>() : nullptr;
			return obj && FoodFilter::IsFood(obj);
		}

		// Adds to a_out every list reachable from a_list (itself included).
		void Collect(RE::TESLevItem* a_list, std::unordered_set<RE::TESLevItem*>& a_out, std::uint32_t a_depth = 0)
		{
			if (!a_list || a_depth > kMaxDepth || !a_out.insert(a_list).second) {
				return;
			}
			for (const auto& entry : a_list->entries) {
				Collect(AsList(entry.form), a_out, a_depth + 1);
			}
		}

		// Lists reachable from the base inventory of a container or an NPC.
		void CollectFrom(const RE::TESContainer* a_container, std::unordered_set<RE::TESLevItem*>& a_out)
		{
			a_container->ForEachContainerObject([&](RE::ContainerObject& a_obj) {
				Collect(AsList(a_obj.obj), a_out);
				return RE::BSContainer::ForEachResult::kContinue;
			});
		}

		// A "food only" list only produces food items, directly or through its sub-lists. Its chance
		// none therefore only removes food.
		class FoodOnly
		{
		public:
			bool operator()(RE::TESLevItem* a_list, std::uint32_t a_depth = 0)
			{
				if (auto it = memo.find(a_list); it != memo.end()) {
					return it->second;
				}
				memo.emplace(a_list, false);  // a list that contains itself is not "food only"
				bool result = a_depth <= kMaxDepth && a_list->entries.size() > 0;
				for (const auto& entry : a_list->entries) {
					if (!result) {
						break;
					}
					if (auto* child = AsList(entry.form)) {
						result = (*this)(child, a_depth + 1);
					} else {
						result = IsFoodEntry(entry.form);
					}
				}
				memo[a_list] = result;
				return result;
			}

		private:
			std::unordered_map<RE::TESLevItem*, bool> memo;
		};

		struct Target
		{
			std::uint32_t            containers{ 0 };
			std::vector<std::string> examples;
			std::string              reason;  // for untouched lists
		};

		// What forbids modifying a list (it can still be walked through).
		struct Guards
		{
			std::unordered_set<RE::TESLevItem*>                merchant;
			std::unordered_map<RE::TESLevItem*, std::uint32_t> npcUse;
			std::unordered_set<RE::TESLevItem*>                excluded;

			std::string Reason(RE::TESLevItem* a_list) const
			{
				if (merchant.contains(a_list)) {
					return "merchant";
				}
				if (excluded.contains(a_list)) {
					return "excluded by the config";
				}
				if (a_list->chanceGlobal) {
					return "chance none tied to a global";
				}
				if (auto it = npcUse.find(a_list); it != npcUse.end() && it->second > Config::settings.maxNpcSharing) {
					return std::format("shared with {} NPCs (handled by the corpse copies)", it->second);
				}
				return {};
			}
		};

		struct Mixed
		{
			std::uint32_t food{ 0 };  // food items placed directly in a list that also produces other things
			std::uint32_t entries{ 0 };
			std::uint32_t containers{ 0 };
		};

		struct Plan
		{
			std::unordered_map<RE::TESLevItem*, Target> targets;
			std::unordered_map<RE::TESLevItem*, Target> untouched;  // forbidden by a guard
			std::unordered_map<RE::TESLevItem*, Mixed>  mixed;
		};

		void Note(std::unordered_map<RE::TESLevItem*, Target>& a_map, RE::TESLevItem* a_list, const RE::TESObjectCONT* a_cont,
			std::unordered_set<RE::TESLevItem*>& a_counted)
		{
			auto& t = a_map[a_list];
			if (a_counted.insert(a_list).second) {
				++t.containers;
				if (t.examples.size() < 3) {
					t.examples.push_back(ContainerName(a_cont));
				}
			}
		}

		// Walks down from a container list to the highest "food only" subtrees.
		// A guarded list (see Guards) is never a target: we then go one level down.
		// a_visited: lists already walked for this container. Without it, lists shared by several
		// sub-lists (or that contain themselves) are walked once per path: exponential with some load orders.
		void Walk(RE::TESLevItem* a_list, const RE::TESObjectCONT* a_cont, FoodOnly& a_foodOnly, const Guards& a_guards,
			Plan& a_plan, std::unordered_set<RE::TESLevItem*>& a_counted, std::unordered_set<RE::TESLevItem*>& a_visited,
			std::uint32_t a_depth = 0)
		{
			if (!a_list || a_depth > kMaxDepth || !a_visited.insert(a_list).second) {
				return;
			}
			if (a_foodOnly(a_list)) {
				auto reason = a_guards.Reason(a_list);
				if (reason.empty()) {
					Note(a_plan.targets, a_list, a_cont, a_counted);
					return;
				}
				Note(a_plan.untouched, a_list, a_cont, a_counted);
				a_plan.untouched[a_list].reason = std::move(reason);
			} else {
				Mixed m;
				for (const auto& entry : a_list->entries) {
					++m.entries;
					if (!AsList(entry.form) && IsFoodEntry(entry.form)) {
						++m.food;
					}
				}
				if (m.food > 0) {
					auto& slot = a_plan.mixed[a_list];
					slot.food = m.food;
					slot.entries = m.entries;
					if (a_counted.insert(a_list).second) {
						++slot.containers;
					}
				}
			}
			for (const auto& entry : a_list->entries) {
				Walk(AsList(entry.form), a_cont, a_foodOnly, a_guards, a_plan, a_counted, a_visited, a_depth + 1);
			}
		}

		template <class T>
		std::vector<std::pair<RE::TESLevItem*, const T*>> ByContainers(const std::unordered_map<RE::TESLevItem*, T>& a_map)
		{
			std::vector<std::pair<RE::TESLevItem*, const T*>> sorted;
			for (const auto& [list, info] : a_map) {
				sorted.emplace_back(list, &info);
			}
			std::ranges::sort(sorted, [](const auto& a, const auto& b) { return a.second->containers > b.second->containers; });
			return sorted;
		}

		std::string Join(const std::vector<std::string>& a_items)
		{
			std::string out;
			for (const auto& item : a_items) {
				out += out.empty() ? item : " ; " + item;
			}
			return out;
		}

		// Copies for hostile NPCs: which lists must be copied?
		// A "food only" list gets a poor copy (chance none raised); a list that leads to food through a
		// sub-list gets a copy that points to the copies of its sub-lists. The others stay shared as is.
		class ClonePlan
		{
		public:
			std::unordered_set<RE::TESLevItem*> poor;       // copies with a raised chance none
			std::unordered_set<RE::TESLevItem*> structure;  // copies that redirect to other copies
			std::unordered_set<RE::TESLevItem*> globals;    // food only but chance tied to a global: not copied
			std::unordered_set<RE::TESLevItem*> mixed;      // direct food entries in a mixed list: kept

			explicit ClonePlan(FoodOnly& a_foodOnly) :
				foodOnly(a_foodOnly)
			{}

			// True if the list must be replaced by a copy for a hostile NPC.
			bool Needs(RE::TESLevItem* a_list, std::uint32_t a_depth = 0)
			{
				if (!a_list || a_depth > kMaxDepth) {
					return false;
				}
				if (auto it = memo.find(a_list); it != memo.end()) {
					return it->second;
				}
				memo.emplace(a_list, false);  // safety net against loops
				bool needs = false;
				if (foodOnly(a_list)) {
					if (a_list->chanceGlobal) {
						globals.insert(a_list);
					} else {
						poor.insert(a_list);
						needs = true;
					}
				} else {
					for (const auto& entry : a_list->entries) {
						if (auto* child = AsList(entry.form)) {
							needs = Needs(child, a_depth + 1) || needs;
						} else if (IsFoodEntry(entry.form)) {
							mixed.insert(a_list);
						}
					}
					if (needs) {
						structure.insert(a_list);
					}
				}
				memo[a_list] = needs;
				return needs;
			}

		private:
			FoodOnly&                                 foodOnly;
			std::unordered_map<RE::TESLevItem*, bool> memo;
		};

		// Base inventory and death item of an NPC.
		void ForEachNpcList(RE::TESNPC* a_npc, const std::function<void(RE::TESLevItem*)>& a_fn)
		{
			a_npc->ForEachContainerObject([&](RE::ContainerObject& a_obj) {
				if (auto* list = AsList(a_obj.obj)) {
					a_fn(list);
				}
				return RE::BSContainer::ForEachResult::kContinue;
			});
			if (a_npc->deathItem) {
				a_fn(a_npc->deathItem);
			}
		}

		enum class NpcKind
		{
			kHostile,   // humanoid, aggressive or more, no law enforcement faction
			kLaw,       // aggressive but member of a faction that tracks crime (guards)
			kSpared,    // aggressive but member of a faction spared by the config
			kPeaceful,  // non-aggressive humanoid
			kCreature   // not ActorTypeNPC (animals, monsters): never affected
		};
		constexpr std::size_t kNpcKinds = 5;

		// Factions of the NPC, following its template when it inherits them (NPC template or leveled NPC list).
		// a_visited: forms already followed (same reason as Walk).
		void ForEachFaction(RE::TESForm* a_actor, const std::function<void(RE::TESFaction*)>& a_fn,
			std::unordered_set<RE::TESForm*>& a_visited, std::uint32_t a_depth = 0)
		{
			if (!a_actor || a_depth > kMaxDepth || !a_visited.insert(a_actor).second) {
				return;
			}
			if (auto* lvln = a_actor->As<RE::TESLevCharacter>()) {
				for (const auto& entry : lvln->entries) {
					ForEachFaction(entry.form, a_fn, a_visited, a_depth + 1);
				}
				return;
			}
			auto* npc = a_actor->As<RE::TESNPC>();
			if (!npc) {
				return;
			}
			if (npc->UsesTemplate() && npc->actorData.templateUseFlags.any(RE::ACTOR_BASE_DATA::TEMPLATE_USE_FLAG::kFactions)) {
				ForEachFaction(npc->baseTemplateForm, a_fn, a_visited, a_depth + 1);
				return;
			}
			for (const auto& rank : npc->factions) {
				if (rank.faction) {
					a_fn(rank.faction);
				}
			}
		}

		NpcKind Classify(RE::TESNPC* a_npc, const std::unordered_set<RE::TESFaction*>& a_spared)
		{
			auto* race = a_npc->GetRace();
			if (!race || !race->HasKeywordString("ActorTypeNPC")) {
				return NpcKind::kCreature;
			}
			if (a_npc->GetAggressionLevel() < RE::ACTOR_AGGRESSION::kAggressive) {
				return NpcKind::kPeaceful;
			}
			bool                             law = false;
			bool                             spared = false;
			std::unordered_set<RE::TESForm*> visited;
			ForEachFaction(
				a_npc, [&](RE::TESFaction* a_faction) {
					law = law || (a_faction->data.flags & RE::FACTION_DATA::Flag::kTrackCrime) != 0;
					spared = spared || a_spared.contains(a_faction);
				},
				visited);
			return law ? NpcKind::kLaw : spared ? NpcKind::kSpared : NpcKind::kHostile;
		}

		// Original values of the modified lists, to roll back on every Apply.
		std::unordered_map<RE::TESLevItem*, std::int8_t> originals;

		void Restore()
		{
			for (auto& [list, chance] : originals) {
				list->chanceNone = chance;
			}
			originals.clear();
		}

		// Poor copies for hostile NPCs (created once, when data is loaded) and the chance none of their
		// original list, before any change.
		std::unordered_map<RE::TESLevItem*, std::int8_t> poorClones;

		// Every copy (poor and structure) with its form ID at creation.
		std::vector<std::pair<RE::TESLevItem*, RE::FormID>> allClones;

		void UpdateCorpseChances()
		{
			const bool on = Config::settings.enabled && Config::settings.corpses;
			const auto target = static_cast<std::int8_t>(std::clamp(static_cast<int>(Config::settings.corpseChanceNone) + Season::ChanceShift(), 0, 100));
			for (auto& [clone, original] : poorClones) {
				clone->chanceNone = on ? (std::max)(original, target) : original;
			}
			if (!poorClones.empty()) {
				logger::info("[NPC] {} poor copies: chance none {}", poorClones.size(),
					on ? std::format("raised to {} %", target) : "original (corpses off)"s);
			}
		}
	}

	void Apply()
	{
		Restore();
		UpdateCorpseChances();

		auto* dh = RE::TESDataHandler::GetSingleton();
		if (!dh) {
			return;
		}
		if (!Config::settings.enabled || !Config::settings.containers) {
			logger::info("[Lists] Containers off in the config: original lists");
			return;
		}

		Guards guards;

		// Merchant chests: any list they reach must stay untouched.
		std::unordered_set<RE::TESObjectCONT*> merchantChests;
		for (auto* faction : dh->GetFormArray<RE::TESFaction>()) {
			auto* chest = faction ? faction->vendorData.merchantContainer : nullptr;
			auto* base = chest ? chest->GetBaseObject() : nullptr;
			if (auto* cont = base ? base->As<RE::TESObjectCONT>() : nullptr) {
				merchantChests.insert(cont);
			}
		}
		for (auto* cont : merchantChests) {
			CollectFrom(cont, guards.merchant);
		}

		// NPC inventories: a widely shared list is left to the corpse copies.
		for (auto* npc : dh->GetFormArray<RE::TESNPC>()) {
			if (!npc) {
				continue;
			}
			std::unordered_set<RE::TESLevItem*> lists;
			CollectFrom(npc, lists);
			for (auto* list : lists) {
				++guards.npcUse[list];
			}
		}

		for (const auto& ref : Config::settings.excludedLists) {
			auto* form = Config::ResolveForm(ref);
			if (auto* list = form ? form->As<RE::TESLevItem>() : nullptr) {
				guards.excluded.insert(list);
			} else if (form) {
				logger::warn("excluded_lists: '{}' is not an item list", ref);
			}
		}

		FoodOnly      foodOnly;
		Plan          plan;
		std::uint32_t containers = 0;
		for (auto* cont : dh->GetFormArray<RE::TESObjectCONT>()) {
			if (!cont || merchantChests.contains(cont)) {
				continue;
			}
			std::unordered_set<RE::TESLevItem*> counted;
			std::unordered_set<RE::TESLevItem*> visited;
			cont->ForEachContainerObject([&](RE::ContainerObject& a_obj) {
				Walk(AsList(a_obj.obj), cont, foodOnly, guards, plan, counted, visited);
				return RE::BSContainer::ForEachResult::kContinue;
			});
			if (!counted.empty()) {
				++containers;
			}
		}

		const auto    target = static_cast<std::int8_t>(std::clamp(static_cast<int>(Config::settings.containerChanceNone) + Season::ChanceShift(), 0, 100));
		std::uint32_t changed = 0;
		for (const auto& [list, info] : ByContainers(plan.targets)) {
			const auto before = list->chanceNone;
			if (before < target) {
				originals.emplace(list, before);
				list->chanceNone = target;
				++changed;
			}
			const auto npc = guards.npcUse.contains(list) ? guards.npcUse.at(list) : 0;
			logger::info("[Lists] MODIFIED  {}: {} % → {} %, {} containers{} — e.g. {}", Label(list), before, list->chanceNone,
				info->containers, npc ? std::format(" [NPC {}]", npc) : ""s, Join(info->examples));
		}
		for (const auto& [list, info] : ByContainers(plan.untouched)) {
			logger::info("[Lists] UNTOUCHED {}: {}, {} containers — e.g. {}", Label(list), info->reason, info->containers,
				Join(info->examples));
		}
		for (const auto& [list, info] : ByContainers(plan.mixed)) {
			logger::info("[Lists] MIXED     {}: {}/{} entries are direct food items, {} containers (not handled)", Label(list),
				info->food, info->entries, info->containers);
		}
		logger::info("[Lists] {} ordinary containers ({} merchant chests skipped): {} lists at {} % chance none ({} raised),"
					 " {} left untouched, {} mixed",
			containers, merchantChests.size(), plan.targets.size(), target, changed, plan.untouched.size(), plan.mixed.size());
	}

	void BuildCorpses()
	{
		auto* dh = RE::TESDataHandler::GetSingleton();
		if (!dh) {
			return;
		}
		if (!Config::settings.enabled || !Config::settings.corpses) {
			logger::info("[NPC] Corpses off at launch: no copy created (restart the game to turn them on)");
			return;
		}
		auto* factory = RE::IFormFactory::GetConcreteFormFactoryByType<RE::TESLevItem>();
		if (!factory) {
			logger::error("[NPC] Leveled list factory not found: corpses not handled");
			return;
		}

		std::unordered_set<RE::TESFaction*> spared;
		for (const auto& ref : Config::settings.sparedFactions) {
			auto* form = Config::ResolveForm(ref);
			if (auto* faction = form ? form->As<RE::TESFaction>() : nullptr) {
				spared.insert(faction);
			} else if (form) {
				logger::warn("spared_factions: '{}' is not a faction", ref);
			}
		}

		// 1. NPC classification and copy plan.
		FoodOnly                                        foodOnly;
		ClonePlan                                       plan{ foodOnly };
		std::array<std::uint32_t, kNpcKinds>            counts{};
		std::array<std::vector<std::string>, kNpcKinds> examples;
		std::vector<RE::TESNPC*>                        hostiles;

		auto label = [](RE::TESNPC* a_npc) {
			const char* name = a_npc->GetName();
			return std::format("{} {}", name && *name ? name : "(no name)", Label(a_npc));
		};

		for (auto* npc : dh->GetFormArray<RE::TESNPC>()) {
			if (!npc) {
				continue;
			}
			const auto kind = Classify(npc, spared);
			const auto k = static_cast<std::size_t>(kind);
			++counts[k];
			if ((kind == NpcKind::kLaw || kind == NpcKind::kSpared) && examples[k].size() < 6) {
				examples[k].push_back(label(npc));
			}
			if (kind != NpcKind::kHostile) {
				continue;
			}
			bool any = false;
			ForEachNpcList(npc, [&](RE::TESLevItem* a_list) { any = plan.Needs(a_list) || any; });
			if (any) {
				hostiles.push_back(npc);
			}
		}

		// 2. Creating the copies, sub-lists first (a structure copy points to the copies of its sub-lists).
		std::unordered_map<RE::TESLevItem*, RE::TESLevItem*> clones;
		RE::FormID                                           minID = 0xFFFFFFFF;
		RE::FormID                                           maxID = 0;
		std::uint32_t                                        unregistered = 0;
		std::uint32_t                                        failed = 0;

		std::function<RE::TESLevItem*(RE::TESLevItem*, std::uint32_t)> make = [&](RE::TESLevItem* a_list, std::uint32_t a_depth) -> RE::TESLevItem* {
			if (auto it = clones.find(a_list); it != clones.end()) {
				return it->second;
			}
			const bool poor = plan.poor.contains(a_list);
			if ((!poor && !plan.structure.contains(a_list)) || a_depth > kMaxDepth) {
				return a_list;  // shared as is
			}
			clones.emplace(a_list, a_list);  // safety net against loops

			auto* clone = factory->Create();
			if (!clone) {
				++failed;
				return a_list;
			}
			clone->entries.resize(a_list->entries.size());
			for (std::uint32_t i = 0; i < a_list->entries.size(); ++i) {
				auto entry = a_list->entries[i];
				entry.itemExtra = nullptr;  // never shared: the original may free it (script, other mod)
				if (auto* child = AsList(entry.form)) {
					entry.form = make(child, a_depth + 1);
				}
				clone->entries[i] = entry;
			}
			clone->numEntries = a_list->numEntries;
			clone->llFlags = a_list->llFlags;
			clone->chanceGlobal = a_list->chanceGlobal;  // null for a poor copy (globals excluded from the plan)
			clone->unk18 = nullptr;
			// Original value even if the container pass raised the list in the meantime.
			const auto original = originals.contains(a_list) ? originals.at(a_list) : a_list->chanceNone;
			clone->chanceNone = original;
			if (poor) {
				poorClones.emplace(clone, original);
			}

			const auto id = clone->GetFormID();
			minID = (std::min)(minID, id);
			maxID = (std::max)(maxID, id);
			if (id == 0 || RE::TESForm::LookupByID(id) != clone) {
				++unregistered;
			}
			allClones.emplace_back(clone, id);
			logger::debug("[NPC] copy of {} → 0x{:08X}{}", Label(a_list), id, poor ? " (poor)" : "");
			clones[a_list] = clone;
			return clone;
		};

		std::uint32_t swaps = 0;
		for (auto* npc : hostiles) {
			npc->ForEachContainerObject([&](RE::ContainerObject& a_obj) {
				if (auto* list = AsList(a_obj.obj)) {
					if (auto* clone = make(list, 0); clone != list) {
						a_obj.obj = clone;
						++swaps;
					}
				}
				return RE::BSContainer::ForEachResult::kContinue;
			});
			if (npc->deathItem) {
				if (auto* clone = make(npc->deathItem, 0); clone != npc->deathItem) {
					npc->deathItem = clone;
					++swaps;
				}
			}
		}

		std::uint32_t created = 0;
		for (const auto& [list, clone] : clones) {
			if (clone != list) {
				++created;
			}
		}

		logger::info("[NPC] {} hostile, {} guards and law enforcement (spared), {} spared by the config, {} peaceful, {} creatures",
			counts[0], counts[1], counts[2], counts[3], counts[4]);
		logger::info("[NPC]   spared guards, e.g.: {}", Join(examples[1]));
		if (!examples[2].empty()) {
			logger::info("[NPC]   spared by the config, e.g.: {}", Join(examples[2]));
		}
		logger::info("[NPC] {} copies created ({} poor, {} structure, {} failed); {} hostile NPCs rewired, {} entries replaced",
			created, poorClones.size(), created - poorClones.size(), failed, hostiles.size(), swaps);
		if (created > 0) {
			logger::info("[NPC] Copy form IDs: 0x{:08X} to 0x{:08X}; {} missing from the form table{}", minID, maxID,
				unregistered, minID >= 0xFF000000 ? " (dynamic FF range)" : "");
		}
		for (const auto& [clone, original] : poorClones) {
			for (const auto& [list, c] : clones) {
				if (c == clone) {
					logger::info("[NPC] COPY {} → 0x{:08X}: {} % originally", Label(list), clone->GetFormID(), original);
					break;
				}
			}
		}
		for (auto* list : plan.mixed) {
			logger::info("[NPC] MIXED {}: direct food entries kept", Label(list));
		}
		for (auto* list : plan.globals) {
			logger::info("[NPC] GLOBAL {}: chance none tied to a global, not copied", Label(list));
		}

		UpdateCorpseChances();
	}

	void CheckClones()
	{
		std::uint32_t broken = 0;
		for (const auto& [clone, id] : allClones) {
			if (RE::TESForm::LookupByID(id) != clone) {
				if (++broken <= 5) {
					logger::error("[NPC] Copy 0x{:08X} replaced in the form table after loading the game", id);
				}
			}
		}
		if (broken > 0) {
			logger::error("[NPC] {} copies out of {} conflict with the save: set \"corpses\" to false and report it to the author", broken,
				allClones.size());
		} else if (!allClones.empty()) {
			logger::info("[NPC] {} copies intact after loading the game", allClones.size());
		}
	}
}
