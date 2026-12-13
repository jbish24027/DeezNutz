#include "Manager.h"
#include <format>
#include <unordered_set>  // Authoria fix 2026-12-02

#include "AutoPilot.h"
#include "Settings.h"

namespace {
    using Clock = std::chrono::steady_clock;

    std::atomic<bool> g_gameReady{false};
    std::atomic<bool> g_controlling{false};  // true while the auto-pilot is driving the player
    std::atomic<bool> g_framePending{false};
    std::atomic<bool> g_timerStarted{false};
    std::atomic<int> g_candidates{0};

    // Main thread only
    RE::ActorHandle g_target;
    Clock::time_point g_targetSince{};
    Clock::time_point g_lastTargetSeen{};
    Clock::time_point g_lastSave{};
    Clock::time_point g_lastFrame{};
    std::unordered_map<RE::FormID, Clock::time_point> g_blacklist;  // formID -> blacklisted until

    bool g_restoreThirdPerson = false;  // main thread only: we switched to first person and should switch back

    bool g_detachedByUs = false;  // main thread only: we switched the camera to free-camera mode and must switch it back

    void EnterFirstPerson() {
        auto cam = RE::PlayerCamera::GetSingleton();
        if (!cam) return;
        if (Settings::detachCamera) {
            // Same as the tfc console command (time keeps running). Already in free camera (the user typed tfc)? Leave it.
            if (!IsFreeCamera()) {
                cam->ToggleFreeCameraMode(false);
                g_detachedByUs = true;
            }
            return;
        }
        if (!Settings::forceFirstPerson) return;
        if (cam->IsInThirdPerson()) {
            cam->ForceFirstPerson();
            g_restoreThirdPerson = true;
        }
    }

    void RestoreCamera() {
        if (g_detachedByUs) {
            g_detachedByUs = false;
            auto cam = RE::PlayerCamera::GetSingleton();
            if (cam && IsFreeCamera()) cam->ToggleFreeCameraMode(false);
        }
        if (!g_restoreThirdPerson) return;
        g_restoreThirdPerson = false;
        auto cam = RE::PlayerCamera::GetSingleton();
        if (cam && cam->IsInFirstPerson()) cam->ForceThirdPerson();
    }

    std::mutex g_statusMutex;
    std::string g_status = "Waiting for game to load";

    void SetStatus(std::string s) {
        std::lock_guard lock(g_statusMutex);
        g_status = std::move(s);
    }

    void Notify(const std::string& msg) {
        if (Settings::notifications) RE::SendHUDMessage::ShowHUDMessage(msg.c_str());  // Authoria build compat
    }

    std::string NameOf(RE::Actor* a) {
        if (!a) return "?";
        const char* n = a->GetName();
        return (n && *n) ? n : "unnamed actor";
    }

    // Calls the native Papyrus function Actor.StartCombat(akTarget) on `who`.
    void StartCombat(RE::Actor* who, RE::Actor* target) {
        if (!who || !target) return;
        auto vm = RE::BSScript::Internal::VirtualMachine::GetSingleton();
        if (!vm) return;
        auto policy = vm->GetObjectHandlePolicy();
        if (!policy) return;
        auto handle = policy->GetHandleForObject(RE::Actor::FORMTYPE, who);
        if (!handle) return;
        auto args = RE::MakeFunctionArguments(static_cast<RE::Actor*>(target));
        RE::BSTSmartPointer<RE::BSScript::IStackCallbackFunctor> callback;
        vm->DispatchMethodCall(handle, "Actor", "StartCombat", args, callback);
    }

    // Resolve the configured faction filter. Also refreshes the status text shown in the menu.
    std::vector<RE::TESFaction*> ResolveFactions() {
        std::vector<RE::TESFaction*> out;
        auto dh = RE::TESDataHandler::GetSingleton();
        if (!dh) return out;
        std::lock_guard lock(Settings::mutex);
        for (auto& e : Settings::factions) {
            auto* f = dh->LookupForm<RE::TESFaction>(e.formID, e.plugin);
            e.resolved = f != nullptr;
            if (f) {
                const char* n = f->GetName();
                e.resolvedName = (n && *n) ? n : "found (no display name)";
                out.push_back(f);
            } else {
                e.resolvedName = "NOT FOUND - check plugin name / form ID";
            }
        }
        return out;
    }

    // ---- Faction based enmity ------------------------------------------------------------------------------
    // Actor::IsHostileToActor() stays false until an actor has noticed us (and "Aggression" can be 0 for idle bosses),
    // so unaware bandits were never picked. Factions carry the real relations (Bandits are enemies of the
    // PlayerFaction whether or not they have seen us), so look those up directly.
    // Written as templates with requires-checks so it still compiles if a CommonLib version names members differently;
    // in that case the lookup simply reports "unknown" and the old behaviour remains.
    template <class T>
    auto* AddrOf(T* p) {
        return p;
    }
    template <class T>
    auto* AddrOf(T& v) {
        return std::addressof(v);
    }

    // 0 neutral, 1 enemy, 2 ally, 3 friend, -1 unknown / no entry
    template <class FactionT, class OtherT>
    int ReactionOf(const FactionT* from, const OtherT* other) {
        int result = -1;
        if constexpr (requires { from->reactions; }) {
            // CommonLib's const BSSimpleList::begin() doesn't compile (const Node* -> iterator_base),
            // so iterate through the non-const list instead.
            auto& reactionList = const_cast<FactionT*>(from)->reactions;
            for (auto&& node : reactionList) {
                auto* r = AddrOf(node);
                if (!r || r->form != other) continue;
                if constexpr (requires { r->fightReaction.underlying(); }) {
                    result = static_cast<int>(r->fightReaction.underlying());
                } else if constexpr (requires { static_cast<int>(r->fightReaction); }) {
                    result = static_cast<int>(r->fightReaction);
                } else if constexpr (requires { static_cast<int>(r->reaction); }) {
                    result = static_cast<int>(r->reaction);
                }
                break;
            }
        }
        return result;
    }

    // Authoria fix 2026-12-02: an NPC's faction list can be rewritten by another thread (a script adding factions
    // to a freshly loaded actor) while we walk it, which handed us a stale pointer and crashed in GetName().
    // Every faction the game loaded is in the data handler, so only accept pointers found there: checking
    // membership never touches the pointed-to memory.
    const std::unordered_set<const RE::TESFaction*>& KnownFactions() {
        static std::unordered_set<const RE::TESFaction*> known;
        if (known.empty()) {
            if (auto* dh = RE::TESDataHandler::GetSingleton()) {
                for (auto* f : dh->GetFormArray<RE::TESFaction>()) {
                    if (f) known.insert(f);
                }
            }
        }
        return known;
    }

    // Authoria fix 2026-12-03: the 12-02 check was not enough. A third crash (Belrand, Winking Skeever) went through
    // a pointer that IS in the data handler's faction array yet whose memory is no longer a faction. So also check
    // the object itself: it must still say "faction" and the game's form table must map its FormID back to it.
    // The raw reads sit behind SEH in case the memory is not even readable.
    bool ReadFormHeader(const void* form, std::uint32_t& id, std::uint8_t& type) noexcept {
        __try {
            const auto* p = static_cast<const std::uint8_t*>(form);
            id = *reinterpret_cast<const std::uint32_t*>(p + 0x14);
            type = p[0x1A];
            return true;
        } __except (1) {
            return false;
        }
    }

    bool IsLiveFaction(RE::TESFaction* f) {
        std::uint32_t id = 0;
        std::uint8_t type = 0;
        const bool readable = ReadFormHeader(f, id, type);
        const bool ok = readable && type == static_cast<std::uint8_t>(RE::FormType::Faction) &&
                        RE::TESForm::LookupByID(id) == static_cast<RE::TESForm*>(f);
        if (!ok) {
            static std::unordered_set<const void*> reported;
            if (reported.size() < 64 && reported.insert(f).second) {
                logger::warn("Authoria fix: skipped a dead faction entry {:p} (readable={}, formID={:08X}, formType={:02X})",
                             static_cast<const void*>(f), readable, id, type);
            }
        }
        return ok;
    }

    // Last line of defence: never let a name lookup take the game down.
    const char* SafeFactionName(const RE::TESFaction* f) noexcept {
        __try {
            return f->GetName();
        } __except (1) {
            return nullptr;
        }
    }

    template <class ActorT>
    void CollectBaseFactions(ActorT* actor, std::vector<RE::TESFaction*>& out) {
        auto* npc = actor->GetActorBase();
        if (!npc) return;
        const auto& known = KnownFactions();
        if constexpr (requires { npc->factions; }) {
            // A levelled creature's generated base (seen: Creation Club goblins) can carry a junk faction list.
            if (npc->factions.size() > 512) return;
            for (auto&& fr : npc->factions) {
                if constexpr (requires { AddrOf(fr)->faction; }) {
                    if (auto* f = AddrOf(fr)->faction; f && known.contains(f) && IsLiveFaction(f)) out.push_back(f);
                }
            }
        }
    }

    template <class ActorT>
    bool EnemyByFaction(ActorT* a, ActorT* player) {
        std::vector<RE::TESFaction*> fa, fp;
        CollectBaseFactions(a, fa);
        CollectBaseFactions(player, fp);
        if (auto* pf = RE::TESForm::LookupByID<RE::TESFaction>(0x00000DB1)) fp.push_back(pf);  // PlayerFaction

        bool enemy = false, friendly = false;
        for (auto* x : fa) {
            for (auto* y : fp) {
                if (x == y) {
                    friendly = true;
                    continue;
                }
                for (int r : {ReactionOf(x, y), ReactionOf(y, x)}) {
                    if (r == 1) enemy = true;
                    else if (r == 2 || r == 3) friendly = true;
                }
            }
        }
        return enemy && !friendly;
    }

    // Aggression of an actor. The live actor value reads 0 for actors that are not loaded yet / have not noticed us
    // (a "Bandit Chief" showed 0 from afar and 2 once close), so also look at the base value and the NPC's AI data.
    template <class ActorT>
    float AggressionOf(ActorT* a) {
        auto* avo = a->AsActorValueOwner();
        float v = avo->GetActorValue(RE::ActorValue::kAggression);
        v = std::max(v, avo->GetBaseActorValue(RE::ActorValue::kAggression));
        if (auto* npc = a->GetActorBase()) {
            if constexpr (requires { npc->aiData.aggression; }) {
                auto raw = npc->aiData.aggression;
                if constexpr (requires { raw.underlying(); }) {
                    v = std::max(v, static_cast<float>(raw.underlying()));
                } else if constexpr (requires { static_cast<int>(raw); }) {
                    v = std::max(v, static_cast<float>(static_cast<int>(raw)));
                }
            }
        }
        return v;
    }

    template <class ActorT>
    std::string FactionNames(ActorT* actor) {
        std::vector<RE::TESFaction*> fs;
        CollectBaseFactions(actor, fs);
        std::string out;
        for (auto* f : fs) {
            const char* n = SafeFactionName(f);
            if (!out.empty()) out += "/";
            out += (n && *n) ? n : std::format("{:08X}", f->GetFormID());
        }
        return out.empty() ? "no factions" : out;
    }

    // Bandits: member of the vanilla BanditFaction, or of any faction with "bandit" in its name (mods, DLC).
    bool IsBandit(RE::Actor* a) {
        if (auto* bf = RE::TESForm::LookupByID<RE::TESFaction>(0x0001BCC0)) {  // BanditFaction (Skyrim.esm)
            if (a->IsInFaction(bf)) return true;
        }
        std::vector<RE::TESFaction*> fs;
        CollectBaseFactions<RE::Actor>(a, fs);
        for (auto* f : fs) {
            const char* n = SafeFactionName(f);
            if (!n || !*n) continue;
            std::string lower = n;
            std::transform(lower.begin(), lower.end(), lower.begin(), [](unsigned char c) { return std::tolower(c); });
            if (lower.find("bandit") != std::string::npos) return true;
        }
        return false;
    }

    bool IsCreature(RE::Actor* a) {
        auto race = a->GetRace();
        return !(race && race->HasKeywordString("ActorTypeNPC"));
    }

    // Returns the nearest valid hostile within the configured radius (or null).
    RE::Actor* FindTarget(RE::PlayerCharacter* player, Clock::time_point now, int& count, RE::Actor* prefer) {
        count = 0;
        auto lists = RE::ProcessLists::GetSingleton();
        if (!lists) return nullptr;

        auto factions = ResolveFactions();
        const bool useFilter = Settings::useFactionFilter;
        if (useFilter && factions.empty()) return nullptr;

        const float radius = Settings::radius;
        const auto playerPos = player->GetPosition();
        float bestScore = std::numeric_limits<float>::max();
        RE::Actor* best = nullptr;
        RE::Actor* preferred = nullptr;

        int diagScanned = 0, diagInRadius = 0, diagHostile = 0;
        std::vector<std::string> diagSamples;  // in-radius actors rejected as not hostile

        auto* playerCell = player->GetParentCell();
        if (!playerCell) return nullptr;

        auto consider = [&](const RE::ActorHandle& handle) {
            auto ptr = handle.get();
            RE::Actor* a = ptr.get();
            if (!a || a == player) return;
            // Only actors in the same cell as the player are considered.
            if (a->GetParentCell() != playerCell) return;
            ++diagScanned;  // valid actors only (the lists also hold stale handles)
            // Cheapest test first: most actors in the lists are nowhere near the player.
            const float dist = playerPos.GetDistance(a->GetPosition());
            const bool isPreferred = a == prefer;
            if (dist > (isPreferred ? radius * 1.3f : radius)) return;
            // Note: no Is3DLoaded() check. Actors that have not been noticed yet often sit in the low process levels without a
            // loaded 3D model; they still have a valid position and load in as we approach.
            if (a->IsDead() || a->IsDisabled() || a->IsDeleted()) return;
            if (a->IsPlayerTeammate() || a->IsInKillMove()) return;
            if (Settings::ignoreGuards && a->IsGuard()) return;

            const bool creature = IsCreature(a);
            if (creature && !Settings::includeCreatures) return;
            if (!creature && !Settings::includeNPCs) return;

            if (auto it = g_blacklist.find(a->GetFormID()); it != g_blacklist.end() && it->second > now) return;

            // (The current target got extra range slack above so it is not dropped the moment it steps over the edge.)

            // With a faction filter, membership of a chosen faction is enough: the player is the aggressor, so the
            // actor does not have to be hostile / in combat yet. Without a filter, anything hostile to us counts
            // (checked both ways, since the two directions can disagree for unaware actors).
            ++diagInRadius;
            bool hostile = a->IsHostileToActor(player) || player->IsHostileToActor(a);
            // Enemy factions, even if it has not noticed us yet
            if (!hostile && Settings::huntEnemyFactions) hostile = EnemyByFaction<RE::Actor>(a, player);
            // Bandits are always fair game, whatever their aggression is
            if (!hostile && Settings::huntBandits) hostile = IsBandit(a);
            if (!hostile && Settings::huntAggressive) {
                hostile = AggressionOf<RE::Actor>(a) >= 1.0f;
            }
            if (!useFilter && !hostile) {
                if (diagSamples.size() < 6) {
                    diagSamples.push_back(NameOf(a) + " (aggression " +
                                          std::to_string(static_cast<int>(AggressionOf<RE::Actor>(a))) + ", " +
                                          FactionNames<RE::Actor>(a) + ")");
                }
                return;
            }
            ++diagHostile;

            if (useFilter) {
                bool inFilter = false;
                for (auto* f : factions) {
                    if (a->IsInFaction(f)) {
                        inFilter = true;
                        break;
                    }
                }
                if (!inFilter) return;
            }

            if (isPreferred) preferred = a;
            ++count;
            // Prefer enemies we can actually see: one behind a wall is ranked as if it were 2500 units farther.
            float score = dist;
            if (Settings::requireLineOfSight) {
                if (!HasLOS(player, a)) score += 2500.0f;
            }
            if (dist <= radius && score < bestScore) {
                bestScore = score;
                best = a;
            }
        };

        // Actors that are not in combat are usually in the middle-low / low process levels, so scan every level.
        // (Before, only high / middle-high were scanned, which is why the hunt only started once combat began.)
        for (auto* arr : {&lists->highActorHandles, &lists->middleHighActorHandles, &lists->middleLowActorHandles,
                          &lists->lowActorHandles}) {
            for (auto& h : *arr) consider(h);
        }

        // Diagnostics in AutoCombat.log (at most every 5 s while idle) to see why nothing gets targeted.
        static Clock::time_point lastDiag{};
        if (!best && !g_controlling && now - lastDiag > 5s) {
            lastDiag = now;
            std::string who;
            for (auto& n : diagSamples) who += (who.empty() ? "" : ", ") + n;
            logger::info("Scan: {} actors in the player's cell, {} within {:.0f} units, {} hostile/valid. Not hostile: {}",
                         diagScanned, diagInRadius, radius, diagHostile, who.empty() ? "-" : who);
        }
        // Stick with the current target, unless it is blocked (no line of sight / out of reach) or another enemy is
        // much closer (e.g. a bandit is hitting us while we stare at an archer in the distance).
        if (preferred && best && best != preferred) {
            const float dp = playerPos.GetDistance(preferred->GetPosition());
            const float db = playerPos.GetDistance(best->GetPosition());
            if (Pilot::TargetBlocked() || (db < 500.0f && db < dp * 0.6f)) return best;
        }
        return preferred ? preferred : best;
    }

    void FlushSettings(Clock::time_point now) {
        if (Settings::dirty && now - g_lastSave > 1s) {
            Settings::Save();
            g_lastSave = now;
        }
    }
}

namespace Manager {
    void ReleaseControl(const char* reason) {
        if (g_controlling.exchange(false)) {
            Pilot::Stop();
            Pilot::RestoreLoadout();
            RestoreCamera();
            logger::info("Auto-pilot stopped: {}", reason);
            Notify("Auto Combat: control returned to you");
        }
        g_target.reset();
    }

    void Toggle() {
        const bool now = !Settings::enabled;
        Settings::enabled = now;
        Settings::dirty = true;
        if (!now) ReleaseControl("disabled");
        Notify(now ? "Auto Combat: ON" : "Auto Combat: OFF");
    }

    void ToggleDetach() {
        const bool now = !Settings::detachCamera;
        Settings::detachCamera = now;
        Settings::dirty = true;

        auto cam = RE::PlayerCamera::GetSingleton();
        if (now) {
            if (g_controlling) {
                EnterFirstPerson();  // detaches the camera (detachCamera is now on)
                Notify("Auto Combat: camera detached");
            } else {
                Notify("Auto Combat: camera will detach when hunting starts");
            }
        } else {
            // Leave free camera mode, whoever started it (us, or the tfc console command).
            if (cam && IsFreeCamera()) cam->ToggleFreeCameraMode(false);
            g_detachedByUs = false;
            if (g_controlling) EnterFirstPerson();  // back to the normal "first person while hunting" behaviour
            Notify("Auto Combat: camera attached");
        }
    }

    void OnGameLoaded() {
        // Older versions used AI-driven mode; clear a flag that may be stuck in the save.
        if (auto player = RE::PlayerCharacter::GetSingleton()) player->SetAIDriven(false);
        g_controlling = false;
        g_restoreThirdPerson = false;
        g_detachedByUs = false;
        Pilot::Reset();
        g_target.reset();
        g_blacklist.clear();
        g_gameReady = true;
        SetStatus("Idle");
    }

    void OnGameUnloading() {
        g_gameReady = false;
        g_controlling = false;
        g_target.reset();
        SetStatus("Waiting for game to load");
    }

    void Tick() {
        const auto now = Clock::now();
        FlushSettings(now);

        auto player = RE::PlayerCharacter::GetSingleton();
        if (!player || !g_gameReady) return;

        // Disabled, or the player died: make sure we are not holding the controls.
        if (!Settings::enabled || player->IsDead()) {
            ReleaseControl(Settings::enabled ? "player died" : "disabled");
            SetStatus(Settings::enabled ? "Player is dead" : "Disabled");
            return;
        }

        if (!player->Is3DLoaded() || !player->GetParentCell()) return;

        // Don't act while any menu pauses the game or while talking to someone.
        if (auto ui = RE::UI::GetSingleton()) {
            if (ui->GameIsPaused() || ui->IsMenuOpen(RE::DialogueMenu::MENU_NAME) ||
                ui->IsMenuOpen(RE::LoadingMenu::MENU_NAME)) {
                if (g_controlling) Pilot::Stop();
                return;
            }
        }

        // Leave the player alone in states where AI control would misbehave.
        auto st = player->AsActorState();
        if (!st || st->IsBleedingOut() || st->GetSitSleepState() != RE::SIT_SLEEP_STATE::kNormal ||
            player->IsInRagdollState() || player->IsOnMount()) {
            if (g_controlling) ReleaseControl("player state changed");
            SetStatus("Paused (player is mounted / sitting / downed)");
            return;
        }

        // Drop expired blacklist entries.
        std::erase_if(g_blacklist, [&](const auto& kv) { return kv.second <= now; });

        // Give up on a target we have been chasing for too long (unreachable, stuck, etc).
        if (auto cur = g_target.get(); cur && Settings::maxEngageSeconds > 0.0f) {
            const std::chrono::duration<float> spent = now - g_targetSince;
            if (spent.count() > Settings::maxEngageSeconds) {
                logger::info("Giving up on {} after {:.0f}s", NameOf(cur.get()), spent.count());
                g_blacklist[cur->GetFormID()] = now + 30s;
                g_target.reset();
            }
        }

        int count = 0;
        RE::Actor* target = FindTarget(player, now, count, g_target.get().get());
        g_candidates = count;

        if (!target) {
            if (g_controlling) {
                ReleaseControl("area clear");
                SetStatus("Area clear");
            } else {
                SetStatus("Scanning - no hostile targets in range");
            }
            return;
        }

        g_lastTargetSeen = now;
        const bool newTarget = g_target.get().get() != target;
        if (newTarget) {
            g_target = target->GetHandle();
            g_targetSince = now;
            Pilot::ResetLineOfSight();
            logger::info("Engaging {} ({:08X}) at {:.0f} units", NameOf(target), target->GetFormID(),
                         player->GetPosition().GetDistance(target->GetPosition()));
            Notify("Auto Combat: engaging " + NameOf(target));
            if (Settings::drawWeapon && !st->IsWeaponDrawn()) player->DrawWeaponMagicHands(true);
        }

        if (Settings::takeControl && !g_controlling) {
            g_controlling = true;
            g_lastFrame = now;
            EnterFirstPerson();
        } else if (!Settings::takeControl && g_controlling) {
            ReleaseControl("auto-pilot turned off");
        }

        // Make the target aware of us so it fights back instead of fleeing or ignoring us.
        if (newTarget && Settings::alertTarget) StartCombat(target, player);

        SetStatus((g_controlling ? "Hunting: " : "Target found: ") + NameOf(target) + " (" + std::to_string(count) +
                  " hostile in range)");
    }

    // Runs about every 16 ms while the auto-pilot is active: steering, walking, attacking.
    void FrameTick() {
        g_framePending = false;
        if (!g_gameReady || !g_controlling) return;

        auto player = RE::PlayerCharacter::GetSingleton();
        if (!player) return;

        const auto now = Clock::now();
        float dt = std::chrono::duration<float>(now - g_lastFrame).count();
        g_lastFrame = now;
        dt = std::clamp(dt, 0.001f, 0.1f);

        if (auto ui = RE::UI::GetSingleton()) {
            if (ui->GameIsPaused() || ui->IsMenuOpen(RE::DialogueMenu::MENU_NAME)) {
                Pilot::Stop();
                return;
            }
        }

        auto targetPtr = g_target.get();
        RE::Actor* target = targetPtr.get();
        if (!target || target->IsDead() || target->IsDisabled() || player->IsDead()) {
            Pilot::Stop();
            return;
        }
        if (Pilot::Drive(player, target, dt)) {
            logger::info("Skipping {}: {}", NameOf(target), Pilot::GiveUpReason());
            // An enemy that is already fighting us or standing next to us is rarely really "unreachable": retry soon.
            // Except when it is out of reach vertically (on a ledge): leave it alone for a while.
            const bool close = player->GetPosition().GetDistance(target->GetPosition()) < 400.0f;
            const bool up = Pilot::GiveUpWasUnreachable();
            g_blacklist[target->GetFormID()] = now + (up ? 20s : ((close || target->IsInCombat()) ? 3s : 30s));
            g_target.reset();
            Pilot::Stop();
        }
    }

    void StartTimer() {
        if (g_timerStarted.exchange(true)) return;
        std::thread([] {
            auto last = Clock::now();
            float scanAcc = 0.0f;
            while (true) {
                std::this_thread::sleep_for(16ms);
                if (!g_gameReady) continue;

                const auto now = Clock::now();
                scanAcc += std::chrono::duration<float>(now - last).count();
                last = now;

                if (g_controlling && !g_framePending.exchange(true)) {
                    SKSE::GetTaskInterface()->AddTask([] { FrameTick(); });
                }

                float interval = std::clamp(Settings::scanInterval, 0.25f, 10.0f);
                if (g_controlling) interval = std::min(interval, 0.5f);  // re-target quickly while fighting
                if (scanAcc >= interval) {
                    scanAcc = 0.0f;
                    if (Settings::enabled || g_controlling || Settings::dirty) {
                        SKSE::GetTaskInterface()->AddTask([] { Tick(); });
                    }
                }
            }
        }).detach();
    }

    std::string GetStatus() {
        std::lock_guard lock(g_statusMutex);
        return g_status;
    }

    int GetCandidateCount() { return g_candidates; }
    bool IsControllingPlayer() { return g_controlling; }
}
