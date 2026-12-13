#pragma once
#include <random>

#include "Settings.h"

// Auto-pilot: turns the player toward a target, walks to it and attacks by injecting the same input events a
// keyboard/mouse would produce (so the game's own movement, animation and combat code does the actual work).
// Header-only; included only by Manager.cpp.
//   Pilot::Drive(player, target, dt)  - call every ~16 ms while piloting
//   Pilot::Stop()                     - release every key/button we are holding

namespace {
    constexpr std::uint32_t kInvalidKey = 0xFF;
    constexpr float kPi = 3.14159265358979f;

    struct Key {
        RE::INPUT_DEVICE device = RE::INPUT_DEVICE::kKeyboard;
        std::int32_t id = 0;
    };

    struct Held {
        bool on = false;
        float secs = 0.0f;
    };

    enum class Kind { Melee, Bow, Spell };

    Key g_forwardKey, g_attackKey, g_leftKey, g_shoutKey, g_jumpKey;
    bool g_keysResolved = false;

    Held g_forward, g_attack, g_left, g_shout, g_jump;
    float g_attackTimer = 0.0f;
    bool g_attackHolding = false;
    bool g_holdLeft = false;     // the swing being held is a left-hand one
    bool g_powerSwing = false;   // the swing being held is a power attack
    bool g_moveInputSet = false; // we are driving PlayerControls' move vector (detached camera)
    bool g_shouting = false;     // the shout key is being held
    float g_shoutHold = 0.0f;
    float g_shoutCooldownLeft = 0.0f;
    float g_shoutRoll = 0.0f;


    RE::NiPoint3 g_stuckPos{};
    float g_stuckTimer = 0.0f;
    float g_jumpTimer = 0.0f;

    Key Lookup(std::string_view userEvent, std::initializer_list<RE::INPUT_DEVICE> devices, Key fallback) {
        if (auto cm = RE::ControlMap::GetSingleton()) {
            for (auto dev : devices) {
                const auto k = cm->GetMappedKey(userEvent, dev);
                if (k < kInvalidKey) return Key{dev, static_cast<std::int32_t>(k)};
            }
        }
        return fallback;
    }

    void ResolveKeys() {
        if (g_keysResolved) return;
        // Respect the user's own key bindings, fall back to the Skyrim defaults (W, left mouse, Space).
        g_forwardKey = Lookup("Forward", {RE::INPUT_DEVICE::kKeyboard}, Key{RE::INPUT_DEVICE::kKeyboard, 17});
        g_attackKey = Lookup("Right Attack/Block", {RE::INPUT_DEVICE::kMouse, RE::INPUT_DEVICE::kKeyboard},
                             Key{RE::INPUT_DEVICE::kMouse, 0});
        g_leftKey = Lookup("Left Attack/Block", {RE::INPUT_DEVICE::kMouse, RE::INPUT_DEVICE::kKeyboard},
                           Key{RE::INPUT_DEVICE::kMouse, 1});
        g_shoutKey = Lookup("Shout", {RE::INPUT_DEVICE::kKeyboard, RE::INPUT_DEVICE::kMouse},
                            Key{RE::INPUT_DEVICE::kKeyboard, 44});
        g_jumpKey = Lookup("Jump", {RE::INPUT_DEVICE::kKeyboard}, Key{RE::INPUT_DEVICE::kKeyboard, 57});
        g_keysResolved = true;
        logger::info("Pilot keys: forward={} attack={} (device {}) jump={}", g_forwardKey.id, g_attackKey.id,
                     static_cast<int>(g_attackKey.device), g_jumpKey.id);
    }

    void Send(const Key& k, float value, float secs) {
        auto q = RE::BSInputEventQueue::GetSingleton();
        if (!q || q->buttonEventCount >= RE::BSInputEventQueue::MAX_BUTTON_EVENTS) return;
        q->AddButtonEvent(k.device, k.id, value, secs);
    }

    // Holds `key` while `want` is true by sending a press event, then a repeat event every frame (like a real
    // keyboard does), then a release event.
    void SetHeld(Held& h, const Key& key, bool want, float dt) {
        if (want) {
            if (!h.on) {
                h.on = true;
                h.secs = 0.0f;
            } else {
                h.secs += dt;
            }
            Send(key, 1.0f, h.secs);
        } else if (h.on) {
            Send(key, 0.0f, h.secs);
            h.on = false;
            h.secs = 0.0f;
        }
    }

    float Wrap(float a) {
        while (a > kPi) a -= 2.0f * kPi;
        while (a < -kPi) a += 2.0f * kPi;
        return a;
    }

    // ---- Mouse turning -------------------------------------------------------------------------------------
    // The mouse turns different things in different camera modes:
    //   first person: the player's body (GetAngleZ changes)
    //   third person: the CAMERA orbits the player; the body only follows later, and only while moving.
    // Steering must therefore read the heading of whatever the mouse actually rotates. Reading the body heading in
    // third person never converges while standing still, so the loop kept pushing the mouse and the camera spun.
    // Radians of heading per mouse pixel (signed) is measured once per mode by Calibrate().
    float g_k[2] = {0.015f, 0.015f};      // [0] = first person, [1] = third person
    bool g_kValid[2] = {false, false};
    int g_calMode = -1;
    int g_calFrame = 0;
    int g_calPushed = 0;
    int g_calFails[2] = {0, 0};
    int g_fpWaitFrames = 0;
    float g_calStartYaw = 0.0f;
    constexpr int kCalibPushFrames = 8;
    constexpr int kCalibSettleFrames = 10;
    constexpr std::int32_t kCalibPixels = 25;

    // Steering watchdog: if we keep pushing the mouse and the error does not shrink, stop instead of spinning.
    int g_steerFrames = 0;
    float g_steerStartErr = 0.0f;
    float g_steerPause = 0.0f;
    int g_stallCount = 0;
    constexpr int kSteerWindow = 40;  // frames (~0.65 s)

    bool PushMouse(std::int32_t px) {
        auto q = RE::BSInputEventQueue::GetSingleton();
        if (!q || q->mouseEventCount >= RE::BSInputEventQueue::MAX_MOUSE_EVENTS) return false;
        q->AddMouseMoveEvent(px, 0);
        return true;
    }

    // Horizontal heading of the camera, same convention as Actor::GetAngleZ (clockwise from north).
    bool CameraHeading(float& out) {
        auto cam = RE::PlayerCamera::GetSingleton();
        if (!cam || !cam->cameraRoot) return false;
        const RE::NiPoint3 fwd = cam->cameraRoot->world.rotate * RE::NiPoint3(0.0f, 1.0f, 0.0f);
        if (fwd.x * fwd.x + fwd.y * fwd.y < 1e-4f) return false;
        out = std::atan2(fwd.x, fwd.y);
        return true;
    }

    // The heading that mouse movement changes in the current camera mode.
    float SteerHeading(RE::PlayerCharacter* player, bool thirdPerson) {
        float h = 0.0f;
        if (thirdPerson && CameraHeading(h)) return h;
        return player->GetAngleZ();
    }

    // Returns true while calibration is still running (caller should not steer or walk meanwhile).
    bool Calibrate(RE::PlayerCharacter* player, bool thirdPerson) {
        const int m = thirdPerson ? 1 : 0;
        if (g_kValid[m]) return false;
        if (g_calMode != m) {  // camera mode changed mid-calibration: start over
            g_calMode = m;
            g_calFrame = 0;
        }
        // The camera is still switching to first person: wait a moment before calibrating in third person.
        if (thirdPerson && Settings::forceFirstPerson && g_fpWaitFrames < 120) {
            ++g_fpWaitFrames;
            return true;
        }

        if (g_calFrame == 0) {
            g_calStartYaw = SteerHeading(player, thirdPerson);
            g_calPushed = 0;
        }
        if (g_calFrame < kCalibPushFrames && PushMouse(kCalibPixels)) ++g_calPushed;
        ++g_calFrame;

        if (g_calFrame >= kCalibPushFrames + kCalibSettleFrames) {
            const float moved = Wrap(SteerHeading(player, thirdPerson) - g_calStartYaw);
            const float pixels = static_cast<float>(kCalibPixels * g_calPushed);
            g_calFrame = 0;
            if (pixels > 0.0f && std::fabs(moved) > 0.02f) {
                g_k[m] = moved / pixels;
                g_kValid[m] = true;
                g_calFails[m] = 0;
                logger::info("Mouse turn calibrated ({}): {:.5f} rad per pixel", thirdPerson ? "third person" : "first person",
                             g_k[m]);
            } else if (++g_calFails[m] >= 3) {
                g_k[m] = 0.015f * (Settings::invertTurn ? -1.0f : 1.0f);
                g_kValid[m] = true;
                g_calFails[m] = 0;
                logger::warn("Mouse turn calibration failed ({}), using default {:.4f}",
                             thirdPerson ? "third person" : "first person", g_k[m]);
            }
        }
        return !g_kValid[m];
    }

    // Closed-loop heading control with a deliberately low gain (input has a frame or two of latency) and a dead band.
    // Returns true if mouse input was sent.
    bool Turn(float err, bool thirdPerson, float deadband = 0.05f) {
        if (std::fabs(err) < deadband) return false;
        const int m = thirdPerson ? 1 : 0;
        const float k = g_kValid[m] ? g_k[m] : 0.015f * (Settings::invertTurn ? -1.0f : 1.0f);
        // Turn speed setting (default 0.08) scales the loop gain. Heading is now read from the camera in third
        // person, so it responds as quickly as in first person; use a slightly lower gain there for smoothness.
        const float gain = std::clamp(Settings::turnSpeed, 0.02f, 0.4f) * (thirdPerson ? 3.0f : 3.75f);
        const float maxPx = 0.12f / std::fabs(k);  // never turn more than ~7 degrees per frame
        float px = std::clamp(gain * err / k, -maxPx, maxPx);
        if (std::fabs(px) < 1.0f) px = px < 0.0f ? -1.0f : 1.0f;
        return PushMouse(static_cast<std::int32_t>(std::lround(px)));
    }

    // ---- Vertical aim (bows and spells) --------------------------------------------------------------------
    // Pitch is read from the camera in both camera modes (it is what the crosshair / projectile follows).
    // Positive = looking up. Mouse Y changes it by an amount that is calibrated once per camera mode.
    float g_kp[2] = {-0.01f, -0.01f};  // radians of pitch-up per mouse pixel (default: mouse down looks down)
    bool g_kpValid[2] = {false, false};
    int g_pcFrame = 0;
    int g_pcPushed = 0;
    int g_pcFails[2] = {0, 0};
    float g_pcStart = 0.0f;
    constexpr int kPitchPushFrames = 8;
    constexpr std::int32_t kPitchPixels = 10;

    bool PushMouseY(std::int32_t px) {
        auto q = RE::BSInputEventQueue::GetSingleton();
        if (!q || q->mouseEventCount >= RE::BSInputEventQueue::MAX_MOUSE_EVENTS) return false;
        q->AddMouseMoveEvent(0, px);
        return true;
    }

    bool CameraPitchUp(float& out) {
        auto cam = RE::PlayerCamera::GetSingleton();
        if (!cam || !cam->cameraRoot) return false;
        const RE::NiPoint3 fwd = cam->cameraRoot->world.rotate * RE::NiPoint3(0.0f, 1.0f, 0.0f);
        out = std::asin(std::clamp(fwd.z, -1.0f, 1.0f));
        return true;
    }

    bool CameraOrigin(RE::PlayerCharacter* player, RE::NiPoint3& out) {
        auto cam = RE::PlayerCamera::GetSingleton();
        if (cam && cam->cameraRoot) {
            out = cam->cameraRoot->world.translate;
            return true;
        }
        out = player->GetPosition();
        out.z += 120.0f;
        return true;
    }

    // Pitch (radians, up positive) that points the camera at the target's chest. Arrows drop with distance, so
    // bows aim slightly above the target.
    bool DesiredPitchUp(RE::PlayerCharacter* player, RE::Actor* target, bool bow, float& out, bool fromCamera = true) {
        RE::NiPoint3 o;
        if (fromCamera) {
            CameraOrigin(player, o);
        } else {
            o = player->GetPosition();
            o.z += 120.0f;
        }
        const auto tp = target->GetPosition();
        const float dx = tp.x - o.x, dy = tp.y - o.y;
        const float horiz = std::sqrt(dx * dx + dy * dy);
        if (horiz < 50.0f) return false;
        const float tz = tp.z + std::max(40.0f, target->GetHeight() * 0.65f);
        out = std::atan2(tz - o.z, horiz) + (bow ? horiz * 0.00003f : 0.0f);
        return true;
    }

    // Returns true while the pitch calibration is running.
    bool CalibratePitch(bool thirdPerson) {
        const int m = thirdPerson ? 1 : 0;
        if (g_kpValid[m]) return false;
        float cur = 0.0f;
        if (!CameraPitchUp(cur)) {
            g_kpValid[m] = true;
            return false;
        }
        if (g_pcFrame == 0) {
            g_pcStart = cur;
            g_pcPushed = 0;
        }
        // Push towards the horizon if we are already looking far up or down, so we do not hit the limit.
        const std::int32_t dir = (cur > 0.5f) ? 1 : -1;  // unknown sign: pick; the measured result decides
        if (g_pcFrame < kPitchPushFrames && PushMouseY(kPitchPixels * dir)) ++g_pcPushed;
        ++g_pcFrame;
        if (g_pcFrame >= kPitchPushFrames + 10) {
            const float moved = cur - g_pcStart;
            const float pixels = static_cast<float>(kPitchPixels * dir * g_pcPushed);
            g_pcFrame = 0;
            if (g_pcPushed > 0 && std::fabs(moved) > 0.01f) {
                g_kp[m] = moved / pixels;
                g_kpValid[m] = true;
                g_pcFails[m] = 0;
                logger::info("Pitch calibrated ({}): {:.5f} rad per pixel", thirdPerson ? "third person" : "first person", g_kp[m]);
            } else if (++g_pcFails[m] >= 3) {
                g_kpValid[m] = true;
                g_pcFails[m] = 0;
                logger::warn("Pitch calibration failed ({}), using default {:.4f}", thirdPerson ? "third person" : "first person", g_kp[m]);
            }
        }
        return !g_kpValid[m];
    }

    void TurnPitch(float err, bool thirdPerson) {
        if (std::fabs(err) < 0.02f) return;
        const int m = thirdPerson ? 1 : 0;
        const float k = g_kp[m];
        const float gain = std::clamp(Settings::turnSpeed, 0.02f, 0.4f) * 3.0f;
        const float maxPx = 0.08f / std::fabs(k);
        float px = std::clamp(gain * err / k, -maxPx, maxPx);
        if (std::fabs(px) < 1.0f) px = px < 0.0f ? -1.0f : 1.0f;
        PushMouseY(static_cast<std::int32_t>(std::lround(px)));
    }

    // ---- Free camera (tfc) ---------------------------------------------------------------------------------------
    bool IsFreeCamera() {
        auto cam = RE::PlayerCamera::GetSingleton();
        return cam && cam->currentState && cam->currentState->id == RE::CameraState::kFree;
    }

    // With the camera detached the mouse no longer turns the player, so set the heading directly (smoothly).
    template <class P>
    void SetHeadingZ(P* p, float a) {
        while (a < 0.0f) a += 2.0f * kPi;
        while (a >= 2.0f * kPi) a -= 2.0f * kPi;
        if constexpr (requires { p->SetRotationZ(a); }) p->SetRotationZ(a);
        p->data.angle.z = a;
    }

    void TurnDirect(RE::PlayerCharacter* player, float err, float dt) {
        if (std::fabs(err) < 0.03f) return;
        const float rate = std::clamp(Settings::turnSpeed, 0.02f, 0.4f) * 40.0f;  // rad/s
        const float step = std::clamp(err, -rate * dt, rate * dt);
        SetHeadingZ(player, player->GetAngleZ() + step);
    }

    // ---- Body size (big targets such as mammoths) ----------------------------------------------------------------
    // Horizontal half-size of the target. The player can never get closer than this to the target's centre, so
    // distances to big creatures have to be measured to their edge, or the player keeps walking into them.
    template <class A>
    float BodyRadius(A* a) {
        float r = 0.0f;
        if constexpr (requires { a->GetBoundMax(); a->GetBoundMin(); }) {
            const auto mx = a->GetBoundMax();
            const auto mn = a->GetBoundMin();
            r = 0.5f * std::max(mx.x - mn.x, mx.y - mn.y);
        }
        if (r <= 1.0f) r = a->GetHeight() * 0.25f;
        return std::clamp(r, 0.0f, 700.0f);
    }

    // ---- Walking around walls ------------------------------------------------------------------------------------
    float g_navTimer = 0.0f;
    float g_navHeading = 0.0f;
    int g_navSide = 0;            // -1 / +1: the side we are detouring around; remembered so we do not zig-zag
    bool g_navActive = false;
    float g_progressTimer = 0.0f;
    float g_progressBest = 1e9f;
    float g_unreachSecs = 0.0f;
    bool g_giveUpUnreachable = false;
    const char* g_giveUpReason = "";

    // How far we can walk from the player along `heading` before hitting world geometry (up to `maxLen`).
    float FreeDistance(RE::PlayerCharacter* player, float heading, float maxLen) {
        auto* cell = player->GetParentCell();
        auto* world = cell ? cell->GetbhkWorld() : nullptr;
        if (!world) return maxLen;
        RE::NiPoint3 from = player->GetPosition();
        from.z += 70.0f;
        const RE::NiPoint3 to(from.x + std::sin(heading) * maxLen, from.y + std::cos(heading) * maxLen, from.z);
        const float scale = RE::bhkWorld::GetWorldScale();
        RE::bhkPickData pick;
        pick.rayInput.from = RE::hkVector4(from * scale);
        pick.rayInput.to = RE::hkVector4(to * scale);
        pick.rayInput.filterInfo.filter = static_cast<std::uint32_t>(RE::COL_LAYER::kLOS);
        world->PickObject(pick);
        if (!pick.rayOutput.HasHit()) return maxLen;
        return pick.rayOutput.hitFraction * maxLen;
    }

    // The target is hidden behind geometry. Look in a ring around the player for the direction that is both open
    // and closest to the target, preferring the side we already chose.
    float PickDetour(RE::PlayerCharacter* player, float bearing) {
        constexpr float kLen = 500.0f;
        float bestScore = -1e9f;
        float bestOff = 0.0f;
        for (int i = -5; i <= 6; ++i) {  // -150 .. +180 degrees in 30 degree steps
            const float off = static_cast<float>(i) * kPi / 6.0f;
            const float free = FreeDistance(player, Wrap(bearing + off), kLen);
            float score = free / kLen + std::cos(off) * 0.7f;
            if (free < 120.0f) score -= 2.0f;  // basically a wall
            const int side = off > 0.1f ? 1 : (off < -0.1f ? -1 : 0);
            if (side != 0 && side == g_navSide) score += 0.5f;
            if (score > bestScore) {
                bestScore = score;
                bestOff = off;
            }
        }
        if (bestOff > 0.2f) g_navSide = 1;
        else if (bestOff < -0.2f) g_navSide = -1;
        return Wrap(bearing + bestOff);
    }

    float g_diagT = 0.0f;

    Kind DetectKind(RE::PlayerCharacter* player) {
        auto right = player->GetEquippedObject(false);
        if (!right) return Kind::Melee;  // fists
        if (auto weap = right->As<RE::TESObjectWEAP>()) {
            if (weap->IsBow() || weap->IsCrossbow()) return Kind::Bow;
            if (weap->IsStaff()) return Kind::Spell;
            return Kind::Melee;
        }
        if (right->Is(RE::FormType::Spell)) return Kind::Spell;
        return Kind::Melee;
    }

    // ---- Left hand / power attacks / misc ------------------------------------------------------------------------
    enum class Left { None, Weapon, Spell };

    Left DetectLeft(RE::PlayerCharacter* player) {
        auto* l = player->GetEquippedObject(true);
        if (!l) return Left::None;
        if (auto* w = l->As<RE::TESObjectWEAP>()) {
            if (w->IsBow() || w->IsCrossbow()) return Left::None;
            return w->IsStaff() ? Left::Spell : Left::Weapon;
        }
        if (l->Is(RE::FormType::Spell)) return Left::Spell;
        return Left::None;  // shield, torch, nothing: holding the left button there would block
    }

    bool LeftSpellReady(RE::PlayerCharacter* player) {
        auto* l = player->GetEquippedObject(true);
        if (!l) return false;
        if (auto* w = l->As<RE::TESObjectWEAP>()) return w->IsStaff();  // staves use charges, not magicka
        auto* spell = l->As<RE::SpellItem>();
        if (!spell) return false;
        return player->AsActorValueOwner()->GetActorValue(RE::ActorValue::kMagicka) >= spell->CalculateMagickaCost(player);
    }

    // The shout (or power) selected in the Magic menu.
    template <class P>
    RE::TESForm* SelectedPower(P* p) {
        if constexpr (requires { p->GetActorRuntimeData().selectedPower; }) {
            return p->GetActorRuntimeData().selectedPower;
        } else if constexpr (requires { p->selectedPower; }) {
            return p->selectedPower;
        } else {
            return nullptr;
        }
    }

    // A shout counts as damaging when one of its effects is hostile and works on health (Fire / Frost Breath,
    // Storm Call, Drain Vitality, ...). Pure force / utility shouts do not.
    template <class S>
    bool IsDamagingShout(S* shout) {
        if constexpr (requires { shout->variations[0].spell; }) {
            for (auto& v : shout->variations) {
                auto* spell = v.spell;
                if (!spell) continue;
                for (auto* eff : spell->effects) {
                    if (!eff || !eff->baseEffect) continue;
                    auto* be = eff->baseEffect;
                    bool hostile = true;
                    if constexpr (requires { be->IsHostile(); }) hostile = be->IsHostile();
                    if (hostile && (be->data.primaryAV == RE::ActorValue::kHealth ||
                                    be->data.secondaryAV == RE::ActorValue::kHealth)) {
                        return true;
                    }
                }
            }
            return false;
        } else {
            return true;  // cannot tell
        }
    }

    bool ShoutUsable(RE::PlayerCharacter* player) {
        auto* power = SelectedPower(player);
        auto* shout = power ? power->As<RE::TESShout>() : nullptr;
        if (!shout) return false;
        return !Settings::shoutDamagingOnly || IsDamagingShout(shout);
    }

    float Rand01() {
        static std::mt19937 rng{std::random_device{}()};
        return std::uniform_real_distribution<float>(0.0f, 1.0f)(rng);
    }

    // Free camera: the camera swallows the forward key (it flies forward = "zooms in"), so while detached the player
    // is walked by setting the move vector directly instead of pressing W.
    template <class PC>
    void SetMoveInput(PC* pc, float y) {
        if constexpr (requires { pc->data.moveInputVec.y; }) {
            if (pc) pc->data.moveInputVec.y = y;
        }
    }

    // ---- Line of sight -------------------------------------------------------------------------------------------
    bool g_los = true;
    float g_losTimer = 0.0f;
    float g_noLosSecs = 0.0f;
    bool g_approaching = false;  // walking towards the target (hysteresis: stop when close, resume only when it backs off)
    bool g_preferRanged = false;  // target is out of melee reach (above / below us): use a bow if we have one

    // Physics ray from the player's eyes to the target's chest. HasLineOfSight() (engine call) proved unreliable for
    // actors that have not noticed us, so we cast our own ray and treat any world geometry in the way as a block.
    bool RayBlocked(RE::PlayerCharacter* player, RE::Actor* target) {
        auto* cell = player->GetParentCell();
        auto* world = cell ? cell->GetbhkWorld() : nullptr;
        if (!world) return false;

        RE::NiPoint3 from = player->GetPosition();
        from.z += 110.0f;
        RE::NiPoint3 to = target->GetPosition();
        to.z += std::max(30.0f, target->GetHeight() * 0.6f);
        const float len = from.GetDistance(to);
        if (len < 60.0f) return false;

        const float scale = RE::bhkWorld::GetWorldScale();
        RE::bhkPickData pick;
        pick.rayInput.from = RE::hkVector4(from * scale);
        pick.rayInput.to = RE::hkVector4(to * scale);
        pick.rayInput.filterInfo.filter = static_cast<std::uint32_t>(RE::COL_LAYER::kLOS);
        world->PickObject(pick);
        if (!pick.rayOutput.HasHit()) return false;
        // Something was hit. Ignore hits within ~100 units of the target itself (its own collision / the floor under it).
        return (1.0f - pick.rayOutput.hitFraction) * len > 100.0f;
    }

    bool HasLOS(RE::PlayerCharacter* player, RE::Actor* target) { return !RayBlocked(player, target); }

    // ---- Automatic weapon switching ------------------------------------------------------------------------------
    float g_switchCooldown = 0.0f;
    bool g_switched = false;       // we changed the player's right hand and should restore it later
    RE::FormID g_origRight = 0;    // what was in the right hand before (0 = fists)

    const RE::BGSEquipSlot* RightSlot() { return RE::TESForm::LookupByID<RE::BGSEquipSlot>(0x00013F42); }

    void NotifyLoadout(const std::string& msg) {
        logger::info("{}", msg);
        if (Settings::notifications) RE::SendHUDMessage::ShowHUDMessage(msg.c_str());  // Authoria build compat
    }

    float MagickaFraction(RE::PlayerCharacter* player) {
        auto av = player->AsActorValueOwner();
        const float cur = av->GetActorValue(RE::ActorValue::kMagicka);
        const float max = av->GetPermanentActorValue(RE::ActorValue::kMagicka);
        return max > 1.0f ? cur / max : 1.0f;
    }

    // Best (highest damage) melee weapon in the inventory: no bows, crossbows or staves.
    RE::TESObjectWEAP* FindBestMelee(RE::PlayerCharacter* player) {
        RE::TESObjectWEAP* best = nullptr;
        float bestDmg = -1.0f;
        auto inv = player->GetInventory([](RE::TESBoundObject& o) { return o.IsWeapon(); });
        for (auto& [obj, data] : inv) {
            auto* w = obj ? obj->As<RE::TESObjectWEAP>() : nullptr;
            if (!w || data.first <= 0) continue;
            if (w->IsBow() || w->IsCrossbow() || w->IsStaff()) continue;
            const float dmg = static_cast<float>(w->GetAttackDamage());
            if (dmg > bestDmg) {
                bestDmg = dmg;
                best = w;
            }
        }
        return best;
    }

    // A bow plus arrows for it. Crossbows/bolts are not auto-selected.
    bool FindBowAndAmmo(RE::PlayerCharacter* player, RE::TESObjectWEAP*& bow, RE::TESAmmo*& ammo) {
        bow = nullptr;
        ammo = nullptr;
        float bestDmg = -1.0f;
        auto weapons = player->GetInventory([](RE::TESBoundObject& o) { return o.IsWeapon(); });
        for (auto& [obj, data] : weapons) {
            auto* w = obj ? obj->As<RE::TESObjectWEAP>() : nullptr;
            if (!w || data.first <= 0 || !w->IsBow()) continue;
            const float dmg = static_cast<float>(w->GetAttackDamage());
            if (dmg > bestDmg) {
                bestDmg = dmg;
                bow = w;
            }
        }
        if (!bow) return false;

        int bestCount = 0;
        auto ammos = player->GetInventory([](RE::TESBoundObject& o) { return o.IsAmmo(); });
        for (auto& [obj, data] : ammos) {
            auto* a = obj ? obj->As<RE::TESAmmo>() : nullptr;
            if (!a || data.first <= 0) continue;
            std::string name = a->GetName() ? a->GetName() : "";
            std::transform(name.begin(), name.end(), name.begin(), [](unsigned char c) { return std::tolower(c); });
            if (name.find("bolt") != std::string::npos) continue;  // crossbow ammo
            if (data.first > bestCount) {
                bestCount = data.first;
                ammo = a;
            }
        }
        return ammo != nullptr;
    }

    void EquipItem(RE::PlayerCharacter* player, RE::TESBoundObject* obj) {
        if (auto em = RE::ActorEquipManager::GetSingleton()) {
            em->EquipObject(player, obj, nullptr, 1, nullptr, true, false, false, false);
        }
    }

    void RememberRightHand(RE::PlayerCharacter* player) {
        if (g_switched) return;
        auto* cur = player->GetEquippedObject(false);
        g_origRight = cur ? cur->GetFormID() : 0;
        g_switched = true;
    }

    // Decides whether the right hand should change, and does it. Rate limited.
    void UpdateLoadout(RE::PlayerCharacter* player, Kind kind, float dist, float dt) {
        g_switchCooldown = std::max(0.0f, g_switchCooldown - dt);
        if (!Settings::autoSwitchWeapon || g_switchCooldown > 0.0f) return;

        enum class Want { None, Melee, Bow } want = Want::None;
        auto* right = player->GetEquippedObject(false);
        const bool farAway = dist > Settings::bowSwitchDistance;

        if (kind == Kind::Spell && right && right->Is(RE::FormType::Spell)) {
            // Out of magicka? (below the configured percentage, or less than this spell costs)
            auto* spell = right->As<RE::SpellItem>();
            const float cur = player->AsActorValueOwner()->GetActorValue(RE::ActorValue::kMagicka);
            const bool low = MagickaFraction(player) * 100.0f < Settings::lowMagickaPercent ||
                             (spell && cur < spell->CalculateMagickaCost(player));
            if (low) want = farAway ? Want::Bow : Want::Melee;
        } else if (kind == Kind::Melee && (farAway || g_preferRanged)) {
            want = Want::Bow;
        } else if (kind == Kind::Bow && dist < Settings::meleeSwitchDistance && !g_preferRanged) {
            want = Want::Melee;
        }
        if (want == Want::None) return;

        g_switchCooldown = 3.0f;  // also used when nothing could be equipped, so we do not rescan every frame

        if (want == Want::Bow) {
            RE::TESObjectWEAP* bow = nullptr;
            RE::TESAmmo* ammo = nullptr;
            if (FindBowAndAmmo(player, bow, ammo)) {
                RememberRightHand(player);
                EquipItem(player, bow);
                EquipItem(player, ammo);
                NotifyLoadout("Auto Combat: switching to bow");
                return;
            }
            if (kind != Kind::Spell) return;  // no bow: a melee fighter just keeps walking
            want = Want::Melee;                // out of magicka and no bow: fall back to melee
        }

        if (want == Want::Melee) {
            if (auto* w = FindBestMelee(player)) {
                RememberRightHand(player);
                EquipItem(player, w);
                NotifyLoadout(kind == Kind::Spell ? "Auto Combat: out of magicka, switching to melee"
                                                  : "Auto Combat: target close, switching to melee");
            }
        }
    }
}

namespace Pilot {
    inline void Stop() {
        ResolveKeys();
        SetHeld(g_forward, g_forwardKey, false, 0.0f);
        SetHeld(g_attack, g_attackKey, false, 0.0f);
        SetHeld(g_left, g_leftKey, false, 0.0f);
        SetHeld(g_shout, g_shoutKey, false, 0.0f);
        SetHeld(g_jump, g_jumpKey, false, 0.0f);
        g_shouting = false;
        if (g_moveInputSet) {
            SetMoveInput(RE::PlayerControls::GetSingleton(), 0.0f);
            g_moveInputSet = false;
        }
        g_attackHolding = false;
        g_holdLeft = false;
        g_powerSwing = false;
        g_attackTimer = 0.0f;
        g_stuckTimer = 0.0f;
        g_jumpTimer = 0.0f;
        g_calFrame = 0;  // restart an interrupted calibration
        g_fpWaitFrames = 0;
        g_steerFrames = 0;
        g_steerPause = 0.0f;
        g_stallCount = 0;
        g_pcFrame = 0;
    }

    // Re-equip whatever was in the right hand before we switched weapons. Call when the auto-pilot ends.
    inline void RestoreLoadout() {
        if (!g_switched) return;
        g_switched = false;
        g_switchCooldown = 0.0f;
        auto player = RE::PlayerCharacter::GetSingleton();
        auto em = RE::ActorEquipManager::GetSingleton();
        if (!player || !em || g_origRight == 0) return;
        auto* form = RE::TESForm::LookupByID(g_origRight);
        if (!form) return;
        if (auto* spell = form->As<RE::SpellItem>()) {
            em->EquipSpell(player, spell, RightSlot());
        } else if (auto* obj = form->As<RE::TESBoundObject>()) {
            if (player->GetItemCount(obj) > 0) em->EquipObject(player, obj, nullptr, 1, nullptr, true, false, false, false);
        }
    }

    // New game / load: forget everything about the previous session.
    inline void Reset() {
        g_switched = false;
        g_origRight = 0;
        g_switchCooldown = 0.0f;
        g_los = true;
        g_losTimer = 0.0f;
        g_noLosSecs = 0.0f;
        g_preferRanged = false;
    }

    // Called when a new target is picked: the per-target state belongs to the previous target.
    inline void ResetLineOfSight() {
        g_los = true;
        g_losTimer = 0.0f;
        g_noLosSecs = 0.0f;
        g_approaching = false;
        g_preferRanged = false;
        g_unreachSecs = 0.0f;
        g_navSide = 0;
        g_navTimer = 0.0f;
        g_progressTimer = 0.0f;
        g_progressBest = 1e9f;
    }

    inline const char* GiveUpReason() { return g_giveUpReason; }
    inline bool GiveUpWasUnreachable() { return g_giveUpUnreachable; }

    // The current target cannot be reached / seen right now: the Manager may switch to another enemy.
    inline bool TargetBlocked() { return g_noLosSecs > 1.0f || g_unreachSecs > 1.0f; }

    // Returns true when the current target should be given up on (see GiveUpReason()).
    inline bool Drive(RE::PlayerCharacter* player, RE::Actor* target, float dt) {
        if (!player || !target) return false;
        ResolveKeys();

        const auto p = player->GetPosition();
        const auto t = target->GetPosition();
        const float dx = t.x - p.x;
        const float dy = t.y - p.y;
        const float dist = std::sqrt(dx * dx + dy * dy);

        // Which camera are we in? The mouse turns the body in first person but only the camera in third person,
        // so the heading error has to be measured against that same thing. With a free (detached) camera the mouse
        // does not turn the player at all: the heading is then set directly.
        auto cam = RE::PlayerCamera::GetSingleton();
        const bool detached = IsFreeCamera();
        const bool thirdPerson = !detached && !(cam && cam->IsInFirstPerson());

        // Skyrim headings run clockwise from north: heading = atan2(east, north).
        const float bearing = std::atan2(dx, dy);

        // Target hidden behind geometry: head for the most promising opening instead of straight into the wall.
        // Only for a target that has been hidden for a while and is not right next to us (a flickering ray at
        // melee distance must never turn the player away from an enemy that is hitting it).
        g_navActive = Settings::avoidWalls && Settings::requireLineOfSight && !g_los && g_noLosSecs > 0.4f &&
                      dist > std::max(300.0f, Settings::attackDistance * 2.5f);
        float aim = bearing;
        if (g_navActive) {
            g_navTimer -= dt;
            if (g_navTimer <= 0.0f) {
                g_navTimer = 0.3f;
                g_navHeading = PickDetour(player, bearing);
            }
            aim = g_navHeading;
        } else {
            g_navTimer = 0.0f;
        }

        const float err = Wrap(aim - SteerHeading(player, thirdPerson));
        const float absErr = std::fabs(err);

        // First time per camera mode only: measure how far one mouse pixel turns the view.
        if (!detached && Calibrate(player, thirdPerson)) return false;

        // When standing almost on top of the target the bearing is meaningless and would make the view twitch.
        g_steerPause = std::max(0.0f, g_steerPause - dt);
        bool steered = false;
        const bool bowEquipped = DetectKind(player) == Kind::Bow;
        if (dist > 60.0f) {
            if (detached) {
                TurnDirect(player, err, dt);
            } else if (g_steerPause <= 0.0f) {
                steered = Turn(err, thirdPerson, bowEquipped ? 0.02f : 0.05f);
            }
        }

        // Watchdog: pushing the mouse for ~0.65 s without the error shrinking means something is wrong (wrong
        // direction, camera not reacting, ...). Pause steering, and after two stalls recalibrate.
        if (steered && absErr > 0.15f) {
            if (g_steerFrames == 0) g_steerStartErr = absErr;
            if (++g_steerFrames >= kSteerWindow) {
                g_steerFrames = 0;
                if (absErr > g_steerStartErr - 0.05f) {
                    g_steerPause = 1.0f;
                    if (++g_stallCount >= 2) {
                        g_stallCount = 0;
                        g_kValid[thirdPerson ? 1 : 0] = false;
                        logger::warn("Steering stalled in {}, recalibrating", thirdPerson ? "third person" : "first person");
                    }
                } else {
                    g_stallCount = 0;
                }
            }
        } else {
            g_steerFrames = 0;
        }

        // Line of sight (a raycast, so only every 0.1 s). Walls between us and the target stop all attacks.
        g_losTimer -= dt;
        if (g_losTimer <= 0.0f) {
            g_losTimer = 0.1f;
            g_los = !Settings::requireLineOfSight || HasLOS(player, target);
        }
        if (g_los) {
            g_noLosSecs = 0.0f;
        } else {
            g_noLosSecs += dt;
        }
        // While detouring around an obstacle, getting closer counts as progress, so do not give up yet.
        if (g_navActive) {
            g_progressTimer += dt;
            if (g_progressTimer >= 2.0f) {
                g_progressTimer = 0.0f;
                if (dist < g_progressBest - 60.0f) g_noLosSecs = 0.0f;
                g_progressBest = std::min(g_progressBest, dist);
            }
        } else {
            g_progressTimer = 0.0f;
            g_progressBest = dist;
        }
        bool giveUp = Settings::requireLineOfSight && g_noLosSecs > Settings::noLosGiveUpSeconds;
        g_giveUpUnreachable = false;
        g_giveUpReason = giveUp ? "no line of sight for too long" : "";

        const Kind kind = DetectKind(player);
        UpdateLoadout(player, kind, dist, dt);

        // Vertical aim for bows and spells: first calibrate the mouse's vertical sensitivity, then track the target.
        float pitchErr = 0.0f;
        if (kind != Kind::Melee) {
            if (!detached && CalibratePitch(thirdPerson)) return false;
            float cur = 0.0f, want = 0.0f;
            if (detached) {
                // Skyrim's angle.x is positive when looking DOWN.
                if (DesiredPitchUp(player, target, kind == Kind::Bow, want, false)) {
                    player->data.angle.x = -std::clamp(want, -1.2f, 1.2f);
                }
            } else if (CameraPitchUp(cur) && DesiredPitchUp(player, target, kind == Kind::Bow, want)) {
                pitchErr = want - cur;
                if (g_steerPause <= 0.0f) TurnPitch(pitchErr, thirdPerson);
            }
        }
        const float reach = Settings::attackDistance;
        const float range = Settings::rangedDistance;

        // Big targets (mammoths, giants, dragons): measure to their edge, not their centre, or we would keep
        // walking into them without ever being "in range". Can the melee weapon reach them vertically at all?
        const float extra = std::max(0.0f, BodyRadius<RE::Actor>(target) - 30.0f);
        const float reachDist = std::max(0.0f, dist - extra);
        const float dz = t.z - p.z;
        const float tHeight = target->GetHeight();
        const bool vertOK = dz < std::max(150.0f, tHeight * 0.8f) && dz > -170.0f;  // stairs / slopes must not count

        bool wantForward = false;
        bool wantAttack = false;
        float holdSecs = 0.1f;
        float gapSecs = 0.6f;

        // Walk until within `stopAt`, then stand still; only start walking again once the target is farther than
        // `resumeAt`. The gap between the two stops the stop-go shuffling (and bumping into the enemy) around one
        // distance. `resumeAt` must stay below the attack range, or there is a dead zone where we neither walk nor hit.
        auto approach = [&](float d, float stopAt, float resumeAt) {
            if (!g_approaching && d > resumeAt) g_approaching = true;
            else if (g_approaching && d <= stopAt) g_approaching = false;
            return g_approaching;
        };

        switch (kind) {
            case Kind::Melee:
                wantForward = approach(reachDist, reach * 0.9f, reach * 1.1f);
                wantAttack = reachDist <= reach * 1.15f && absErr < 0.7f && vertOK && (g_los || g_noLosSecs < 0.5f || reachDist <= reach * 0.8f);
                holdSecs = 0.1f;
                gapSecs = 0.65f;
                break;
            case Kind::Bow:
                wantForward = approach(dist, range, range * 1.1f);
                wantAttack = dist <= range * 1.2f && absErr < 0.07f && std::fabs(pitchErr) < 0.07f && g_los;
                holdSecs = 1.1f;  // long enough to fully draw
                gapSecs = 0.5f;
                break;
            case Kind::Spell: {
                const float spellRange = std::min(range, 2000.0f);
                wantForward = approach(dist, spellRange * 0.7f, spellRange * 0.85f);
                wantAttack = dist <= spellRange && absErr < 0.15f && std::fabs(pitchErr) < 0.15f && g_los;
                holdSecs = 0.9f;
                gapSecs = 0.4f;
                break;
            }
        }

        // Don't walk while facing the wrong way (it makes the player circle): turn first, then advance.
        // No clear line to the target: keep approaching so we get around the corner, but never shoot the wall.
        if (!g_los) wantForward = true;

        if (absErr > 0.6f) wantForward = false;

        // Target standing above (a ledge, a wall, a tower) or far below: a melee weapon only swings at the air.
        // Stand still instead of pushing against the structure, try a bow, and give up on it after a few seconds.
        if (kind == Kind::Melee && !vertOK && reachDist < reach * 2.0f) {
            wantForward = false;
            wantAttack = false;
            g_unreachSecs += dt;
            if (g_unreachSecs > 1.0f) g_preferRanged = true;
            if (g_unreachSecs > 4.0f && !giveUp) {
                giveUp = true;
                g_giveUpUnreachable = true;
                g_giveUpReason = "out of melee reach (above or below us)";
            }
        } else {
            g_unreachSecs = 0.0f;
        }

        // Shout: now and then use the equipped (damaging) shout when the target is in range and in sight. The key is
        // held long enough to say all unlocked words, then released; we stand still and do not swing meanwhile.
        g_shoutCooldownLeft = std::max(0.0f, g_shoutCooldownLeft - dt);
        bool shoutDown = false;
        if (g_shouting) {
            g_shoutHold -= dt;
            if (g_shoutHold <= 0.0f) {
                g_shouting = false;
                g_shoutCooldownLeft = Settings::shoutCooldown;
            } else {
                shoutDown = true;
            }
        } else if (Settings::shoutChance > 0.0f && g_shoutCooldownLeft <= 0.0f && g_los && absErr < 0.2f &&
                   dist >= 120.0f && dist <= std::min(range, 1200.0f) && !g_attackHolding && ShoutUsable(player)) {
            g_shoutRoll -= dt;
            if (g_shoutRoll <= 0.0f) {
                g_shoutRoll = 1.5f;
                if (Rand01() * 100.0f < Settings::shoutChance) {
                    g_shouting = true;
                    g_shoutHold = 1.8f;
                    shoutDown = true;
                }
            }
        }
        if (g_shouting) {
            wantForward = false;
            wantAttack = false;
        }

        // Attack cadence: hold for holdSecs, release for gapSecs, repeat while a target is attackable.
        // Power attack: Skyrim turns a held attack into a power attack, so some melee swings are held longer.
        // Left hand: when dual wielding (or with a spell in the left hand) some attacks use it instead of the right.
        const Left leftKind = (kind == Kind::Melee && Settings::useLeftHand) ? DetectLeft(player) : Left::None;
        bool attackDown = false;
        bool leftDown = false;
        if (!wantAttack) {
            g_attackHolding = false;
            g_attackTimer = 0.0f;
            g_powerSwing = false;
            g_holdLeft = false;
        } else {
            g_attackTimer -= dt;
            if (g_attackHolding && g_attackTimer <= 0.0f) {
                g_attackHolding = false;
                g_attackTimer = g_powerSwing ? gapSecs + 0.3f : gapSecs;  // a power attack needs longer to recover
                g_powerSwing = false;
                g_holdLeft = false;
            } else if (!g_attackHolding && g_attackTimer <= 0.0f) {
                g_attackHolding = true;
                g_holdLeft = false;
                g_powerSwing = false;
                if (leftKind != Left::None && Rand01() * 100.0f < Settings::leftHandChance) {
                    if (leftKind == Left::Weapon) {
                        g_holdLeft = true;
                        g_attackTimer = 0.1f;
                    } else if (LeftSpellReady(player) && g_los && absErr < 0.15f) {
                        g_holdLeft = true;
                        g_attackTimer = 0.9f;
                    }
                }
                if (!g_holdLeft) {
                    const float stamina = player->AsActorValueOwner()->GetActorValue(RE::ActorValue::kStamina);
                    g_powerSwing = kind == Kind::Melee && stamina >= 40.0f &&
                                   Rand01() * 100.0f < Settings::powerAttackChance;
                    g_attackTimer = g_powerSwing ? 0.9f : holdSecs;
                }
            }
            attackDown = g_attackHolding && !g_holdLeft;
            leftDown = g_attackHolding && g_holdLeft;
        }

        // Stuck detection: if we have been walking for 1.5 s and barely moved, hop.
        if (wantForward) {
            g_stuckTimer += dt;
            if (g_stuckTimer >= 1.5f) {
                if (p.GetDistance(g_stuckPos) < 40.0f) {
                    if (g_los) {
                        // Hop over small obstacles, but only when the target is visible.
                        g_jumpTimer = 0.2f;
                    } else if (g_navActive) {
                        // Pressed against a wall while detouring: try the other way round.
                        g_navSide = g_navSide == 0 ? 1 : -g_navSide;
                        g_navTimer = 0.0f;
                    }
                }
                g_stuckPos = p;
                g_stuckTimer = 0.0f;
            }
        } else {
            g_stuckTimer = 0.0f;
            g_stuckPos = p;
        }
        const bool wantJump = g_jumpTimer > 0.0f;
        g_jumpTimer = std::max(0.0f, g_jumpTimer - dt);

        g_diagT += dt;
        if (g_diagT >= 2.0f) {
            g_diagT = 0.0f;
            logger::info("Drive: kind={} dist={:.0f} edge={:.0f} dz={:.0f} yawErr={:.2f} pitchErr={:.2f} los={} nav={} forward={} attack={} {}",
                         static_cast<int>(kind), dist, reachDist, dz, err, pitchErr, g_los, g_navActive, wantForward,
                         wantAttack, detached ? "free" : (thirdPerson ? "3rd" : "1st"));
        }

        if (detached) {
            // Never send W / Space to the free camera (it would fly off); walk the player directly.
            SetHeld(g_forward, g_forwardKey, false, dt);
            SetHeld(g_jump, g_jumpKey, false, dt);
            SetMoveInput(RE::PlayerControls::GetSingleton(), wantForward ? 1.0f : 0.0f);
            g_moveInputSet = true;
        } else {
            if (g_moveInputSet) {
                SetMoveInput(RE::PlayerControls::GetSingleton(), 0.0f);
                g_moveInputSet = false;
            }
            SetHeld(g_forward, g_forwardKey, wantForward, dt);
            SetHeld(g_jump, g_jumpKey, wantJump, dt);
        }
        SetHeld(g_attack, g_attackKey, attackDown, dt);
        SetHeld(g_left, g_leftKey, leftDown, dt);
        SetHeld(g_shout, g_shoutKey, shoutDown, dt);
        return giveUp;
    }
}
