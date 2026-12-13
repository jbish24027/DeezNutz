# Applies the Authoria seasonal edits to the stock Every Crumb Counts 1.1.2 source.
# Re-runnable: each edit asserts a single match and skips itself when already applied.
import io, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))


def patch(rel, edits):
    p = os.path.join(ROOT, rel)
    t = io.open(p, encoding="utf-8").read()
    for marker, old, new in edits:
        if marker in t:
            print("  already:", rel, "|", marker[:50])
            continue
        assert t.count(old) == 1, (rel, old[:60], t.count(old))
        t = t.replace(old, new)
        assert marker in t, (rel, marker)
        print("  patched:", rel, "|", marker[:50])
    io.open(p, "w", encoding="utf-8", newline="").write(t)


# ---- Season.cpp: explicit headers ----
patch("src/Season.cpp", [
    ("#include <chrono>", '#include "Season.h"\n', '#include "Season.h"\n\n#include <array>\n#include <chrono>\n'),
])

# ---- CMakeLists ----
patch("CMakeLists.txt", [
    ("src/Season.cpp", "\tsrc/WorldFood.cpp\n", "\tsrc/WorldFood.cpp\n\tsrc/Season.h\n\tsrc/Season.cpp\n"),
])

# ---- Config.h ----
patch("src/Config.h", [
    ("struct SeasonFoodGroup",
     "\tstruct Settings\n\t{\n",
     "\t// Seasonal extension: foods with one of these keywords use their own factor per season\n"
     "\t// (index 1 winter, 2 spring, 3 summer, 4 autumn; index 0 unused).\n"
     "\tstruct SeasonFoodGroup\n\t{\n"
     "\t\tstd::string              name;\n"
     "\t\tstd::vector<std::string> keywords;\n"
     "\t\tstd::array<float, 5>     factor{ 1.0f, 1.0f, 1.0f, 1.0f, 1.0f };\n"
     "\t};\n\n"
     "\tstruct Settings\n\t{\n"
     "\t\t// Seasonal extension (Authoria build). Factors multiply keep_rate_by_location; shifts are added\n"
     "\t\t// to the chance none values. Index 1 winter, 2 spring, 3 summer, 4 autumn.\n"
     "\t\tbool                         seasonsEnabled{ true };\n"
     "\t\tstd::string                  forceSeason;  // \"winter\", \"spring\", \"summer\", \"autumn\": for testing\n"
     "\t\tstd::array<float, 5>         seasonKeep{ 1.0f, 0.75f, 0.85f, 1.0f, 1.25f };\n"
     "\t\tstd::array<int, 5>           seasonChanceShift{ 0, 10, 5, 0, -10 };\n"
     "\t\tstd::vector<std::string>     seasonExempt{ \"inn\", \"store\", \"player_house\" };\n"
     "\t\tstd::vector<SeasonFoodGroup> seasonFoodGroups;\n\n"),
])

# ---- Config.cpp ----
SEASON_PARSE = '''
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
'''
SEASON_HELPER = '''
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
'''
SEASON_LOG = '''		logger::info("  seasons: {}{} ; keep factor winter {:.2f}, spring {:.2f}, summer {:.2f}, autumn {:.2f} ; chance none shift {} {} {} {} ; {} food groups, {} exempt categories",
			settings.seasonsEnabled ? "on" : "off", settings.forceSeason.empty() ? ""s : " (forced: " + settings.forceSeason + ")",
			settings.seasonKeep[1], settings.seasonKeep[2], settings.seasonKeep[3], settings.seasonKeep[4],
			settings.seasonChanceShift[1], settings.seasonChanceShift[2], settings.seasonChanceShift[3], settings.seasonChanceShift[4],
			settings.seasonFoodGroups.size(), settings.seasonExempt.size());
'''
patch("src/Config.cpp", [
    ("GetSeasonValues(const nlohmann::json",
     "\t\t// Chance none: clamped to [0, 100].\n",
     SEASON_HELPER.lstrip("\n") + "\n\t\t// Chance none: clamped to [0, 100].\n"),
    ('j->find("seasons")',
     '\t\t\tGet(*j, "excluded_foods", s.excludedFoods);\n',
     '\t\t\tGet(*j, "excluded_foods", s.excludedFoods);\n' + SEASON_PARSE),
    ('"  seasons: {}{}',
     '\t\tlogger::info("  exceptions: {} location overrides',
     SEASON_LOG + '\t\tlogger::info("  exceptions: {} location overrides'),
])

# ---- WorldFood.cpp ----
patch("src/WorldFood.cpp", [
    ('#include "Season.h"', '#include "WorldFood.h"\n', '#include "WorldFood.h"\n\n#include "Season.h"\n'),
    ("hiddenBySeason;",
     "\t\tbool IsPlayerOwner(const RE::TESForm* a_owner)\n",
     "\t\t// References this plugin hid from the loading hook. When one comes through the hook again (its\n"
     "\t\t// area reloads), the flag is cleared first so the item is judged afresh: a richer season brings\n"
     "\t\t// it back.\n"
     "\t\tstd::mutex                     hiddenLock;\n"
     "\t\tstd::unordered_set<RE::FormID> hiddenBySeason;\n\n"
     "\t\tbool IsPlayerOwner(const RE::TESForm* a_owner)\n"),
    ("Season::Factor(info.category",
     "\t\t\treturn Roll(a_ref) >= info.keepRate ? Verdict::kRemove : Verdict::kKeep;\n",
     "\t\t\t// Seasonal extension: the startup pass runs before any game is loaded, so it stays neutral.\n"
     "\t\t\tconst auto* base = a_ref->GetBaseObject();\n"
     "\t\t\tconst float factor = a_startupPass ? 1.0f : Season::Factor(info.category, base ? base->As<RE::AlchemyItem>() : nullptr);\n"
     "\t\t\tconst double rate = std::clamp(static_cast<double>(info.keepRate) * factor, 0.0, 1.0);\n"
     "\t\t\treturn Roll(a_ref) >= rate ? Verdict::kRemove : Verdict::kKeep;\n"),
    ("hiddenBySeason.erase(a_ref->GetFormID())",
     "\t\t\tconst auto verdict = Judge(a_ref, cell, false);\n",
     "\t\t\t{\n"
     "\t\t\t\tstd::scoped_lock lock{ hiddenLock };\n"
     "\t\t\t\tif (hiddenBySeason.erase(a_ref->GetFormID()) != 0) {\n"
     "\t\t\t\t\ta_ref->formFlags &= ~static_cast<std::uint32_t>(RE::TESObjectREFR::RecordFlags::kInitiallyDisabled);\n"
     "\t\t\t\t}\n"
     "\t\t\t}\n\n"
     "\t\t\tconst auto verdict = Judge(a_ref, cell, false);\n"),
    ("hiddenBySeason.insert(a_ref->GetFormID())",
     "\t\t\tif (remove) {\n\t\t\t\tHide(a_ref);\n\t\t\t}\n",
     "\t\t\tif (remove) {\n\t\t\t\tHide(a_ref);\n"
     "\t\t\t\tstd::scoped_lock lock{ hiddenLock };\n"
     "\t\t\t\thiddenBySeason.insert(a_ref->GetFormID());\n"
     "\t\t\t}\n"),
    ("Season::Poll();",
     "\t\t\t\tif (!a_event || !a_event->cell) {\n\t\t\t\t\treturn RE::BSEventNotifyControl::kContinue;\n\t\t\t\t}\n",
     "\t\t\t\tif (!a_event || !a_event->cell) {\n\t\t\t\t\treturn RE::BSEventNotifyControl::kContinue;\n\t\t\t\t}\n"
     "\t\t\t\tSeason::Poll();\n"),
])

# ---- LeveledLists.cpp ----
patch("src/LeveledLists.cpp", [
    ('#include "Season.h"', '#include "LeveledLists.h"\n', '#include "LeveledLists.h"\n\n#include "Season.h"\n'),
    ("corpseChanceNone) + Season::ChanceShift()",
     "\t\t\tconst auto target = static_cast<std::int8_t>(Config::settings.corpseChanceNone);\n",
     "\t\t\tconst auto target = static_cast<std::int8_t>(std::clamp(static_cast<int>(Config::settings.corpseChanceNone) + Season::ChanceShift(), 0, 100));\n"),
    ("containerChanceNone) + Season::ChanceShift()",
     "\t\tconst auto    target = static_cast<std::int8_t>(Config::settings.containerChanceNone);\n",
     "\t\tconst auto    target = static_cast<std::int8_t>(std::clamp(static_cast<int>(Config::settings.containerChanceNone) + Season::ChanceShift(), 0, 100));\n"),
])

# ---- main.cpp ----
patch("src/main.cpp", [
    ('#include "Season.h"', '#include "WorldFood.h"\n', '#include "WorldFood.h"\n#include "Season.h"\n'),
    ('Step("Season settings", Season::Init);',
     '\t\t\tStep("Config", WorldFood::Reload);\n',
     '\t\t\tStep("Config", WorldFood::Reload);\n\t\t\tStep("Season settings", Season::Init);\n'),
    ("Season::OnPreLoad();",
     "\t\t\tWorldFood::Reload();\n\t\t\tLeveledLists::Apply();\n",
     "\t\t\tSeason::OnPreLoad();\n\t\t\tWorldFood::Reload();\n\t\t\tLeveledLists::Apply();\n"),
    ("case SKSE::MessagingInterface::kNewGame:",
     "\t\t\tLeveledLists::CheckClones();\n\t\t\tbreak;\n",
     "\t\t\tLeveledLists::CheckClones();\n\t\t\tSeason::OnGameStart();\n\t\t\tbreak;\n"
     "\t\tcase SKSE::MessagingInterface::kNewGame:\n\t\t\tSeason::OnGameStart();\n\t\t\tbreak;\n"),
    ("Authoria seasonal build",
     '\t\t\tlogger::info("Data loaded, Every Crumb Counts ready");\n',
     '\t\t\tlogger::info("Data loaded, Every Crumb Counts ready (Authoria seasonal build)");\n'),
])
print("done")
