#include "MCP.h"

#include "Events.h"
#include "Manager.h"
#include "Settings.h"
#include "SKSEMenuFramework.h"

namespace {
    char g_pluginBuf[128] = "Skyrim.esm";
    char g_formIdBuf[16] = "";
    std::string g_addError;

    std::string KeyName(std::uint32_t code) {
        static const std::pair<std::uint32_t, const char*> names[] = {
            {0, "None"},     {1, "Esc"},      {14, "Backspace"}, {15, "Tab"},      {28, "Enter"},     {57, "Space"},
            {59, "F1"},      {60, "F2"},      {61, "F3"},        {62, "F4"},       {63, "F5"},        {64, "F6"},
            {65, "F7"},      {66, "F8"},      {67, "F9"},        {68, "F10"},      {87, "F11"},       {88, "F12"},
            {71, "Num 7"},   {72, "Num 8"},   {73, "Num 9"},     {75, "Num 4"},    {76, "Num 5"},     {77, "Num 6"},
            {79, "Num 1"},   {80, "Num 2"},   {81, "Num 3"},     {82, "Num 0"},    {199, "Home"},     {200, "Up"},
            {201, "Page Up"},{203, "Left"},   {205, "Right"},    {207, "End"},     {208, "Down"},     {209, "Page Down"},
            {210, "Insert"}, {211, "Delete"}, {41, "Tilde"},     {26, "["},        {27, "]"},         {43, "\\"},
        };
        for (auto& [c, n] : names) {
            if (c == code) return n;
        }
        static const char* letters[] = {"Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"};
        if (code >= 16 && code <= 25) return letters[code - 16];
        static const char* row2[] = {"A", "S", "D", "F", "G", "H", "J", "K", "L"};
        if (code >= 30 && code <= 38) return row2[code - 30];
        static const char* row3[] = {"Z", "X", "C", "V", "B", "N", "M"};
        if (code >= 44 && code <= 50) return row3[code - 44];
        if (code >= 2 && code <= 11) return std::to_string(code == 11 ? 0 : code - 1);
        return "Scan code " + std::to_string(code);
    }

    // Reads the next key press straight from the menu's own input (the game's input events are blocked while the
    // menu is open, which is why capturing through the game's input sink never fired).
    // Returns the DirectInput scan code, 0 if nothing was pressed, 1 for Esc.
    std::uint32_t PollKeyForCapture() {
        using namespace ImGuiMCP;
        struct Map {
            ImGuiKey key;
            std::uint32_t dik;
        };
        static const Map map[] = {
            {ImGuiKey_Escape, 1},      {ImGuiKey_0, 11},          {ImGuiKey_1, 2},           {ImGuiKey_2, 3},
            {ImGuiKey_3, 4},           {ImGuiKey_4, 5},           {ImGuiKey_5, 6},           {ImGuiKey_6, 7},
            {ImGuiKey_7, 8},           {ImGuiKey_8, 9},           {ImGuiKey_9, 10},          {ImGuiKey_A, 30},
            {ImGuiKey_B, 48},          {ImGuiKey_C, 46},          {ImGuiKey_D, 32},          {ImGuiKey_E, 18},
            {ImGuiKey_F, 33},          {ImGuiKey_G, 34},          {ImGuiKey_H, 35},          {ImGuiKey_I, 23},
            {ImGuiKey_J, 36},          {ImGuiKey_K, 37},          {ImGuiKey_L, 38},          {ImGuiKey_M, 50},
            {ImGuiKey_N, 49},          {ImGuiKey_O, 24},          {ImGuiKey_P, 25},          {ImGuiKey_Q, 16},
            {ImGuiKey_R, 19},          {ImGuiKey_S, 31},          {ImGuiKey_T, 20},          {ImGuiKey_U, 22},
            {ImGuiKey_V, 47},          {ImGuiKey_W, 17},          {ImGuiKey_X, 45},          {ImGuiKey_Y, 21},
            {ImGuiKey_Z, 44},          {ImGuiKey_F1, 59},         {ImGuiKey_F2, 60},         {ImGuiKey_F3, 61},
            {ImGuiKey_F4, 62},         {ImGuiKey_F5, 63},         {ImGuiKey_F6, 64},         {ImGuiKey_F7, 65},
            {ImGuiKey_F8, 66},         {ImGuiKey_F9, 67},         {ImGuiKey_F10, 68},        {ImGuiKey_F11, 87},
            {ImGuiKey_F12, 88},        {ImGuiKey_Tab, 15},        {ImGuiKey_LeftArrow, 203}, {ImGuiKey_RightArrow, 205},
            {ImGuiKey_UpArrow, 200},   {ImGuiKey_DownArrow, 208}, {ImGuiKey_PageUp, 201},    {ImGuiKey_PageDown, 209},
            {ImGuiKey_Home, 199},      {ImGuiKey_End, 207},       {ImGuiKey_Insert, 210},    {ImGuiKey_Delete, 211},
            {ImGuiKey_Backspace, 14},  {ImGuiKey_Space, 57},      {ImGuiKey_Enter, 28},      {ImGuiKey_Apostrophe, 40},
            {ImGuiKey_Comma, 51},      {ImGuiKey_Minus, 12},      {ImGuiKey_Period, 52},     {ImGuiKey_Slash, 53},
            {ImGuiKey_Semicolon, 39},  {ImGuiKey_Equal, 13},      {ImGuiKey_LeftBracket, 26},{ImGuiKey_Backslash, 43},
            {ImGuiKey_RightBracket, 27},{ImGuiKey_GraveAccent, 41},{ImGuiKey_CapsLock, 58},  {ImGuiKey_ScrollLock, 70},
            {ImGuiKey_PrintScreen, 183},{ImGuiKey_Pause, 197},    {ImGuiKey_Keypad0, 82},    {ImGuiKey_Keypad1, 79},
            {ImGuiKey_Keypad2, 80},    {ImGuiKey_Keypad3, 81},    {ImGuiKey_Keypad4, 75},    {ImGuiKey_Keypad5, 76},
            {ImGuiKey_Keypad6, 77},    {ImGuiKey_Keypad7, 71},    {ImGuiKey_Keypad8, 72},    {ImGuiKey_Keypad9, 73},
            {ImGuiKey_KeypadDecimal, 83},{ImGuiKey_KeypadDivide, 181},{ImGuiKey_KeypadMultiply, 55},
            {ImGuiKey_KeypadSubtract, 74},{ImGuiKey_KeypadAdd, 78},{ImGuiKey_KeypadEnter, 156},
        };
        for (const auto& m : map) {
            if (IsKeyPressed(m.key, false)) return m.dik;
        }
        return 0;
    }

    bool TryAddFaction() {
        std::string plugin = g_pluginBuf;
        std::string idText = g_formIdBuf;
        if (plugin.empty() || idText.empty()) {
            g_addError = "Enter a plugin name and a hex form ID.";
            return false;
        }
        std::uint32_t id = 0;
        try {
            id = static_cast<std::uint32_t>(std::stoul(idText, nullptr, 16));
        } catch (...) {
            g_addError = "Form ID must be hexadecimal, e.g. 0001BCC0.";
            return false;
        }
        // The load order index is not part of a "local" form ID; strip it if the user pasted a full one.
        id &= 0x00FFFFFF;

        std::lock_guard lock(Settings::mutex);
        Settings::factions.push_back({plugin, id, "(resolving...)", false});
        g_addError.clear();
        return true;
    }

    void __stdcall Render() {
        using namespace ImGuiMCP;
        bool changed = false;

        // ---- Status -------------------------------------------------------------------------------------------
        SeparatorText("Status");
        const std::string status = Manager::GetStatus();
        Text("%s", status.c_str());
        Text("Hostile targets in range: %d", Manager::GetCandidateCount());
        if (Manager::IsControllingPlayer()) {
            TextColored(ImVec4{1.0f, 0.75f, 0.2f, 1.0f}, "Auto-pilot is active.");
        }

        // ---- Main ---------------------------------------------------------------------------------------------
        SeparatorText("Auto Combat");
        bool enabled = Settings::enabled;
        if (Checkbox("Enabled", &enabled)) {
            Settings::enabled = enabled;
            changed = true;
        }
        if (IsItemHovered()) {
            SetTooltip("While enabled, the player automatically picks fights with hostile actors in range.\n"
                       "Turning it off gives the controls back.");
        }

        changed |= SliderFloat("Search radius", &Settings::radius, 200.0f, 15000.0f, "%.0f units");
        Text("about %.0f metres (70 game units = 1 metre)", Settings::radius / 70.0f);
        changed |= SliderFloat("Scan interval", &Settings::scanInterval, 0.25f, 5.0f, "%.2f s");
        changed |= SliderFloat("Give up on a target after", &Settings::maxEngageSeconds, 10.0f, 300.0f, "%.0f s");
        if (IsItemHovered()) {
            SetTooltip("If a target cannot be killed in this time (unreachable, stuck), it is ignored for 30 s.");
        }

        // ---- Behaviour ----------------------------------------------------------------------------------------
        SeparatorText("Behaviour");
        changed |= Checkbox("Auto-pilot: walk to targets and attack automatically", &Settings::takeControl);
        if (IsItemHovered()) {
            SetTooltip("The mod turns the player toward the target, walks up to it and attacks, using simulated\n"
                       "keyboard/mouse input. Melee weapons, bows and spells are handled.\n"
                       "If off, the mod only draws your weapon and alerts the target; you fight yourself.");
        }
        changed |= SliderFloat("Melee attack distance", &Settings::attackDistance, 60.0f, 300.0f, "%.0f units");
        if (IsItemHovered()) SetTooltip("The player stops and swings when this close. Longer weapons can use more.");
        changed |= SliderFloat("Ranged / spell distance", &Settings::rangedDistance, 300.0f, 4000.0f, "%.0f units");
        changed |= SliderFloat("Turn speed", &Settings::turnSpeed, 0.02f, 0.4f, "%.2f");
        changed |= SliderFloat("Power attack chance", &Settings::powerAttackChance, 0.0f, 100.0f, "%.0f %%");
        if (IsItemHovered()) SetTooltip("Share of melee swings that are held into a power attack (needs some stamina).");
        changed |= SliderFloat("Shout chance", &Settings::shoutChance, 0.0f, 100.0f, "%.0f %%");
        if (IsItemHovered()) {
            SetTooltip("Chance to use the equipped shout each time the target is in range and in sight (checked every\n"
                       "1.5 s). 0 = never shout. Needs a shout equipped in the Magic menu.");
        }
        if (Settings::shoutChance > 0.0f) {
            changed |= SliderFloat("Minimum time between shouts", &Settings::shoutCooldown, 0.0f, 60.0f, "%.0f s");
            changed |= Checkbox("Only shouts that damage health", &Settings::shoutDamagingOnly);
        }
        changed |= Checkbox("Sometimes use the left hand (dual wielding weapon / spell)", &Settings::useLeftHand);
        if (Settings::useLeftHand) {
            changed |= SliderFloat("Left hand chance", &Settings::leftHandChance, 0.0f, 100.0f, "%.0f %%");
            if (IsItemHovered()) {
                SetTooltip("Share of melee attacks made with the left-hand weapon or spell instead of the right hand.\n"
                           "Shields and torches are never used.");
            }
        }
        if (IsItemHovered()) SetTooltip("Lower = smoother. If the camera spins or wobbles, lower this.");
        changed |= Checkbox("Switch to first person while hunting (recommended)", &Settings::forceFirstPerson);
        if (IsItemHovered()) {
            SetTooltip("Turning toward targets is far more reliable in first person. The previous camera is\n"
                       "restored when the auto-pilot stops.");
        }
        changed |= Checkbox("Require line of sight before attacking / casting", &Settings::requireLineOfSight);
        if (IsItemHovered()) {
            SetTooltip("Stops the player from casting or shooting at walls when the target is behind them.\n"
                       "Targets with a clear line are preferred when choosing who to fight.");
        }
        if (Settings::requireLineOfSight) {
            changed |= SliderFloat("Skip a target with no line of sight after", &Settings::noLosGiveUpSeconds, 1.0f, 30.0f, "%.0f s");
        }
        changed |= Checkbox("Auto-switch weapons (spell -> melee when out of magicka, melee -> bow when far)", &Settings::autoSwitchWeapon);
        if (IsItemHovered()) {
            SetTooltip("Your original right-hand item is re-equipped when the auto-pilot stops.\n"
                       "A bow is only used if one and matching arrows are in your inventory.");
        }
        if (Settings::autoSwitchWeapon) {
            changed |= SliderFloat("Switch from spell when magicka below", &Settings::lowMagickaPercent, 0.0f, 80.0f, "%.0f %%");
            changed |= SliderFloat("Use a bow when the target is farther than", &Settings::bowSwitchDistance, 300.0f, 4000.0f, "%.0f units");
            changed |= SliderFloat("Back to melee when the target is closer than", &Settings::meleeSwitchDistance, 150.0f, 2000.0f, "%.0f units");
        }
        changed |= Checkbox("Also hunt aggressive actors that are not reported hostile yet", &Settings::huntAggressive);
        if (IsItemHovered()) {
            SetTooltip("Use this if the player only reacts once combat has started.\n"
                       "Targets any actor with Aggression 1+ (bandits, animals, undead...). Aggressive but friendly\n"
                       "actors (e.g. soldiers of a faction you are allied with) can be attacked too, so use with care.");
        }
        changed |= Checkbox("Always attack bandits on sight (any aggression)", &Settings::huntBandits);
        changed |= Checkbox("Always attack actors of factions that are enemies of the player", &Settings::huntEnemyFactions);
        if (IsItemHovered()) {
            SetTooltip("Targets actors even if they have not noticed you or are not in combat yet.");
        }
        changed |= Checkbox("Walk around walls when the target is out of sight", &Settings::avoidWalls);
        changed |= Checkbox("Detach camera while hunting (free camera, like tfc)", &Settings::detachCamera);
        if (IsItemHovered()) {
            SetTooltip("Experimental. The camera is released like the tfc console command while the player keeps fighting.\n"
                       "Takes effect the next time the auto-pilot starts.");
        }
        changed |= Checkbox("Invert turning (only used if calibration fails)", &Settings::invertTurn);
        changed |= Checkbox("Draw weapon when engaging", &Settings::drawWeapon);
        changed |= Checkbox("Alert the target (it also starts combat)", &Settings::alertTarget);
        changed |= Checkbox("Attack NPCs (bandits, mages, ...)", &Settings::includeNPCs);
        changed |= Checkbox("Attack creatures (wolves, spiders, dragons, ...)", &Settings::includeCreatures);
        changed |= Checkbox("Ignore guards", &Settings::ignoreGuards);
        changed |= Checkbox("Show notifications", &Settings::notifications);

        // ---- Hotkey -------------------------------------------------------------------------------------------
        SeparatorText("Hotkey (toggle on/off and take control back)");
        Text("Current key: %s", KeyName(Settings::hotkey).c_str());
        SameLine();
        if (Events::capturingHotkey) {
            const std::uint32_t pressed = PollKeyForCapture();
            if (pressed == 1) {
                Events::capturingHotkey = false;  // Esc cancels
            } else if (pressed != 0) {
                Settings::hotkey = pressed;
                Events::capturingHotkey = false;
                changed = true;
            }
            if (Button("Press a key now... (Esc to cancel)")) Events::capturingHotkey = false;
        } else if (Button("Change key")) {
            Events::capturingHotkey = true;
        }
        SameLine();
        if (Button("Clear")) {
            Settings::hotkey = 0;
            changed = true;
        }
        if (Settings::hotkey == 0) {
            TextColored(ImVec4{1.0f, 0.5f, 0.3f, 1.0f},
                        "No hotkey set. Use the checkbox above to switch auto-pilot off.");
        }

        SeparatorText("Detach camera key (toggles the free camera while hunting)");
        Text("Current key: %s", KeyName(Settings::detachHotkey).c_str());
        SameLine();
        if (Events::capturingDetachHotkey) {
            const std::uint32_t pressed = PollKeyForCapture();
            if (pressed == 1) {
                Events::capturingDetachHotkey = false;  // Esc cancels
            } else if (pressed != 0) {
                Settings::detachHotkey = pressed;
                Events::capturingDetachHotkey = false;
                changed = true;
            }
            if (Button("Press a key now... (Esc to cancel)##detach")) Events::capturingDetachHotkey = false;
        } else if (Button("Change key##detach")) {
            Events::capturingDetachHotkey = true;
        }
        SameLine();
        if (Button("Clear##detach")) {
            Settings::detachHotkey = 0;
            changed = true;
        }

        // ---- Faction filter -----------------------------------------------------------------------------------
        SeparatorText("Faction filter");
        changed |= Checkbox("Only attack members of the factions below", &Settings::useFactionFilter);
        if (IsItemHovered()) {
            SetTooltip("Off: attack anything hostile to the player.\n"
                       "On: attack only hostile actors that belong to at least one listed faction.");
        }

        {
            std::lock_guard lock(Settings::mutex);
            int removeIndex = -1;
            for (int i = 0; i < static_cast<int>(Settings::factions.size()); ++i) {
                auto& f = Settings::factions[i];
                PushID(i);
                char idText[16];
                std::snprintf(idText, sizeof(idText), "%08X", f.formID);
                Text("%s | %s  ->  %s", f.plugin.c_str(), idText, f.resolvedName.c_str());
                SameLine();
                if (Button("Remove")) removeIndex = i;
                PopID();
            }
            if (removeIndex >= 0) {
                Settings::factions.erase(Settings::factions.begin() + removeIndex);
                changed = true;
            }
            if (Settings::factions.empty()) {
                Text("(no factions listed)");
            }
        }

        Text("Add faction (plugin file name + local form ID in hex):");
        InputText("Plugin##addPlugin", g_pluginBuf, sizeof(g_pluginBuf));
        InputText("Form ID##addFormId", g_formIdBuf, sizeof(g_formIdBuf));
        if (Button("Add faction")) {
            if (TryAddFaction()) changed = true;
        }
        SameLine();
        if (Button("Add vanilla BanditFaction")) {
            std::lock_guard lock(Settings::mutex);
            Settings::factions.push_back({"Skyrim.esm", 0x0001BCC0, "(resolving...)", false});
            changed = true;
        }
        if (!g_addError.empty()) {
            TextColored(ImVec4{1.0f, 0.4f, 0.4f, 1.0f}, "%s", g_addError.c_str());
        }

        // ---- Save ---------------------------------------------------------------------------------------------
        Spacing();
        if (Button("Save settings now")) Settings::Save();
        SameLine();
        if (Button("Reload from INI")) Settings::Load();
        Text("Changes are saved automatically to Data/SKSE/Plugins/AutoCombat.ini");

        if (changed) Settings::dirty = true;
    }
}

namespace MCP {
    void Register() {
        if (!SKSEMenuFramework::IsInstalled()) {
            logger::warn("SKSE Menu Framework not installed - settings menu unavailable, using INI only");
            return;
        }
        SKSEMenuFramework::SetSection("Auto Combat");
        SKSEMenuFramework::AddSectionItem("Settings", Render);
        logger::info("Menu registered");
    }
}
