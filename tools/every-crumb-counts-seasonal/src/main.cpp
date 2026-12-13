// SPDX-License-Identifier: GPL-3.0-or-later
// Every Crumb Counts — Copyright (C) 2026 narziel. See COPYING and THIRD_PARTY_LICENSES.txt.

#include "Config.h"
#include "FoodFilter.h"
#include "LeveledLists.h"
#include "WorldFood.h"
#include "Season.h"

namespace
{
	// Runs a startup step and logs its duration: if the game hangs, the last "start" line names the step.
	void Step(const char* a_name, void (*a_fn)())
	{
		logger::info("[Startup] {}: start", a_name);
		const auto start = std::chrono::steady_clock::now();
		a_fn();
		const auto ms = std::chrono::duration_cast<std::chrono::milliseconds>(std::chrono::steady_clock::now() - start).count();
		logger::info("[Startup] {}: {} ms", a_name, ms);
	}

	void OnMessage(SKSE::MessagingInterface::Message* a_msg)
	{
		switch (a_msg->type) {
		case SKSE::MessagingInterface::kDataLoaded:
			Step("Config", WorldFood::Reload);
			Step("Season settings", Season::Init);
			Step("Persistent food", WorldFood::HandlePersistentFood);
			WorldFood::Register();
			Step("Container lists", LeveledLists::Apply);
			Step("Corpse copies", LeveledLists::BuildCorpses);
			Step("Food census", FoodFilter::Census);
			logger::info("Data loaded, Every Crumb Counts ready (Authoria seasonal build)");
			break;
		case SKSE::MessagingInterface::kPreLoadGame:
			// Config read again on every load: a changed rate applies to the cells loaded afterwards.
			Season::OnPreLoad();
			WorldFood::Reload();
			LeveledLists::Apply();
			logger::info("Config read again (game load)");
			break;
		case SKSE::MessagingInterface::kPostLoadGame:
			LeveledLists::CheckClones();
			Season::OnGameStart();
			break;
		case SKSE::MessagingInterface::kNewGame:
			Season::OnGameStart();
			break;
		default:
			break;
		}
	}
}

SKSE_PLUGIN_LOAD(const SKSE::LoadInterface* a_skse)
{
	SKSE::Init(a_skse, { .logLevel = spdlog::level::info });

	logger::info("Loading {} v{} (runtime {})", SKSE::GetPluginName(), SKSE::GetPluginVersion(), REL::Module::get().version());

	// Before data loading; the hook stays inactive until the first Reload (kDataLoaded).
	WorldFood::Install();

	if (!SKSE::GetMessagingInterface()->RegisterListener(OnMessage)) {
		logger::error("Cannot listen to SKSE messages");
		return false;
	}

	logger::info("Plugin loaded");
	return true;
}
