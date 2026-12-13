#pragma once

#include "RE/Skyrim.h"
#include "SKSE/SKSE.h"

// SKSEMenuFramework.h uses std::filesystem and RE::InputEvent without including either itself,
// so both have to be in scope before it is included anywhere.
#include <filesystem>

#include <algorithm>
#include <array>
#include <atomic>
#include <cctype>
#include <chrono>
#include <cmath>
#include <condition_variable>
#include <format>
#include <functional>
#include <mutex>
#include <initializer_list>
#include <optional>
#include <ranges>
#include <span>
#include <string>
#include <string_view>
#include <unordered_map>
#include <utility>
#include <vector>

namespace logger = SKSE::log;

// Authoria build compat: the library this is built against (CommonLibVR ng v13) names the
// notification call differently. Same behaviour, old spelling kept so the mod's code is untouched.
namespace RE
{
	inline void DebugNotification(const char* a_notification, const char* a_soundToPlay = nullptr,
		bool a_cancelIfAlreadyQueued = true)
	{
		RE::SendHUDMessage::ShowHUDMessage(a_notification, a_soundToPlay, a_cancelIfAlreadyQueued);
	}
}

using namespace std::literals;
