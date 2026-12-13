// SPDX-License-Identifier: GPL-3.0-or-later
// Every Crumb Counts — Copyright (C) 2026 narziel. See COPYING and THIRD_PARTY_LICENSES.txt.

#include "WorldFood.h"

#include "Season.h"

#include "Config.h"
#include "FoodFilter.h"
#include "LocationRules.h"

namespace WorldFood
{
	namespace
	{
		constexpr std::size_t kInitItemImplIndex = 0x13;  // TESObjectREFR::InitItemImpl (SE/AE)

		constexpr RE::FormID kPlayerNPC = 0x000007;
		constexpr RE::FormID kPlayerFaction = 0x000DB1;

		// The hook runs on the cell loading threads, in parallel: it takes this lock for reading,
		// Reload takes it for writing (config and caches replaced in one go).
		std::shared_mutex rulesLock;
		std::atomic<bool> ready{ false };

		struct CellInfo
		{
			std::string category;
			float       keepRate{ 1.0f };
			bool        player{ false };  // cell owned by the player: never touched
		};

		// Classification per cell, computed at the first food item met.
		std::mutex                               cellLock;
		std::unordered_map<RE::FormID, CellInfo> cells;

		struct Counts
		{
			std::uint32_t found{ 0 };       // food items that went through the roll
			std::uint32_t removed{ 0 };
			std::uint32_t persistent{ 0 };  // quest, script, alias, package
			std::uint32_t enableParent{ 0 };  // enable state parent or children
			std::uint32_t other{ 0 };       // dynamic, already disabled, activate parent, player, no cell
		};

		// Counters per cell, filled by the hook, emptied by the cell loaded log.
		std::mutex                             countLock;
		std::unordered_map<RE::FormID, Counts> counts;

		// References this plugin hid from the loading hook. When one comes through the hook again (its
		// area reloads), the flag is cleared first so the item is judged afresh: a richer season brings
		// it back.
		std::mutex                     hiddenLock;
		std::unordered_set<RE::FormID> hiddenBySeason;

		bool IsPlayerOwner(const RE::TESForm* a_owner)
		{
			return a_owner && (a_owner->GetFormID() == kPlayerNPC || a_owner->GetFormID() == kPlayerFaction);
		}

		std::uint64_t SplitMix64(std::uint64_t a_x)
		{
			a_x += 0x9E3779B97F4A7C15ull;
			a_x = (a_x ^ (a_x >> 30)) * 0xBF58476D1CE4E5B9ull;
			a_x = (a_x ^ (a_x >> 27)) * 0x94D049BB133111EBull;
			return a_x ^ (a_x >> 31);
		}

		std::uint64_t Fnv1a(std::string_view a_text)
		{
			std::uint64_t h = 0xCBF29CE484222325ull;
			for (const unsigned char ch : a_text) {
				h = (h ^ static_cast<unsigned char>(std::tolower(ch))) * 0x100000001B3ull;
			}
			return h;
		}

		// Roll in [0, 1) that only depends on the seed, the reference's original plugin and its
		// local ID: the same from one load to the next, even if the load order changes.
		double Roll(const RE::TESObjectREFR* a_ref)
		{
			const auto* file = a_ref->GetFile(0);
			const auto  id = a_ref->GetFormID();
			const auto  local = file && file->IsLight() ? id & 0xFFF : id & 0xFFFFFF;
			const auto  key = Fnv1a(file ? file->GetFilename() : ""sv) ^ (static_cast<std::uint64_t>(Config::settings.seed) << 32) ^ local;
			return static_cast<double>(SplitMix64(key) >> 11) * 0x1.0p-53;
		}

		CellInfo GetCellInfo(RE::TESObjectCELL* a_cell)
		{
			const auto id = a_cell->GetFormID();
			{
				std::scoped_lock lock{ cellLock };
				if (auto it = cells.find(id); it != cells.end()) {
					return it->second;
				}
			}

			const auto loc = LocationRules::Classify(a_cell);
			CellInfo   info;
			info.category = loc.category;
			info.player = IsPlayerOwner(a_cell->GetOwner());
			if (auto it = Config::settings.keepRateByLocation.find(loc.category); it != Config::settings.keepRateByLocation.end()) {
				info.keepRate = it->second;
			}
			logger::debug("[Location] {}: category '{}', keep rate {:.2f}{}", Config::FormLabel(a_cell), info.category, info.keepRate,
				info.player ? ", player cell" : "");
			logger::debug("[Location]   {}", loc.chain.empty() ? "no location"s : loc.chain);

			std::scoped_lock lock{ cellLock };
			cells.emplace(id, info);
			return info;
		}

		void Count(RE::FormID a_cellID, std::uint32_t Counts::*a_field)
		{
			std::scoped_lock lock{ countLock };
			++(counts[a_cellID].*a_field);
		}

		enum class Verdict
		{
			kOther,         // dynamic, deleted, player cell, no cell
			kDisabled,      // already disabled (initially disabled in its plugin, or by a script)
			kActivateParent,
			kPersistent,    // persistent reference met by the loading hook (handled by the startup pass)
			kQuest,         // forced reference of a quest alias
			kEnableParent,  // enable state parent or children
			kKeep,
			kRemove
		};

		// FormIDs of the references forced into a quest alias: never touched (startup pass only; the
		// loading hook never handles persistent references, and forced references are persistent).
		std::unordered_set<RE::FormID> questRefs;

		// Common rules for a placed food item in a_cell. Does not change the reference.
		Verdict Judge(RE::TESObjectREFR* a_ref, RE::TESObjectCELL* a_cell, bool a_startupPass)
		{
			if (!a_cell || a_ref->IsDynamicForm() || a_ref->IsDeleted()) {
				return Verdict::kOther;
			}
			if (a_ref->IsDisabled()) {
				return Verdict::kDisabled;
			}
			// Persistent references are loaded once at startup and handled by HandlePersistentFood.
			if (!a_startupPass && a_ref->IsPersistent()) {
				return Verdict::kPersistent;
			}
			if (questRefs.contains(a_ref->GetFormID())) {
				return Verdict::kQuest;
			}
			// The engine recomputes the state of these references from their parent: the flag would be overwritten.
			if (a_ref->extraList.HasType(RE::ExtraDataType::kEnableStateParent) ||
				a_ref->extraList.HasType(RE::ExtraDataType::kEnableStateChildren)) {
				return Verdict::kEnableParent;
			}
			// No GetOwner() here: inside the loading hook, before the original function, the forms
			// referenced by the extra data (owner…) are not yet resolved to pointers (it crashed during
			// development). Player items stay protected: placed by the player = dynamic, player homes =
			// player cell or player_house location.
			if (a_ref->extraList.HasType(RE::ExtraDataType::kActivateRef)) {
				return Verdict::kActivateParent;
			}
			const auto info = GetCellInfo(a_cell);
			if (info.player) {
				return Verdict::kOther;
			}
			// Seasonal extension: the startup pass runs before any game is loaded, so it stays neutral.
			const auto* base = a_ref->GetBaseObject();
			const float factor = a_startupPass ? 1.0f : Season::Factor(info.category, base ? base->As<RE::AlchemyItem>() : nullptr);
			const double rate = std::clamp(static_cast<double>(info.keepRate) * factor, 0.0, 1.0);
			return Roll(a_ref) >= rate ? Verdict::kRemove : Verdict::kKeep;
		}

		// Exterior cell of a world space at a position, or nullptr if the world space has no cell there.
		RE::TESObjectCELL* ExteriorCellAt(RE::TESWorldSpace* a_worldspace, const RE::NiPoint3& a_pos)
		{
			if (!a_worldspace) {
				return nullptr;
			}
			constexpr float kCellSize = 4096.0f;
			const auto      x = static_cast<std::int16_t>(std::floor(a_pos.x / kCellSize));
			const auto      y = static_cast<std::int16_t>(std::floor(a_pos.y / kCellSize));
			const auto      it = a_worldspace->cellMap.find(RE::CellID(y, x));
			return it != a_worldspace->cellMap.end() ? it->second : nullptr;
		}

		void Hide(RE::TESObjectREFR* a_ref)
		{
			a_ref->formFlags |= RE::TESObjectREFR::RecordFlags::kInitiallyDisabled;
		}

		// Decision for a reference whose base is an AlchemyItem, from the loading hook.
		void Decide(RE::TESObjectREFR* a_ref)
		{
			if (!Config::settings.enabled || !Config::settings.world || !FoodFilter::IsFood(a_ref->GetBaseObject())) {
				return;
			}

			auto* cell = a_ref->GetParentCell();
			if (!cell) {
				cell = a_ref->GetSaveParentCell();
			}
			const auto cellID = cell ? cell->GetFormID() : 0;

			{
				std::scoped_lock lock{ hiddenLock };
				if (hiddenBySeason.erase(a_ref->GetFormID()) != 0) {
					a_ref->formFlags &= ~static_cast<std::uint32_t>(RE::TESObjectREFR::RecordFlags::kInitiallyDisabled);
				}
			}

			const auto verdict = Judge(a_ref, cell, false);
			switch (verdict) {
			case Verdict::kOther:
			case Verdict::kDisabled:
			case Verdict::kActivateParent:
			case Verdict::kQuest:
				Count(cellID, &Counts::other);
				return;
			case Verdict::kPersistent:
				Count(cellID, &Counts::persistent);
				return;
			case Verdict::kEnableParent:
				Count(cellID, &Counts::enableParent);
				return;
			default:
				break;
			}

			const bool remove = verdict == Verdict::kRemove;
			if (remove) {
				Hide(a_ref);
				std::scoped_lock lock{ hiddenLock };
				hiddenBySeason.insert(a_ref->GetFormID());
			}
			{
				std::scoped_lock lock{ countLock };
				auto& c = counts[cellID];
				++c.found;
				if (remove) {
					++c.removed;
				}
			}
			logger::debug("  {} {} [{}] — {}", a_ref->GetBaseObject()->GetName(), Config::FormLabel(a_ref),
				Config::FormLabel(a_ref->GetBaseObject()), remove ? "removed" : "kept");
		}

		struct InitItemHook
		{
			static void thunk(RE::TESObjectREFR* a_ref)
			{
				// Fast path: anything that is not an AlchemyItem goes through with no other test.
				const auto* base = a_ref->GetBaseObject();
				if (base && base->GetFormType() == RE::FormType::AlchemyItem && ready.load(std::memory_order_acquire)) {
					std::shared_lock lock{ rulesLock };
					Decide(a_ref);
				}
				func(a_ref);
			}
			static inline REL::Relocation<decltype(thunk)> func;
		};

		std::string CellLabel(const RE::TESObjectCELL* a_cell)
		{
			const char* edid = a_cell->GetFormEditorID();
			if (edid && *edid) {
				return std::format("{} [{}]", edid, Config::FormLabel(a_cell));
			}
			const char* name = a_cell->GetName();
			if (name && *name) {
				return std::format("{} [{}]", name, Config::FormLabel(a_cell));
			}
			return std::format("{} [{}]", a_cell->IsInteriorCell() ? "interior" : "exterior", Config::FormLabel(a_cell));
		}

		// Log only: reads the hook counters, does not touch the world.
		class CellLoadedSink final : public RE::BSTEventSink<RE::TESCellFullyLoadedEvent>
		{
		public:
			static CellLoadedSink* GetSingleton()
			{
				static CellLoadedSink instance;
				return &instance;
			}

			RE::BSEventNotifyControl ProcessEvent(const RE::TESCellFullyLoadedEvent* a_event,
				RE::BSTEventSource<RE::TESCellFullyLoadedEvent>*) override
			{
				if (!a_event || !a_event->cell) {
					return RE::BSEventNotifyControl::kContinue;
				}
				Season::Poll();
				const auto id = a_event->cell->GetFormID();
				Counts     c;
				{
					std::scoped_lock lock{ countLock };
					auto it = counts.find(id);
					if (it == counts.end()) {
						return RE::BSEventNotifyControl::kContinue;  // no food item initialized in this cell
					}
					c = it->second;
					counts.erase(it);
				}
				std::string category;
				{
					std::scoped_lock lock{ cellLock };
					if (auto it = cells.find(id); it != cells.end()) {
						category = it->second.category;
					}
				}
				logger::info("[World] {} ({}): {} food items found, {} removed — spared: {} persistent, {} enable parent, {} other",
					CellLabel(a_event->cell), category.empty() ? "-"s : category, c.found, c.removed, c.persistent, c.enableParent,
					c.other);
				return RE::BSEventNotifyControl::kContinue;
			}
		};
	}

	void Install()
	{
		REL::Relocation<std::uintptr_t> vtbl{ RE::VTABLE_TESObjectREFR[0] };
		InitItemHook::func = vtbl.write_vfunc(kInitItemImplIndex, InitItemHook::thunk);
		logger::info("Hook TESObjectREFR::InitItemImpl (index 0x{:X}) installed", kInitItemImplIndex);
	}

	void HandlePersistentFood()
	{
		std::unique_lock lock{ rulesLock };

		auto* dh = RE::TESDataHandler::GetSingleton();
		if (!dh) {
			return;
		}

		// References forced into a quest alias: a quest names them, they must stay.
		questRefs.clear();
		for (auto* quest : dh->GetFormArray<RE::TESQuest>()) {
			if (!quest) {
				continue;
			}
			for (auto* alias : quest->aliases) {
				if (!alias || alias->GetVMTypeID() != RE::BGSRefAlias::VMTYPEID ||
					alias->fillType != RE::BGSBaseAlias::FILL_TYPE::kForced) {
					continue;
				}
				const auto ref = static_cast<RE::BGSRefAlias*>(alias)->fillData.forced.forcedRef.get();
				if (ref) {
					questRefs.insert(ref->GetFormID());
				}
			}
		}

		if (!Config::settings.enabled || !Config::settings.world) {
			logger::info("[World] Persistent food: world off in the config at launch, nothing hidden (restart the game to apply)");
			return;
		}

		struct PluginStats
		{
			std::uint32_t found{ 0 };
			std::uint32_t removed{ 0 };
			std::uint32_t quest{ 0 };
			std::uint32_t enableParent{ 0 };
			std::uint32_t spared{ 0 };  // activate parent, player cell, no cell, dynamic, disabled…
		};
		std::unordered_set<RE::TESObjectCELL*> persistentCells;  // the world spaces' persistent cells
		std::uint32_t                          inPersistentCell = 0;
		std::map<std::string, PluginStats>   byPlugin;
		std::map<std::string, std::uint32_t> removedByCategory;
		std::unordered_set<RE::FormID>       seen;

		// Collected first, decided afterwards: the location lookups never run under a cell's lock.
		std::vector<RE::TESObjectREFR*> candidates;
		auto collect = [&](RE::TESObjectREFR* a_ref) {
			if (a_ref && a_ref->IsPersistent() && FoodFilter::IsFood(a_ref->GetBaseObject()) &&
				seen.insert(a_ref->GetFormID()).second) {
				candidates.push_back(a_ref);
			}
			return RE::BSContainer::ForEachResult::kContinue;
		};
		for (auto* cell : dh->interiorCells) {
			if (cell) {
				cell->ForEachReference(collect);
			}
		}
		for (auto* worldspace : dh->GetFormArray<RE::TESWorldSpace>()) {
			if (worldspace && worldspace->persistentCell) {
				persistentCells.insert(worldspace->persistentCell);
				worldspace->persistentCell->ForEachReference(collect);
			}
		}

		std::uint32_t fromPosition = 0;
		for (auto* a_ref : candidates) {
			// Interior persistent references live in their interior cell. Exterior ones live in the
			// world space persistent cell, which has no location: their real cell is found from their
			// position (exterior cells are 4096 units wide). Without a real cell, the item is spared.
			auto* cell = a_ref->GetSaveParentCell();
			if (!cell) {
				cell = a_ref->GetParentCell();
			}
			if (cell && persistentCells.contains(cell)) {
				auto* real = ExteriorCellAt(cell->GetRuntimeData().worldSpace, a_ref->GetPosition());
				if (real) {
					++fromPosition;
				} else {
					++inPersistentCell;
				}
				cell = real;
			}
			const auto* file = a_ref->GetFile(0);
			auto&       s = byPlugin[file ? std::string(file->GetFilename()) : "(no file)"s];
			++s.found;

			const auto  verdict = Judge(a_ref, cell, true);
			const char* text = "kept";
			switch (verdict) {
			case Verdict::kRemove:
				Hide(a_ref);
				++s.removed;
				++removedByCategory[GetCellInfo(cell).category];
				text = "removed";
				break;
			case Verdict::kQuest:
				++s.quest;
				text = "quest";
				break;
			case Verdict::kEnableParent:
				++s.enableParent;
				text = "enable parent";
				break;
			case Verdict::kKeep:
				break;
			case Verdict::kDisabled:
				++s.spared;
				text = "already disabled";
				break;
			case Verdict::kActivateParent:
				++s.spared;
				text = "activate parent";
				break;
			default:
				++s.spared;
				text = "spared (no cell, dynamic, deleted or player cell)";
				break;
			}
			logger::debug("  persistent {} {} [{}] in {} ({}) — {}", a_ref->GetBaseObject()->GetName(), Config::FormLabel(a_ref),
				Config::FormLabel(a_ref->GetBaseObject()), cell ? CellLabel(cell) : "no cell"s,
				cell ? GetCellInfo(cell).category : "-"s, text);
		}

		PluginStats total;
		for (const auto& [plugin, s] : byPlugin) {
			total.found += s.found;
			total.removed += s.removed;
			total.quest += s.quest;
			total.enableParent += s.enableParent;
			total.spared += s.spared;
		}
		logger::info("[World] Persistent food: {} items, {} removed, {} kept by quests ({} quest aliases), {} with an enable parent,"
					 " {} spared otherwise, {} kept by the keep rate; exterior cell found from the position for {}, not found for {} (spared)",
			total.found, total.removed, total.quest, questRefs.size(), total.enableParent, total.spared,
			total.found - total.removed - total.quest - total.enableParent - total.spared, fromPosition, inPersistentCell);
		std::string categories;
		for (const auto& [category, n] : removedByCategory) {
			categories += std::format("{}{} {}", categories.empty() ? "" : ", ", n, category);
		}
		logger::info("[World]   removed by location: {}", categories.empty() ? "none"s : categories);
		for (const auto& [plugin, s] : byPlugin) {
			logger::info("[World]   {}: {} found, {} removed, {} quest, {} enable parent, {} spared", plugin, s.found, s.removed, s.quest,
				s.enableParent, s.spared);
		}
	}

	void Reload()
	{
		std::unique_lock lock{ rulesLock };
		Config::Load();
		FoodFilter::Init();
		LocationRules::Init();
		{
			std::scoped_lock cellGuard{ cellLock };
			cells.clear();
		}
		ready.store(true, std::memory_order_release);
	}

	void Register()
	{
		auto* holder = RE::ScriptEventSourceHolder::GetSingleton();
		if (!holder) {
			logger::error("ScriptEventSourceHolder not found: no per-cell log");
			return;
		}
		holder->AddEventSink<RE::TESCellFullyLoadedEvent>(CellLoadedSink::GetSingleton());
		logger::info("WorldFood: cell load log active");
	}
}
