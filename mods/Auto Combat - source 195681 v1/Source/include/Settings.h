#pragma once

// All user-facing options. Persisted to Data/SKSE/Plugins/AutoCombat.ini.
// Threading: the menu (render thread) edits values, the game's main thread reads them.
// Plain floats/bools are fine for that; the faction list is guarded by Settings::mutex.
namespace Settings {
    struct FactionEntry {
        std::string plugin;           // e.g. "Skyrim.esm"
        std::uint32_t formID = 0;     // local form ID (no load-order prefix)
        std::string resolvedName;     // filled in by the main thread: what the entry resolved to
        bool resolved = false;
    };

    inline std::mutex mutex;  // guards `factions`

    inline std::atomic<bool> enabled{false};  // off by default: the mod takes over the player's controls
    inline std::atomic<bool> dirty{false};    // set by the menu, flushed to disk by the main thread

    inline float radius = 3000.0f;            // game units (~70 units per metre)
    inline float scanInterval = 1.0f;         // seconds between scans
    inline float maxEngageSeconds = 60.0f;    // give up on one target after this long
    inline float attackDistance = 150.0f;     // melee: stop and swing inside this distance (game units)
    inline float rangedDistance = 1500.0f;    // bows/spells: stop and shoot inside this distance
    inline float turnSpeed = 0.08f;           // 0.02 (slow, smooth) .. 0.4 (fast, may overshoot)
    inline bool forceFirstPerson = true;      // switch to first person while hunting (turning is far more reliable)
    inline bool autoSwitchWeapon = true;      // spell caster out of magicka -> melee; melee target far away -> bow
    inline float lowMagickaPercent = 15.0f;   // switch away from a spell below this % of max magicka (or below its cost)
    inline float bowSwitchDistance = 900.0f;  // target farther than this: draw a bow if one (with arrows) is in the inventory
    inline float meleeSwitchDistance = 350.0f; // bow equipped and target closer than this: switch back to melee
    inline bool requireLineOfSight = true;    // never attack (or cast) without a clear line to the target (walls!)
    inline float noLosGiveUpSeconds = 5.0f;   // no line of sight for this long: skip the target for a while
    inline bool huntAggressive = true;        // also target aggressive actors that are not (yet) reported as hostile
    inline bool huntBandits = true;           // always target bandits (BanditFaction / "bandit" factions), any aggression
    inline bool huntEnemyFactions = true;     // always target actors whose faction is an enemy of the player's factions
    inline float powerAttackChance = 33.0f;   // % of melee swings that are held into a power attack
    inline bool useLeftHand = true;           // dual wielding / spell in the left hand: sometimes use it
    inline float leftHandChance = 30.0f;      // % of attacks made with the left hand
    inline float shoutChance = 20.0f;         // % chance per opportunity (every ~1.5 s in range) to use the equipped shout
    inline float shoutCooldown = 10.0f;       // minimum seconds between our own shouts
    inline bool shoutDamagingOnly = true;     // only shouts with a harmful effect on health (Fire Breath, Frost Breath, ...)
    inline bool avoidWalls = true;            // no line of sight: steer around obstacles instead of walking into them
    inline bool detachCamera = false;         // free camera (like the tfc console command) while the auto-pilot runs
    inline bool invertTurn = false;           // flip turning direction if the player turns away from targets

    inline bool takeControl = true;           // auto-pilot: the mod walks the player to the target and attacks
    inline bool drawWeapon = true;
    inline bool alertTarget = true;           // also make the target start combat with the player
    inline bool includeNPCs = true;
    inline bool includeCreatures = true;
    inline bool ignoreGuards = true;          // guards are hostile when you have a bounty; skip them
    inline bool notifications = true;

    inline bool useFactionFilter = false;     // false = anything hostile to the player
    inline std::vector<FactionEntry> factions;

    inline std::uint32_t detachHotkey = 0;    // DirectInput scan code: toggles the detached (free) camera. 0 = none.
    inline std::uint32_t hotkey = 207;        // DirectInput scan code, 207 = End. 0 = none.

    std::filesystem::path IniPath();
    void Load();
    void Save();
}
