// SPDX-License-Identifier: GPL-3.0-or-later
// Every Crumb Counts — Copyright (C) 2026 narziel. See COPYING and THIRD_PARTY_LICENSES.txt.

#pragma once

// Food placed in the world.
//
// The decision is made when the game initializes each reference (TESObjectREFR::InitItemImpl hook),
// before its 3D model: a food item to remove gets the "disabled" flag in memory and is never shown.
// Nothing is modified while playing and nothing is written to the save; the deterministic roll gives
// the same decision on every load.
namespace WorldFood
{
	// From SKSE_PLUGIN_LOAD: installs the hook (inactive until the first Reload).
	void Install();

	// Reads (or reads again) the config and clears the caches. Exclusive with the hook.
	void Reload();

	// Listens to cell loading, for the log only.
	void Register();

	// Once, when data is loaded (after Reload): placed food in persistent references. Those are loaded
	// at startup, before the loading hook is active, so they are decided here with the same rules and
	// the same roll; references forced into a quest alias are never touched. Decided with the config
	// read at launch: changing it for these references needs a game restart.
	void HandlePersistentFood();
}
