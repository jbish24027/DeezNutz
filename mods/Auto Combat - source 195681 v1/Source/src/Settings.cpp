#include "Settings.h"

namespace {
    std::string Trim(std::string s) {
        auto notSpace = [](unsigned char c) { return !std::isspace(c); };
        s.erase(s.begin(), std::find_if(s.begin(), s.end(), notSpace));
        s.erase(std::find_if(s.rbegin(), s.rend(), notSpace).base(), s.end());
        return s;
    }

    bool ToBool(const std::string& v) { return v == "1" || v == "true" || v == "True"; }

    float ToFloat(const std::string& v, float fallback) {
        try {
            return std::stof(v);
        } catch (...) {
            return fallback;
        }
    }
}

namespace Settings {
    std::filesystem::path IniPath() { return "Data/SKSE/Plugins/AutoCombat.ini"; }

    void Load() {
        std::ifstream in(IniPath());
        if (!in) {
            logger::info("No AutoCombat.ini found, using defaults");
            return;
        }

        std::lock_guard lock(mutex);
        factions.clear();

        std::string line;
        while (std::getline(in, line)) {
            line = Trim(line);
            if (line.empty() || line[0] == ';' || line[0] == '#' || line[0] == '[') continue;
            auto eq = line.find('=');
            if (eq == std::string::npos) continue;
            auto key = Trim(line.substr(0, eq));
            auto val = Trim(line.substr(eq + 1));

            if (key == "Enabled") enabled = ToBool(val);
            else if (key == "Radius") radius = std::clamp(ToFloat(val, radius), 100.0f, 20000.0f);
            else if (key == "ScanInterval") scanInterval = std::clamp(ToFloat(val, scanInterval), 0.25f, 10.0f);
            else if (key == "MaxEngageSeconds") maxEngageSeconds = std::clamp(ToFloat(val, maxEngageSeconds), 5.0f, 600.0f);
            else if (key == "AttackDistance") attackDistance = std::clamp(ToFloat(val, attackDistance), 50.0f, 400.0f);
            else if (key == "RangedDistance") rangedDistance = std::clamp(ToFloat(val, rangedDistance), 300.0f, 6000.0f);
            else if (key == "TurnSpeed") turnSpeed = std::clamp(ToFloat(val, turnSpeed), 0.02f, 0.4f);
            else if (key == "ForceFirstPerson") forceFirstPerson = ToBool(val);
            else if (key == "AutoSwitchWeapon") autoSwitchWeapon = ToBool(val);
            else if (key == "LowMagickaPercent") lowMagickaPercent = std::clamp(ToFloat(val, lowMagickaPercent), 0.0f, 90.0f);
            else if (key == "BowSwitchDistance") bowSwitchDistance = std::clamp(ToFloat(val, bowSwitchDistance), 200.0f, 6000.0f);
            else if (key == "MeleeSwitchDistance") meleeSwitchDistance = std::clamp(ToFloat(val, meleeSwitchDistance), 100.0f, 3000.0f);
            else if (key == "RequireLineOfSight") requireLineOfSight = ToBool(val);
            else if (key == "NoLosGiveUpSeconds") noLosGiveUpSeconds = std::clamp(ToFloat(val, noLosGiveUpSeconds), 1.0f, 60.0f);
            else if (key == "HuntAggressive") huntAggressive = ToBool(val);
            else if (key == "HuntBandits") huntBandits = ToBool(val);
            else if (key == "HuntEnemyFactions") huntEnemyFactions = ToBool(val);
            else if (key == "PowerAttackChance") powerAttackChance = std::clamp(ToFloat(val, powerAttackChance), 0.0f, 100.0f);
            else if (key == "UseLeftHand") useLeftHand = ToBool(val);
            else if (key == "LeftHandChance") leftHandChance = std::clamp(ToFloat(val, leftHandChance), 0.0f, 100.0f);
            else if (key == "ShoutChance") shoutChance = std::clamp(ToFloat(val, shoutChance), 0.0f, 100.0f);
            else if (key == "ShoutCooldown") shoutCooldown = std::clamp(ToFloat(val, shoutCooldown), 0.0f, 120.0f);
            else if (key == "ShoutDamagingOnly") shoutDamagingOnly = ToBool(val);
            else if (key == "AvoidWalls") avoidWalls = ToBool(val);
            else if (key == "DetachCamera") detachCamera = ToBool(val);
            else if (key == "InvertTurn") invertTurn = ToBool(val);
            else if (key == "TakeControl") takeControl = ToBool(val);
            else if (key == "DrawWeapon") drawWeapon = ToBool(val);
            else if (key == "AlertTarget") alertTarget = ToBool(val);
            else if (key == "IncludeNPCs") includeNPCs = ToBool(val);
            else if (key == "IncludeCreatures") includeCreatures = ToBool(val);
            else if (key == "IgnoreGuards") ignoreGuards = ToBool(val);
            else if (key == "Notifications") notifications = ToBool(val);
            else if (key == "UseFactionFilter") useFactionFilter = ToBool(val);
            else if (key == "DetachHotkey") {
                try {
                    detachHotkey = static_cast<std::uint32_t>(std::stoul(val));
                } catch (...) {
                }
            } else if (key == "Hotkey") {
                try {
                    hotkey = static_cast<std::uint32_t>(std::stoul(val));
                } catch (...) {
                }
            } else if (key == "Faction") {
                // Faction=Skyrim.esm|0001BCC0
                auto bar = val.find('|');
                if (bar == std::string::npos) continue;
                FactionEntry e;
                e.plugin = Trim(val.substr(0, bar));
                try {
                    e.formID = static_cast<std::uint32_t>(std::stoul(Trim(val.substr(bar + 1)), nullptr, 16));
                } catch (...) {
                    continue;
                }
                factions.push_back(std::move(e));
            }
        }
        logger::info("Settings loaded ({} faction filter entries)", factions.size());
    }

    void Save() {
        std::error_code ec;
        std::filesystem::create_directories(IniPath().parent_path(), ec);
        std::ofstream out(IniPath(), std::ios::trunc);
        if (!out) {
            logger::warn("Could not write {}", IniPath().string());
            return;
        }

        std::lock_guard lock(mutex);
        out << "; AutoCombat settings. Everything here can also be changed in the SKSE Menu Framework.\n";
        out << "Enabled=" << (enabled ? 1 : 0) << "\n";
        out << "Radius=" << radius << "\n";
        out << "ScanInterval=" << scanInterval << "\n";
        out << "MaxEngageSeconds=" << maxEngageSeconds << "\n";
 out << "AttackDistance=" << attackDistance << "\n";
        out << "RangedDistance=" << rangedDistance << "\n";
        out << "TurnSpeed=" << turnSpeed << "\n";
        out << "ForceFirstPerson=" << (forceFirstPerson ? 1 : 0) << "\n";
        out << "AutoSwitchWeapon=" << (autoSwitchWeapon ? 1 : 0) << "\n";
        out << "LowMagickaPercent=" << lowMagickaPercent << "\n";
        out << "BowSwitchDistance=" << bowSwitchDistance << "\n";
        out << "MeleeSwitchDistance=" << meleeSwitchDistance << "\n";
        out << "RequireLineOfSight=" << (requireLineOfSight ? 1 : 0) << "\n";
        out << "NoLosGiveUpSeconds=" << noLosGiveUpSeconds << "\n";
        out << "HuntAggressive=" << (huntAggressive ? 1 : 0) << "\n";
        out << "HuntBandits=" << (huntBandits ? 1 : 0) << "\n";
        out << "HuntEnemyFactions=" << (huntEnemyFactions ? 1 : 0) << "\n";
        out << "PowerAttackChance=" << powerAttackChance << "\n";
        out << "UseLeftHand=" << (useLeftHand ? 1 : 0) << "\n";
        out << "LeftHandChance=" << leftHandChance << "\n";
        out << "ShoutChance=" << shoutChance << "\n";
        out << "ShoutCooldown=" << shoutCooldown << "\n";
        out << "ShoutDamagingOnly=" << (shoutDamagingOnly ? 1 : 0) << "\n";
        out << "AvoidWalls=" << (avoidWalls ? 1 : 0) << "\n";
        out << "DetachCamera=" << (detachCamera ? 1 : 0) << "\n";
        out << "InvertTurn=" << (invertTurn ? 1 : 0) << "\n";
        out << "TakeControl=" << (takeControl ? 1 : 0) << "\n";
        out << "DrawWeapon=" << (drawWeapon ? 1 : 0) << "\n";
        out << "AlertTarget=" << (alertTarget ? 1 : 0) << "\n";
        out << "IncludeNPCs=" << (includeNPCs ? 1 : 0) << "\n";
        out << "IncludeCreatures=" << (includeCreatures ? 1 : 0) << "\n";
        out << "IgnoreGuards=" << (ignoreGuards ? 1 : 0) << "\n";
        out << "Notifications=" << (notifications ? 1 : 0) << "\n";
        out << "DetachHotkey=" << detachHotkey << "\n";
        out << "Hotkey=" << hotkey << "\n";
        out << "UseFactionFilter=" << (useFactionFilter ? 1 : 0) << "\n";
        out << "; One line per faction: Faction=<plugin>|<local form ID in hex>\n";
        for (auto& f : factions) {
            char buf[16];
            std::snprintf(buf, sizeof(buf), "%08X", f.formID);
            out << "Faction=" << f.plugin << "|" << buf << "\n";
        }
        dirty = false;
    }
}
