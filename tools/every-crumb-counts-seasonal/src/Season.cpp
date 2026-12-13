// SPDX-License-Identifier: GPL-3.0-or-later
// Every Crumb Counts — Copyright (C) 2026 narziel. See COPYING and THIRD_PARTY_LICENSES.txt.
// Seasonal extension (Authoria build, 2026-11-11).

#include "Season.h"

#include <array>
#include <chrono>

#include "Config.h"
#include "LeveledLists.h"

namespace Season
{
	namespace
	{
		const std::filesystem::path kSosIni{ "Data/SKSE/Plugins/po3_SeasonsOfSkyrim.ini" };

		const std::array<const char*, 12> kMonths{
			"Morning Star", "Sun's Dawn", "First Seed", "Rain's Hand", "Second Seed", "Mid Year",
			"Sun's Height", "Last Seed", "Hearthfire", "Frost Fall", "Sun's Dusk", "Evening Star"
		};

		// Seasons of Skyrim "Season Type": 1-4 = permanent season, 5 = by calendar month, anything else = off.
		int                 sosType{ 5 };
		std::array<int, 12> monthSeason{ 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 1 };

		std::atomic<bool>         inGame{ false };
		std::atomic<int>          vmSeason{ 0 };   // last answer of SeasonsOfSkyrim.GetCurrentSeason (0 = none yet)
		std::atomic<int>          applied{ -1 };   // season the lists were last built for
		std::atomic<std::int64_t> lastPollMs{ 0 };

		std::string Trim(std::string a_text)
		{
			const auto isSpace = [](unsigned char c) { return std::isspace(c) != 0; };
			while (!a_text.empty() && isSpace(static_cast<unsigned char>(a_text.back()))) {
				a_text.pop_back();
			}
			std::size_t start = 0;
			while (start < a_text.size() && isSpace(static_cast<unsigned char>(a_text[start]))) {
				++start;
			}
			return a_text.substr(start);
		}

		std::int64_t NowMs()
		{
			return std::chrono::duration_cast<std::chrono::milliseconds>(std::chrono::steady_clock::now().time_since_epoch()).count();
		}

		int FromCalendar()
		{
			if (sosType >= 1 && sosType <= 4) {
				return sosType;
			}
			if (sosType != 5) {
				return 0;
			}
			const auto* calendar = RE::Calendar::GetSingleton();
			if (!calendar) {
				return 0;
			}
			const auto month = calendar->GetMonth();
			return month < monthSeason.size() ? monthSeason[month] : 0;
		}

		int Forced()
		{
			const auto& name = Config::settings.forceSeason;
			if (name == "winter") {
				return 1;
			}
			if (name == "spring") {
				return 2;
			}
			if (name == "summer") {
				return 3;
			}
			if (name == "autumn") {
				return 4;
			}
			return 0;
		}

		// Re-applies the container and corpse lists when the season is not the one they were built for.
		void CheckChange()
		{
			const int now = Current();
			if (applied.exchange(now) == now) {
				return;
			}
			if (const auto* tasks = SKSE::GetTaskInterface()) {
				tasks->AddTask([now]() {
					logger::info("[Season] now {}: container and corpse lists applied again", Name(now));
					LeveledLists::Apply();
				});
			}
		}

		class SeasonCallback : public RE::BSScript::IStackCallbackFunctor
		{
		public:
			void operator()(RE::BSScript::Variable a_result) override
			{
				if (a_result.IsInt()) {
					const auto value = a_result.GetSInt();
					if (value >= 0 && value <= 4) {
						vmSeason.store(value);
					}
				}
				CheckChange();
			}

			void SetObject(const RE::BSTSmartPointer<RE::BSScript::Object>&) override {}
		};

		void Ask()
		{
			auto* vm = RE::BSScript::Internal::VirtualMachine::GetSingleton();
			if (!vm) {
				return;
			}
			RE::BSTSmartPointer<RE::BSScript::IStackCallbackFunctor> callback{ new SeasonCallback() };
			auto*                                                    args = RE::MakeFunctionArguments();
			vm->DispatchStaticCall("SeasonsOfSkyrim", "GetCurrentSeason", args, callback);
			delete args;
		}
	}

	void Init()
	{
		std::ifstream file{ kSosIni };
		if (!file) {
			logger::info("[Season] {} not found: calendar months with the default table", kSosIni.string());
			return;
		}
		std::string line;
		std::string section;
		while (std::getline(file, line)) {
			// UTF-8 byte order mark on the first line.
			if (line.size() >= 3 && static_cast<unsigned char>(line[0]) == 0xEF && static_cast<unsigned char>(line[1]) == 0xBB &&
				static_cast<unsigned char>(line[2]) == 0xBF) {
				line.erase(0, 3);
			}
			line = Trim(line);
			if (line.empty() || line[0] == ';' || line[0] == '#') {
				continue;
			}
			if (line[0] == '[') {
				section = line;
				continue;
			}
			if (section != "[Settings]") {
				continue;
			}
			const auto eq = line.find('=');
			if (eq == std::string::npos) {
				continue;
			}
			const auto key = Trim(line.substr(0, eq));
			const auto text = Trim(line.substr(eq + 1));
			int        value = 0;
			try {
				value = std::stoi(text);
			} catch (const std::exception&) {
				continue;
			}
			if (key == "Season Type") {
				sosType = value;
				continue;
			}
			for (std::size_t i = 0; i < kMonths.size(); ++i) {
				if (key == kMonths[i] && value >= 1 && value <= 4) {
					monthSeason[i] = value;
				}
			}
		}
		logger::info("[Season] Seasons of Skyrim settings read: season type {}, months {} {} {} {} {} {} {} {} {} {} {} {}", sosType,
			monthSeason[0], monthSeason[1], monthSeason[2], monthSeason[3], monthSeason[4], monthSeason[5], monthSeason[6],
			monthSeason[7], monthSeason[8], monthSeason[9], monthSeason[10], monthSeason[11]);
	}

	void OnPreLoad()
	{
		inGame.store(false);
		vmSeason.store(0);
		applied.store(-1);
		lastPollMs.store(0);
	}

	void OnGameStart()
	{
		inGame.store(true);
		vmSeason.store(0);
		lastPollMs.store(0);
		Poll();
	}

	void Poll()
	{
		if (!inGame.load() || !Config::settings.seasonsEnabled) {
			return;
		}
		const auto now = NowMs();
		auto       last = lastPollMs.load();
		if (last != 0 && now - last < 15000) {
			return;
		}
		if (!lastPollMs.compare_exchange_strong(last, now)) {
			return;
		}
		Ask();
		CheckChange();
	}

	int Current()
	{
		if (!inGame.load() || !Config::settings.seasonsEnabled) {
			return 0;
		}
		if (const int forced = Forced()) {
			return forced;
		}
		if (const int vm = vmSeason.load()) {
			return vm;
		}
		return FromCalendar();
	}

	const char* Name(int a_season)
	{
		switch (a_season) {
		case 1:
			return "winter";
		case 2:
			return "spring";
		case 3:
			return "summer";
		case 4:
			return "autumn";
		default:
			return "none";
		}
	}

	float Factor(const std::string& a_category, const RE::AlchemyItem* a_food)
	{
		const int season = Current();
		if (season == 0) {
			return 1.0f;
		}
		const auto& s = Config::settings;
		if (std::find(s.seasonExempt.begin(), s.seasonExempt.end(), a_category) != s.seasonExempt.end()) {
			return 1.0f;
		}
		if (a_food) {
			for (const auto& group : s.seasonFoodGroups) {
				for (const auto& kw : group.keywords) {
					if (a_food->HasKeywordString(kw)) {
						return group.factor[season];
					}
				}
			}
		}
		return s.seasonKeep[season];
	}

	int ChanceShift()
	{
		const int season = Current();
		return season == 0 ? 0 : Config::settings.seasonChanceShift[season];
	}
}
