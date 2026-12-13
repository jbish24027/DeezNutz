#include "PCH.h"
#include "InputTaskDispatch.h"
#include "../../../../src/SessionCache.h"
#include "GameLocalization.h"
#include "MeshCut.h"
#include "MeshCollision.h"
#include "Placement.h"
#include "TuningMenu.h"
#include "HitTrigger.h"
#include "CrownContact.h"
#include "TreeAudio.h"
#include "TreeVisibility.h"
#include "TreeFeedback.h"
#include "BranchBending.h"
#include "Interaction.h"
#include "Chopping.h"
#include "HarvestLedger.h"
#include "ForestState.h"
#include "WorkRules.h"
#include "BranchParts.h"
#include "TreePrompts.h"
#include "WoodcuttingCompat.h"
#include "WildfireCompat.h"
#include "HitMarks.h"
#include "WorldEvents.h"
#include "GeometryJob.h"
#include "RuntimePolicy.h"
#include "NotchRules.h"
#include "TrunkFracture.h"
#include "NpcWorkRules.h"
#include "SkyTimberNPC.h"
#include "SkyTimberTether.h"
#include "TetherLease.h"
#include "CreatureImpactRules.h"
#include "CompatibilityRules.h"
#include "TreeTargetRules.h"
#include "OptionalCompat.h"
#include <functional>
#include <atomic>
#include <chrono>
#include <fstream>
#include <format>
#include <set>
#include <mutex>

namespace {
std::recursive_mutex stateMutex;
constexpr unsigned kSlots=timber::resourceSlots;
constexpr unsigned kKeyF8=0x42;
constexpr std::uint32_t kRecord=0x43555453; // CUTS
constexpr std::uint32_t kTestRecord=0x54455354; // TEST
constexpr std::uint32_t kHarvestRecord=0x48525654; // HRVT
constexpr std::uint32_t kForestRecord=0x46525354; // FRST
constexpr std::uint32_t kCommitRecord=0x434D4954; // CMIT
struct ActiveCut {
    RE::NiPointer<RE::TESObjectREFR> original,lower,upper;
    RE::NiPoint3 angularVelocity;
    bool started=false;
    std::chrono::steady_clock::time_point created;
    std::chrono::steady_clock::time_point startedAt;
    RE::NiPoint3 initialPosition,initialUp;
    unsigned motionSamples=0;
    unsigned loadState=~0u;
    bool loadRequested=false;
    std::shared_ptr<timber::crown::Watch> crownWatch;
    unsigned yieldedSectors=0;
    timber::bending::State bending;
    bool fallSoundPlayed=false;
    std::chrono::steady_clock::time_point fallSoundAttempt;
    timber::visual::InitialVisibility lowerVisibility,upperVisibility;
    timber::feedback::LandingAudio landingAudio;
    bool woodHinge=false;
    bool npcInitialTrunk=false;
    float hingeElapsed=0,hingeHold=0;
    RE::NiPoint3 hingeLocal,hingeAnchor,hingeUp,hingeAxis;
    std::chrono::steady_clock::time_point hingeTick;
    std::chrono::steady_clock::time_point lastBreakSound;
    std::string meshPath;
    std::string collisionEdgesPath;
    std::vector<timber::collision::Edge> collisionEdges;
    float minZ=0,maxZ=0,radius=0,massFactor=1;
    unsigned wood=0;
    timber::wood::Share material;
    timber::harvest::Source harvest;
    unsigned asset=~0u;
    bool restoredMotion=false;
    bool inheritMotion=false,fractureSound=false;
    RE::NiPoint3 inheritedCOM;
    float stemHealth=1;
    bool charred=false,charredUpperApplied=false,charredLowerApplied=false;
    timber::charred::Pending delivery;
    timber::brush::State brush;
    RE::FormID recipient=0;
    bool delivering=false;
    std::optional<float> pendingFracture;
    RE::NiPoint3 restoredLinear;
    RE::hkpRigidBody* trackedBody=nullptr;
    RE::NiPoint3 cachedPosition,cachedRotation,cachedLinear,cachedAngular;
    bool cachedPose=false;
    bool recreateOnAttach=false;
    RE::FormID group=0;
    bool collectible=false;
    timber::compat::QuietSurface parkourQuiet;
    bool parkourApplied=false;
    bool wasGrabbed=false;
    float carriedMass=0;
    std::chrono::steady_clock::time_point lastPush;
    std::chrono::steady_clock::time_point rollingTick,rollingLog;
    unsigned rollingSamples=0;
    std::array<float,6> healthFractions{1,1,1,1,1,1};
};
struct SavedCut { RE::FormID original,lower,upper; };
void UpdateCharred(ActiveCut& cut) {
    if(!cut.charred) return;
    if(!cut.upper||!cut.upper->Get3D()) cut.charredUpperApplied=false;
    else if(!cut.charredUpperApplied) cut.charredUpperApplied=timber::wildfire::ApplyCharred(cut.upper.get());
    if(!cut.lower||!cut.lower->Get3D()) cut.charredLowerApplied=false;
    else if(!cut.charredLowerApplied) cut.charredLowerApplied=timber::wildfire::ApplyCharred(cut.lower.get());
}
std::vector<ActiveCut> active;
timber::ChopProgress chopProgress;
timber::notch::Ledger notchProgress;
timber::harvest::Ledger harvestLedger;
timber::forest::Snapshot forestState;
std::set<RE::FormID> materializedForest;
std::set<RE::FormID> failedForest;
bool forestLoaded=false;
bool forestReady=false;
std::array<std::array<std::shared_ptr<const timber::forest::Blob>,kSlots>,2> modelBindings;
std::size_t modelCacheBytes=0;
constexpr std::size_t kModelCacheBudget=128*1024*1024;
std::vector<SavedCut> saved;
std::vector<RE::FormID> savedTests;
std::vector<RE::NiPointer<RE::TESObjectREFR>> testTrees;
std::vector<RE::NiPointer<RE::TESObjectREFR>> testCreatures;
RE::NiPointer<RE::TESObjectREFR> pendingTest;
std::chrono::steady_clock::time_point pendingSince;
std::filesystem::path dataPath;
std::string session;
timber::cache::Session cacheSession;
#ifdef SKYTIMBER_DEVTOOLS
RE::FormID qaForestSource=0,qaForestFailure=0;
#endif
timber::ModelSlots modelSlots;
bool ready=false;
std::atomic_bool queued=false;
std::atomic_bool diagnosticQueued=false;
std::atomic_bool physicsQueued=false;
std::atomic_bool tickQueued=false;
std::atomic_uint worldGeneration=0;
timber::GeometryJob geometryJob;
std::function<void(std::shared_ptr<const timber::GeometryOutput>)> geometryCompletion;
unsigned geometrySerial=20000;
std::uint64_t npcStrikeSerial=0;
unsigned quietNpcWork=0;
struct QuietNpcWork {bool enabled;explicit QuietNpcWork(bool active):enabled(active){if(enabled) ++quietNpcWork;}~QuietNpcWork(){if(enabled) --quietNpcWork;}};
bool NpcCommitValid(RE::FormID,RE::TESObjectREFR*,std::uint64_t,const std::optional<RE::NiPoint3>&);
void PumpGeometry();
bool GeometryBusy() {return geometryJob.Busy();}
void TetherAdvance();
bool TetherHeld(RE::TESObjectREFR*);
bool TetherHeldTree(RE::FormID);
void TetherRevoke(RE::TESObjectREFR*);
std::vector<std::uint32_t> TetherProtectedTrees();
std::string lastTreeDescription="No cuts yet";
std::string modelAnalysis;
std::string lastHeight;
struct CatalogItem {RE::FormID base;std::string model;};
std::vector<CatalogItem> catalog;
unsigned catalogIndex=0;
std::filesystem::path CopyResource(const std::string& model,unsigned slot);
void AnalyzeSelected();
std::string ProtectedReason(RE::TESObjectREFR* ref,bool restoring=false);
void StartCatalog();
void StepCatalog();
std::optional<timber::menu::Action> pendingMenuAction;
std::optional<bool> diagnosticVanity;
void Cut(RE::NiPointer<RE::TESObjectREFR> requested={},std::optional<RE::NiPoint3> impact={},timber::FallCause cause=timber::FallCause::Axe,std::optional<RE::NiPoint3> direction={},std::shared_ptr<const timber::GeometryOutput> geometry={},RE::FormID cutter=0,std::uint64_t npcTicket=0);
void OnWorldImpact(const timber::world::Impact& impact);
timber::world::Damage worldDamage;
timber::wind::Storm windStorm;
void TickWindFelling();
void SpawnTest(bool standing=false,float side=0,float distance=0,RE::FormID baseID=0x1306D);
bool OnWeaponHit(const timber::hits::Contact& hit);
void DeliverBrushwood(RE::TESObjectREFR*,bool collectionOwner=false);
void RestoreAll();
void StepForest();
void RollBackForestGroup(RE::FormID group);
void AgeForest();
bool FellCharred(RE::TESObjectREFR* tree);
timber::forest::Snapshot CaptureForest();
unsigned CaptureAsset(const std::string& path,bool dynamic,unsigned slot,nifly::Vector3 lo,nifly::Vector3 hi);
unsigned ReservedBodies();
timber::forest::Vec Stored(RE::NiPoint3 p);
RE::TESObjectCELL* AttachedCell(timber::forest::Vec position,RE::FormID world,RE::FormID cell);
RE::BGSMovableStatic* FixtureBase(ActiveCut& fixture,const RE::TESBoundObject* parent);
void ApplyPhysics(bool push=false);
void DispatchMenuAction(timber::menu::Action action);
void PublishMenuState();
bool Supported(RE::TESObjectREFR* ref);
// Authoria 2026-12-11: tell a real rigid-body wrapper from an actor's character controller or a stale
// pointer by its vtable address only. No virtual call: a virtual call on a stale collider crashed (null call).
static bool AuthoriaIsRigidBody(const void* object) {
    if(!object) return false;
    const auto vt=*reinterpret_cast<const std::uintptr_t*>(object);
    return vt==RE::VTABLE_bhkRigidBody[0].address()||vt==RE::VTABLE_bhkRigidBodyT[0].address();
}
RE::NiPointer<RE::TESObjectREFR> TargetTree(bool& aimed);
void CutNearest(bool forestFixture=false);
bool Buck(unsigned index,const RE::NiPoint3& impact,std::uint64_t strike=0,std::optional<RE::NiPoint3> normal={},std::shared_ptr<const timber::GeometryOutput> geometry={},bool fracture=false);
void ProcessFractures();
std::optional<timber::interaction::Target> WorkTarget(RE::TESObjectREFR* requested=nullptr);
void Interact(const timber::interaction::Target&,timber::interaction::Action);
struct DeferredWork {
    RE::ObjectRefHandle target;
    bool buck=false;
    RE::NiPoint3 point;
    float height=0;
    unsigned epoch=0;
    std::chrono::steady_clock::time_point expires;
};
std::vector<DeferredWork> deferredWork;
void ProcessDeferredWork();
bool QueueWork(RE::ObjectRefHandle target,bool buck,RE::NiPoint3 point,float height);
bool CanBuckAt(const ActiveCut&,const RE::NiPoint3& point);
bool OwnedLog(RE::TESObjectREFR* ref) {
    return ref&&std::any_of(active.begin(),active.end(),[&](const auto& c){return c.upper.get()==ref&&!c.collectible;});
}
RE::hkpRigidBody* PhysicsBody(RE::TESObjectREFR* ref) {
    auto* root=ref?ref->Get3D():nullptr;auto* collision=root?root->GetCollisionObject():nullptr;
    auto* body=collision&&collision->body?collision->body->AsBhkRigidBody():nullptr;
    return body&&body->referencedObject?static_cast<RE::hkpRigidBody*>(body->referencedObject.get()):nullptr;
}
RE::NiPoint3 PickWorldPoint() {
    // Native diagnostics confirm game-space coordinates, just like Precision.
    const auto* pick=RE::CrosshairPickData::GetSingleton();
    return pick?pick->collisionPoint:RE::NiPoint3{NAN,NAN,NAN};
}
#include "ParkourCompat.inl"
bool SettledLog(const ActiveCut& cut) {
    if(TetherHeld(cut.upper.get())) return false;
    auto* root=cut.upper?cut.upper->Get3D():nullptr;auto* body=PhysicsBody(cut.upper.get());
    if(!root||!body||!body->world) return false;
    auto* cell=cut.upper->GetParentCell();auto* world=cell?cell->GetbhkWorld():nullptr;if(!world) return false;
    RE::BSReadLockGuard lock(world->worldLock);
    return timber::work::Safe(body->motion.linearVelocity.Length3(),body->motion.angularVelocity.Length3(),cut.maxZ-cut.minZ);
}
bool HasAxe(RE::PlayerCharacter* player) {
    if(!player) return false;
    for(bool left:{false,true}) {
        auto* object=player->GetEquippedObject(left);auto* weapon=object?object->As<RE::TESObjectWEAP>():nullptr;
        if(weapon&&(weapon->GetWeaponType()==RE::WEAPON_TYPE::kOneHandAxe||weapon->HasKeywordString("WeapTypeBattleaxe"))) return true;
    }
    return false;
}

// Deliberately small local test interface, so tests do not depend on injected
// keyboard events being visible to Skyrim's DirectInput device.
void PeriodicUpdate() {

    std::unique_lock stateGuard(stateMutex);
    timber::wildfire::ProcessShaderEvents([](RE::TESObjectREFR* reference) {
        for(auto& cut:active) if(cut.original.get()==reference||cut.upper.get()==reference||cut.lower.get()==reference) {
            cut.charred=true;cut.brush.Burn();
            cut.charredUpperApplied=timber::wildfire::Charred(cut.upper.get());
            cut.charredLowerApplied=timber::wildfire::Charred(cut.lower.get());
            for(auto& tree:forestState.trees) if(tree.reference==cut.group) tree.charred=true;
        }
    });


    AgeForest();StepForest();

    for(auto& cut:active) {UpdateCharred(cut);cut.lowerVisibility.Update(cut.lower.get());cut.upperVisibility.Update(cut.upper.get());}

    std::vector<RE::ObjectRefHandle> brushDeliveries;
    for(auto& cut:active) if(cut.upper&&!cut.collectible) {
        if(cut.charred) cut.brush.Burn();
        else if(cut.brush.pending&&!cut.delivering) brushDeliveries.push_back(cut.upper->GetHandle());
    }
    if(!RE::UI::GetSingleton()->GameIsPaused()) for(const auto& handle:brushDeliveries) if(auto ref=handle.get()) DeliverBrushwood(ref.get());
    timber::audio::Tick();

    timber::marks::Tick();

    timber::prompts::Tick(); // Also clears the UI after the final piece disappears.

    PumpGeometry();

    ProcessDeferredWork();

    timber::world::Tick(!GeometryBusy()&&deferredWork.empty()); // Poll impacts/dragons even before the first axe cut.
    TickWindFelling();

    if(ready&&!RE::UI::GetSingleton()->GameIsPaused()&&!GeometryBusy()&&deferredWork.empty())

        timber::wildfire::Tick(timber::menu::GetSettings().wildfireCharredBreakChance,FellCharred);

#ifdef SKYTIMBER_DEVTOOLS

    StepCatalog();
    const auto forestPlan=dataPath/"SKSE"/"Plugins"/"SkyTimberForestQA.txt";
    std::ifstream forestCommand(forestPlan);
    if(forestCommand&&ready&&forestReady&&!RE::UI::GetSingleton()->GameIsPaused()) {
        std::string action,checkpoint;
        forestCommand>>action>>checkpoint;
        forestCommand.close();
        if(action.empty()) return;
        std::ofstream(forestPlan,std::ios::trunc).close();
        auto* player=RE::PlayerCharacter::GetSingleton();
        const auto tree=std::find_if(forestState.trees.begin(),forestState.trees.end(),[](const auto& entry) {
            return entry.reference==qaForestSource;
        });
        auto* form=timber::compat::Brushwood(RE::TESDataHandler::GetSingleton()->LookupForm<RE::TESObjectMISC>(0xC0A,"SkyTimber.esp"));
        if(action=="fell"&&forestState.trees.size()<2) {
            CutNearest(true);
            spdlog::info("Forest QA: cut requested");
        } else if(action=="partial"&&forestState.trees.size()==1&&form&&player) {
            qaForestSource=forestState.trees.front().reference;
            const auto piece=std::find_if(active.begin(),active.end(),[](const auto& cut) {
                return cut.group==qaForestSource&&cut.upper&&cut.started&&!cut.collectible;
            });
            if(piece!=active.end()) {
                auto upper=piece->upper;
                const auto before=player->GetInventoryCounts()[form];
                for(unsigned sector=0;sector<6;++sector) if(piece->brush.Count(1u<<sector)) {
                    piece->brush.Claim(1u<<sector);
                    break;
                }
                DeliverBrushwood(upper.get());
                const auto added=player->GetInventoryCounts()[form]-before;
                spdlog::info("Forest QA: partial ref={:08X} added={}",qaForestSource,added);
            }
        } else if(action=="fail"&&tree!=forestState.trees.end()&&!tree->restoredAfterFailure) {
            qaForestFailure=qaForestSource;
            StepForest();
        } else if(action=="probe"&&tree!=forestState.trees.end()&&form&&player) {
            auto* original=RE::TESForm::LookupByID<RE::TESObjectREFR>(qaForestSource);
            const auto live=std::count_if(active.begin(),active.end(),[](const auto& cut) {return cut.group==qaForestSource;});
            spdlog::info("Forest QA: probe ref={:08X} restored={} enabled={} pieces={} brush={} blocked={}",
                qaForestSource,tree->restoredAfterFailure,original&&!original->IsDisabled(),live,
                player->GetInventoryCounts()[form],harvestLedger.Blocked());
        } else if((action=="save"||action=="load")&&checkpoint.size()==50&&
                  checkpoint.starts_with("SkyTimberForestQA_")&&checkpoint.substr(18).find_first_not_of("0123456789abcdef")==std::string::npos) {
            stateGuard.unlock();
            if(action=="save") RE::BGSSaveLoadManager::GetSingleton()->Save(checkpoint.c_str());
            else RE::BGSSaveLoadManager::GetSingleton()->Load(checkpoint.c_str());
            return;
        }
    }

#endif

    PublishMenuState();

    if(pendingMenuAction&&!RE::UI::GetSingleton()->GameIsPaused()) {

        const auto action=*pendingMenuAction;pendingMenuAction.reset();DispatchMenuAction(action);

    }

#ifdef SKYTIMBER_DEVTOOLS

    const auto directory=dataPath.parent_path().parent_path()/"tools"/"SkyTimber"/"runtime";

    const auto path=directory/"command.txt";

    std::ifstream file(path);

    if(!file) return;

    std::string command;std::getline(file,command);file.close();

    std::filesystem::remove(path);

    spdlog::info("Diagnostic command: {}",command);

    if(command=="catalog") StartCatalog();

    else if(command=="worldstatus") {

        spdlog::info("{}",timber::world::Diagnostics());const auto s=timber::menu::GetSettings();

        spdlog::info("World settings: persistent={}, debug={}, magic={}/{}, shout={}/{}, dragon={}/{}, tree={}/{}",s.allowPersistentTrees,s.debugMenu,

            s.worldImpacts.magic,s.worldImpacts.magicSensitivity,s.worldImpacts.shouts,s.worldImpacts.shoutSensitivity,

            s.worldImpacts.dragons,s.worldImpacts.dragonSensitivity,s.worldImpacts.trees,s.worldImpacts.treeSensitivity);

    }

    else if(command.starts_with("creaturefixture ")) {

        auto* player=RE::PlayerCharacter::GetSingleton();if(!player||testTrees.empty()) return;

        const auto name=command.substr(16);

        const auto kind=name=="giant"?timber::world::CreatureKind::Giant:name=="mammoth"?timber::world::CreatureKind::Mammoth:

            name=="lurker"?timber::world::CreatureKind::Lurker:timber::world::CreatureKind::Troll;

        RE::TESNPC* base=nullptr;

        for(auto* npc:RE::TESDataHandler::GetSingleton()->GetFormArray<RE::TESNPC>()) {

            if(npc&&npc->GetRace()&&timber::world::ClassifyCreature(npc->GetRace()->GetFormEditorID())==kind) {base=npc;break;}

        }

        if(!base) {spdlog::warn("No native creature base for {}",name);return;}

        auto tree=testTrees.back();const auto p=timber::world::CreatureProfile(kind,false);

        auto direction=tree->GetPosition()-player->GetPosition();direction.z=0;if(direction.Length()<1) return;direction=direction/direction.Length();

        auto position=tree->GetPosition()+direction*(p.reach*.65f);

        const RE::NiPoint3 angles{0,0,std::atan2(-direction.x,-direction.y)};

        auto ref=RE::TESDataHandler::GetSingleton()->CreateReferenceAtLocation(base,position,angles,player->GetParentCell(),player->GetWorldspace(),nullptr,nullptr,RE::ObjectRefHandle(),true,true).get();

        if(ref) {testCreatures.push_back(ref);spdlog::info("Native creature fixture: ref={:08X}, base={:08X}, race={}; animation attack is separate",ref->GetFormID(),base->GetFormID(),base->GetRace()->GetFormEditorID());}

    }

    else if(command=="creatureattack"||command=="creaturestatus") {

        for(auto& ref:testCreatures) if(auto* actor=ref?ref->As<RE::Actor>():nullptr) {

            if(command=="creatureattack") spdlog::info("Native creature attackStart accepted={}",actor->NotifyAnimationGraph("attackStart"));

            spdlog::info("Creature status: ref={:08X}, race={}, loaded={}, attack={}, position=({},{},{}), yaw={}",actor->GetFormID(),actor->GetRace()->GetFormEditorID(),actor->Is3DLoaded(),unsigned(actor->AsActorState()->GetAttackState()),actor->GetPositionX(),actor->GetPositionY(),actor->GetPositionZ(),actor->GetAngleZ());

        }

    }

    else if(command=="creaturealign") {

        auto* player=RE::PlayerCharacter::GetSingleton();if(!player||testTrees.empty()) return;

        auto tree=testTrees.back();if(!tree||tree->IsDisabled()) return;

        auto direction=tree->GetPosition()-player->GetPosition();direction.z=0;if(direction.Length()<1) return;direction=direction/direction.Length();

        for(auto& ref:testCreatures) if(auto* actor=ref?ref->As<RE::Actor>():nullptr) {

            const auto kind=timber::world::ClassifyCreature(actor->GetRace()->GetFormEditorID());

            const auto p=timber::world::CreatureProfile(kind,false);

            actor->SetPosition(tree->GetPosition()+direction*(p.reach*.6f),true);

            actor->SetHeading(std::atan2(-direction.x,-direction.y));

            spdlog::info("Native creature aligned: ref={:08X}; combat must be started through the game console",actor->GetFormID());

        }

    }

    else if(command=="voicetest") {

        auto* player=RE::PlayerCharacter::GetSingleton();auto* spell=RE::TESForm::LookupByID<RE::SpellItem>(0x13F3A);

        spdlog::info("SIMULATED shout-cast fixture; testing the private sink and native ray, not player input");

        timber::world::FixtureVoice(player,spell);

    }

    else if(command=="groundprobe") spdlog::info("Native ground probe at player: {}",timber::world::FixtureGround(RE::PlayerCharacter::GetSingleton()));

    else if(command=="voicecast") {

        auto* player=RE::PlayerCharacter::GetSingleton();auto* spell=RE::TESForm::LookupByID<RE::SpellItem>(0x13F3A);

        if(player&&spell&&!testTrees.empty()) if(auto* caster=player->GetMagicCaster(RE::MagicSystem::CastingSource::kInstant)) {

            caster->CastSpellImmediate(spell,false,testTrees.back().get(),1,false,0,player);

            spdlog::info("Native immediate shout cast requested; no synthetic event sent");

        }

    }

    else if(command.starts_with("spelltest ")) {

        auto* player=RE::PlayerCharacter::GetSingleton();

        auto* spell=RE::TESForm::LookupByID<RE::SpellItem>(std::stoul(command.substr(10),nullptr,16));

        if(player&&spell&&!testTrees.empty()) {

            auto tree=testTrees.back();if(!tree||!tree->Get3D()||tree->IsDisabled()) return;

            auto origin=player->GetPosition()+RE::NiPoint3{0,0,100};auto delta=tree->GetPosition()+RE::NiPoint3{0,0,100}-origin;

            if(delta.Length()<1) return;

            const RE::Projectile::ProjectileRot angles{std::atan2(-delta.z,std::hypot(delta.x,delta.y)),std::atan2(delta.x,delta.y)};

            RE::ProjectileHandle projectile;

            RE::Projectile::LaunchSpell(&projectile,player,spell,origin,angles);

            spdlog::info("Native spell fixture: spell={:08X} {}, projectile={}, target={:08X}",spell->GetFormID(),spell->GetName(),projectile.native_handle(),tree->GetFormID());

        }

    }

    else if(command.starts_with("worldtest ")) {

        auto* player=RE::PlayerCharacter::GetSingleton();if(!player||testTrees.empty()) return;

        auto tree=testTrees.back();if(!tree||!tree->Get3D()||tree->IsDisabled()) return;

        const auto kind=command.substr(10);const auto cause=kind=="tree"?timber::world::Cause::Tree:kind=="dragon"?timber::world::Cause::Dragon:kind=="shout"?timber::world::Cause::Shout:timber::world::Cause::Magic;

        spdlog::info("SIMULATED world impact fixture: {}",timber::world::Name(cause));

        static std::uint64_t fixtureToken=0xF000000000000000;

        OnWorldImpact({tree->GetHandle(),player->GetHandle(),tree->GetPosition()+RE::NiPoint3{0,0,100},tree->GetPosition()-player->GetPosition(),cause,10000,++fixtureToken});

    }

    else if(command=="markprobe") timber::marks::Probe();

    else if(command=="notchopposite") {

        auto* player=RE::PlayerCharacter::GetSingleton();

        if(!player||testTrees.empty()||RE::UI::GetSingleton()->GameIsPaused()) return;

        auto tree=testTrees.back();if(!tree||tree->IsDisabled()||!tree->Get3D()) return;

        const auto previous=player->GetPosition();auto offset=previous-tree->GetPosition();offset.z=0;

        if(offset.Length()<60||offset.Length()>400) return;

        auto destination=tree->GetPosition()-offset;destination.z=previous.z+10;

        player->SetPosition(destination,true);

        const auto delta=tree->GetPosition()+RE::NiPoint3{0,0,110}-(destination+RE::NiPoint3{0,0,120});

        player->SetHeading(std::atan2(delta.x,delta.y));player->SetLooking(std::atan2(-delta.z,std::hypot(delta.x,delta.y)));

        RE::PlayerCamera::GetSingleton()->ForceFirstPerson();

        spdlog::info("Opposite-side test: tree={:08X}, playerBefore=({},{},{}), after=({},{},{})",tree->GetFormID(),previous.x,previous.y,previous.z,destination.x,destination.y,destination.z);

    }

    else if(command=="flexdemo") {

        for(auto& cut:active) if(cut.started&&!cut.bending.visuals.empty()) {

            cut.bending.previewUntil=std::chrono::steady_clock::now()+std::chrono::seconds(4);

            cut.bending.previewAngle=.34906585f;break;

        }

    }

    else if(command.starts_with("soundtest ")) {

        if(auto* player=RE::PlayerCharacter::GetSingleton()) {

            const auto cue=command.substr(10)=="impact"?timber::audio::Cue::Impact:command.substr(10)=="break"?timber::audio::Cue::Break:timber::audio::Cue::Fall;

            timber::audio::Play(cue,player,player->GetPosition(),1.f,1500);

        }

    }

    else if(command=="analyze") AnalyzeSelected();

    else if(command.starts_with("fixedheight ")) timber::menu::SetFixedHeight(std::stof(command.substr(12)));

    else if(command.starts_with("testbase ")) {

        const auto id=static_cast<RE::FormID>(std::stoul(command.substr(9),nullptr,16));

        auto* base=RE::TESForm::LookupByID<RE::TESObjectTREE>(id);

        auto* player=RE::PlayerCharacter::GetSingleton();

        if(!base||!player||!player->GetParentCell()||RE::UI::GetSingleton()->GameIsPaused()||pendingTest) return;

        const RE::NiPoint3 angles{0,0,player->GetAngleZ()};

        const float yaw=angles.z,distance=timber::menu::GetSettings().spawnDistance;

        const auto pos=player->GetPosition()+RE::NiPoint3{std::sin(yaw)*distance,std::cos(yaw)*distance,0};

        pendingTest=RE::TESDataHandler::GetSingleton()->CreateReferenceAtLocation(base,pos,angles,player->GetParentCell(),player->GetWorldspace(),nullptr,nullptr,RE::ObjectRefHandle(),true,true).get();

        if(pendingTest) {testTrees.push_back(pendingTest);pendingSince=std::chrono::steady_clock::now();spdlog::info("Catalog test base={:08X} model={}",id,base->GetModel());}

    }

    else if(command=="selftest") SpawnTest();

    else if(command=="selftestleft") SpawnTest(false,-250,350);

    else if(command=="selftestright") SpawnTest(false,250,350);

    else if(command=="firstperson") {

        auto* camera=RE::PlayerCamera::GetSingleton();

        if(camera) {

            if(!diagnosticVanity) diagnosticVanity=camera->allowAutoVanityMode;

            camera->allowAutoVanityMode=false;

            const bool accepted=camera->ForceFirstPerson();

            spdlog::info("Diagnostic first-person camera: accepted={}, first={}, third={}",accepted,camera->IsInFirstPerson(),camera->IsInThirdPerson());

        }

    }

    else if(command.starts_with("interact ")) {

        const auto action=command.substr(9);

        auto* player=RE::PlayerCharacter::GetSingleton();

        if(action=="drop") {

            if(player) if(auto target=WorkTarget(player->GetGrabbedRef().get())) Interact(*target,timber::interaction::Action::Drop);

        } else if(auto target=WorkTarget()) {

            using Action=timber::interaction::Action;

            if(action=="push") Interact(*target,Action::Push);

            else if(action=="limb") Interact(*target,Action::Limb);

            else if(action=="grab") Interact(*target,Action::Grab);

            else if(action=="collect") Interact(*target,Action::CollectWood);

        } else spdlog::info("Diagnostic interaction: no live log under the crosshair");

    }

    else if(command=="shorttest") {

        for(unsigned index=0;index<active.size();++index) if(active[index].upper&&active[index].maxZ-active[index].minZ>110&&SettledLog(active[index])) {

            auto* root=active[index].upper->Get3D();

            Buck(index,root->world.translate+root->world.rotate*RE::NiPoint3{0,0,active[index].minZ+50});break;

        }

    }

    else if(command=="carryfixture") {

        if(!timber::budget::Fits(ReservedBodies(),1,timber::menu::GetSettings().maximumTimberPieces)) return;

        auto found=std::find_if(active.begin(),active.end(),[](const auto& cut){return cut.upper&&!cut.collectible&&cut.maxZ-cut.minZ<=timber::menu::GetSettings().maximumCarryLength+.1f;});

        auto* player=RE::PlayerCharacter::GetSingleton();

        if(player&&found!=active.end()) {

            ActiveCut fixture=*found;fixture.original.reset();fixture.lower.reset();fixture.upper.reset();fixture.crownWatch.reset();fixture.wasGrabbed=false;fixture.harvest={};fixture.wood=0;fixture.material={};fixture.trackedBody=nullptr;fixture.cachedPose=false;fixture.restoredMotion=false;

            fixture.started=false;fixture.group=0;fixture.angularVelocity={};fixture.created=std::chrono::steady_clock::now();fixture.loadRequested=false;fixture.loadState=~0u;fixture.motionSamples=0;

            const RE::NiPoint3 angles{0,0,player->GetAngleZ()};

            const auto position=player->GetPosition()+RE::NiMatrix3(angles)*RE::NiPoint3{0,110,70};

            auto* base=FixtureBase(fixture,found->upper->GetBaseObject());

            fixture.upper=RE::TESDataHandler::GetSingleton()->CreateReferenceAtLocation(base,position,angles,player->GetParentCell(),player->GetWorldspace(),nullptr,nullptr,RE::ObjectRefHandle(),true,true).get();

            if(fixture.upper) {fixture.upper->SetActivationBlocked(false);active.push_back(fixture);spdlog::info("Carry fixture: upper={:08X}, length={}",fixture.upper->GetFormID(),fixture.maxZ-fixture.minZ);}

        }

    }

    else if(command.starts_with("approachwork ")) {

        const auto index=static_cast<unsigned>(std::stoul(command.substr(13)));

        auto* player=RE::PlayerCharacter::GetSingleton();

        if(player&&index<active.size()&&active[index].maxZ-active[index].minZ<=300) if(auto* root=active[index].upper?active[index].upper->Get3D():nullptr) {

            const auto center=root->world*RE::NiPoint3{0,0,(active[index].minZ+active[index].maxZ)*.5f};

            auto offset=player->GetPosition()-center;offset.z=0;

            if(offset.Length()<1) offset={0,1,0};

            offset=offset/offset.Length()*140;offset.z=30;

            player->SetPosition(center+offset,true);

            spdlog::info("Diagnostic approached workpiece {} ({:08X}); material unchanged",index,active[index].upper->GetFormID());

        }

    }

    else if(command=="aimwork") {

        auto* player=RE::PlayerCharacter::GetSingleton();

        if(player) for(auto it=active.rbegin();it!=active.rend();++it) if(it->upper&&!it->collectible) {

            if(auto target=WorkTarget(it->upper.get())) {

                auto eye=player->GetPosition();eye.z+=120;

                const auto delta=target->point-eye;

                player->SetLooking(std::atan2(-delta.z,std::hypot(delta.x,delta.y)));

                player->SetHeading(std::atan2(delta.x,delta.y));

                RE::PlayerCamera::GetSingleton()->ForceFirstPerson();

                spdlog::info("Diagnostic camera aimed at {:08X}; no pick-data override",it->upper->GetFormID());break;

            }

        }

    }

    else if(command=="grabtest") {

        for(auto it=active.rbegin();it!=active.rend();++it) if(it->upper&&!it->collectible&&it->maxZ-it->minZ<=timber::menu::GetSettings().maximumCarryLength+.1f) {

            if(auto target=WorkTarget(it->upper.get())) {

                auto* pick=RE::CrosshairPickData::GetSingleton();

                const auto previousTarget=pick->target,previousGrab=pick->grabPickRef;

                const auto previousPoint=pick->collisionPoint;auto* previousCollider=pick->targetCollider;const auto previousInfo=pick->collisionInfo;

                auto* collision=it->upper->Get3D()->GetCollisionObject();

                pick->target=pick->grabPickRef=target->reference;pick->collisionPoint=target->point;

                pick->targetCollider=collision&&collision->body?collision->body->AsBhkRigidBody():nullptr;pick->collisionInfo=0;

                Interact(*target,timber::interaction::Action::Grab);

                pick->target=previousTarget;pick->grabPickRef=previousGrab;pick->collisionPoint=previousPoint;pick->targetCollider=previousCollider;pick->collisionInfo=previousInfo;

            }

            break;

        }

    }

    else if(command=="droptest") {if(auto* player=RE::PlayerCharacter::GetSingleton()) player->EndGrabObject();}

    else if(command=="pushtest") {

        for(auto& cut:active) if(cut.upper&&!cut.collectible) {if(auto target=WorkTarget(cut.upper.get())) Interact(*target,timber::interaction::Action::Push);break;}

    }

    else if(command.starts_with("bucktest ")) {

        const auto index=static_cast<unsigned>(std::stoul(command.substr(9)));

        if(index<active.size()&&active[index].upper&&active[index].upper->Get3D()) {

            auto* root=active[index].upper->Get3D();

            Buck(index,root->world.translate+root->world.rotate*RE::NiPoint3{0,0,(active[index].minZ+active[index].maxZ)*.5f});

        }

    }

    else if(command.starts_with("limbtest ")) {

        const auto index=static_cast<unsigned>(std::stoul(command.substr(9)));

        if(index<active.size()) for(unsigned sector=0;sector<6;++sector) timber::crown::AxeDamage(active[index].crownWatch,sector,timber::menu::GetSettings().axeBranchDamage);

    }

    else if(command=="collecttest") {

        auto found=std::find_if(active.begin(),active.end(),[](const auto& cut){return cut.upper&&!cut.collectible&&cut.yieldedSectors==63&&cut.maxZ-cut.minZ<=timber::menu::GetSettings().maximumFirewoodLength;});

        if(found!=active.end()) if(auto target=WorkTarget(found->upper.get())) Interact(*target,timber::interaction::Action::Use);

    }

    else if(command=="impacttest"||command=="fracturedrop") {

        if(!timber::budget::Fits(ReservedBodies(),1,timber::menu::GetSettings().maximumTimberPieces)) return;

        auto* player=RE::PlayerCharacter::GetSingleton();

        auto found=std::find_if(active.begin(),active.end(),[](const auto& cut){return cut.upper&&!cut.collectible&&cut.started;});

        if(player&&found!=active.end()&&!RE::UI::GetSingleton()->GameIsPaused()) {

            ActiveCut fixture=*found;fixture.original.reset();fixture.lower.reset();fixture.upper.reset();fixture.crownWatch.reset();fixture.harvest={};fixture.wood=0;fixture.material={};fixture.trackedBody=nullptr;fixture.cachedPose=false;fixture.restoredMotion=false;

            fixture.started=false;fixture.group=0;fixture.angularVelocity={};fixture.created=std::chrono::steady_clock::now();fixture.loadRequested=false;fixture.loadState=~0u;fixture.motionSamples=0;

            fixture.pendingFracture.reset();fixture.stemHealth=1;fixture.inheritMotion=false;fixture.fractureSound=false;

            if(command=="fracturedrop") {fixture.yieldedSectors=63;fixture.healthFractions.fill(0);fixture.restoredMotion=true;fixture.restoredLinear={};}

            const RE::NiPoint3 angles{0,1.5707963f,0};

            RE::NiPoint3 center{0,0,200};

            if(auto* body=PhysicsBody(found->upper.get())) {

                const auto* shape=body->GetShape();

                if(shape&&shape->type==RE::hkpShapeType::kList) shape=static_cast<const RE::hkpListShape*>(shape)->childInfo[0].shape;

                if(shape&&shape->type==RE::hkpShapeType::kCapsule) {

                    const auto* p=reinterpret_cast<const float*>(&static_cast<const RE::hkpCapsuleShape*>(shape)->vertexA.quad);center.x=p[0]*69.99125f;center.y=p[1]*69.99125f;

                }

            }

            const auto position=player->GetPosition()+(command=="fracturedrop"?RE::NiPoint3{1000,0,1600}:RE::NiPoint3{0,0,250})-RE::NiMatrix3(angles)*center;

            auto* base=FixtureBase(fixture,found->upper->GetBaseObject());

            fixture.upper=RE::TESDataHandler::GetSingleton()->CreateReferenceAtLocation(base,position,angles,player->GetParentCell(),player->GetWorldspace(),nullptr,nullptr,RE::ObjectRefHandle(),true,true).get();

            if(fixture.upper) {fixture.upper->SetActivationBlocked(false);active.push_back(fixture);spdlog::info("Native falling fixture: upper={:08X}, fractureDrop={}",fixture.upper->GetFormID(),command=="fracturedrop");}

        }

    }

    else if(command=="attack") {

        auto* player=RE::PlayerCharacter::GetSingleton();

        if(player&&!RE::UI::GetSingleton()->GameIsPaused()) spdlog::info("Diagnostic animation attackStart accepted={}",player->NotifyAnimationGraph("attackStart"));

    }

    else if(command=="hitstatus") {

        spdlog::info("Work pipeline: geometryBusy={}, deferred={}",GeometryBusy(),deferredWork.size());

        auto* player=RE::PlayerCharacter::GetSingleton();

        spdlog::info("{}",timber::hits::Diagnostics());

        if(player) {

            auto* object=player->GetEquippedObject(false);

            spdlog::info("Attack state={} drawn={} rightHand={:08X}",unsigned(player->AsActorState()->GetAttackState()),player->AsActorState()->IsWeaponDrawn(),object?object->GetFormID():0);

            const auto* controls=RE::ControlMap::GetSingleton();

            spdlog::info("Right attack mouse={} keyboard={}",controls->GetMappedKey(RE::UserEvents::GetSingleton()->rightAttack,RE::INPUT_DEVICE::kMouse),controls->GetMappedKey(RE::UserEvents::GetSingleton()->rightAttack,RE::INPUT_DEVICE::kKeyboard));

        }

    }

    else if(command=="standing") SpawnTest(true);

    else if(command.starts_with("standingbase ")) SpawnTest(true,0,0,std::stoul(command.substr(13),nullptr,16));

    else if(command.starts_with("testhits ")) {

        timber::menu::SetHitCounts(std::stoul(command.substr(9)),timber::menu::GetSettings().hitsToBuck);

        spdlog::info("Diagnostic live felling threshold={}; INI unchanged",timber::menu::GetSettings().hitsToFell);

    }

    else if(command=="preparehit"||command=="prepareheighthit") {

        RestoreAll();

        if(command=="preparehit") SpawnTest(true);

        else {

            auto* p=RE::PlayerCharacter::GetSingleton();

            auto* handler=RE::TESDataHandler::GetSingleton();

            auto* base=handler->LookupForm<RE::TESObjectTREE>(0xB8F53,"Skyrim.esm");

            if(p&&p->GetParentCell()&&base&&!RE::UI::GetSingleton()->GameIsPaused()) {

                const float yaw=p->GetAngleZ();const RE::NiPoint3 angles{0,0,yaw};

                const auto position=p->GetPosition()+RE::NiPoint3{std::sin(yaw)*120,std::cos(yaw)*120,250};

                auto fixture=handler->CreateReferenceAtLocation(base,position,angles,p->GetParentCell(),p->GetWorldspace(),nullptr,nullptr,RE::ObjectRefHandle(),true,true).get();

                if(fixture) {testTrees.push_back(fixture);spdlog::info("Height fixture {:08X}: TundraDriftWood01 raised 250 units; origin=({},{},{})",fixture->GetFormID(),position.x,position.y,position.z);}

            }

        }

        auto* player=RE::PlayerCharacter::GetSingleton();

        auto* axe=RE::TESDataHandler::GetSingleton()->LookupForm<RE::TESObjectWEAP>(0x2F2F4,"Skyrim.esm");

        if(player&&axe) {

            player->AddObjectToContainer(axe,nullptr,1,nullptr);

            RE::ActorEquipManager::GetSingleton()->EquipObject(player,axe,nullptr,1,nullptr,false,true,false,true);

            player->DrawWeaponMagicHands(true);

            spdlog::info("Weapon-test woodcutter axe equipped: {:08X}",axe->GetFormID());

        }

    }

    else if(command=="restore") RestoreAll();

    else if(command=="cut") Cut();

    else if(command=="cutnearest") CutNearest();

    else if(command=="menu") timber::menu::Open();

    else if(command=="panel") timber::menu::OpenPanel();

    else if(command=="closemenu") timber::menu::Close();

    else if(command=="menuretest") {timber::menu::Close();DispatchMenuAction(timber::menu::Action::Retest);}

    else if(command=="applyphysics") ApplyPhysics();

    else if(command=="push") {if(auto target=WorkTarget()) Interact(*target,timber::interaction::Action::Push);}

    else if(command=="reloadsettings") timber::menu::Load(dataPath/"SKSE"/"Plugins"/"SkyTimber.ini");

    else if(command=="confirmwarning") {

        if(RE::UI::GetSingleton()->IsMenuOpen(RE::MessageBoxMenu::MENU_NAME)) {

            stateGuard.unlock();
            SKSE::GetTaskInterface()->AddUITask([] {

                auto menu=RE::UI::GetSingleton()->GetMenu<RE::MessageBoxMenu>();

                if(!menu||!menu->uiMovie) return;

                const RE::GFxKeyEvent down{RE::GFxEvent::EventType::kKeyDown,RE::GFxKey::kReturn,13,13,{}};

                const RE::GFxKeyEvent up{RE::GFxEvent::EventType::kKeyUp,RE::GFxKey::kReturn,13,13,{}};

                menu->uiMovie->HandleEvent(down);menu->uiMovie->HandleEvent(up);

                spdlog::info("Sent Scaleform Return to the open message box");

            });

        }

    }

    else if(command=="loadtest"||command=="loadmanual") {

        // Only manual saves in the isolated test profile; never create or

        // overwrite saves, or fall back to another profile/autosave.

        const auto saves=directory.parent_path().parent_path().parent_path()/"profiles"/"SkyTimber - Fast Test"/"saves";

        std::filesystem::path newest;

        std::filesystem::file_time_type newestTime{};

        if(std::filesystem::is_directory(saves)) {

            for(const auto& entry:std::filesystem::directory_iterator(saves)) {

                if(!entry.is_regular_file()||entry.path().extension()!=".ess"||

                   !entry.path().filename().string().starts_with("Save")) continue;

                const auto time=entry.last_write_time();

                if(newest.empty()||time>newestTime) {newest=entry.path();newestTime=time;}

            }

        }

        if(newest.empty()) {spdlog::warn("No manual save in test profile; load cancelled");return;}

        const auto name=newest.stem().string();

        spdlog::info("Loading test-profile manual save: {}",name);

        stateGuard.unlock();RE::BGSSaveLoadManager::GetSingleton()->Load(name.c_str());

    }

    else if(command=="riverwood") {

        auto* player=RE::PlayerCharacter::GetSingleton();

        if(player) spdlog::info("CenterOnCell returned {}",player->CenterOnCell("Riverwood"));

    } else if(command=="status") {

        auto* player=RE::PlayerCharacter::GetSingleton();

        spdlog::info("Status: paused={}, player cell={}, active={}, pending={}",

            RE::UI::GetSingleton()->GameIsPaused(),player&&player->GetParentCell()?player->GetParentCell()->GetFormID():0,

            active.size(),bool(pendingTest));

        const auto settings=timber::menu::GetSettings();

        spdlog::info("Settings: showCollisions={}, hitHeight={}, cutHeight={}, sectorHP={}",settings.showTreeCollisions,settings.useHitHeight,settings.cutHeight,settings.branchSectorHP);

        if(player) spdlog::info("Player position: {},{},{}; angles {},{},{}",player->GetPositionX(),player->GetPositionY(),player->GetPositionZ(),player->GetAngleX(),player->GetAngleY(),player->GetAngleZ());

        if(auto* pick=RE::CrosshairPickData::GetSingleton();pick&&player) {

            const auto point=pick->collisionPoint;

            spdlog::info("Interaction pick: ref={:08X}, raw=({},{},{}), worldDistance={}, activateEnabled={}, player3D={}",

                pick->target?pick->target.get()->GetFormID():0,point.x,point.y,point.z,PickWorldPoint().GetDistance(player->GetPosition()),

                timber::interaction::ActivateEnabled(),bool(player->Get3D()));

        }

        if(player) spdlog::info("Player interaction: health={}, godMode={}, grabbed={:08X}, springs={}, GrabAndThrow={}",

            player->AsActorValueOwner()->GetActorValue(RE::ActorValue::kHealth),RE::PlayerCharacter::IsGodMode(),player->GetGrabbedRef()?player->GetGrabbedRef()->GetFormID():0,

            player->GetPlayerRuntimeData().grabData.grabSpring.size(),timber::interaction::ThrowAvailable());

        if(auto* camera=RE::PlayerCamera::GetSingleton())

            spdlog::info("Camera status: first={}, third={}, enabled={}, vanity={}, root={}",camera->IsInFirstPerson(),camera->IsInThirdPerson(),camera->enabled,camera->allowAutoVanityMode,bool(camera->cameraRoot));

        for(const auto& cut:active) {

            auto* root=cut.upper?cut.upper->Get3D():nullptr;

            auto* collision=root?root->GetCollisionObject():nullptr;

            auto* body=collision&&collision->body?collision->body->AsBhkRigidBody():nullptr;

            auto* havok=body&&body->referencedObject?static_cast<RE::hkpRigidBody*>(body->referencedObject.get()):nullptr;

            auto* cell=cut.upper?cut.upper->GetParentCell():nullptr;

            auto* world=cell?cell->GetbhkWorld():nullptr;

            if(!havok||!havok->world||!world||!root) continue;

            RE::BSWriteLockGuard lock(world->worldLock);

            const auto* shape=havok->GetShape();

            const unsigned shapes=shape&&shape->type==RE::hkpShapeType::kList?

                unsigned(static_cast<const RE::hkpListShape*>(shape)->GetNumChildShapes()):1;

            const auto up=root->world.rotate*RE::NiPoint3{0,0,1};

            spdlog::info("Cut status: upper={:08X}, yielded={}, shapes={}, axialSpin={}, linearSpeed={}, rootZ={}",

                cut.upper->GetFormID(),cut.yieldedSectors,shapes,havok->motion.angularVelocity.Dot3(RE::hkVector4(up)),

                std::sqrt(havok->motion.linearVelocity.Dot3(havok->motion.linearVelocity)),root->world.translate.z);

            spdlog::info("Workpiece {}: length={}, radius={}, wood={}, root=({},{},{}), up=({},{},{}), angularSpeed={}",

                &cut-active.data(),cut.maxZ-cut.minZ,cut.radius,cut.wood,root->world.translate.x,root->world.translate.y,root->world.translate.z,up.x,up.y,up.z,havok->motion.angularVelocity.Length3());

            unsigned limbs=0,hidden=0,dynamic=0;

            if(auto* node=root->AsNode()) for(auto& child:node->GetChildren()) if(child) {

                dynamic+=child->AsDynamicTriShape()!=nullptr;

                const std::string_view name=child->name.c_str()?child->name.c_str():"";

                if(name.starts_with("SkyTimberBranch")||name.starts_with("SkyTimberLimbOnly_")) {++limbs;hidden+=child->GetAppCulled();}

            }

            spdlog::info("Workpiece renderer: ref={:08X}, dynamicShapes={}, limbParts={}, hiddenLimbs={}, activationBlocked={}",cut.upper->GetFormID(),dynamic,limbs,hidden,cut.upper->IsActivationBlocked());

        }

    } else spdlog::warn("Unknown diagnostic command ignored");

#endif

}
timber::ReferenceFrame Frame(RE::NiPoint3 position,RE::NiPoint3 angles) {
    timber::ReferenceFrame result;
    result.origin={position.x,position.y,position.z};
    const RE::NiMatrix3 rotation(angles);
    for(unsigned row=0;row<3;++row)
        for(unsigned col=0;col<3;++col) result.rotation[row][col]=rotation.entry[row][col];
    return result;
}
RE::NiPoint3 Point(nifly::Vector3 p) {return {p.x,p.y,p.z};}

void Notify(const std::string& text) {
    spdlog::info("{}",text);
    timber::menu::Status(text);
    if(timber::menu::GetSettings().showNotifications) RE::SendHUDMessage::ShowHUDMessage(text.c_str());
}
bool WildfireHold(RE::TESObjectREFR* ref) {
    if(!timber::wildfire::Busy(ref)) return false;
    timber::marks::Forget(ref);
    Notify(timber::i18n::Tr("SkyTimber: Wildfire is burning/charring this piece. Wait for its effect to clear before cutting or collecting."));
    return true;
}
void Remove(RE::TESObjectREFR* ref) {
    if(ref) for(auto& cut:active) if(cut.upper.get()==ref) ResetParkour(cut);
    if(!ref) return;
    TetherRevoke(ref);
    timber::marks::Forget(ref);
    if(timber::prompts::OwnsActivation(ref)) timber::prompts::Reset();
    timber::audio::Stop(ref->GetFormID());
    chopProgress.Forget(ref->GetHandle().native_handle());
    notchProgress.Forget(ref->GetHandle().native_handle());
    if(auto* player=RE::PlayerCharacter::GetSingleton();player&&player->GetGrabbedRef().get()==ref) player->EndGrabObject();
    timber::hits::UntrackFelled(ref->GetFormID());
    if(auto* body=PhysicsBody(ref)) timber::crown::Untrack(body);
    for(auto& cut:active) if(cut.upper.get()==ref&&cut.trackedBody) timber::crown::Untrack(cut.trackedBody);
    // Replacement references can attach before Disable's queued scene update.
    // Hide and detach the retired model immediately, so its render/physics
    // cannot overlap the two new pieces during or after that update.
    if(auto* root=ref->Get3D()) {root->SetAppCulled(true);ref->DetachHavok(root);}
    if(!ref->IsDisabled()) ref->Disable();
    if(!ref->IsDeleted()) ref->SetDelete(true);
}
void RestoreAll() {
    std::lock_guard stateGuard(stateMutex);
    if(diagnosticVanity) {
        if(auto* camera=RE::PlayerCamera::GetSingleton()) camera->allowAutoVanityMode=*diagnosticVanity;
        diagnosticVanity.reset();
    }
    timber::marks::Reset();
    timber::audio::Reset();
    ++worldGeneration;deferredWork.clear();
    timber::hits::Reset();
    timber::wildfire::Reset();timber::world::Reset();worldDamage.Reset();windStorm.Reset();
    timber::interaction::Reset();
    timber::prompts::Reset();
    chopProgress.Reset();
    notchProgress.Reset();
    pendingMenuAction.reset();
    for(const auto& tree:forestState.trees) if(!materializedForest.contains(tree.reference))
        if(auto* original=RE::TESForm::LookupByID<RE::TESObjectREFR>(tree.reference))
            if(original->GetBaseObject()&&original->GetBaseObject()->As<RE::TESObjectTREE>()&&!original->extraList.HasType<RE::ExtraAliasInstanceArray>()) original->Enable(false);
    forestState={};materializedForest.clear();failedForest.clear();forestLoaded=false;forestReady=false;
    spdlog::info("Restoring {} cuts and removing {} spawned test trees",active.size(),testTrees.size());
    pendingTest.reset();
    for(auto& cut:active) {
        if(!cut.collectible||!cut.upper||(!cut.upper->IsDisabled()&&!cut.upper->IsDeleted())) Remove(cut.upper.get());
        Remove(cut.lower.get());
        if(cut.original) cut.original->Enable(false);
    }
    active.clear();
    timber::menu::PublishCollisions({});
    for(auto& tree:testTrees) Remove(tree.get());
    testTrees.clear();
    for(auto& creature:testCreatures) Remove(creature.get());
    testCreatures.clear();
    // The forest is empty and usable after this in-game reset.
    forestReady=true;
    PublishMenuState();
}
void RestoreSaved(unsigned generation) {
    std::lock_guard stateGuard(stateMutex);
    if(generation!=worldGeneration.load()) return;
    auto generated=[](RE::FormID id) {
        auto* ref=RE::TESForm::LookupByID<RE::TESObjectREFR>(id);if(!ref||!ref->GetBaseObject()) return;
        auto* first=RE::TESDataHandler::GetSingleton()->LookupForm<RE::TESBoundObject>(0x800,"SkyTimber.esp");
        const auto base=ref->GetBaseObject()->GetFormID();
        if(first&&base>=first->GetFormID()&&base<first->GetFormID()+2*kSlots) Remove(ref);
        else spdlog::warn("Ignored cleanup reference outside SkyTimber namespace: {:08X}",id);
    };
    for(const auto& entry:saved) {
        generated(entry.upper);generated(entry.lower);
        const bool retained=forestLoaded&&std::any_of(forestState.trees.begin(),forestState.trees.end(),[&](const auto& tree){return tree.reference==entry.original;});
        if(!retained) if(auto* original=RE::TESForm::LookupByID<RE::TESObjectREFR>(entry.original))
            if(original->GetBaseObject()&&original->GetBaseObject()->As<RE::TESObjectTREE>()&&!original->extraList.HasType<RE::ExtraAliasInstanceArray>()) original->Enable(false);
    }
    if(!saved.empty()) spdlog::info("Removed serialized runtime references; forest restore queue size={}",forestState.trees.size());
    saved.clear();
    for(auto id:savedTests) if((id>>24)==0xFF) if(auto* ref=RE::TESForm::LookupByID<RE::TESObjectREFR>(id))
        if(ref->GetBaseObject()&&ref->GetBaseObject()->As<RE::TESObjectTREE>()&&!ref->extraList.HasType<RE::ExtraAliasInstanceArray>()) Remove(ref);
    savedTests.clear();
    for(auto& tree:forestState.trees) {tree.lower=0;for(auto& piece:tree.pieces) piece.reference=0;}
    forestReady=true;
}
unsigned HideBranchParts(RE::NiAVObject* root,unsigned mask,bool partial) {
    unsigned hidden=0;
    if(auto* node=root?root->AsNode():nullptr) for(auto& child:node->GetChildren()) {
        if(!child||!child->name.c_str()) continue;
        const std::string_view name(child->name.c_str());
        const bool hide=timber::branches::Classify(name).Hidden(mask,partial);
        if(hide&&!child->GetAppCulled()) {child->SetAppCulled(true);++hidden;}
    }
    return hidden;
}
bool VisibleBranchParts(RE::NiAVObject* root) {
    if(!root||root->GetAppCulled()) return false;
    if(root->name.c_str()&&timber::branches::Classify(root->name.c_str()).Limb()) return true;
    if(auto* node=root->AsNode()) for(auto& child:node->GetChildren()) if(VisibleBranchParts(child.get())) return true;
    return false;
}
void TickCrown(ActiveCut& cut) {
    if(TetherHeld(cut.upper.get())) return; // Geometry and branch retirement wait until release.
    const auto settings=timber::menu::GetSettings();
    if(!cut.crownWatch||RE::UI::GetSingleton()->GameIsPaused()) return;
    timber::crown::Watch::GroundSound sound;
    std::chrono::steady_clock::time_point lastGround;
    {std::lock_guard lock(cut.crownWatch->mutex);sound=cut.crownWatch->groundSound;cut.crownWatch->groundSound={};lastGround=cut.crownWatch->lastTrunkGround;}
    const auto now=std::chrono::steady_clock::now();
    const double audioTime=std::chrono::duration<double>(now.time_since_epoch()).count();
    cut.landingAudio.Observe(audioTime,now-lastGround<std::chrono::milliseconds(120),cut.cachedLinear.z);
    timber::crown::Watch::TrunkHit trunkHit;
    {std::lock_guard lock(cut.crownWatch->mutex);trunkHit=cut.crownWatch->trunkHit;cut.crownWatch->trunkHit={};
        if(trunkHit.speed>0) cut.crownWatch->lastTrunkHit=now;}
    if(settings.impactBreakage&&trunkHit.speed>0&&!cut.woodHinge&&!cut.pendingFracture&&now-cut.startedAt>std::chrono::seconds(2)) {
        auto* player=RE::PlayerCharacter::GetSingleton();auto* root=cut.upper?cut.upper->Get3D():nullptr;
        if(root&&(!player||player->GetGrabbedRef()!=cut.upper)) {
            const auto damage=timber::fracture::Damage(trunkHit.mass,trunkHit.speed,cut.radius,cut.maxZ-cut.minZ,settings.impactBreakSensitivity);
            if(damage>0) {
                cut.stemHealth=std::max(0.f,cut.stemHealth-damage);
                if(cut.stemHealth<=0) {
                    const auto* p=reinterpret_cast<const float*>(&trunkHit.point.quad);
                    const auto local=root->world.Invert()*RE::NiPoint3{p[0]*69.99125f,p[1]*69.99125f,p[2]*69.99125f};
                    cut.pendingFracture=timber::fracture::Height(cut.minZ,cut.maxZ,local.z);
                }
                spdlog::info("Trunk impact damage: ref={:08X}, speed={}, effectiveMass={}, damage={}, remaining={}, pending={}",cut.upper->GetFormID(),trunkHit.speed,trunkHit.mass,damage,cut.stemHealth,cut.pendingFracture.has_value());
            }
        }
    }
    const float gain=timber::feedback::ImpactGain(sound.speed,cut.maxZ-cut.minZ);
    if(gain>0&&cut.landingAudio.Consume(audioTime,sound.speed,cut.maxZ-cut.minZ)) {
        const auto* p=reinterpret_cast<const float*>(&sound.point.quad);
        timber::audio::Play(timber::audio::Cue::Impact,cut.upper.get(),{p[0]*69.99125f,p[1]*69.99125f,p[2]*69.99125f},gain,cut.maxZ-cut.minZ);
    }
    std::vector<timber::crown::Watch::ActorDamage> actors;
    {std::lock_guard lock(cut.crownWatch->mutex);actors.swap(cut.crownWatch->actorDamage);}
    if(settings.treeActorDamage&&!cut.crownWatch->delegateActorDamage) for(const auto& hit:actors) {
        auto reference=hit.actor.get();auto* actor=reference?reference->As<RE::Actor>():nullptr;
        if(!actor||actor->IsDead()||actor->IsGhost()||(actor->IsPlayerRef()&&RE::PlayerCharacter::IsGodMode())) continue;
        const auto before=actor->AsActorValueOwner()->GetActorValue(RE::ActorValue::kHealth);
        // HandleHealthDamage is a post-damage notification, not an HP writer.
        // Use the engine's damage modifier, preserving base/permanent health.
        actor->AsActorValueOwner()->DamageActorValue(RE::ActorValue::kHealth,hit.damage);
        spdlog::info("Tree actor damage: upper={:08X}, actor={:08X}, speed={}, damage={}, health={}->{}",
            cut.upper->GetFormID(),actor->GetFormID(),hit.speed,hit.damage,before,actor->AsActorValueOwner()->GetActorValue(RE::ActorValue::kHealth));
    }
    if(cut.yieldedSectors==0x3fu) return;
    std::array<std::optional<timber::crown::Impact>,timber::crown::sectorCount> impacts;
    std::vector<timber::crown::Watch::Damage> damageEvents;
    {std::lock_guard lock(cut.crownWatch->mutex);impacts=cut.crownWatch->impacts;damageEvents.swap(cut.crownWatch->pendingDamage);}
    unsigned due=0;
    for(unsigned sector=0;sector<impacts.size();++sector) {
        if((cut.yieldedSectors&(1u<<sector))||!impacts[sector]) continue;
        if(std::chrono::duration<float>(std::chrono::steady_clock::now()-impacts[sector]->time).count()>=settings.branchYieldDelay)
            due|=1u<<sector;
    }
    if(!due&&damageEvents.empty()) return;
    auto* root=cut.upper?cut.upper->Get3D():nullptr;
    auto* collision=root?root->GetCollisionObject():nullptr;
    auto* body=collision&&collision->body?collision->body->AsBhkRigidBody():nullptr;
    auto* havok=body&&body->referencedObject?static_cast<RE::hkpRigidBody*>(body->referencedObject.get()):nullptr;
    auto* cell=cut.upper?cut.upper->GetParentCell():nullptr;
    auto* world=cell?cell->GetbhkWorld():nullptr;
    if(!havok||!havok->world||!world) return;
    RE::BSWriteLockGuard lock(world->worldLock);
    for(const auto& damage:damageEvents) {
        // Havok already resolves the rigid contact. Branch bending additionally
        // absorbs a bounded energy budget via an impulse at the actual hit point.
        // Effective mass includes the lever arm and the world inertia tensor.
        const auto velocity=havok->motion.GetPointVelocity(damage.point);
        const float speed=velocity.Length3();float absorbed=0,impulse=0;
        if(std::isfinite(speed)&&speed>1e-4f) {
            const auto direction=velocity/RE::hkVector4(speed);
            float projected=0,inverseEffectiveMass=0;
            havok->motion.GetProjectedPointVelocity(damage.point,direction,projected,inverseEffectiveMass);
            impulse=timber::crown::DampingImpulse(projected,inverseEffectiveMass,damage.energy*settings.branchEnergyAbsorption);
            if(impulse>0) {
                havok->motion.ApplyPointImpulse(direction*RE::hkVector4(-impulse),damage.point);
                absorbed=impulse*projected-.5f*inverseEffectiveMass*impulse*impulse;
            }
        }
        spdlog::info("Crown sector damage: upper={:08X}, sector={}, impactSpeed={}, damage={}, remainingHP={}, energyBudget={}, absorbedEnergy={}, pointImpulse={}",
            cut.upper->GetFormID(),damage.sector,damage.speed,damage.damage,damage.remaining,damage.energy,absorbed,impulse);
    }
    if(!due) return;
    const auto* shape=havok->GetShape();
    // Every generated top owns its compound. Keep shape keys stable; disable the
    // impacted sector's children and let Havok rebuild collision agents/AABBs.
    auto* list=shape&&shape->type==RE::hkpShapeType::kList?const_cast<RE::hkpListShape*>(static_cast<const RE::hkpListShape*>(shape)):nullptr;
    unsigned removed=0;
    for(unsigned key=1;list&&key<unsigned(list->childInfo.size());++key) {
        const unsigned sector=timber::crown::ShapeSector(list->childInfo[key].shape,list->childInfo[0].shape);
        if(sector>=timber::crown::sectorCount||!(due&(1u<<sector))) continue;
        auto& bits=list->enabledChildren[key/32];const auto bit=1u<<(key%32);
        if(!(bits&bit)) continue;
        bits&=~bit;++list->numDisabledChildren;++removed;
    }
    const auto result=removed?havok->UpdateShape(nullptr):RE::hkWorldOperation::Result::kDone;
    cut.brush.Discard(due); // Natural breakage is not a manual harvest reward.
    cut.yieldedSectors|=due;
    if(now-cut.lastBreakSound>std::chrono::milliseconds(350)) {
        timber::audio::Play(timber::audio::Cue::Break,cut.upper.get(),root->world.translate,.65f,cut.maxZ-cut.minZ);
        cut.lastBreakSound=now;
    }
    {std::lock_guard contactLock(cut.crownWatch->mutex);cut.crownWatch->yieldedMask=cut.yieldedSectors;}
    timber::marks::Forget(cut.upper.get()); // Restore original visibility before applying a newly broken limb mask.
    const unsigned hidden=HideBranchParts(root,cut.yieldedSectors,settings.breakBranchVisuals);
    for(unsigned sector=0;sector<impacts.size();++sector) if(due&(1u<<sector)) {
        spdlog::info("Crown sector yielded: upper={:08X}, sector={}, branch={}, impactSpeed={}, removed={}, activeShapes={}, mask={}, result={}, hiddenParts={}",
            cut.upper->GetFormID(),sector,impacts[sector]->branch,impacts[sector]->speed,removed,list?list->GetNumChildShapes():1,cut.yieldedSectors,unsigned(result),hidden);
    }
}
void TickRolling(ActiveCut& cut) {
    if(TetherHeld(cut.upper.get())) return; // The rope owns the applied drive impulse.
    const auto now=std::chrono::steady_clock::now();
    const float dt=cut.rollingTick.time_since_epoch().count()?std::clamp(std::chrono::duration<float>(now-cut.rollingTick).count(),0.f,.05f):0;
    cut.rollingTick=now;
    if(!cut.crownWatch||dt<=0||RE::UI::GetSingleton()->GameIsPaused()) return;
    auto* player=RE::PlayerCharacter::GetSingleton();if(player&&player->GetGrabbedRef()==cut.upper) return;
    {std::lock_guard lock(cut.crownWatch->mutex);if(now-cut.crownWatch->lastTrunkGround>std::chrono::milliseconds(250)) return;}
    auto* root=cut.upper?cut.upper->Get3D():nullptr;auto* body=PhysicsBody(cut.upper.get());
    auto* cell=cut.upper?cut.upper->GetParentCell():nullptr;auto* world=cell?cell->GetbhkWorld():nullptr;
    if(!root||!body||!body->world||!world) return;
    const auto up=root->world.rotate*RE::NiPoint3{0,0,1};if(std::abs(up.z)>=.35f) return;
    const auto settings=timber::menu::GetSettings();if(settings.rollingResistance<=0) return;
    RE::BSWriteLockGuard lock(world->worldLock);
    const auto* v=reinterpret_cast<const float*>(&body->motion.linearVelocity.quad);
    const auto* w=reinterpret_cast<const float*>(&body->motion.angularVelocity.quad);
    const nifly::Vector3 linear{v[0],v[1],v[2]},angular{w[0],w[1],w[2]},axis{up.x,up.y,up.z};
    const auto damped=timber::ResistRolling(linear,angular,axis,settings.rollingResistance,dt*settings.physics.timeFactor);
    body->motion.linearVelocity=RE::hkVector4(Point(damped.linear));body->motion.angularVelocity=RE::hkVector4(Point(damped.angular));
    if(cut.rollingSamples<8&&now-cut.rollingLog>std::chrono::milliseconds(500)&&std::abs(angular.dot(axis))>.02f) {
        cut.rollingLog=now;++cut.rollingSamples;
        spdlog::info("Ground rolling resistance: ref={:08X}, spin={}->{}, speed={}->{}, strength={}",cut.upper->GetFormID(),angular.dot(axis),damped.angular.dot(axis),linear.length(),damped.linear.length(),settings.rollingResistance);
    }
}
void DrawTreeCollisions() {
    std::vector<timber::menu::CollisionLine> lines;
    if(!timber::menu::GetSettings().showTreeCollisions) {timber::menu::PublishCollisions({});return;}
    auto* camera=RE::Main::WorldRootCamera();if(!camera) return;
    auto line=[&](RE::NiPoint3 a,RE::NiPoint3 b,std::uint32_t color) {
        float x1,y1,z1,x2,y2,z2;
        const auto& runtime=camera->GetRuntimeData();const auto& port=camera->GetRuntimeData2().port;
        if(!RE::NiCamera::WorldPtToScreenPt3(runtime.worldToCam,port,a,x1,y1,z1,1e-5f)||
           !RE::NiCamera::WorldPtToScreenPt3(runtime.worldToCam,port,b,x2,y2,z2,1e-5f)||z1<=0||z2<=0) return;
        if(!std::isfinite(x1)||!std::isfinite(y1)||!std::isfinite(x2)||!std::isfinite(y2)) return;
        lines.push_back({x1,1-y1,x2,1-y2,color});
    };
    for(auto& cut:active) {
        auto* root=cut.upper?cut.upper->Get3D():nullptr;
        auto* col=root?root->GetCollisionObject():nullptr;
        auto* body=col&&col->body?col->body->AsBhkRigidBody():nullptr;
        auto* hk=body&&body->referencedObject?static_cast<RE::hkpRigidBody*>(body->referencedObject.get()):nullptr;
        auto* cell=cut.upper?cut.upper->GetParentCell():nullptr;auto* world=cell?cell->GetbhkWorld():nullptr;
        if(!hk||!hk->world||!world||!root) continue;
        if(cut.collisionEdgesPath!=cut.meshPath) {
            cut.collisionEdgesPath=cut.meshPath;cut.collisionEdges.clear();
            try {cut.collisionEdges=timber::collision::ReadHullEdges(dataPath/"meshes"/cut.meshPath);}
            catch(const std::exception& e) {spdlog::warn("Collision overlay unavailable for {}: {}",cut.meshPath,e.what());}
        }
        RE::BSReadLockGuard lock(world->worldLock);
        const auto* shape=hk->GetShape();if(!shape||shape->type!=RE::hkpShapeType::kList) continue;
        const auto* list=static_cast<const RE::hkpListShape*>(shape);
        for(const auto& edge:cut.collisionEdges) {
            if(edge.child>=unsigned(list->childInfo.size())||!(list->enabledChildren[edge.child/32]&(1u<<(edge.child%32)))) continue;
            auto transform=[&](nifly::Vector3 p) {return root->world.translate+root->world.rotate*RE::NiPoint3{p.x,p.y,p.z};};
            line(transform(edge.a),transform(edge.b),0xffffcc40u);
        }
        float maximumHP=100;
        std::array<float,6> hp{};if(cut.crownWatch) {std::lock_guard contactLock(cut.crownWatch->mutex);hp=cut.crownWatch->health;maximumHP=cut.crownWatch->maximumHealth;}
        for(unsigned key=0;key<unsigned(list->childInfo.size());++key) {
            if(!(list->enabledChildren[key/32]&(1u<<(key%32)))) continue;
            const auto* child=list->childInfo[key].shape;if(!child||child->type!=RE::hkpShapeType::kCapsule) continue;
            const auto* cap=static_cast<const RE::hkpCapsuleShape*>(child);
            auto point=[&](const RE::hkVector4& p) {
                const auto* xyz=reinterpret_cast<const float*>(&p.quad);
                return root->world.translate+root->world.rotate*RE::NiPoint3{xyz[0]*69.99125f,xyz[1]*69.99125f,xyz[2]*69.99125f};
            };
            const auto a=point(cap->vertexA),b=point(cap->vertexB);auto axis=b-a;
            if(axis.Length()<1e-4f) continue;axis=axis/axis.Length();
            auto u=axis.Cross(std::abs(axis.z)<.9f?RE::NiPoint3{0,0,1}:RE::NiPoint3{1,0,0});u=u/u.Length();
            const auto v=axis.Cross(u);const float radius=cap->radius*69.99125f;
            const unsigned sector=key?timber::crown::ShapeSector(child,list->childInfo[0].shape):6;
            const std::uint32_t color=key?(sector<6&&hp[sector]<maximumHP*.5f?0xff4080ffu:0xff70ff50u):0xffffcc40u;
            for(unsigned i=0;i<12;++i) {
                const float t=i*6.2831853f/12,next=(i+1)*6.2831853f/12;
                const auto offset=(u*std::cos(t)+v*std::sin(t))*radius;
                const auto nextOffset=(u*std::cos(next)+v*std::sin(next))*radius;
                line(a+offset,a+nextOffset,color);line(b+offset,b+nextOffset,color);
                if(i%3==0) line(a+offset,b+offset,color);
            }
            for(const auto basis:{u,v}) for(unsigned i=0;i<12;++i) {
                const float t=i*3.14159265f/12,next=(i+1)*3.14159265f/12;
                line(a+(basis*std::cos(t)-axis*std::sin(t))*radius,a+(basis*std::cos(next)-axis*std::sin(next))*radius,color);
                line(b+(basis*std::cos(t)+axis*std::sin(t))*radius,b+(basis*std::cos(next)+axis*std::sin(next))*radius,color);
            }
        }
    }
    timber::menu::PublishCollisions(std::move(lines));
}
void TickWoodHinge(ActiveCut& cut) {
    if(!cut.woodHinge) return;
    const auto now=std::chrono::steady_clock::now();
    const float dt=std::clamp(std::chrono::duration<float>(now-cut.hingeTick).count(),0.f,.05f);cut.hingeTick=now;
    if(RE::UI::GetSingleton()->GameIsPaused()) return;
    auto* root=cut.upper?cut.upper->Get3D():nullptr;auto* body=PhysicsBody(cut.upper.get());
    auto* cell=cut.upper?cut.upper->GetParentCell():nullptr;auto* world=cell?cell->GetbhkWorld():nullptr;
    if(!root||!body||!world||dt<=0) return;
    cut.hingeElapsed+=dt;
    const auto up=root->world.rotate*RE::NiPoint3{0,0,1};
    const float tilt=std::acos(std::clamp(up.Dot(cut.hingeUp),-1.f,1.f));
    auto* player=RE::PlayerCharacter::GetSingleton();
    const bool pulled=player&&player->GetGrabbedRef()==cut.upper;
    if(pulled||timber::notch::Release(cut.hingeElapsed,cut.hingeHold,tilt)) {
        cut.woodHinge=false;
        if(cut.maxZ-cut.minZ<300) timber::audio::Play(timber::audio::Cue::Break,cut.upper.get(),cut.hingeAnchor,.65f,cut.maxZ-cut.minZ);
        spdlog::info("Wood hinge released: ref={:08X}, elapsed={}, tilt={}",cut.upper->GetFormID(),cut.hingeElapsed,tilt);return;
    }
    const auto point=root->world.translate+root->world.rotate*cut.hingeLocal;
    const auto error=(point-cut.hingeAnchor)/69.99125f;
    RE::BSWriteLockGuard lock(world->worldLock);
    // A compliant point hinge keeps the cut near its stump without teleporting
    // a dynamic body. Bound each correction and let ground contacts win.
    const std::array<RE::NiPoint3,3> axes{{{1,0,0},{0,1,0},{0,0,1}}};
    for(const auto& axis:axes) {
        float speed=0,inverseMass=0;body->motion.GetProjectedPointVelocity(RE::hkVector4(point/69.99125f),RE::hkVector4(axis),speed,inverseMass);
        if(inverseMass>1e-8f) {
            const float target=timber::notch::PivotSpeed(error.Dot(axis),dt);
            const float impulse=std::clamp((target-speed)/inverseMass,-body->motion.GetMass()*.12f,body->motion.GetMass()*.12f);
            body->motion.ApplyPointImpulse(RE::hkVector4(axis)*RE::hkVector4(impulse),RE::hkVector4(point/69.99125f));
        }
    }
    const auto angular=body->motion.angularVelocity;
    const RE::hkVector4 axis(cut.hingeAxis);
    const float along=std::clamp(angular.Dot3(axis),.01f,.25f);
    const auto constrained=axis*RE::hkVector4(along)+(angular-axis*RE::hkVector4(angular.Dot3(axis)))*RE::hkVector4(std::exp(-12*dt));
    body->motion.angularVelocity=constrained;
}
void Tick() {
    std::lock_guard stateGuard(stateMutex);
    if(timber::compat::parkourEnabled&&!RE::UI::GetSingleton()->GameIsPaused()) {
        static auto last=std::chrono::steady_clock::time_point{};const auto now=std::chrono::steady_clock::now();
        if(now-last>=std::chrono::milliseconds(150)) {last=now;for(auto& cut:active) TickParkour(cut);}
    }
    TetherAdvance();
    // Enforce the same limit for vanilla and external grab initiation. Checking
    // only our menu action allows another input path to lift an entire tree.
    if(auto* player=RE::PlayerCharacter::GetSingleton();player&&!RE::UI::GetSingleton()->GameIsPaused()) {
        auto grabbed=player->GetGrabbedRef();
        if(grabbed) for(const auto& cut:active) if(cut.upper==grabbed&&!cut.collectible&&
            !timber::work::Carry(cut.maxZ-cut.minZ,timber::menu::GetSettings().maximumCarryLength)) {
            player->EndGrabObject();
            static auto lastNotice=std::chrono::steady_clock::time_point{};
            const auto now=std::chrono::steady_clock::now();
            if(now-lastNotice>std::chrono::seconds(2)) {
                lastNotice=now;Notify(timber::i18n::Tr("SkyTimber: piece too long to carry; cut it shorter or push it."));
                spdlog::info("Rejected external timber grab: ref={:08X}, length={}",grabbed->GetFormID(),cut.maxZ-cut.minZ);
            }
            break;
        }
    }
    timber::audio::Tick();
    timber::marks::Tick();
    PumpGeometry();
    ProcessDeferredWork();
    timber::world::Tick(!GeometryBusy()&&deferredWork.empty());
    timber::prompts::Tick();
    static auto characterScan=std::chrono::steady_clock::time_point{};
    if(!active.empty()&&!RE::UI::GetSingleton()->GameIsPaused()&&std::chrono::steady_clock::now()-characterScan>std::chrono::milliseconds(500)) {
        characterScan=std::chrono::steady_clock::now();timber::crown::TrackCharacters();
    }
    for(auto it=active.begin();it!=active.end();) {
        UpdateCharred(*it);it->lowerVisibility.Update(it->lower.get());it->upperVisibility.Update(it->upper.get());
        if(it->collectible&&it->upper&&(it->upper->IsDisabled()||it->upper->IsDeleted())) it->upper.reset();
        if(!it->upper||it->collectible) {++it;continue;}
        auto* liveRoot=it->upper->Get3D();auto* liveBody=PhysicsBody(it->upper.get());
        const bool detached=it->started&&(!liveRoot||liveBody!=it->trackedBody);
        if(liveRoot&&!detached&&!it->recreateOnAttach) {
            it->cachedPosition=liveRoot->world.translate;liveRoot->world.rotate.ToEulerAnglesXYZ(it->cachedRotation);it->cachedPose=true;
            auto* cell=it->upper->GetParentCell();auto* world=cell?cell->GetbhkWorld():nullptr;
            if(liveBody&&world) {RE::BSReadLockGuard lock(world->worldLock);
                const auto* v=reinterpret_cast<const float*>(&liveBody->motion.linearVelocity.quad);const auto* w=reinterpret_cast<const float*>(&liveBody->motion.angularVelocity.quad);
                it->cachedLinear={v[0],v[1],v[2]};it->cachedAngular={w[0],w[1],w[2]};
            }
        }
        if(detached) {
            timber::audio::Stop(it->upper->GetFormID());it->bending={};
            if(it->crownWatch) {std::lock_guard lock(it->crownWatch->mutex);for(unsigned i=0;i<6;++i) it->healthFractions[i]=std::clamp(it->crownWatch->health[i]/std::max(.001f,it->crownWatch->maximumHealth),0.f,1.f);}
            if(it->trackedBody) timber::crown::Untrack(it->trackedBody);it->trackedBody=nullptr;it->crownWatch.reset();
            it->started=false;it->restoredMotion=true;it->angularVelocity=it->cachedAngular;it->restoredLinear=it->cachedLinear;
            it->created=std::chrono::steady_clock::now();it->loadRequested=false;it->recreateOnAttach=it->cachedPose;
        }
        auto* parentCell=it->upper->GetParentCell();
        if(it->recreateOnAttach) parentCell=AttachedCell(Stored(it->cachedPosition),it->upper->GetWorldspace()?it->upper->GetWorldspace()->GetFormID():0,parentCell?parentCell->GetFormID():0);
        if(!liveRoot&&(!parentCell||!parentCell->IsAttached())) {it->created=std::chrono::steady_clock::now();++it;continue;}
        if(it->recreateOnAttach&&parentCell&&parentCell->IsAttached()) {
            auto previous=it->upper;
            auto replacement=RE::TESDataHandler::GetSingleton()->CreateReferenceAtLocation(previous->GetBaseObject(),it->cachedPosition,it->cachedRotation,parentCell,previous->GetWorldspace(),nullptr,nullptr,RE::ObjectRefHandle(),true,true).get();
            if(replacement) {
                Remove(previous.get());it->upper=replacement;it->upper->SetActivationBlocked(false);it->recreateOnAttach=false;
                it->created=std::chrono::steady_clock::now();it->loadState=~0u;
            } else {it->recreateOnAttach=false;harvestLedger.Block();Notify(timber::i18n::Tr("SkyTimber: cell-reattach recreation failed; existing body retained and collection blocked."));}
            ++it;continue;
        }
        if(it->started) {
            TickWoodHinge(*it);
            if(!it->fallSoundPlayed&&!it->restoredMotion&&liveRoot&&!RE::UI::GetSingleton()->GameIsPaused()&&
               timber::feedback::FallAudioReady((liveRoot->world.rotate*RE::NiPoint3{0,0,1}).Dot(it->initialUp),it->maxZ-it->minZ,!it->woodHinge)&&
               std::chrono::steady_clock::now()-it->fallSoundAttempt>=std::chrono::milliseconds(250)) {
                it->fallSoundAttempt=std::chrono::steady_clock::now();
                const auto crackPoint=liveRoot->world.translate+liveRoot->world.rotate*it->hingeLocal;
                it->fallSoundPlayed=timber::audio::Play(timber::audio::Cue::Fall,it->upper.get(),crackPoint,1.f,it->maxZ-it->minZ,it->radius);
            }
            TickCrown(*it);
            TickRolling(*it);
            auto* physics=PhysicsBody(it->upper.get());
            auto* player=RE::PlayerCharacter::GetSingleton();
            const bool grabbed=player&&player->GetGrabbedRef()==it->upper;
            if(grabbed) {it->wasGrabbed=true;if(it->crownWatch) it->crownWatch->delegateActorDamage=true;}
            else if(it->wasGrabbed) {
                it->upper->SetActivationBlocked(false);
                if(physics&&it->carriedMass>0) {
                    if(auto* cell=it->upper->GetParentCell()) if(auto* world=cell->GetbhkWorld()) {
                        RE::BSWriteLockGuard lock(world->worldLock);physics->motion.SetMass(it->carriedMass);it->carriedMass=0;
                    }
                }
                if(!timber::interaction::ThrowAvailable()||(physics&&physics->motion.linearVelocity.Length3()<.1f&&physics->motion.angularVelocity.Length3()<.1f)) {
                    it->wasGrabbed=false;if(it->crownWatch) it->crownWatch->delegateActorDamage=false;
                }
            }
            if(it->motionSamples<8 && !RE::UI::GetSingleton()->GameIsPaused() &&
               std::chrono::steady_clock::now()-it->startedAt>std::chrono::seconds(2*(it->motionSamples+1))) {
                if(auto* node=it->upper?it->upper->Get3D():nullptr) {
                    const auto currentUp=node->world.rotate*RE::NiPoint3{0,0,1};
                    const float movement=node->world.translate.GetDistance(it->initialPosition);
                    const float alignment=currentUp.Dot(it->initialUp);
                    const float degrees=std::acos(std::clamp(alignment,-1.f,1.f))*57.29578f;
                    auto* collision=node->GetCollisionObject();
                    auto* body=collision&&collision->body?collision->body->AsBhkRigidBody():nullptr;
                    auto* havok=body&&body->referencedObject?static_cast<RE::hkpRigidBody*>(body->referencedObject.get()):nullptr;
                    const float twist=havok?havok->motion.angularVelocity.Dot3(RE::hkVector4(currentUp)):0;
                    spdlog::info("Physics sample {}: upper={:08X}, displacement={}, orientation dot={}, tiltDeg={}, axialSpin={}",
                        ++it->motionSamples,it->upper->GetFormID(),movement,alignment,degrees,twist);
                } else it->motionSamples=8;
            }
            ++it;continue;
        }
        auto* lower3D=it->lower?it->lower->Get3D():nullptr;
        auto* upper3D=it->upper?it->upper->Get3D():nullptr;
        auto* collision=upper3D?upper3D->GetCollisionObject():nullptr;
        auto* body=collision&&collision->body?collision->body->AsBhkRigidBody():nullptr;
        auto* havok=body&&body->referencedObject?static_cast<RE::hkpRigidBody*>(body->referencedObject.get()):nullptr;
        auto* cell=it->upper?it->upper->GetParentCell():nullptr;
        auto* world=cell?cell->GetbhkWorld():nullptr;
        const unsigned state=unsigned(lower3D!=nullptr)|(unsigned(upper3D!=nullptr)<<1)|
            (unsigned(collision!=nullptr)<<2)|(unsigned(body!=nullptr)<<3)|
            (unsigned(havok!=nullptr)<<4)|(unsigned(havok&&havok->world)<<5)|(unsigned(world!=nullptr)<<6);
        if(state!=it->loadState) {
            it->loadState=state;
            spdlog::info("Load state: lower3D={}, upper3D={}, collision={}, body={}, havok={}, attached={}, cellWorld={}, disabled={}/{}",
                bool(lower3D),bool(upper3D),bool(collision),bool(body),bool(havok),bool(havok&&havok->world),bool(world),it->lower&&it->lower->IsDisabled(),it->upper->IsDisabled());
        }
        if(!it->loadRequested&&(!lower3D||!upper3D)&&std::chrono::steady_clock::now()-it->created>std::chrono::seconds(2)) {
            it->loadRequested=true;
            for(auto* ref:{it->lower.get(),it->upper.get()}) {
                if(!ref||ref->Get3D()) continue;
                RE::NiPointer<RE::NiAVObject> model{ref->Load3D(false)};
                spdlog::info("Explicit Load3D {:08X}: returned={}, assigned={}",ref->GetFormID(),bool(model),bool(ref->Get3D()));
                if(model&&!ref->Get3D()) ref->Set3D(model.get());
            }
        }
        if((!it->lower||lower3D)&&body&&havok&&havok->world&&world) {
            // Set the initial spin once. Havok controls the rest of the fall.
            RE::BSWriteLockGuard lock(world->worldLock);
            // Skyrim's NIF loader resets timeFactor to 1 on this runtime.
            // Apply the per-body value after the actual motion exists.
            havok->motion.motionState.timeFactor=timber::menu::GetSettings().physics.timeFactor;
            body->SetAngularVelocity(RE::hkVector4(it->angularVelocity));
            const auto* com=reinterpret_cast<const float*>(&havok->motion.motionState.sweptTransform.centerOfMassLocal.quad);
            const auto up=upper3D->world.rotate*RE::NiPoint3{0,0,1};
            auto linear=it->restoredMotion?nifly::Vector3{it->restoredLinear.x,it->restoredLinear.y,it->restoredLinear.z}:
                timber::PivotLinearVelocity({it->angularVelocity.x,it->angularVelocity.y,it->angularVelocity.z},{up.x,up.y,up.z},com[2]);
            if(it->inheritMotion) {
                const auto* center=reinterpret_cast<const float*>(&havok->motion.motionState.sweptTransform.centerOfMass1.quad);
                const RE::NiPoint3 delta{center[0]-it->inheritedCOM.x,center[1]-it->inheritedCOM.y,center[2]-it->inheritedCOM.z};
                const auto velocity=it->restoredLinear+it->angularVelocity.Cross(delta);
                linear={velocity.x,velocity.y,velocity.z};it->inheritMotion=false;
            }
            body->SetLinearVelocity(RE::hkVector4(Point(linear)));
            spdlog::info("Initial pivot velocity: angular=({},{},{}), linear=({},{},{}), COM height={}",it->angularVelocity.x,it->angularVelocity.y,it->angularVelocity.z,linear.x,linear.y,linear.z,com[2]);
            it->started=true;
            it->startedAt=std::chrono::steady_clock::now();
            if(it->fractureSound) {timber::audio::Play(timber::audio::Cue::Break,it->upper.get(),upper3D->world.translate,.9f,it->maxZ-it->minZ);it->fractureSound=false;}
            it->initialPosition=upper3D->world.translate;
            it->initialUp=upper3D->world.rotate*RE::NiPoint3{0,0,1};
            if(it->woodHinge&&!it->restoredMotion) {
                it->hingeAnchor=upper3D->world.translate+upper3D->world.rotate*it->hingeLocal;
                it->hingeUp=it->initialUp;it->hingeTick=std::chrono::steady_clock::now();
                it->hingeAxis=it->angularVelocity/it->angularVelocity.Length();
                spdlog::info("Wood hinge engaged: ref={:08X}, hold={}",it->upper->GetFormID(),it->hingeHold);
            } else it->woodHinge=false;
            // A short, bare segment has nothing to clear. It must not inherit
            // an uncleared crown state from the full tree it was cut from.
            if(!VisibleBranchParts(upper3D)) {it->yieldedSectors=63;it->brush.Discard(63);}
            it->crownWatch=timber::crown::Track(havok,it->maxZ-it->minZ,it->radius,it->yieldedSectors);
            it->trackedBody=havok;
            timber::bending::Attach(it->bending,upper3D,havok);
            it->landingAudio.armed=!it->restoredMotion&&!it->fallSoundPlayed;
            if(it->restoredMotion&&it->yieldedSectors) {
                auto* shape=havok->GetShape();
                if(shape&&shape->type==RE::hkpShapeType::kList) {
                    auto* list=const_cast<RE::hkpListShape*>(static_cast<const RE::hkpListShape*>(shape));unsigned removed=0;
                    for(unsigned key=1;key<unsigned(list->childInfo.size());++key) {
                        const auto sector=timber::crown::ShapeSector(list->childInfo[key].shape,list->childInfo[0].shape);
                        auto& bits=list->enabledChildren[key/32];const auto bit=1u<<(key%32);
                        if(sector<6&&(it->yieldedSectors&(1u<<sector))&&(bits&bit)) {bits&=~bit;++list->numDisabledChildren;++removed;}
                    }
                    if(removed) havok->UpdateShape(nullptr);
                }
            }
            for(unsigned sector=0;sector<6;++sector) it->crownWatch->health[sector]*=it->healthFractions[sector];
            for(unsigned sector=0;sector<6;++sector) if(it->crownWatch->health[sector]<=0&&!(it->crownWatch->yieldedMask&(1u<<sector)))
                timber::crown::AxeDamage(it->crownWatch,sector,1);
            it->yieldedSectors=it->crownWatch->yieldedMask;
            HideBranchParts(upper3D,it->yieldedSectors,timber::menu::GetSettings().breakBranchVisuals);
            timber::hits::TrackFelled(it->upper->GetFormID());
            spdlog::info("Branch durability: health={}, minimumImpactSpeed={}, length={}, radius={}",it->crownWatch->maximumHealth,it->crownWatch->minimumImpactSpeed,it->maxZ-it->minZ,it->radius);
            spdlog::info("Havok body attached to world, upper {:08X}, mass={}, timeFactor={}, maxAngularCode={}",it->upper->GetFormID(),havok->motion.GetMass(),float(havok->motion.motionState.timeFactor),havok->motion.motionState.maxAngularVelocity.value);
        } else if(std::chrono::steady_clock::now()-it->created>std::chrono::seconds(10)) {
            const auto group=it->group;
            if(group) {
                RollBackForestGroup(group);
                it=active.begin();
            } else {Remove(it->upper.get());Remove(it->lower.get());it=active.erase(it);}
            Notify(timber::i18n::Tr("SkyTimber: model/physics did not load; original tree restored."));
            continue;
        }
        ++it;
    }
    ProcessFractures();
    if(pendingTest) {
        if(pendingTest->Is3DLoaded()) {
            auto tree=pendingTest; pendingTest.reset();
            try {Cut(tree);} catch(const std::exception& e) {Notify(std::string(timber::i18n::Tr("SkyTimber test: "))+e.what());}
        } else if(std::chrono::steady_clock::now()-pendingSince>std::chrono::seconds(10)) {
            pendingTest.reset();Notify(timber::i18n::Tr("SkyTimber: test tree did not load; see log."));
        }
    }
    DrawTreeCollisions();
}
bool Supported(RE::TESObjectREFR* ref) {
    auto* tree=ref&&ref->GetBaseObject()?ref->GetBaseObject()->As<RE::TESObjectTREE>():nullptr;
    const auto* model=tree?tree->GetModel():nullptr;
    return ref&&!ref->IsDisabled()&&ref->Is3DLoaded()&&model&&timber::targets::TreeModel(model);
}
RE::NiPointer<RE::TESObjectREFR> TargetTree(bool& aimed) {
    aimed=false;
    auto* player=RE::PlayerCharacter::GetSingleton();
    if(!player||!player->GetParentCell()||RE::UI::GetSingleton()->IsMenuOpen(RE::LoadingMenu::MENU_NAME)) return {};
    auto* pick=RE::CrosshairPickData::GetSingleton();
    RE::NiPointer<RE::TESObjectREFR> tree=pick?pick->target.get():nullptr;
    if(!Supported(tree.get())&&!OwnedLog(tree.get())&&!(tree&&tree->As<RE::Actor>())&&pick&&pick->targetCollider&&AuthoriaIsRigidBody(pick->targetCollider)&&pick->targetCollider->referencedObject) { // Authoria 2026-12-10: never read an actor's controller as a rigid body
        // Non-activatable TREE objects may only be present in the collider pick.
        auto* body=static_cast<RE::hkpWorldObject*>(pick->targetCollider->referencedObject.get());
        tree.reset(body->GetUserData());
    }
    aimed=Supported(tree.get())||OwnedLog(tree.get());
    if(!aimed) tree=RE::Console::GetSelectedRef();
    return Supported(tree.get())||OwnedLog(tree.get())?tree:nullptr;
}
void PublishMenuState() {
    std::lock_guard stateGuard(stateMutex);
    timber::menu::State state;
    bool aimed=false;auto tree=TargetTree(aimed);
    if(tree) state.selected=std::format("Selected {:08X} / base {:08X} | {}",tree->GetFormID(),tree->GetBaseObject()->GetFormID(),OwnedLog(tree.get())?"Felled log":tree->GetBaseObject()->As<RE::TESObjectTREE>()->GetModel());
    if(tree) {
        const auto settings=timber::menu::GetSettings();const auto required=OwnedLog(tree.get())?settings.hitsToBuck:settings.hitsToFell;
        state.chopProgress=std::format("Selected trunk hits: {} / {}",std::min(chopProgress.Hits(tree->GetHandle().native_handle()),required),required);
    }
    state.lastHeight=lastHeight;state.modelAnalysis=modelAnalysis;state.lastTree=lastTreeDescription;state.active=static_cast<unsigned>(active.size());
    if(harvestLedger.Blocked()) {
        const bool canUnlock=forestReady&&harvestLedger.CanUnlock();
        state.harvestRecovery=canUnlock?timber::menu::HarvestRecovery::Available:timber::menu::HarvestRecovery::Unavailable;
    }
    else if(tree&&OwnedLog(tree.get())) {
        const auto cut=std::find_if(active.begin(),active.end(),[&](const auto& c){return c.upper==tree;});
        if(cut!=active.end()) {
            const auto remaining=cut->harvest.Tracked()?harvestLedger.Remaining(cut->harvest):std::optional<unsigned>{cut->wood};
            if(cut->charred||cut->delivery.Active()) {
                const bool logs=cut->delivery.Active()?cut->delivery.mode==timber::charred::Mode::TreeLog:timber::woodcutting::TreeLog()!=nullptr;
                const auto yield=cut->delivery.Active()?timber::charred::Yield{cut->delivery.wood,cut->delivery.coal}:logs?timber::charred::TreeLog(forestState.charredLogPhase):timber::charred::Firewood(cut->material);
                state.harvestStatus=std::format("{}: {} {} + {} Charcoal | Brushwood pending: {}",cut->charred?"Charred piece":"Pending collection",yield.wood,logs?"Tree Log":"Firewood",yield.coal,cut->brush.pending);
            } else if(remaining) state.harvestStatus=std::format("This piece: {} Firewood | Source tree allowance remaining: {}",std::min(cut->wood,*remaining),*remaining);
        }
    }
    state.remaining=modelSlots.Remaining();
    state.hitSource=timber::hits::Available()?"Weapon impact: Precision contact listener ready":"Weapon impact unavailable: enable Precision and restart";
    if(!active.empty()&&active.back().crownWatch) {
        auto watch=active.back().crownWatch;std::lock_guard lock(watch->mutex);
        const auto& hp=watch->health;
        state.crownHealth=std::format("Last crown HP: {:.0f} / {:.0f} / {:.0f} / {:.0f} / {:.0f} / {:.0f}",hp[0],hp[1],hp[2],hp[3],hp[4],hp[5]);
    }
    timber::menu::Publish(std::move(state));
}
void ApplyPhysics(bool push) {
    std::lock_guard stateGuard(stateMutex);
    const auto settings=timber::menu::GetSettings();unsigned count=0;
    for(auto& cut:active) {
        if(cut.collectible||TetherHeld(cut.upper.get())) continue;
        if(auto* player=RE::PlayerCharacter::GetSingleton();player&&player->GetGrabbedRef()==cut.upper) continue;
        auto* root=cut.upper?cut.upper->Get3D():nullptr;
        auto* col=root?root->GetCollisionObject():nullptr;
        auto* body=col&&col->body?col->body->AsBhkRigidBody():nullptr;
        auto* havok=body&&body->referencedObject?static_cast<RE::hkpRigidBody*>(body->referencedObject.get()):nullptr;
        auto* cell=cut.upper?cut.upper->GetParentCell():nullptr;
        auto* world=cell?cell->GetbhkWorld():nullptr;
        if(!havok||!havok->world||!world) continue;
        RE::BSWriteLockGuard lock(world->worldLock);
        auto& motion=havok->motion;
        const float oldMass=motion.GetMass();
        if(oldMass<=0) continue;
        auto* inverse=reinterpret_cast<float*>(&motion.inertiaAndMassInv.quad);
        const float mass=std::max(1.f,settings.physics.mass*cut.massFactor);
        for(unsigned i=0;i<3;++i) inverse[i]*=oldMass/mass;
        motion.SetMass(mass);
        if(cut.crownWatch) {
            std::lock_guard contactLock(cut.crownWatch->mutex);auto& watch=*cut.crownWatch;
            const float hp=settings.branchSectorHP*(settings.scaleBranchHP?timber::crown::HealthScale(cut.maxZ-cut.minZ,cut.radius):1.f);
            for(auto& health:watch.health) health*=hp/std::max(.001f,watch.maximumHealth);
            watch.maximumHealth=hp;watch.minimumImpactSpeed=settings.branchMinimumImpactSpeed*(settings.scaleBranchHP?timber::crown::ImpactSpeedScale(cut.maxZ-cut.minZ):1.f);
        }
        motion.motionState.linearDamping=settings.physics.linearDamping;
        motion.motionState.angularDamping=settings.physics.angularDamping;
        motion.motionState.timeFactor=settings.physics.timeFactor;
        // Havok stores a table index here, not IEEE float. Use its native
        // converter (also used by Precision) rather than inventing an encoding.
        using Convert=RE::hkUFloat8* (*)(RE::hkUFloat8&,const float&);
        REL::Relocation<Convert>{REL::RelocationID(56679,57086)}(motion.motionState.maxAngularVelocity,settings.physics.maxAngularSpeed);
        if(push) {
            const auto* player=RE::PlayerCharacter::GetSingleton();
            const auto p=player?player->GetPosition():root->world.translate;
            RE::NiPoint3 angles{};root->world.rotate.ToEulerAnglesXYZ(angles);
            const auto velocity=Frame(root->world.translate,angles).ToppleVelocity({p.x,p.y,p.z})*(settings.toppleSpeed/.18f);
            body->SetAngularVelocity(RE::hkVector4(Point(velocity)));
        }
        ++count;
        spdlog::info("Applied live physics {:08X}: mass={}, damping={}/{}, timeFactor={}, maxAngularCode={}, push={}",cut.upper->GetFormID(),motion.GetMass(),float(motion.motionState.linearDamping),float(motion.motionState.angularDamping),float(motion.motionState.timeFactor),motion.motionState.maxAngularVelocity.value,push);
    }
    timber::menu::Status(timber::i18n::Format("Physics applied to {} cut trees",count));
}
void DispatchMenuAction(timber::menu::Action action) {
    const bool physics=action==timber::menu::Action::ApplyPhysics;
    if(physics&&physicsQueued.exchange(true)) return;
    const auto epoch=worldGeneration.load();
    SKSE::GetTaskInterface()->AddTask([action,physics,epoch] {
        try {
            if((action==timber::menu::Action::Cut||action==timber::menu::Action::Spawn||action==timber::menu::Action::Standing||action==timber::menu::Action::Retest)&&RE::UI::GetSingleton()->GameIsPaused()) {
                pendingMenuAction=action;timber::menu::Status(timber::i18n::Tr("Waiting for the game to resume"));return;
            }
            switch(action) {
            case timber::menu::Action::UnlockHarvest: {
                std::lock_guard stateGuard(stateMutex);
                if(epoch==worldGeneration.load()&&forestReady&&harvestLedger.Unlock())
                    Notify(timber::i18n::Tr("SkyTimber: wood collection unlocked. Save in a new slot."));
                break;
            }
            case timber::menu::Action::Analyze:AnalyzeSelected();break;
            case timber::menu::Action::Cut:Cut();break;
            case timber::menu::Action::Spawn:SpawnTest();break;
            case timber::menu::Action::Standing:SpawnTest(true);break;
            case timber::menu::Action::Restore:RestoreAll();Notify(timber::i18n::Tr("SkyTimber: original trees restored."));break;
            case timber::menu::Action::Retest:RestoreAll();SpawnTest();break;
            case timber::menu::Action::ApplyPhysics:ApplyPhysics();break;
            case timber::menu::Action::ProbeAudio:timber::audio::Probe();timber::menu::Status(timber::i18n::Tr("Audio / water state recorded in SkyTimber.log"));break;
            case timber::menu::Action::Push:if(auto target=WorkTarget()) Interact(*target,timber::interaction::Action::Push);break;
            }
        } catch(const std::exception& e) {Notify(std::string(timber::i18n::Tr("SkyTimber menu: "))+e.what());}
        if(physics) physicsQueued=false;
        PublishMenuState();
    });
}
void CutNearest(bool forestFixture) {
    auto* player=RE::PlayerCharacter::GetSingleton();if(!player) return;
    const float radius=forestFixture?2500.f:1000.f;
    RE::NiPointer<RE::TESObjectREFR> nearest;float distance=radius;
    const auto inspect=[&](RE::TESObjectREFR* ref) {
        if(!Supported(ref)) return RE::BSContainer::ForEachResult::kContinue;
        if(forestFixture) {
            auto* base=ref->GetBaseObject()->As<RE::TESObjectTREE>();
            if(!base||!base->GetModel()) return RE::BSContainer::ForEachResult::kContinue;
            std::string path=base->GetModel();
            for(auto& c:path) {
                if(c=='/') c='\\';
                else if(c>='A'&&c<='Z') c=char(c-'A'+'a');
            }
            if(!path.starts_with("landscape\\trees\\treepineforest"))
                return RE::BSContainer::ForEachResult::kContinue;
        }
        if(!ProtectedReason(ref).empty()) return RE::BSContainer::ForEachResult::kContinue;
        const auto candidate=ref->GetPosition().GetDistance(player->GetPosition());
        if(candidate<distance) {nearest.reset(ref);distance=candidate;}
        return RE::BSContainer::ForEachResult::kContinue;
    };
    auto* originCell=player->GetParentCell();
    if(!originCell) return;
    originCell->ForEachReferenceInRange(player->GetPosition(),radius,inspect);
    // TES::ForEachReferenceInRange also reads TES::worldSpace, whose layout
    // differs on this runtime. Only inspect attached grid cells here; never
    // follow the obsolete global world-space member to GetSkyCell().
    if(originCell->IsExteriorCell()) {
        auto* grid=RE::TES::GetSingleton()->gridCells;
        if(grid&&grid->length>0&&grid->length<=9) {
            for(unsigned x=0;x<grid->length;++x) for(unsigned y=0;y<grid->length;++y) {
                auto* cell=grid->GetCell(x,y);
                if(cell&&cell!=originCell&&cell->IsAttached()) cell->ForEachReferenceInRange(player->GetPosition(),radius,inspect);
            }
        }
    }
    if(nearest) {
#ifdef SKYTIMBER_DEVTOOLS
        // The second forest test tree can lie beyond the player's manual cut range.
        if(forestFixture&&!forestState.trees.empty()) {Cut(nearest,{},timber::FallCause::Magic);return;}
#endif
        Cut(nearest);
    } else Notify(timber::i18n::Tr("SkyTimber: no supported loaded tree within 1000 units."));
}
std::filesystem::path WriteResourceCopy(const std::string& model,const std::filesystem::path& path) {
    RE::BSResourceNiBinaryStream stream("meshes\\"+model);
    if(!stream.good()||!stream.stream||stream.stream->totalSize==0||stream.stream->totalSize>32*1024*1024)
        throw std::runtime_error("Cannot read source model through Skyrim resource system");
    std::vector<char> bytes(stream.stream->totalSize);
    if(!stream.read(bytes.data(),static_cast<std::uint32_t>(bytes.size())))
        throw std::runtime_error("Source model read failed");
    std::filesystem::create_directories(path.parent_path());
    std::ofstream file(path,std::ios::binary);
    file.write(bytes.data(),static_cast<std::streamsize>(bytes.size()));
    if(!file) throw std::runtime_error("Cannot write source cache");
    return path;
}
std::filesystem::path CopyResource(const std::string& model,unsigned slot) {
    return WriteResourceCopy(model,dataPath/"SKSE"/"Plugins"/"SkyTimber"/"cache"/session/std::format("source{:02}.nif",slot));
}
std::string ProtectedReason(RE::TESObjectREFR* ref,bool restoring) {
    if(!ref) return timber::i18n::Tr("No tree selected");
    if(!restoring&&failedForest.contains(ref->GetFormID())) return timber::i18n::Tr("Protected: saved tree source changed; use another tree");
    // Existing journal entries must restore even if the opt-in was turned off.
    const bool own=std::any_of(testTrees.begin(),testTrees.end(),[&](const auto& test){return test.get()==ref;});
    if(ref->extraList.HasType<RE::ExtraAliasInstanceArray>()) return timber::i18n::Tr("Protected: tree has quest alias data");
    if(timber::world::Protected(false,ref->IsPersistent(),own,restoring||timber::menu::GetSettings().allowPersistentTrees)) return timber::i18n::Tr("Protected: persistent tree reference (enable Allow persistent trees in Settings)");
    return {};
}
void AnalyzeSelected() {
    bool aimed=false;auto tree=TargetTree(aimed);
    if(!tree||OwnedLog(tree.get())) {modelAnalysis="Select a standing TREE for analysis";return;}
    const std::string model=tree->GetBaseObject()->As<RE::TESObjectTREE>()->GetModel();
    if(const auto reason=ProtectedReason(tree.get());!reason.empty()) {modelAnalysis=model+": "+reason;return;}
    const auto settings=timber::menu::GetSettings();
    const float height=settings.cutHeight;
    const auto analysis=timber::AnalyzeNif(CopyResource(model,999),height,tree->GetScale());
    modelAnalysis=std::format("{} | height {:.1f} | {}: {} | {} shapes, {} triangles",model,height,analysis.code,analysis.reason,analysis.shapes,analysis.triangles);
    spdlog::info("Model analysis: {}",modelAnalysis);
}
void StartCatalog() {
    if(!catalog.empty()) {spdlog::warn("TREE catalog already running");return;}
    std::set<std::string> seen;
    for(auto* base:RE::TESDataHandler::GetSingleton()->GetFormArray<RE::TESObjectTREE>()) {
        if(!base||!base->GetModel()||!base->GetModel()[0]) continue;
        std::string model=base->GetModel(),key=model;
        std::transform(key.begin(),key.end(),key.begin(),[](unsigned char c){return char(std::tolower(c));});
        if(seen.insert(key).second&&catalog.size()<512) catalog.push_back({base->GetFormID(),model});
    }
    catalogIndex=0;
    const auto dir=dataPath/"SKSE"/"Plugins"/"SkyTimber"/"cache"/session;
    std::filesystem::create_directories(dir);
    std::ofstream file(dir/"tree-catalog.tsv");file<<"base\tmodel\tcache\tstatus\n";
    spdlog::info("TREE catalog started: {} distinct resource paths; copying one per diagnostic tick",catalog.size());
}
void StepCatalog() {
    if(catalog.empty()) return;
    const auto item=catalog[catalogIndex];
    std::string cache,status="copied";
    try {cache=CopyResource(item.model,1000+catalogIndex).filename().string();}
    catch(const std::exception& e) {status=e.what();}
    const auto dir=dataPath/"SKSE"/"Plugins"/"SkyTimber"/"cache"/session;
    std::ofstream file(dir/"tree-catalog.tsv",std::ios::app);
    file<<std::format("{:08X}",item.base)<<'\t'<<item.model<<'\t'<<cache<<'\t'<<status<<'\n';
    if(++catalogIndex>=catalog.size()) {spdlog::info("TREE catalog complete: {} models; {}",catalog.size(),(dir/"tree-catalog.tsv").string());catalog.clear();}
}
void SetBounds(RE::TESBoundObject* base,nifly::Vector3 lo,nifly::Vector3 hi) {
    auto shortValue=[](float value){return static_cast<std::int16_t>(std::clamp(value,-32000.f,32000.f));};
    base->boundData.boundMin={shortValue(lo.x),shortValue(lo.y),shortValue(lo.z)};
    base->boundData.boundMax={shortValue(hi.x),shortValue(hi.y),shortValue(hi.z)};
}
timber::forest::Vec Stored(RE::NiPoint3 p) {return {p.x,p.y,p.z};}
RE::NiPoint3 Native(timber::forest::Vec p) {return {p[0],p[1],p[2]};}
float GameDay() {const auto* calendar=RE::Calendar::GetSingleton();return calendar?calendar->GetDaysPassed():0;}
void BindModel(bool dynamic,unsigned slot,std::shared_ptr<const timber::forest::Blob> bytes) {
    auto& previous=modelBindings[dynamic][slot];
    if(previous) {if(*previous!=*bytes) throw std::runtime_error("Attempt to overwrite an already cached model");return;}
    if(bytes->size()>kModelCacheBudget-modelCacheBytes) throw std::runtime_error("Model cache byte budget exhausted; restart Skyrim");
    modelCacheBytes+=bytes->size();previous=std::move(bytes);
}
unsigned ReservedBodies() {
    unsigned count=0;
    for(const auto& cut:active) if(cut.upper&&!cut.collectible) ++count;
    for(const auto& tree:forestState.trees) if(!tree.restoredAfterFailure&&!failedForest.contains(tree.reference)&&!timber::forest::Expired(tree.felledDay,GameDay(),timber::menu::GetSettings().woodCleanupDays))
        for(const auto& piece:tree.pieces) if(!piece.resident) ++count;
    return count;
}
unsigned CaptureAsset(const std::string& path,bool dynamic,unsigned slot,nifly::Vector3 lo,nifly::Vector3 hi) {
    if(slot>=kSlots||path!=std::format("SkyTimber\\generated\\{}{:02}.nif",dynamic?"upper":"lower",slot)) throw std::runtime_error("Invalid generated asset path");
    const auto file=dataPath/"meshes"/path;const auto size=std::filesystem::file_size(file);
    if(size==0||size>timber::forest::maxAssetBytes) throw std::runtime_error("Generated asset exceeds save budget");
    timber::ValidateSavedNif(file,dynamic);
    auto bytes=std::make_shared<timber::forest::Blob>(std::size_t(size));std::ifstream input(file,std::ios::binary);
    if(!input.read(reinterpret_cast<char*>(bytes->data()),static_cast<std::streamsize>(size))) throw std::runtime_error("Generated asset read failed");
    for(unsigned index=0;index<forestState.assets.size();++index) if(forestState.assets[index].dynamic==dynamic&&*forestState.assets[index].data==*bytes) {BindModel(dynamic,slot,forestState.assets[index].data);return index;}
    if(forestState.assets.size()>=timber::forest::maxAssets) throw std::runtime_error("Forest asset budget exhausted");
    BindModel(dynamic,slot,bytes);
    forestState.assets.push_back({dynamic,slot,{lo.x,lo.y,lo.z},{hi.x,hi.y,hi.z},bytes});return unsigned(forestState.assets.size()-1);
}
RE::TESBoundObject* MaterializeAsset(unsigned index) {
    if(index>=forestState.assets.size()) throw std::runtime_error("Forest asset index invalid");
    auto& asset=forestState.assets[index];auto& bindings=modelBindings[asset.dynamic];unsigned slot=kSlots;
    // Never rewrite a model path with different bytes: Skyrim may retain it.
    if(!asset.dynamic) for(unsigned i=0;i<kSlots;++i) if(bindings[i]&&*bindings[i]==*asset.data) {slot=i;break;}
    auto resource=[&](unsigned n){return std::format("SkyTimber\\generated\\{}{:02}.nif",asset.dynamic?"upper":"lower",n);};
    // First materialization uses a new path so material migrations also run on saved stumps.
    if(slot==kSlots) {
        const auto allocated=modelSlots.Allocate(1);if(!allocated) throw std::runtime_error("No uncached model slots for forest restore; restart Skyrim");
        slot=*allocated;
        const auto path=dataPath/"meshes"/resource(slot);std::ofstream file(path,std::ios::binary);
        if(!file.write(reinterpret_cast<const char*>(asset.data->data()),asset.data->size()).flush()) throw std::runtime_error("Forest model write failed");
        file.close();
        // The co-save bytes were authenticated before materialization. Migrate
        // renderer streams only at a newly allocated path, before Skyrim sees it.
        if(timber::NormalizeSavedNif(path,asset.dynamic)) {
            const auto size=std::filesystem::file_size(path);
            if(!size||size>timber::forest::maxAssetBytes) throw std::runtime_error("Migrated tree exceeds asset budget");
            auto bytes=std::make_shared<timber::forest::Blob>(std::size_t(size));
            std::ifstream migrated(path,std::ios::binary);
            if(!migrated.read(reinterpret_cast<char*>(bytes->data()),static_cast<std::streamsize>(size))) throw std::runtime_error("Migrated tree read failed");
            asset.data=std::move(bytes);
            spdlog::info("Upgraded saved tree {}: static renderer / limb labels",index);
        }
    }
    const auto path=dataPath/"meshes"/resource(slot);
    timber::ValidateSavedNif(path,asset.dynamic);BindModel(asset.dynamic,slot,asset.data);asset.slot=slot;modelSlots.Reserve(slot);
    RE::TESBoundObject* base=nullptr;
    if(asset.dynamic) {
        auto* form=RE::TESDataHandler::GetSingleton()->LookupForm<RE::BGSMovableStatic>(0x801+slot*2,"SkyTimber.esp");
        if(form) {form->SetModel(resource(slot).c_str());base=form;}
    } else {
        auto* form=RE::TESDataHandler::GetSingleton()->LookupForm<RE::TESObjectSTAT>(0x800+slot*2,"SkyTimber.esp");
        if(form) {form->SetModel(resource(slot).c_str());base=form;}
    }
    if(!base) throw std::runtime_error("Forest base form missing");
    SetBounds(base,{asset.minimum[0],asset.minimum[1],asset.minimum[2]},{asset.maximum[0],asset.maximum[1],asset.maximum[2]});return base;
}
RE::BGSMovableStatic* FixtureBase(ActiveCut& fixture,const RE::TESBoundObject* parent) {
    const auto allocation=modelSlots.Allocate(1);if(!allocation) throw std::runtime_error("No unique model resource for diagnostic fixture");
    const auto path=std::format("SkyTimber\\generated\\upper{:02}.nif",*allocation);
    std::filesystem::copy_file(dataPath/"meshes"/fixture.meshPath,dataPath/"meshes"/path,std::filesystem::copy_options::overwrite_existing);
    nifly::Vector3 lo{-fixture.radius,-fixture.radius,fixture.minZ},hi{fixture.radius,fixture.radius,fixture.maxZ};
    if(parent) {const auto& bounds=parent->boundData;lo={float(bounds.boundMin.x),float(bounds.boundMin.y),float(bounds.boundMin.z)};hi={float(bounds.boundMax.x),float(bounds.boundMax.y),float(bounds.boundMax.z)};}
    if(fixture.asset<forestState.assets.size()) {const auto& asset=forestState.assets[fixture.asset];lo={asset.minimum[0],asset.minimum[1],asset.minimum[2]};hi={asset.maximum[0],asset.maximum[1],asset.maximum[2]};}
    fixture.asset=CaptureAsset(path,true,*allocation,lo,hi);fixture.meshPath=path;
    auto* base=RE::TESDataHandler::GetSingleton()->LookupForm<RE::BGSMovableStatic>(0x801+2*(*allocation),"SkyTimber.esp");
    if(!base) throw std::runtime_error("Diagnostic fixture base missing");base->SetModel(path.c_str());SetBounds(base,lo,hi);return base;
}
void CaptureTreePieces(timber::forest::Tree& tree,float day) {
    if(tree.restoredAfterFailure) return;
    timber::forest::DiscardResidentPieces(tree);
    if(materializedForest.contains(tree.reference)) tree.lower=0;
    for(const auto& cut:active) if(cut.harvest.reference==tree.reference) {
        if(cut.lower) {tree.lower=cut.lower->GetFormID();tree.charred=tree.charred||cut.charred||timber::wildfire::Charred(cut.lower.get());}
        if(!cut.upper||cut.collectible||cut.upper->IsDisabled()||cut.upper->IsDeleted()||(!TetherHeldTree(tree.reference)&&timber::forest::Expired(tree.felledDay,day,timber::menu::GetSettings().woodCleanupDays))) continue;
        timber::forest::Piece piece;piece.reference=cut.upper->GetFormID();piece.asset=cut.asset;piece.wood=cut.wood;piece.material=cut.material;piece.brush=cut.brush;piece.mask=cut.yieldedSectors;
        const auto* first=RE::TESDataHandler::GetSingleton()->LookupForm<RE::BGSMovableStatic>(0x801,"SkyTimber.esp");
        piece.slot=(cut.upper->GetBaseObject()->GetFormID()-first->GetFormID())/2;
        if(auto* cell=cut.upper->GetParentCell()) piece.cell=cell->GetFormID();
        if(auto* world=cut.upper->GetWorldspace()) piece.world=world->GetFormID();
        piece.minZ=cut.minZ;piece.maxZ=cut.maxZ;piece.radius=cut.radius;piece.massFactor=cut.massFactor;piece.health=cut.healthFractions;piece.stemHealth=std::clamp(cut.stemHealth,.01f,1.f);
        piece.charred=cut.charred||timber::wildfire::Charred(cut.upper.get());piece.delivery=cut.delivery;piece.recipient=cut.recipient;if(piece.charred) piece.brush.Burn();
        auto* root=cut.upper->Get3D();RE::NiPoint3 angles=cut.upper->GetAngle();if(root) root->world.rotate.ToEulerAnglesXYZ(angles);
        piece.position=Stored(root?root->world.translate:(cut.cachedPose?cut.cachedPosition:cut.upper->GetPosition()));piece.rotation=Stored(root?angles:(cut.cachedPose?cut.cachedRotation:angles));
        piece.linear=Stored(cut.cachedLinear);piece.angular=Stored(cut.cachedAngular);
        auto* cell=cut.upper->GetParentCell();auto* world=cell?cell->GetbhkWorld():nullptr;
        if(world) {RE::BSReadLockGuard lock(world->worldLock);if(auto* body=PhysicsBody(cut.upper.get())) {
            const auto* v=reinterpret_cast<const float*>(&body->motion.linearVelocity.quad);const auto* w=reinterpret_cast<const float*>(&body->motion.angularVelocity.quad);
            piece.linear={v[0],v[1],v[2]};piece.angular={w[0],w[1],w[2]};
        }}
        if(cut.crownWatch) {std::lock_guard lock(cut.crownWatch->mutex);for(unsigned i=0;i<6;++i) piece.health[i]=std::clamp(cut.crownWatch->health[i]/std::max(.001f,cut.crownWatch->maximumHealth),0.f,1.f);}
        timber::forest::RecordResidentPiece(tree,std::move(piece));
    }
}
timber::forest::Snapshot CaptureForest() {
    auto snapshot=forestState;snapshot.savedDay=GameDay();
    for(auto& tree:snapshot.trees) CaptureTreePieces(tree,snapshot.savedDay);
    timber::forest::Expire(snapshot,snapshot.savedDay,timber::menu::GetSettings().woodCleanupDays,TetherProtectedTrees());
    timber::forest::Compact(snapshot);
    return snapshot;
}
void RestoreRolledBackTree(RE::FormID reference,RE::FormID base,RE::TESObjectREFR* original) {
    if(!original||original->IsDeleted()||!original->GetBaseObject()||
       original->GetBaseObject()->GetFormID()!=base||
       !original->GetBaseObject()->As<RE::TESObjectTREE>()||!ProtectedReason(original,true).empty()) return;
    if(original->IsDisabled()) original->Enable(false);
    if(!original->IsDisabled()) materializedForest.insert(reference);
}
void RollBackForestGroup(RE::FormID group) {
    auto saved=std::find_if(forestState.trees.begin(),forestState.trees.end(),[&](const auto& tree) {
        return tree.reference==group;
    });
    const auto base=saved!=forestState.trees.end()?saved->base:0;
    if(base) {
        CaptureTreePieces(*saved,GameDay());
        saved->restoredAfterFailure=true;
    }
    materializedForest.erase(group);

    std::vector<RE::NiPointer<RE::TESObjectREFR>> generated;
    RE::NiPointer<RE::TESObjectREFR> original;
    for(const auto& cut:active) if(cut.group==group) {
        if(cut.upper) generated.push_back(cut.upper);
        if(cut.lower) generated.push_back(cut.lower);
        if(cut.original) original=cut.original;
    }
    for(const auto& ref:generated) Remove(ref.get());
    std::erase_if(active,[&](const auto& cut){return cut.group==group;});
    if(base) {
        if(!original) original.reset(RE::TESForm::LookupByID<RE::TESObjectREFR>(group));
        RestoreRolledBackTree(group,base,original.get());
    } else {
        if(original) original->Enable(false);
        failedForest.insert(group);
    }
    spdlog::warn("Forest model rollback: ref={:08X}, tracked={}",group,base!=0);
}
void AgeForest() {
    if(!forestLoaded||!forestReady||RE::UI::GetSingleton()->GameIsPaused()) return;
    const float now=GameDay();std::set<RE::FormID> expired;
    if(timber::wildfire::Available()) for(const auto& tree:forestState.trees) {
        if(tree.restoredAfterFailure||timber::forest::RegrowthDue(tree.felledDay,now,timber::menu::GetSettings().treeRespawnDays)||failedForest.contains(tree.reference)||!materializedForest.contains(tree.reference)) continue;
        auto* original=RE::TESForm::LookupByID<RE::TESObjectREFR>(tree.reference);
        if(original&&!original->IsDisabled()&&!original->IsDeleted()&&original->GetBaseObject()&&
           original->GetBaseObject()->GetFormID()==tree.base&&ProtectedReason(original,true).empty()) {
            original->Disable();spdlog::debug("Retained felled original against an early external restore: {:08X}",tree.reference);
        }
    }
    for(auto& tree:forestState.trees) if(!TetherHeldTree(tree.reference)&&timber::forest::Expired(tree.felledDay,now,timber::menu::GetSettings().woodCleanupDays)) {tree.pieces.clear();expired.insert(tree.reference);}
    for(auto it=active.begin();it!=active.end();) {
        if(!expired.contains(it->harvest.reference)) {++it;continue;}
        Remove(it->upper.get());it->upper.reset();it->crownWatch.reset();it->collectible=true;
        if(!it->lower&&!it->original) it=active.erase(it);else ++it;
    }
    // Bound native work after long waits/fast travel. Unresolved originals are
    // retained until their cell is available; never spawn a replacement TREE.
    if(harvestLedger.Blocked()) return;
    for(const auto& tree:forestState.trees) {
        if(TetherHeldTree(tree.reference)||!timber::forest::RegrowthDue(tree.felledDay,now,timber::menu::GetSettings().treeRespawnDays)||failedForest.contains(tree.reference)) continue;
        auto* original=RE::TESForm::LookupByID<RE::TESObjectREFR>(tree.reference);
        if(!original||original->IsDeleted()||!original->GetBaseObject()||
           original->GetBaseObject()->GetFormID()!=tree.base||!original->GetBaseObject()->As<RE::TESObjectTREE>()||
           !ProtectedReason(original,true).empty()) continue;
        if(timber::wildfire::Busy(original)||std::any_of(active.begin(),active.end(),[&](const auto& cut){
            return cut.group==tree.reference&&(timber::wildfire::Busy(cut.lower.get())||timber::wildfire::Busy(cut.upper.get()));
        })) continue;
        // Restore the saved transform as well as enable state: disabled
        // originals may be relocated below the world during save/load.
        const auto position=Native(tree.position),rotation=Native(tree.rotation);
        if(original->GetPosition().GetDistance(position)>.01f||original->GetAngle().GetDistance(rotation)>.001f) {
            original->data.angle=rotation;
            original->SetPosition(position);
            if(original->GetPosition().GetDistance(position)>.01f) break;
        }
        // Enable() may be queued by the engine. Keep the journal and budget
        // until the disabled flag is actually clear, so a save cannot lose it.
        if(original->IsDisabled()) original->Enable(false);
        if(original->IsDisabled()) break;
        timber::wildfire::ClearColdForRegrowth(original);
        const auto source=timber::harvest::Source{tree.reference,tree.base,tree.budget};
        for(auto& cut:active) if(cut.group==tree.reference) {Remove(cut.upper.get());Remove(cut.lower.get());}
        // These may be non-resident co-save references. Check the exact base
        // namespace before retiring anything resolved from a saved FormID.
        auto retire=[&](RE::FormID id) {
            auto* ref=RE::TESForm::LookupByID<RE::TESObjectREFR>(id);
            auto* first=RE::TESDataHandler::GetSingleton()->LookupForm<RE::TESBoundObject>(0x800,"SkyTimber.esp");
            if(!ref||!first||!ref->GetBaseObject()) return;
            const auto base=ref->GetBaseObject()->GetFormID();
            if(base>=first->GetFormID()&&base<first->GetFormID()+2*kSlots) Remove(ref);
        };
        retire(tree.lower);for(const auto& piece:tree.pieces) retire(piece.reference);
        std::erase_if(active,[&](const auto& cut){return cut.group==source.reference;});
        timber::marks::Forget(original);
        chopProgress.Forget(original->GetHandle().native_handle());notchProgress.Forget(original->GetHandle().native_handle());
        materializedForest.erase(source.reference);failedForest.erase(source.reference);
        timber::forest::CompleteRegrowth(forestState,source.reference);
        harvestLedger.CompleteRegrowth(source);
        spdlog::info("Tree regrown: {:08X}, day={}, delayDays={}",source.reference,now,timber::menu::GetSettings().treeRespawnDays);
        break;
    }
}
RE::TESObjectCELL* AttachedCell(timber::forest::Vec position,RE::FormID world,RE::FormID hint) {
    if(!world) {
        auto* cell=RE::TESForm::LookupByID<RE::TESObjectCELL>(hint);return cell&&cell->IsAttached()&&cell->IsInteriorCell()?cell:nullptr;
    }
    auto* player=RE::PlayerCharacter::GetSingleton();if(!player||!player->GetWorldspace()||player->GetWorldspace()->GetFormID()!=world) return nullptr;
    const int x=int(std::floor(position[0]/4096.f)),y=int(std::floor(position[1]/4096.f));
    auto* grid=RE::TES::GetSingleton()->gridCells;if(!grid||grid->length<=0||grid->length>9) return nullptr;
    for(unsigned i=0;i<grid->length;++i) for(unsigned j=0;j<grid->length;++j) {
        auto* cell=grid->GetCell(i,j);if(!cell||!cell->IsAttached()||cell->IsInteriorCell()) continue;
        const auto* coordinates=cell->GetCoordinates();auto* space=cell->GetRuntimeData().worldSpace;
        if(coordinates&&space&&space->GetFormID()==world&&coordinates->cellX==x&&coordinates->cellY==y) return cell;
    }
    return nullptr;
}
void StepForest() {
    if(!forestLoaded||!forestReady||RE::UI::GetSingleton()->GameIsPaused()) return;
    RE::FormID failedStump=0;
#ifdef SKYTIMBER_DEVTOOLS
    failedStump=std::exchange(qaForestFailure,0);
#endif
    for(auto& cut:active) if(cut.harvest.Tracked()&&cut.lower&&!cut.lower->Get3D()) {
        const auto* cell=cut.lower->GetParentCell();
        if(!cell||!cell->IsAttached()) {cut.created=std::chrono::steady_clock::now();continue;}
        const auto age=std::chrono::steady_clock::now()-cut.created;
        if(!cut.loadRequested&&age>std::chrono::seconds(2)) {cut.loadRequested=true;RE::NiPointer<RE::NiAVObject> model{cut.lower->Load3D(false)};}
        if(age>std::chrono::seconds(10)) {failedStump=cut.harvest.reference;break;}
    }
    if(failedStump) {
        RollBackForestGroup(failedStump);
        Notify(timber::i18n::Tr("SkyTimber: model/physics did not load; original tree restored."));
        return;
    }
    for(auto& tree:forestState.trees) {
        if(failedForest.contains(tree.reference)) continue;
        const auto sourceId=tree.reference;
        auto* original=RE::TESForm::LookupByID<RE::TESObjectREFR>(tree.reference);
        if(tree.restoredAfterFailure) {
            if(!materializedForest.contains(sourceId)) RestoreRolledBackTree(sourceId,tree.base,original);
            continue;
        }
        auto* sourceBase=RE::TESForm::LookupByID<RE::TESObjectTREE>(tree.base);
        if(!sourceBase||(original&&(!original->GetBaseObject()||original->GetBaseObject()->GetFormID()!=tree.base||!ProtectedReason(original,true).empty()))) {
            failedForest.insert(tree.reference);
            harvestLedger.Quarantine({tree.reference,tree.base,tree.budget});
            spdlog::warn("Forest source quarantined: ref={:08X}, savedBase={:08X}, currentBase={:08X}, protected={}; other sources remain collectible",tree.reference,tree.base,
                original&&original->GetBaseObject()?original->GetBaseObject()->GetFormID():0,original?ProtectedReason(original,true):"source unavailable");continue;
        }
        RE::NiPointer<RE::TESObjectREFR> created;
        try {
            if(!materializedForest.contains(sourceId)&&original) if(auto* cell=AttachedCell(tree.position,tree.world,tree.cell)) {
                auto* stump=MaterializeAsset(tree.stumpAsset);auto* world=tree.world?RE::TESForm::LookupByID<RE::TESWorldSpace>(tree.world):nullptr;
                created=RE::TESDataHandler::GetSingleton()->CreateReferenceAtLocation(stump,Native(tree.position),Native(tree.rotation),cell,world,nullptr,nullptr,RE::ObjectRefHandle(),true,true).get();
                if(!created) throw std::runtime_error("Forest stump creation failed");
                ActiveCut owner;owner.group=sourceId;owner.original.reset(original);owner.lower=created;owner.harvest={sourceId,tree.base,tree.budget};
                owner.charred=tree.charred;
                owner.collectible=true;owner.created=std::chrono::steady_clock::now();active.push_back(owner);
                tree.lower=created->GetFormID();original->Disable();materializedForest.insert(sourceId);return;
            }
            if(timber::forest::Expired(tree.felledDay,GameDay(),timber::menu::GetSettings().woodCleanupDays)) continue;
            for(auto& piece:tree.pieces) if(!piece.resident) if(auto* cell=AttachedCell(piece.position,piece.world,piece.cell)) {
                auto* base=MaterializeAsset(piece.asset);auto* world=piece.world?RE::TESForm::LookupByID<RE::TESWorldSpace>(piece.world):nullptr;
                created=RE::TESDataHandler::GetSingleton()->CreateReferenceAtLocation(base,Native(piece.position),Native(piece.rotation),cell,world,nullptr,nullptr,RE::ObjectRefHandle(),true,true).get();
                if(!created) throw std::runtime_error("Forest piece creation failed");
                ActiveCut cut;cut.group=sourceId;cut.harvest={sourceId,tree.base,tree.budget};cut.created=std::chrono::steady_clock::now();cut.upper=created;
                cut.charred=piece.charred;cut.delivery=piece.delivery;cut.recipient=piece.recipient;
                created->SetActivationBlocked(false);cut.asset=piece.asset;cut.minZ=piece.minZ;cut.maxZ=piece.maxZ;cut.radius=piece.radius;
                cut.massFactor=piece.massFactor;cut.wood=piece.wood;cut.material=piece.material;cut.brush=piece.brush;cut.yieldedSectors=piece.mask;cut.healthFractions=piece.health;cut.stemHealth=piece.stemHealth;
                cut.angularVelocity=Native(piece.angular);cut.restoredLinear=Native(piece.linear);cut.restoredMotion=true;
                const auto* first=RE::TESDataHandler::GetSingleton()->LookupForm<RE::BGSMovableStatic>(0x801,"SkyTimber.esp");
                cut.meshPath=std::format("SkyTimber\\generated\\upper{:02}.nif",(base->GetFormID()-first->GetFormID())/2);
                active.push_back(cut);piece.resident=true;return;
            }
        } catch(const std::exception& e) {
            RollBackForestGroup(sourceId);
            Remove(created.get());
            spdlog::error("Forest restore failed {:08X}: {}",sourceId,e.what());
            Notify(timber::i18n::Tr("SkyTimber: model/physics did not load; original tree restored."));
            return;
        }
    }
}
std::optional<timber::interaction::Target> WorkTarget(RE::TESObjectREFR* requested) {
    std::lock_guard stateGuard(stateMutex);
    auto* pick=RE::CrosshairPickData::GetSingleton();
    RE::NiPointer<RE::TESObjectREFR> reference=requested?RE::NiPointer<RE::TESObjectREFR>{requested}:(pick?pick->target.get():nullptr);
    // Authoria 2026-12-10: with an actor (or nothing) under the crosshair the collider is not a rigid body
    // (character controller) or is stale after a cell change; reading it as hkpWorldObject crashed in
    // FindCollidableRef. Only trust it for a live, non-actor target whose collider really is a rigid body.
    const bool colliderTrusted=!requested&&pick&&reference&&!reference->As<RE::Actor>()&&reference->Get3D()&&
        pick->targetCollider&&AuthoriaIsRigidBody(pick->targetCollider);
    if(colliderTrusted&&pick->targetCollider->referencedObject) {
        auto* owner=static_cast<RE::hkpWorldObject*>(pick->targetCollider->referencedObject.get())->GetUserData();
        const auto id=timber::work::Pick(reference?reference->GetFormID():0,owner?owner->GetFormID():0);
        if(owner&&owner->GetFormID()==id) reference.reset(owner);
    }
    auto found=std::find_if(active.begin(),active.end(),[&](const auto& cut){return cut.upper==reference&&!cut.collectible;});
    if(!reference||found==active.end()||reference->IsDisabled()||reference->IsDeleted()||!reference->Get3D()) return {};
    auto* root=reference->Get3D();
    RE::NiPoint3 center{0,0,(found->minZ+found->maxZ)*.5f};
    if(requested) if(auto* body=PhysicsBody(reference.get())) {
        const auto* p=reinterpret_cast<const float*>(&body->motion.motionState.sweptTransform.centerOfMassLocal.quad);
        center={p[0]*69.99125f,p[1]*69.99125f,p[2]*69.99125f};
    }
    const auto point=requested?root->world.translate+root->world.rotate*center:PickWorldPoint();
    auto* player=RE::PlayerCharacter::GetSingleton();
    if(!player||reference->GetWorldspace()!=player->GetWorldspace()||
       (!reference->GetWorldspace()&&reference->GetParentCell()!=player->GetParentCell())||!timber::work::InRange(point.GetDistance(player->GetPosition()))) return {};
    const auto settings=timber::menu::GetSettings();const float length=found->maxZ-found->minZ;
    const bool safe=SettledLog(*found),grabbed=player->GetGrabbedRef()==reference;
    const bool inventoryLog=found->delivery.Active()?found->delivery.mode==timber::charred::Mode::TreeLog:timber::woodcutting::TreeLog()!=nullptr;
    const float collectionLength=inventoryLog?timber::woodcutting::maximumLogLength:settings.maximumFirewoodLength;
    return timber::interaction::Target{reference->GetHandle(),point,length,safe,timber::work::Carry(length,settings.maximumCarryLength),
        found->yieldedSectors!=63&&bool(found->crownWatch)&&!found->charred&&!timber::wildfire::Charred(reference.get()),HasAxe(player),
        safe&&length<=collectionLength+.1f&&found->wood>0&&!harvestLedger.Blocked()&&!failedForest.contains(found->harvest.reference),grabbed,inventoryLog,found->charred};
}
#include "BrushwoodCollection.inl"
#include "CharredCollection.inl"
void Interact(const timber::interaction::Target& requested,timber::interaction::Action action) {
    std::lock_guard stateGuard(stateMutex);
    auto reference=requested.reference.get();auto* player=RE::PlayerCharacter::GetSingleton();
    if(!player||!reference||RE::UI::GetSingleton()->GameIsPaused()||player->IsDead()) return;
    auto found=std::find_if(active.begin(),active.end(),[&](const auto& cut){return cut.upper==reference&&!cut.collectible;});
    if(found==active.end()||found->delivering||TetherHeld(reference.get())) return;
    // Dropping must work even when the original hit point is stale or far away.
    if(action==timber::interaction::Action::Drop) {if(player->GetGrabbedRef()==reference) player->EndGrabObject();return;}
    const auto current=WorkTarget();
    if(!current||current->reference!=requested.reference) return;
    const auto& target=*current;
    ResetParkour(*found);
    if(action!=timber::interaction::Action::Push&&WildfireHold(reference.get())) return;
    const auto settings=timber::menu::GetSettings();const float length=found->maxZ-found->minZ;
    if(action==timber::interaction::Action::Grab) {
        if(player->GetGrabbedRef()) return;
        if(!timber::work::Carry(length,settings.maximumCarryLength)) {Notify(timber::i18n::Tr("SkyTimber: piece too long to carry; tap E to push."));return;}
        reference->SetActivationBlocked(false);
        auto* pick=RE::CrosshairPickData::GetSingleton();
        // MSTT collision hits can resolve to our log while Skyrim's separate grab
        // pick is empty. StartGrabObject reads that pick, not the argument above.
        const auto previousGrab=pick->grabPickRef;
        const auto previousTarget=pick->target;const auto previousPoint=pick->collisionPoint;
        auto* previousCollider=pick->targetCollider;const auto previousInfo=pick->collisionInfo;
        pick->grabPickRef=target.reference;
        pick->target=target.reference;pick->collisionPoint=target.point;
        auto* collision=reference->Get3D()->GetCollisionObject();
        pick->targetCollider=collision&&collision->body?collision->body->AsBhkRigidBody():nullptr;pick->collisionInfo=0;
        auto* grabBody=PhysicsBody(reference.get());
        float originalMass=0;
        if(grabBody) if(auto* cell=reference->GetParentCell()) if(auto* world=cell->GetbhkWorld()) {
            RE::BSWriteLockGuard lock(world->worldLock);
            originalMass=grabBody->motion.GetMass();
            if(originalMass>40) grabBody->motion.SetMass(40);
        }
        player->StartGrabObject();
        pick->grabPickRef=previousGrab;
        pick->target=previousTarget;pick->collisionPoint=previousPoint;pick->targetCollider=previousCollider;pick->collisionInfo=previousInfo;
        const bool grabbed=player->GetGrabbedRef()==reference;
        if(grabBody&&originalMass>40) {
            if(grabbed) found->carriedMass=originalMass;
            else if(auto* cell=reference->GetParentCell()) if(auto* world=cell->GetbhkWorld()) {
                RE::BSWriteLockGuard lock(world->worldLock);grabBody->motion.SetMass(originalMass);
            }
        }
        reference->SetActivationBlocked(false);
        if(grabbed) {found->wasGrabbed=true;if(found->crownWatch) found->crownWatch->delegateActorDamage=true;}
        spdlog::info("Native timber grab: ref={:08X}, length={}, success={}, springs={}, grabType={}, GrabAndThrow={}",
            reference->GetFormID(),length,grabbed,player->GetPlayerRuntimeData().grabData.grabSpring.size(),unsigned(player->GetPlayerRuntimeData().grabType.underlying()),timber::interaction::ThrowAvailable());
        Notify(grabbed?timber::i18n::Tr("SkyTimber: E drops; hold and release R to throw with Grab And Throw."):timber::i18n::Tr("SkyTimber: native grab failed; move closer and aim at the piece."));
        return;
    }
    if(player->GetGrabbedRef()==reference) return;
    if(action==timber::interaction::Action::Limb) {
        if(!HasAxe(player)||!SettledLog(*found)||!found->crownWatch) return;
        if(found->charred||timber::wildfire::Charred(reference.get())) {found->charred=true;found->brush.Burn();return;}
        found->brush.Discard(found->yieldedSectors);found->brush.Claim();
        for(unsigned sector=0;sector<6;++sector) timber::crown::AxeDamage(found->crownWatch,sector,found->crownWatch->maximumHealth);
        TickCrown(*found);
        spdlog::info("SkyPrompt limbed log: ref={:08X}, mask={}",reference->GetFormID(),found->yieldedSectors);
        return;
    }
    auto* inventoryLog=timber::woodcutting::TreeLog();
    const bool collectingLogs=found->delivery.Active()?found->delivery.mode==timber::charred::Mode::TreeLog:inventoryLog!=nullptr;
    const float collectionLength=collectingLogs?timber::woodcutting::maximumLogLength:settings.maximumFirewoodLength;
    if((action==timber::interaction::Action::Use||action==timber::interaction::Action::CollectWood)&&length<=collectionLength+.1f&&SettledLog(*found)) {
        CollectTimber(reference.get());return;
    }
    if(action!=timber::interaction::Action::Use&&action!=timber::interaction::Action::Push) return;
    if(std::chrono::steady_clock::now()-found->lastPush<std::chrono::milliseconds(700)) return;
    auto* root=reference->Get3D();auto* collision=root?root->GetCollisionObject():nullptr;
    auto* wrapper=collision&&collision->body?collision->body->AsBhkRigidBody():nullptr;
    auto* body=PhysicsBody(reference.get());auto* cell=reference->GetParentCell();auto* world=cell?cell->GetbhkWorld():nullptr;
    if(!wrapper||!body||!body->world||!world) return;
    auto direction=target.point-player->GetPosition();direction.z=0;
    if(direction.Length()<1) direction={std::sin(player->GetAngleZ()),std::cos(player->GetAngleZ()),0};
    direction=direction/direction.Length();direction.z=.05f;direction=direction/direction.Length();
    RE::BSWriteLockGuard lock(world->worldLock);
    const RE::hkVector4 point(target.point/69.99125f),axis(direction);
    float projected=0,inverseMass=0;body->motion.GetProjectedPointVelocity(point,axis,projected,inverseMass);
    const float impulse=timber::work::PushImpulse(body->motion.GetMass(),settings.pushSpeed,projected,inverseMass);
    if(impulse<=0) return;
    found->lastPush=std::chrono::steady_clock::now();body->motion.ApplyPointImpulse(axis*RE::hkVector4(impulse),point);
    // Native setters wake a sleeping body after the point impulse updates motion.
    wrapper->SetLinearVelocity(body->motion.linearVelocity);wrapper->SetAngularVelocity(body->motion.angularVelocity);
    spdlog::info("Pushed timber: ref={:08X}, point=({},{},{}), impulse={}, speedBefore={}, speedAfter={}",reference->GetFormID(),target.point.x,target.point.y,target.point.z,impulse,projected,body->motion.GetPointVelocity(point).Dot3(axis));
}
void HitFeedback(RE::TESObjectREFR* ref,RE::NiPoint3 point,RE::NiPoint3 normal,float progress) {
    timber::audio::Play(progress>=1.f?timber::audio::Cue::HeavyChop:timber::audio::Cue::Chop,ref,point,.65f+.25f*std::clamp(progress,0.f,1.f),300);
    timber::marks::Chips(ref,point,normal);
}
timber::notch::Choice RecordNotch(RE::TESObjectREFR* ref,RE::NiPoint3 point,RE::NiPoint3 normal,std::uint64_t strike,unsigned required,bool fixedHeight) {
    auto* root=ref?ref->Get3D():nullptr;if(!root) return {};
    auto local=root->world.Invert()*point;
    auto side=root->world.rotate.Transpose()*normal;side.z=0;
    if(side.Length()<.01f) side={local.x,local.y,0};
    if(fixedHeight) local.z=timber::menu::GetSettings().cutHeight/root->world.scale;
    return notchProgress.Hit(ref->GetHandle().native_handle(),strike,side.x,side.y,local.z,required,local.x,local.y,root->world.scale);
}
void ShowNotch(RE::TESObjectREFR* ref,const std::string& model,unsigned required,unsigned mask=0) {
    if(!ref||!ref->Get3D()) return;
    timber::marks::Hit(ref,model,notchProgress.All(ref->GetHandle().native_handle(),required),mask);
}
bool OnWeaponHit(const timber::hits::Contact& hit) {
    std::lock_guard stateGuard(stateMutex);
    const auto settings=timber::menu::GetSettings();
    if(!ready||!settings.cutOnHit||RE::UI::GetSingleton()->GameIsPaused()) return false;
    auto tree=hit.tree.get();auto* player=RE::PlayerCharacter::GetSingleton();
    if((!Supported(tree.get())&&!OwnedLog(tree.get()))||!player||
       hit.position.GetDistance(player->GetPosition())>400) return false;
    if(WildfireHold(tree.get())) return true;
    for(unsigned i=0;i<active.size();++i) if(active[i].upper==tree&&!active[i].collectible) {
        ResetParkour(active[i]);
        if(hit.sector<timber::crown::sectorCount) {
            if(active[i].charred||timber::wildfire::Charred(tree.get())) {active[i].charred=true;active[i].brush.Burn();return false;}
            if(timber::crown::AxeDamage(active[i].crownWatch,hit.sector,settings.axeBranchDamage)) {
                bool severed=false;
                {std::lock_guard lock(active[i].crownWatch->mutex);severed=active[i].crownWatch->health[hit.sector]<=0;}
                if(severed) {active[i].brush.Discard(active[i].yieldedSectors);active[i].brush.Claim(1u<<hit.sector);}
                HitFeedback(tree.get(),hit.position,hit.normal,0);
                spdlog::info("Axe limb: log={:08X}, swing={}, sector={}, damage={}",tree->GetFormID(),hit.strike,hit.sector,settings.axeBranchDamage);return true;
            }
            // A depleted limb must not consume the swing before a trunk contact.
            return false;
        }
        return Buck(i,hit.position,hit.strike,hit.normal);
    }
    if(std::any_of(active.begin(),active.end(),[&](auto& cut){return cut.original==tree;})) return false;
    if(failedForest.contains(tree->GetFormID())) {Notify(timber::i18n::Tr("SkyTimber: this saved tree source is unavailable; use another tree."));return true;}
    if(const auto reason=ProtectedReason(tree.get());!reason.empty()) {Notify(timber::i18n::Tr("SkyTimber: ")+reason);return true;}
    if(!modelSlots.Find(1)) {Notify(timber::i18n::Tr("SkyTimber: model resources exhausted; restart Skyrim."));return true;}
    const auto progress=chopProgress.Strike(tree->GetHandle().native_handle(),hit.strike,settings.hitsToFell);
    if(!progress.accepted) return false;
    RecordNotch(tree.get(),hit.position,hit.normal,hit.strike,settings.hitsToFell,!settings.useHitHeight);
    HitFeedback(tree.get(),hit.position,hit.normal,float(progress.hits)/progress.required);
    ShowNotch(tree.get(),tree->GetBaseObject()->As<RE::TESObjectTREE>()->GetModel(),settings.hitsToFell);
    spdlog::info("Felling progress: tree={:08X}, swing={}, hits={}/{}",tree->GetFormID(),hit.strike,progress.hits,progress.required);
    if(!progress.ready) {
        Notify(timber::i18n::Format("Axe hit: {} / {}",progress.hits,progress.required));return true;
    }
    spdlog::info("Weapon impact tree={:08X}, weapon={:08X}, layer={}, world=({},{},{}), speed={}",
        tree->GetFormID(),hit.weapon,hit.layer,hit.position.x,hit.position.y,hit.position.z,hit.velocity.Length());
    if(GeometryBusy()) QueueWork(tree->GetHandle(),false,hit.position,0);
    else Cut(tree,hit.position);
    return true;
}
bool CanBuckAt(const ActiveCut& cut,const RE::NiPoint3& point) {
    if(cut.woodHinge) return false;
    auto* root=cut.upper?cut.upper->Get3D():nullptr;auto* body=PhysicsBody(cut.upper.get());
    auto* cell=cut.upper?cut.upper->GetParentCell():nullptr;auto* world=cell?cell->GetbhkWorld():nullptr;
    if(!root||!body||!body->world||!world) return false;
    RE::BSReadLockGuard lock(world->worldLock);
    return timber::work::CanBuck(body->motion.linearVelocity.Length3(),body->motion.angularVelocity.Length3(),
        body->motion.GetPointVelocity(RE::hkVector4(point/69.99125f)).Length3());
}
bool QueueWork(RE::ObjectRefHandle target,bool buck,RE::NiPoint3 point,float height) {
    if(std::any_of(deferredWork.begin(),deferredWork.end(),[&](const auto& pending){return pending.target==target;})) return true;
    if(deferredWork.size()>=8) {Notify(timber::i18n::Tr("SkyTimber: work queue full; hit counted, strike again shortly."));return false;}
    if(buck) if(auto ref=target.get()) if(auto* root=ref->Get3D()) {
        RE::NiPoint3 angles{};root->world.rotate.ToEulerAnglesXYZ(angles);
        point=Point(Frame(root->world.translate,angles).Local({point.x,point.y,point.z}));
    }
    deferredWork.push_back({target,buck,point,height,worldGeneration.load(),std::chrono::steady_clock::now()+std::chrono::seconds(10)});
    spdlog::info("Deferred work: ref={}, buck={}, localHeight={}, geometryBusy={}",target.native_handle(),buck,height,GeometryBusy());
    Notify(GeometryBusy()?timber::i18n::Tr("SkyTimber: hit registered; preparing another cut first."):timber::i18n::Tr("SkyTimber: hit registered; cut will finish when the log slows down."));return true;
}
void ProcessDeferredWork() {
    const auto now=std::chrono::steady_clock::now();
    std::erase_if(deferredWork,[&](const auto& pending){
        auto ref=pending.target.get();
        if(pending.epoch!=worldGeneration.load()||!ref||ref->IsDeleted()||ref->IsDisabled()) return true;
        if(now>pending.expires) {Notify(timber::i18n::Tr("SkyTimber: queued cut expired; hit count retained."));return true;}return false;
    });
    if(GeometryBusy()||RE::UI::GetSingleton()->GameIsPaused()) return;
    auto* player=RE::PlayerCharacter::GetSingleton();if(!player||player->IsDead()) return;
    for(unsigned n=0;n<deferredWork.size();++n) {
        const auto pending=deferredWork[n];auto ref=pending.target.get();if(!ref||!ref->Get3D()) continue;
        auto* root=ref->Get3D();const auto point=pending.buck?root->world.translate+root->world.rotate*pending.point:pending.point;
        if(point.GetDistance(player->GetPosition())>400||ref->GetWorldspace()!=player->GetWorldspace()||
           (!ref->GetWorldspace()&&ref->GetParentCell()!=player->GetParentCell())) continue;
        if(!pending.buck) {
            deferredWork.erase(deferredWork.begin()+n);Cut(ref,pending.point);return;
        }
        for(unsigned index=0;index<active.size();++index) if(active[index].upper==ref&&!active[index].collectible) {
            if(player->GetGrabbedRef()==ref||!CanBuckAt(active[index],point)) break;
            deferredWork.erase(deferredWork.begin()+n);Buck(index,point);return;
        }
    }
}
void PumpGeometry() {
    if(RE::UI::GetSingleton()->GameIsPaused()) return;
    auto output=geometryJob.Poll();if(!output) return;
    struct Scratch {
        std::filesystem::path directory;
        ~Scratch() {timber::cache::Session::DiscardScratch(directory);}
    } scratch{output->request.directory};
    auto completion=std::move(geometryCompletion);geometryCompletion={};
    if(output->request.generation!=worldGeneration.load()) {
        spdlog::info("Discarded geometry from previous world generation");return;
    }
    if(!output->error.empty()) {
        if(const auto ref=output->request.windReference) {
            windStorm.Reject(ref);
            spdlog::warn("Wind felling skipped {:08X}: {}",ref,output->error);
        } else Notify(timber::i18n::Tr("SkyTimber geometry: ")+output->error);
        return;
    }
    if(!output->notchFallback.empty()) spdlog::warn("Notch geometry fallback: {}",output->notchFallback);
    if(output->smoothNotchCaps) spdlog::info("Notch retained: smooth end caps used instead of unstable relief");
    if(completion) {
        const auto start=std::chrono::steady_clock::now();
        completion(std::make_shared<const timber::GeometryOutput>(std::move(*output)));
        spdlog::info("Geometry main-thread commit took {:.1f} ms",std::chrono::duration<double,std::milli>(std::chrono::steady_clock::now()-start).count());
    }
}
#include "WindFelling.inl"
void OnWorldImpact(const timber::world::Impact& hit) {
    std::lock_guard stateGuard(stateMutex);
    auto tree=hit.target.get();auto source=hit.source.get();auto* player=RE::PlayerCharacter::GetSingleton();
    if(!ready||!player||!source||!Supported(tree.get())||!tree->Is3DLoaded()||tree->IsDisabled()||tree->IsDeleted()||
       !ProtectedReason(tree.get()).empty()||tree->GetPosition().GetDistance(player->GetPosition())>3000||!modelSlots.Find(1)) return;
    if(tree->GetWorldspace()!=player->GetWorldspace()||(!tree->GetWorldspace()&&tree->GetParentCell()!=player->GetParentCell())) return;
    if(std::any_of(active.begin(),active.end(),[&](const auto& cut){return cut.original==tree;})) return;
    const auto settings=timber::menu::GetSettings();const float sensitivity=settings.worldImpacts.Sensitivity(hit.cause);
    if(sensitivity<=0) return;
    const auto lo=tree->GetBoundMin(),hi=tree->GetBoundMax();
    const float height=std::max(100.f,tree->GetHeight());
    // Crown bounds overestimate the trunk: use a bounded estimate without parsing
    // a NIF for every low-energy hit. The actual split still validates geometry.
    const float radius=std::clamp(std::min(std::abs(hi.x-lo.x),std::abs(hi.y-lo.y))/12.f,10.f,100.f);
    const float resistance=timber::world::Resistance(height,radius)*(hit.cause==timber::world::Cause::Tree?4.f:1.f);
    const auto now=std::chrono::duration<double>(std::chrono::steady_clock::now().time_since_epoch()).count();
    if(!worldDamage.Hit(tree->GetFormID(),hit.token,hit.strength*sensitivity,resistance,now)) return;
    const auto cause=hit.cause==timber::world::Cause::Tree?timber::FallCause::TreeImpact:
        hit.cause==timber::world::Cause::Dragon?timber::FallCause::Dragon:
        hit.cause>=timber::world::Cause::Giant?timber::FallCause::Creature:timber::FallCause::Magic;
    spdlog::info("World felling: cause={}, target={:08X}, source={:08X}, strength={}, sensitivity={}, resistance={}",
        timber::world::Name(hit.cause),tree->GetFormID(),source->GetFormID(),hit.strength,sensitivity,resistance);
    Cut(tree,hit.point,cause,hit.direction);
}
bool FellCharred(RE::TESObjectREFR* tree) {
    if(!ready||GeometryBusy()||!Supported(tree)||!ProtectedReason(tree).empty()||harvestLedger.Blocked()||
       std::any_of(active.begin(),active.end(),[&](const auto& cut){return cut.original.get()==tree;})||!modelSlots.Find(1)) return false;
    spdlog::info("Wildfire cooled charred collapse queued: {:08X}",tree->GetFormID());
    RE::NiPointer<RE::TESObjectREFR> held{tree};
    try {Cut(held,{},timber::FallCause::Wildfire);}
    catch(const std::exception& e) {spdlog::warn("Wildfire collapse retained original {:08X}: {}",tree->GetFormID(),e.what());}
    return true;
}
void Cut(RE::NiPointer<RE::TESObjectREFR> requested,std::optional<RE::NiPoint3> impact,timber::FallCause cause,std::optional<RE::NiPoint3> direction,std::shared_ptr<const timber::GeometryOutput> geometry,RE::FormID cutter,std::uint64_t npcTicket) {
    std::lock_guard stateGuard(stateMutex);
    QuietNpcWork quiet(cutter!=0);
    if(!geometry&&GeometryBusy()) return;
    if(!ready) {Notify(timber::i18n::Tr("SkyTimber: required ESP records are missing; see log."));return;}
    if(RE::UI::GetSingleton()->GameIsPaused()) return;
    if(!modelSlots.Find(1)) {Notify(timber::i18n::Tr("SkyTimber: model resources exhausted; restart Skyrim."));return;}
    for(const auto* name:{"textures\\SkyTimber\\endgrain_d.dds","textures\\SkyTimber\\endgrain_n.dds"}) {
        RE::BSResourceNiBinaryStream texture(name);
        if(!texture.good()||!texture.stream||texture.stream->totalSize<128)
            throw std::runtime_error(std::string("Cut texture unavailable: ")+name);
        spdlog::info("Cut texture available: {} bytes={}",name,texture.stream->totalSize);
    }
    auto* pick=RE::CrosshairPickData::GetSingleton();
    bool aimed=false;
    RE::NiPointer<RE::TESObjectREFR> tree=requested?requested:TargetTree(aimed);
    if(OwnedLog(tree.get())) {
        const auto point=impact?*impact:PickWorldPoint();
        for(unsigned i=0;i<active.size();++i) if(active[i].upper==tree) {Buck(i,point);return;}
    }
    if(cutter&&!NpcCommitValid(cutter,tree.get(),npcTicket,direction)) return;
    if(!Supported(tree.get())) {
        Notify(timber::i18n::Tr("SkyTimber: aim at a TREE, or click one in console, close console, press F8."));return;
    }
    if(WildfireHold(tree.get())) return;
    auto* player=RE::PlayerCharacter::GetSingleton();
    if(!player||tree->GetPosition().GetDistance(player->GetPosition())>(cutter?3000:(cause==timber::FallCause::Axe?1000:3000))) {
        Notify(timber::i18n::Tr("SkyTimber: move closer to the tree."));return;
    }
    auto* treeBase=tree->GetBaseObject()->As<RE::TESObjectTREE>();
    if(std::any_of(forestState.trees.begin(),forestState.trees.end(),[&](const auto& entry){return entry.reference==tree->GetFormID();})) {
        Notify(timber::i18n::Tr("SkyTimber: this source is already in the forest journal; restore it successfully or use Restore all."));return;
    }
    if((tree->GetFormID()>>24)!=0xFF&&forestState.trees.size()>=timber::forest::maxTrees) {Notify(timber::i18n::Tr("SkyTimber: forest journal capacity reached."));return;}
    const std::string model=treeBase->GetModel();
    const auto rotation=tree->GetAngle();
    const auto scale=tree->GetScale();
    spdlog::info("Selected ref={:08X}, base={:08X}, model={}, scale={}, angles=({},{},{}), source={}",
        tree->GetFormID(),treeBase->GetFormID(),model,scale,rotation.x,rotation.y,rotation.z,
        requested?"explicit":(aimed?"crosshair/collider":"console"));
    lastTreeDescription=std::format("Last {:08X} | {} | scale {:.2f}",tree->GetFormID(),model,scale);
    if(failedForest.contains(tree->GetFormID())) {Notify(timber::i18n::Tr("SkyTimber: this saved tree source is unavailable; use another tree."));return;}
    if(const auto reason=ProtectedReason(tree.get());!reason.empty()) {
        modelAnalysis=reason;Notify(timber::i18n::Tr("SkyTimber: ")+reason);return;
    }
    const auto frame=Frame(tree->GetPosition(),rotation);
    const auto settings=timber::menu::GetSettings();
    const bool environmental=cause!=timber::FallCause::Axe;
    const auto notch=geometry?geometry->request.workingNotch:notchProgress.Get(tree->GetHandle().native_handle(),settings.hitsToFell);
    auto weaponPoint=impact&&(settings.useHitHeight||environmental)?std::optional<nifly::Vector3>{{impact->x,impact->y,impact->z}}:std::nullopt;
    if(environmental&&weaponPoint) {
        const float localHeight=std::clamp(frame.CutHeight(*weaponPoint),30.f,std::clamp(tree->GetHeight()*.35f,40.f,500.f));
        *weaponPoint=frame.World({0,0,localHeight});
    }
    const auto pickPoint=PickWorldPoint();
    const auto aimPoint=aimed&&settings.useAimHeight?std::optional<nifly::Vector3>{{pickPoint.x,pickPoint.y,pickPoint.z}}:std::nullopt;
    const auto selectedHeight=timber::SelectCutHeight(frame,settings.cutHeight,weaponPoint,aimPoint);
    const float height=geometry?geometry->request.height:(!environmental&&notch.valid?notch.height*scale:selectedHeight.height);
    const auto origin=tree->GetPosition();
    const float rawHeight=impact?frame.CutHeight({impact->x,impact->y,impact->z}):height;
    lastHeight=std::format("Cut height: {:.2f} game units | {}",height,timber::HeightSourceName(selectedHeight.source));
    spdlog::info("Height selection: source={}, fixed={}, rawContact={}, selected={}, scale={}, origin=({},{},{})",timber::HeightSourceName(selectedHeight.source),settings.cutHeight,rawHeight,height,scale,origin.x,origin.y,origin.z);
    auto* handler=RE::TESDataHandler::GetSingleton();
    if(!geometry) {
        const auto serial=++geometrySerial;
        auto profile=settings.cutProfile;if(environmental) profile.style=timber::CutStyle::Broken;
        const auto scratch=dataPath/"SKSE"/"Plugins"/"SkyTimber"/"cache"/session/std::format("geometry{}",serial);
        timber::GeometryRequest request{WriteResourceCopy(model,scratch/"source.nif"),scratch,
            height,scale,settings.physics,{false,0,-1,{settings.cutSurfaceDepth,settings.cutSurfaceWavelength,tree->GetFormID()},profile},true,worldGeneration.load()};
        request.workingNotch=notch;
        if(cause==timber::FallCause::Wind) request.windReference=tree->GetFormID();
        for(const auto& wound:notchProgress.All(tree->GetHandle().native_handle(),settings.hitsToFell)) {
            const bool selected=wound.height==notch.height&&wound.pointX==notch.pointX&&wound.pointY==notch.pointY&&wound.x==notch.x&&wound.y==notch.y;
            if(!environmental&&(!selected||settings.keepNotchAfterCut))
                request.notches.push_back({{{wound.pointX,wound.pointY,wound.height},{wound.x,wound.y,0},1,.55f},wound.progress});
        }
        const auto handle=tree->GetHandle();const auto position=tree->GetPosition();
        if(geometryJob.Start(std::move(request))) geometryCompletion=[handle,impact,cause,direction,position,rotation,scale,model,cutter,npcTicket](auto prepared) {
            auto ref=handle.get();
            if(!ref||ref->IsDisabled()||ref->IsDeleted()||!ref->Is3DLoaded()||ref->GetScale()!=scale||
               ref->GetPosition().GetDistance(position)>.01f||ref->GetAngle().GetDistance(rotation)>.001f||
               !ref->GetBaseObject()->As<RE::TESObjectTREE>()||model!=ref->GetBaseObject()->As<RE::TESObjectTREE>()->GetModel()) return;
            if(cutter&&!NpcCommitValid(cutter,ref.get(),npcTicket,direction)) return;
            if(cause!=timber::FallCause::Wind) {
                Cut(ref,impact,cause,direction,std::move(prepared),cutter,npcTicket);
                return;
            }
            try {Cut(ref,impact,cause,direction,std::move(prepared),cutter,npcTicket);}
            catch(const std::exception& e) {
                windStorm.Reject(ref->GetFormID());
                spdlog::warn("Wind felling retained {:08X}: {}",ref->GetFormID(),e.what());
            }
        };
        spdlog::info("Geometry queued: tree={:08X}, generation={}, height={}",tree->GetFormID(),worldGeneration.load(),height);
        if(impact&&!environmental) Notify(timber::i18n::Tr("Hit registered. Preparing the cut..."));
        return;
    }
    const auto& results=geometry->results;
    const auto& scratch=geometry->request.directory;
    if(!timber::budget::Fits(ReservedBodies(),results.size(),settings.maximumTimberPieces)) {Notify(timber::i18n::Format("SkyTimber: timber piece limit reached ({}/{}). Collect wood or wait for cleanup.",ReservedBodies(),settings.maximumTimberPieces));return;}
    const auto allocation=modelSlots.Allocate(unsigned(results.size()));
    if(!allocation) {Notify(timber::i18n::Tr("SkyTimber: contiguous model resources exhausted; restart Skyrim."));return;}
    const auto slot=*allocation;
    for(unsigned stem=0;stem<results.size();++stem) {
        std::filesystem::copy_file(scratch/std::format("lower{}.nif",stem),dataPath/"meshes"/std::format("SkyTimber\\generated\\lower{:02}.nif",slot+stem),std::filesystem::copy_options::overwrite_existing);
        std::filesystem::copy_file(scratch/std::format("upper{}.nif",stem),dataPath/"meshes"/std::format("SkyTimber\\generated\\upper{:02}.nif",slot+stem),std::filesystem::copy_options::overwrite_existing);
    }
    modelAnalysis=std::format("{}: {} independent stems",model,results.size());
    spdlog::info("Background procedural split took {:.1f} ms; stems={}, trigger={}",geometry->milliseconds,results.size(),impact?"weapon contact":"manual/test");
    const auto playerPosition=player->GetPosition();
    auto angular=Point(frame.ToppleVelocity({playerPosition.x,playerPosition.y,playerPosition.z})*(settings.toppleSpeed/.18f));
    const bool hinged=!environmental&&settings.directionalFelling&&notch.valid;
    if(hinged) {
        const auto local=geometry->request.notch?geometry->request.notch->normal:nifly::Vector3{notch.x,notch.y,0};
        const auto fall=frame.Direction(local),up=frame.Direction({0,0,1});
        angular=Point(up.cross(fall)*std::max(.015f,settings.toppleSpeed));
        spdlog::info("Notch-directed fall: tree={:08X}, side=({},{},{}), depthProgress={}",tree->GetFormID(),fall.x,fall.y,fall.z,notch.progress);
    }
    if((environmental||cutter)&&direction) {auto d=*direction;d.z=0;const float length=d.Length();
        if(std::isfinite(length)&&length>.01f) angular={-d.y/length*std::max(.045f,settings.toppleSpeed),d.x/length*std::max(.045f,settings.toppleSpeed),0};}
    if(cause==timber::FallCause::Wind&&direction) {
        angular=Point(timber::DirectedToppleVelocity(frame.Direction({0,0,1}),
            {direction->x,direction->y,direction->z},std::max(.045f,settings.toppleSpeed)));
        spdlog::info("Wind fall direction applied: ref={:08X}, direction=({},{},{}), angular=({},{},{})",
            tree->GetFormID(),direction->x,direction->y,direction->z,angular.x,angular.y,angular.z);
    }
    const auto upperPosition=Point(frame.World({0,0,height+2.f}));
    auto* cell=tree->GetParentCell();auto* worldspace=tree->GetWorldspace();
    timber::harvest::Source harvestSource;
    if((tree->GetFormID()>>24)!=0xFF) {
        unsigned budget=0;for(const auto& result:results) budget+=timber::wood::ForLog(result.max.z-height,result.collisionRadius).Count();
        harvestSource={tree->GetFormID(),treeBase->GetFormID(),budget};
    }
    std::vector<ActiveCut> replacements;
    try {
        for(unsigned stem=0;stem<results.size();++stem) {
            const auto& result=results[stem];
            const auto lowerRelative=std::format("SkyTimber\\generated\\lower{:02}.nif",slot+stem);
            const auto upperRelative=std::format("SkyTimber\\generated\\upper{:02}.nif",slot+stem);
            auto* upperBase=handler->LookupForm<RE::BGSMovableStatic>(0x801+(slot+stem)*2,"SkyTimber.esp");
            if(!upperBase) throw std::runtime_error("Missing upper model slot");
            upperBase->SetModel(upperRelative.c_str());
            SetBounds(upperBase,{result.min.x,result.min.y,0},{result.max.x,result.max.y,result.max.z-height});
            ActiveCut cut;cut.group=tree->GetFormID();cut.angularVelocity=angular;cut.created=std::chrono::steady_clock::now();
            cut.charred=timber::wildfire::Charred(tree.get());
            cut.woodHinge=hinged;cut.hingeHold=timber::notch::HoldTime(settings.hingeSeconds,notch.progress);
            cut.hingeLocal={result.trunkCenter.x,result.trunkCenter.y,0};
            cut.meshPath=upperRelative;cut.minZ=0;cut.maxZ=result.max.z-height;cut.radius=result.collisionRadius;cut.massFactor=result.stemMassFraction;
            cut.material=timber::wood::ForLog(cut.maxZ,cut.radius);cut.wood=cut.material.Count();
            cut.brush=timber::brush::ForLog(cut.maxZ);if(cut.charred) cut.brush.Burn();
            cut.harvest=harvestSource;
            if(harvestSource.Tracked()) cut.asset=CaptureAsset(upperRelative,true,slot+stem,{result.min.x,result.min.y,0},{result.max.x,result.max.y,result.max.z-height});
            cut.npcInitialTrunk=cutter!=0;
            replacements.push_back(cut);auto& replacement=replacements.back();
            if(stem==0) {
                auto* lowerBase=handler->LookupForm<RE::TESObjectSTAT>(0x800+slot*2,"SkyTimber.esp");
                if(!lowerBase) throw std::runtime_error("Missing stump model slot");
                lowerBase->SetModel(lowerRelative.c_str());SetBounds(lowerBase,result.min,{result.max.x,result.max.y,height});
                replacement.original=tree;
                replacement.lower=handler->CreateReferenceAtLocation(lowerBase,origin,rotation,cell,worldspace,nullptr,nullptr,RE::ObjectRefHandle(),true,true).get();
                if(!replacement.lower) throw std::runtime_error("Failed to create stump");
            }
            replacement.upper=handler->CreateReferenceAtLocation(upperBase,upperPosition,rotation,cell,worldspace,nullptr,nullptr,RE::ObjectRefHandle(),true,true).get();
            if(!replacement.upper) throw std::runtime_error("Failed to create trunk");
            replacement.upper->SetActivationBlocked(false);
            spdlog::info("Stem {}: upper={:08X}, center=({},{},{}), radius={}, length={}, massFraction={}, discardedStumpTriangles={}, triangles={}/{}, caps={}/{}, wood={}",
                stem,replacement.upper->GetFormID(),result.trunkCenter.x,result.trunkCenter.y,result.trunkCenter.z,result.collisionRadius,cut.maxZ,result.stemMassFraction,result.stumpDiscardedTriangles,
                result.lowerTriangles,result.upperTriangles,result.lowerCapTriangles,result.capTriangles,cut.wood);
        }
        if(harvestSource.Tracked()) {
            timber::forest::Tree record;record.reference=harvestSource.reference;record.base=harvestSource.base;record.budget=harvestSource.budget;
            record.charred=replacements[0].charred;
            record.lower=replacements[0].lower->GetFormID();record.felledDay=GameDay();record.position=Stored(origin);record.rotation=Stored(rotation);
            record.cell=cell->GetFormID();record.world=worldspace?worldspace->GetFormID():0;
            record.stumpAsset=CaptureAsset(std::format("SkyTimber\\generated\\lower{:02}.nif",slot),false,slot,results[0].min,{results[0].max.x,results[0].max.y,height});
            forestState.trees.push_back(record);materializedForest.insert(record.reference);forestLoaded=true;forestReady=true;
        }
    } catch(...) {
        for(auto& cut:replacements) {Remove(cut.upper.get());Remove(cut.lower.get());}throw;
    }
    timber::marks::Forget(tree.get());tree->Disable();chopProgress.Forget(tree->GetHandle().native_handle());notchProgress.Forget(tree->GetHandle().native_handle());active.insert(active.end(),replacements.begin(),replacements.end());
    if(cause==timber::FallCause::Wind) {
        const auto now=std::chrono::steady_clock::now().time_since_epoch();
        windStorm.Spend(std::chrono::duration<double>(now).count(),settings.wind.cooldown);
        spdlog::info("Wind felling committed: ref={:08X}",tree->GetFormID());
    }
    Tick();Notify(timber::i18n::Format("SkyTimber: cut into {} independent trunks.",results.size()));
}
bool Buck(unsigned index,const RE::NiPoint3& impact,std::uint64_t strike,std::optional<RE::NiPoint3> normal,std::shared_ptr<const timber::GeometryOutput> geometry,bool fracture) {
    std::lock_guard stateGuard(stateMutex);
    if(index<active.size()) if(auto* player=RE::PlayerCharacter::GetSingleton();player&&player->GetGrabbedRef()==active[index].upper) {
        Notify(timber::i18n::Tr("SkyTimber: drop the piece before cutting it."));return true;
    }
    if(index>=active.size()||!active[index].upper||!active[index].upper->Get3D()) return false;
    if(TetherHeld(active[index].upper.get())) return true;
    ResetParkour(active[index]);
    if(WildfireHold(active[index].upper.get())) return true;
    if(active[index].delivery.Active()||active[index].brush.pending||active[index].delivering) {
        if(strike) HitFeedback(active[index].upper.get(),impact,normal.value_or(RE::NiPoint3{0,0,1}),0);
        Notify(timber::i18n::Tr("SkyTimber: finish collecting the remaining items before cutting this piece."));return true;
    }
    const auto parent=active[index];auto* root=parent.upper->Get3D();
    RE::NiPoint3 angles{};root->world.rotate.ToEulerAnglesXYZ(angles);
    const auto frame=Frame(root->world.translate,angles);
    float height=geometry?geometry->request.height:frame.CutHeight({impact.x,impact.y,impact.z});
    if(!std::isfinite(height)||height-parent.minZ<30||parent.maxZ-height<30) {if(strike) HitFeedback(parent.upper.get(),impact,normal.value_or(RE::NiPoint3{0,0,1}),0);Notify(timber::i18n::Tr("SkyTimber: cut at least 30 units from either end."));return true;}
    if(strike) {
        const auto progress=chopProgress.Strike(parent.upper->GetHandle().native_handle(),strike,timber::menu::GetSettings().hitsToBuck);
        if(!progress.accepted) return false;
        RecordNotch(parent.upper.get(),impact,normal.value_or(RE::NiPoint3{}),strike,timber::menu::GetSettings().hitsToBuck,false);
        HitFeedback(parent.upper.get(),impact,normal.value_or(RE::NiPoint3{0,0,1}),float(progress.hits)/progress.required);
        ShowNotch(parent.upper.get(),parent.meshPath,timber::menu::GetSettings().hitsToBuck,parent.yieldedSectors);
        spdlog::info("Bucking progress: log={:08X}, swing={}, hits={}/{}",parent.upper->GetFormID(),strike,progress.hits,progress.required);
        if(!progress.ready) {
            Notify(timber::i18n::Format("Axe hit: {} / {}",progress.hits,progress.required));return true;
        }
    }
    if(!geometry&&!fracture) {
        const auto selected=notchProgress.Get(parent.upper->GetHandle().native_handle(),timber::menu::GetSettings().hitsToBuck);
        if(selected.valid) height=selected.height*root->world.scale;
    }
    if(fracture&&GeometryBusy()) return false;
    if(!fracture&&(GeometryBusy()||!CanBuckAt(parent,impact))) {
        QueueWork(parent.upper->GetHandle(),true,impact,height);return true;
    }
    if(!modelSlots.Find(2)) {Notify(timber::i18n::Tr("SkyTimber: two uncached model slots needed; restart Skyrim."));return true;}
    if(!timber::budget::Fits(ReservedBodies(),1,timber::menu::GetSettings().maximumTimberPieces)) {Notify(timber::i18n::Format("SkyTimber: timber piece limit reached ({}/{}). Collect wood or wait for cleanup.",ReservedBodies(),timber::menu::GetSettings().maximumTimberPieces));return true;}
    if(!geometry) {
        const auto serial=++geometrySerial;const auto settings=timber::menu::GetSettings();auto physics=settings.physics;
        if(auto* body=PhysicsBody(parent.upper.get())) physics.mass=body->motion.GetMass();
        const auto scratch=dataPath/"SKSE"/"Plugins"/"SkyTimber"/"cache"/session/std::format("geometry{}",serial);
        timber::GeometryRequest request{WriteResourceCopy(parent.meshPath,scratch/"source.nif"),scratch,
            height,1,physics,{true,parent.yieldedSectors,-1,{settings.cutSurfaceDepth,settings.cutSurfaceWavelength,parent.upper->GetFormID()},settings.cutProfile},false,worldGeneration.load()};
        if(fracture) {request.options.profile.style=timber::CutStyle::Broken;request.options.profile.splinterLength=std::min(40.f,parent.radius);}
        const auto notch=notchProgress.Get(parent.upper->GetHandle().native_handle(),settings.hitsToBuck);
        if(!fracture) for(const auto& wound:notchProgress.All(parent.upper->GetHandle().native_handle(),settings.hitsToBuck)) {
            const bool selected=wound.height==notch.height&&wound.pointX==notch.pointX&&wound.pointY==notch.pointY&&wound.x==notch.x&&wound.y==notch.y;
            if(!selected||settings.keepNotchAfterCut)
                request.notches.push_back({{{wound.pointX,wound.pointY,wound.height},{wound.x,wound.y,0},1,.55f},wound.progress});
        }
        const auto handle=parent.upper->GetHandle();const auto mesh=parent.meshPath;const auto sectors=parent.yieldedSectors;
        const auto local=Point(frame.Local({impact.x,impact.y,impact.z}));
        if(geometryJob.Start(std::move(request))) geometryCompletion=[handle,mesh,sectors,local,fracture](auto prepared) {
            for(unsigned i=0;i<active.size();++i) if(active[i].upper&&active[i].upper->GetHandle()==handle&&!active[i].collectible&&active[i].meshPath==mesh) {
                auto* current=active[i].upper->Get3D();if(!current) return;
                const auto point=current->world.translate+current->world.rotate*local;
                if(active[i].yieldedSectors!=sectors) {if(fracture) active[i].pendingFracture=prepared->request.height;else QueueWork(handle,true,point,prepared->request.height);return;}
                Buck(i,point,0,{},std::move(prepared),fracture);return;
            }
            spdlog::info("Bucking completion cancelled: original piece was removed or replaced");
        };
        if(strike) Notify(timber::i18n::Tr("Hit registered. Preparing the cut..."));
        return true;
    }
    const auto slot=*modelSlots.Allocate(2);
    const auto lowerPath=std::format("SkyTimber\\generated\\upper{:02}.nif",slot);
    const auto upperPath=std::format("SkyTimber\\generated\\upper{:02}.nif",slot+1);
    std::filesystem::copy_file(geometry->request.directory/"lower0.nif",dataPath/"meshes"/lowerPath,std::filesystem::copy_options::overwrite_existing);
    std::filesystem::copy_file(geometry->request.directory/"upper0.nif",dataPath/"meshes"/upperPath,std::filesystem::copy_options::overwrite_existing);
    const auto& result=geometry->results[0];
    spdlog::info("Background bucking geometry took {:.1f} ms",geometry->milliseconds);
    auto* handler=RE::TESDataHandler::GetSingleton();std::array<ActiveCut,2> pieces;
    const float fraction=std::clamp((height-parent.minZ)/(parent.maxZ-parent.minZ),0.f,1.f);
    const auto shares=parent.material.Split(fraction);
    const auto brushShares=parent.brush.Split(fraction);
    const unsigned lowerWood=shares.first.Count();
    try {
        for(unsigned half=0;half<2;++half) {
            auto& piece=pieces[half];piece.group=parent.group;piece.created=std::chrono::steady_clock::now();piece.radius=parent.radius;
            piece.charred=parent.charred||timber::wildfire::Charred(parent.upper.get());
            piece.meshPath=half?upperPath:lowerPath;piece.minZ=half?0:parent.minZ;piece.maxZ=half?parent.maxZ-height:height;
            piece.fallSoundPlayed=true; // Bucking does not start another tree-fall creak.
            piece.stemHealth=fracture?1.f:parent.stemHealth;piece.fractureSound=fracture;
            if(fracture) if(auto* body=PhysicsBody(parent.upper.get())) if(auto* cell=parent.upper->GetParentCell()) if(auto* world=cell->GetbhkWorld()) {
                RE::BSReadLockGuard lock(world->worldLock);
                const auto* v=reinterpret_cast<const float*>(&body->motion.linearVelocity.quad);
                const auto* w=reinterpret_cast<const float*>(&body->motion.angularVelocity.quad);
                const auto* c=reinterpret_cast<const float*>(&body->motion.motionState.sweptTransform.centerOfMass1.quad);
                piece.restoredMotion=true;piece.inheritMotion=true;piece.restoredLinear={v[0],v[1],v[2]};piece.angularVelocity={w[0],w[1],w[2]};piece.inheritedCOM={c[0],c[1],c[2]};
            }
            piece.material=half?shares.second:shares.first;piece.brush=half?brushShares.second:brushShares.first;if(piece.charred) piece.brush.Burn();piece.wood=piece.material.Count();piece.yieldedSectors=parent.yieldedSectors;
            piece.harvest=parent.harvest;
            if(piece.harvest.Tracked()) piece.asset=CaptureAsset(piece.meshPath,true,slot+half,{result.min.x,result.min.y,piece.minZ},{result.max.x,result.max.y,piece.maxZ});
            piece.massFactor=parent.massFactor*(half?1-fraction:fraction);
            if(parent.crownWatch) {
                std::lock_guard contactLock(parent.crownWatch->mutex);
                for(unsigned sector=0;sector<6;++sector) piece.healthFractions[sector]=parent.crownWatch->health[sector]/std::max(.001f,parent.crownWatch->maximumHealth);
            }
            auto* base=handler->LookupForm<RE::BGSMovableStatic>(0x801+(slot+half)*2,"SkyTimber.esp");
            if(!base) throw std::runtime_error("Missing bucking slot");
            base->SetModel(piece.meshPath.c_str());SetBounds(base,{result.min.x,result.min.y,piece.minZ},{result.max.x,result.max.y,piece.maxZ});
            const auto position=half?Point(frame.World({0,0,height+2.f})):root->world.translate;
            piece.upper=handler->CreateReferenceAtLocation(base,position,angles,parent.upper->GetParentCell(),parent.upper->GetWorldspace(),nullptr,nullptr,RE::ObjectRefHandle(),true,true).get();
            if(!piece.upper) throw std::runtime_error("Failed to create bucked segment");
            piece.upper->SetActivationBlocked(false);
        }
    } catch(...) {for(auto& piece:pieces) Remove(piece.upper.get());throw;}
    pieces[0].original=parent.original;pieces[0].lower=parent.lower;
    Remove(parent.upper.get());active[index]=pieces[0];active.push_back(pieces[1]);
    spdlog::info("Bucked log {:08X}: localHeight={}, lengths={}/{}, wood={}+{}={}, removedSectors={}",parent.upper->GetFormID(),height,pieces[0].maxZ-pieces[0].minZ,pieces[1].maxZ,lowerWood,parent.wood-lowerWood,parent.wood,parent.yieldedSectors);
    Notify(fracture?timber::i18n::Tr("SkyTimber: the trunk broke under the impact."):timber::i18n::Tr("SkyTimber: trunk split; limb and cut short pieces to collect firewood."));
    return true;
}

void ProcessFractures() {
    if(GeometryBusy()||RE::UI::GetSingleton()->GameIsPaused()) return;
    const auto settings=timber::menu::GetSettings();
    for(unsigned i=0;i<active.size();++i) if(active[i].pendingFracture) {
        auto& cut=active[i];if(!settings.impactBreakage) {cut.pendingFracture.reset();continue;}
        auto* player=RE::PlayerCharacter::GetSingleton();auto* root=cut.upper?cut.upper->Get3D():nullptr;
        if(!root||cut.woodHinge||TetherHeld(cut.upper.get())||(player&&player->GetGrabbedRef()==cut.upper)) continue;
        const auto point=root->world*RE::NiPoint3{0,0,*cut.pendingFracture};
        cut.pendingFracture.reset();cut.stemHealth=std::max(.01f,cut.stemHealth);
        try {Buck(i,point,0,{},{},true);} catch(const std::exception& error) {spdlog::warn("Impact fracture retained original: {}",error.what());}
        break; // Never mutate active while its physics iterator is live.
    }
}
void SpawnTest(bool standing,float side,float distance,RE::FormID baseID) {
    std::lock_guard stateGuard(stateMutex);
    if(!ready||RE::UI::GetSingleton()->GameIsPaused()) return;
    if(pendingTest) {Notify(timber::i18n::Tr("SkyTimber: waiting for the test tree to load."));return;}
    auto* player=RE::PlayerCharacter::GetSingleton();
    auto* handler=RE::TESDataHandler::GetSingleton();
    auto* base=RE::TESForm::LookupByID<RE::TESObjectTREE>(baseID);
    if(!player||!base||!player->GetParentCell()) return;
    const RE::NiPoint3 angles{0,0,player->GetAngleZ()};
    const auto position=Point(Frame(player->GetPosition(),angles).World({side,standing?120.f:(distance>0?distance:timber::menu::GetSettings().spawnDistance),0}));
    pendingTest=handler->CreateReferenceAtLocation(base,position,angles,player->GetParentCell(),player->GetWorldspace(),nullptr,nullptr,RE::ObjectRefHandle(),true,true).get();
    if(!pendingTest) throw std::runtime_error("Failed to spawn test tree");
    testTrees.push_back(pendingTest);pendingSince=std::chrono::steady_clock::now();
    if(standing) {
        spdlog::info("Standing test pine {:08X}; waiting for a real weapon contact",pendingTest->GetFormID());
        pendingTest.reset();Notify(timber::i18n::Tr("SkyTimber: standing pine ready. Strike the trunk with an axe."));return;
    }
    spdlog::info("Spawned test pine {:08X}; will cut after 3D loads",pendingTest->GetFormID());
    Notify(timber::i18n::Tr("SkyTimber: test pine placed ahead; waiting for 3D."));
    Tick();
}
#include "NpcBackend.inl"
#include "TetherBackend.inl"

class Input final: public RE::BSTEventSink<RE::InputEvent*> {
    unsigned shift=0;
    unsigned control=0;
    std::chrono::steady_clock::time_point lastAction{};
    std::chrono::steady_clock::time_point lastDiagnostic{};
public:
    RE::BSEventNotifyControl ProcessEvent(RE::InputEvent* const* events,RE::BSTEventSource<RE::InputEvent*>*) override {
        timber::tasks::CaptureAndSubmit(stateMutex,[&](auto& pendingTasks) {
            timber::hits::UpdateAttackState();
            const auto timestamp=std::chrono::steady_clock::now();
            const bool periodic=timestamp-lastDiagnostic>std::chrono::milliseconds(250)&&!diagnosticQueued.exchange(true);
            if(periodic) {
                lastDiagnostic=timestamp;
                pendingTasks.emplace_back([] {
                    try {PeriodicUpdate();} catch(const std::exception& e) {spdlog::error("Periodic update failed: {}",e.what());}
                    diagnosticQueued=false;
                });
            }
            for(auto* event=events?*events:nullptr;event;event=event->next) {
                auto* button=event->AsButtonEvent();
                if(!button||button->GetDevice()!=RE::INPUT_DEVICE::kKeyboard) continue;
                const auto key=button->GetIDCode();
                if(key==0x2a||key==0x36) {
                    unsigned bit=key==0x2a?1u:2u;
                    if(button->IsPressed()) shift|=bit; else shift&=~bit;
                }
                if(key==0x1d||key==0x9d) {
                    unsigned bit=key==0x1d?1u:2u;
                    if(button->IsPressed()) control|=bit; else control&=~bit;
                }
                const auto now=std::chrono::steady_clock::now();
                if(key==kKeyF8&&button->IsDown()&&timber::menu::GetSettings().debugMenu&&now-lastAction>std::chrono::milliseconds(500)&&!queued.exchange(true)) {
                    lastAction=now;
                    const auto* keyboard=RE::BSInputDeviceManager::GetSingleton()->GetKeyboard();
                    const bool reset=shift!=0||(keyboard&&((keyboard->curState[0x2a]|keyboard->curState[0x36])&0x80));
                    const bool test=control!=0||(keyboard&&((keyboard->curState[0x1d]|keyboard->curState[0x9d])&0x80));
                    pendingTasks.emplace_back([reset,test] {
                        try {
                            if(reset) {RestoreAll();Notify(timber::i18n::Tr("SkyTimber: original trees restored."));}
                            else if(test) SpawnTest();
                            else Cut();
                        } catch(const std::exception& e) {Notify(std::string(timber::i18n::Tr("SkyTimber: "))+e.what());}
                        queued=false;
                    });
                }
            }
            // Poll readiness without a persistent worker thread or unbounded task recursion.
            if((pendingTest||timber::marks::NeedsTick()||timber::tasks::TimberTickDue(active,periodic))&&!tickQueued.exchange(true)) {
                const auto epoch=worldGeneration.load();
                pendingTasks.emplace_back([epoch]{
                    struct Release {~Release(){tickQueued=false;}} release;
                    if(epoch!=worldGeneration.load()) return;
                    try {Tick();} catch(const std::exception& e) {spdlog::error("Physics tick failed: {}",e.what());}
                });
            }
        },[](auto task) {SKSE::GetTaskInterface()->AddTask(std::move(task));});
        return RE::BSEventNotifyControl::kContinue;
    }
};
Input input;
void Save(SKSE::SerializationInterface* api) {
    std::lock_guard stateGuard(stateMutex);
    try {
        const auto forest=timber::forest::Encode(CaptureForest());const auto ledger=timber::harvest::Encode(harvestLedger.Save());
        std::array<std::uint32_t,2> commit{};
        for(unsigned i=0;i<4;++i) {commit[0]|=std::uint32_t(ledger[16+i])<<(8*i);commit[1]|=std::uint32_t(forest[8+i])<<(8*i);}
        if(!api->WriteRecord(kCommitRecord,1,commit)||!api->WriteRecord(kHarvestRecord,1,ledger.data(),static_cast<std::uint32_t>(ledger.size()))||
           !api->WriteRecord(kForestRecord,1,forest.data(),static_cast<std::uint32_t>(forest.size()))) {
            const std::uint8_t invalid=0;api->WriteRecord(kForestRecord,0,invalid);harvestLedger.Block();
            spdlog::error("Forest co-save write incomplete; invalid marker appended and collection blocked");
        }
        spdlog::info("Forest co-save snapshot: {} bytes geometry/state, {} bytes harvest ledger",forest.size(),ledger.size());
    } catch(const std::exception& e) {
        const std::uint8_t invalid=0;api->WriteRecord(kForestRecord,0,invalid);
        spdlog::error("Forest co-save snapshot refused: {}. Invalid marker written; cleanup records follow",e.what());
    }
    for(auto& cut:active) {
        SavedCut record{cut.original?cut.original->GetFormID():0,cut.lower?cut.lower->GetFormID():0,cut.upper?cut.upper->GetFormID():0};
        if(!api->WriteRecord(kRecord,1,record)) spdlog::error("Cannot write cleanup record");
    }
    // A save may land in the brief asynchronous mark-load window. Record its
    // temporary carrier for the same authenticated-namespace cleanup on load.
    for(auto id:timber::marks::CleanupReferences()) {
        SavedCut record{0,0,id};
        if(!api->WriteRecord(kRecord,1,record)) spdlog::error("Cannot write mark cleanup record");
    }
    for(auto& tree:testTrees) {
        const auto id=tree->GetFormID();
        if(!api->WriteRecord(kTestRecord,1,id)) spdlog::error("Cannot write test tree cleanup record");
    }
    for(const auto& tree:forestState.trees) if(tree.restoredAfterFailure||!materializedForest.contains(tree.reference)) {
        SavedCut stump{tree.reference,tree.lower,0};api->WriteRecord(kRecord,1,stump);
        for(const auto& piece:tree.pieces) {SavedCut body{0,0,piece.reference};api->WriteRecord(kRecord,1,body);}
    }
}
void Load(SKSE::SerializationInterface* api) {
    std::lock_guard stateGuard(stateMutex);
    harvestLedger.Reset();bool harvestSeen=false,harvestValid=false,forestSeen=false,forestBad=false,commitSeen=false;
    forestState={};materializedForest.clear();failedForest.clear();forestLoaded=false;forestReady=false;
    std::array<std::uint32_t,2> expected{},actual{};
    saved.clear();
    savedTests.clear();
    std::uint32_t type,version,length;
    while(api->GetNextRecordInfo(type,version,length)) {
        if(type==kCommitRecord) {
            if(commitSeen||version!=1||length!=sizeof(expected)||api->ReadRecordData(expected)!=sizeof(expected)) forestBad=true;
            commitSeen=true;continue;
        }
        if(type==kForestRecord) {
            if(forestSeen||version!=1||length>timber::forest::maxPayloadBytes||length<24) {forestSeen=true;forestBad=true;continue;}
            forestSeen=true;std::vector<std::uint8_t> bytes(length);
            if(api->ReadRecordData(bytes.data(),length)!=length) {forestBad=true;continue;}
            for(unsigned i=0;i<4;++i) actual[1]|=std::uint32_t(bytes[8+i])<<(8*i);
            auto decoded=timber::forest::Decode(bytes);
            if(!decoded.snapshot) {forestBad=true;spdlog::error("Forest co-save rejected: {}",decoded.error);continue;}
            auto resolved=std::move(*decoded.snapshot);std::set<RE::FormID> identities;
            std::erase_if(resolved.trees,[&](auto& tree) {
                RE::FormID reference=0,base=0;
                if(!api->ResolveFormID(tree.reference,reference)||!api->ResolveFormID(tree.base,base)||!reference||!base) {forestBad=true;return true;}
                if(!identities.insert(reference).second) forestBad=true;
                tree.reference=reference;tree.base=base;RE::FormID lower=0;api->ResolveFormID(tree.lower,lower);tree.lower=lower;
                const auto remap=[&](RE::FormID id){RE::FormID result=0;if(id&&!api->ResolveFormID(id,result)) forestBad=true;return result;};
                tree.cell=remap(tree.cell);tree.world=remap(tree.world);
                for(auto& piece:tree.pieces) {RE::FormID upper=0;api->ResolveFormID(piece.reference,upper);piece.reference=upper;piece.cell=remap(piece.cell);piece.world=remap(piece.world);if(piece.recipient) {RE::FormID recipient=0;if(api->ResolveFormID(piece.recipient,recipient)) piece.recipient=recipient;else piece.recipient=0xFFFFFFFF;}}
                return false;
            });
            for(const auto& asset:resolved.assets) modelSlots.Reserve(asset.slot);
            for(const auto& tree:resolved.trees) for(const auto& piece:tree.pieces) modelSlots.Reserve(piece.slot);
            forestState=std::move(resolved);continue;
        }
        if(type==kHarvestRecord) {
            if(harvestSeen||version!=1||length>timber::harvest::maxEncodedSize||length<20) {
                harvestSeen=true;harvestValid=false;harvestLedger.Block();spdlog::error("Harvest record duplicated, unsupported or invalid size; collection blocked");continue;
            }
            harvestSeen=true;std::vector<std::uint8_t> bytes(length);
            if(api->ReadRecordData(bytes.data(),length)!=length) {harvestLedger.Block();spdlog::error("Harvest record truncated; collection blocked");continue;}
            for(unsigned i=0;i<4;++i) actual[0]|=std::uint32_t(bytes[16+i])<<(8*i);
            auto decoded=timber::harvest::Decode(bytes);
            if(!decoded.snapshot) {harvestLedger.Block();spdlog::error("{}; collection blocked",decoded.error);continue;}
            timber::harvest::Snapshot resolved;resolved.blocked=decoded.snapshot->blocked;unsigned missing=0;
            for(const auto& entry:decoded.snapshot->entries) {
                RE::FormID reference=0,base=0;
                if(!api->ResolveFormID(entry.reference,reference)||!api->ResolveFormID(entry.base,base)||!reference||!base) {++missing;resolved.blocked=true;continue;}
                resolved.entries.push_back({reference,base,entry.budget,entry.issued});
            }
            const bool loaded=harvestLedger.Load(resolved);
            harvestValid=loaded&&missing==0;
            if(!loaded) spdlog::error("Resolved harvest identities collided or invalid; collection blocked");
            spdlog::info("Harvest ledger loaded: {} sources, {} missing forms, blocked={}",resolved.entries.size(),missing,harvestLedger.Blocked());
            continue;
        }
        if(type==kTestRecord&&version==1&&length==sizeof(RE::FormID)) {
            RE::FormID oldID=0,newID=0;
            if(api->ReadRecordData(oldID)==sizeof(oldID)&&api->ResolveFormID(oldID,newID)) savedTests.push_back(newID);
            continue;
        }
        if(type!=kRecord||version!=1||length!=sizeof(SavedCut)) continue;
        SavedCut record{},resolved{};
        if(api->ReadRecordData(record)!=sizeof(record)) continue;
        if(!record.original||api->ResolveFormID(record.original,resolved.original)) {
            api->ResolveFormID(record.lower,resolved.lower); api->ResolveFormID(record.upper,resolved.upper);
            saved.push_back(resolved);
        }
    }
    if((commitSeen||forestSeen||harvestSeen)&&(!commitSeen||!forestSeen||!harvestSeen||actual!=expected)) forestBad=true;
    if(forestBad) {forestState={};harvestLedger.Block();spdlog::error("Forest co-save commit invalid, incomplete or unresolved; state discarded and collection blocked");}
    else forestLoaded=forestSeen;
    if(harvestLedger.Blocked()&&forestLoaded&&harvestValid) {
        const bool prepaidValid=timber::forest::PrepaidHarvestMatches(forestState,harvestLedger);
        harvestLedger.VerifySavedBlock(prepaidValid);
        if(prepaidValid) spdlog::info("Wood collection can be unlocked from the SkyTimber menu");
        else spdlog::warn("Wood collection cannot be unlocked: missing prepaid harvest allowances");
    }
}
void Message(SKSE::MessagingInterface::Message* message) {
    std::unique_lock stateGuard(stateMutex);
    switch(message->type) {
    case SKSE::MessagingInterface::kDataLoaded:
        // A direct start in an exterior cell can skip kNewGame. Save loads still
        // clear readiness on revert until their own forest record has been read.
        forestReady=true;
        timber::i18n::Initialize();
        ready=RE::TESDataHandler::GetSingleton()->LookupForm<RE::TESObjectSTAT>(0x800,"SkyTimber.esp")!=nullptr&&
            RE::TESDataHandler::GetSingleton()->LookupForm<RE::BGSMovableStatic>(0x801+2*(kSlots-1),"SkyTimber.esp")!=nullptr;
        for(unsigned slot=0;slot<kSlots;++slot) {
            if(auto* log=RE::TESDataHandler::GetSingleton()->LookupForm<RE::BGSMovableStatic>(0x801+2*slot,"SkyTimber.esp")) log->fullName=timber::i18n::Tr("Felled tree");
        }
        if(auto* brush=RE::TESDataHandler::GetSingleton()->LookupForm<RE::TESObjectMISC>(0xC0A,"SkyTimber.esp")) brush->fullName=timber::i18n::Tr("Brushwood");
        RE::BSInputDeviceManager::GetSingleton()->AddEventSink(&input);
        timber::menu::Register(DispatchMenuAction);
        timber::hits::Register(OnWeaponHit);
        timber::world::Register(OnWorldImpact);
        timber::woodcutting::Register();
        timber::compat::Register(dataPath);
        timber::wildfire::Register(dataPath/"SKSE/Plugins/Wildfire/Refs/SkyTimber.json");
        timber::audio::Register(dataPath);
        timber::interaction::Register(WorkTarget,Interact);
        timber::prompts::Register(WorkTarget,Interact);
        timber::marks::Initialize(dataPath,CopyResource,[]{return modelSlots.Allocate(1);});
        spdlog::info("Data loaded, esp={}",ready);break;
    case SKSE::MessagingInterface::kPreLoadGame:
        RestoreAll();harvestLedger.Reset();break;
    case SKSE::MessagingInterface::kPostLoadGame: {
        const auto generation=worldGeneration.load();
        stateGuard.unlock();
        SKSE::GetTaskInterface()->AddTask([generation]{RestoreSaved(generation);});
        break;
    }
    case SKSE::MessagingInterface::kNewGame:
        for(auto& cut:active) ResetParkour(cut);
        timber::marks::Reset();
        timber::audio::Reset();
        ++worldGeneration;deferredWork.clear();
        timber::hits::Reset();
        timber::wildfire::Reset();timber::world::Reset();worldDamage.Reset();windStorm.Reset();
        timber::interaction::Reset();timber::prompts::Reset();chopProgress.Reset();notchProgress.Reset();harvestLedger.Reset();
        active.clear();saved.clear();savedTests.clear();testTrees.clear();pendingTest.reset();forestState={};materializedForest.clear();failedForest.clear();forestLoaded=false;forestReady=true;break;
    default:break;
    }
}
}
extern "C" __declspec(dllexport) constinit SKSE::PluginVersionData SKSEPlugin_Version=[] {
    SKSE::PluginVersionData version;
    version.PluginVersion({0,4,2,0});version.PluginName("SkyTimber");version.AuthorName("SkyTimber");
    version.UsesAddressLibrary();version.UsesUpdatedStructs();
version.CompatibleVersions({REL::Version(1,5,97,0),REL::Version(1,6,640,0),REL::Version(1,6,1170,0),REL::Version(1,6,1179,1),REL::Version(1,7,99,0),REL::Version(1,7,104,0)});
    version.MinimumRequiredXSEVersion({2,0,20,0});
    return version;
}();
namespace {
bool RuntimeAllowed(REL::Version version) {
#ifdef SKYTIMBER_MULTI_RUNTIME
    constexpr bool multi=true;
#else
    constexpr bool multi=false;
#endif
    return timber::runtime::Allowed({version[0],version[1],version[2],version[3]},multi);
}
}
// SE 1.5.97 discovers plugins through Query; AE uses the version declaration.
extern "C" __declspec(dllexport) bool SKSEPlugin_Query(const SKSE::QueryInterface* query,SKSE::PluginInfo* info) {
    info->infoVersion=SKSE::PluginInfo::kVersion;info->name="SkyTimber";info->version=REL::Version(0,4,2,0).pack();
    if(!query||query->IsEditor()||!RuntimeAllowed(query->RuntimeVersion())) return false;
    const auto v=query->RuntimeVersion();
    return timber::runtime::SKSEAllowed({v[0],v[1],v[2],v[3]},timber::runtime::Unpack(query->SKSEVersion()));
}
extern "C" __declspec(dllexport) bool SKSEPlugin_Load(const SKSE::LoadInterface* skse) {
    // Reject unknown layouts before initializing Address Library or game hooks.
    if(!skse||skse->IsEditor()||!RuntimeAllowed(skse->RuntimeVersion())) return false;
    const auto runtimeVersion=skse->RuntimeVersion();
    if(!timber::runtime::SKSEAllowed({runtimeVersion[0],runtimeVersion[1],runtimeVersion[2],runtimeVersion[3]},timber::runtime::Unpack(skse->SKSEVersion()))) return false;
    SKSE::Init(skse);
    auto logPath=SKSE::log::log_directory();
    if(!logPath) return false;
    auto sink=std::make_shared<spdlog::sinks::basic_file_sink_mt>((*logPath/"SkyTimber.log").string(),true);
    spdlog::set_default_logger(std::make_shared<spdlog::logger>("SkyTimber",sink));
    spdlog::flush_on(spdlog::level::info);
    std::array<wchar_t,32768> executable{};
    const auto pathLength=REX::W32::GetModuleFileNameW(nullptr,executable.data(),static_cast<std::uint32_t>(executable.size()));
    if(!pathLength||pathLength>=executable.size()) return false;
    dataPath=std::filesystem::path(executable.data()).parent_path()/"Data";
    timber::menu::Load(dataPath/"SKSE"/"Plugins"/"SkyTimber.ini");
    session=cacheSession.Start(dataPath/"SKSE"/"Plugins"/"SkyTimber"/"cache");
    SKSE::GetMessagingInterface()->RegisterListener(Message);
    auto* serialization=SKSE::GetSerializationInterface();
    serialization->SetUniqueID(0x53544D42);serialization->SetSaveCallback(Save);serialization->SetLoadCallback(Load);
    serialization->SetRevertCallback([](auto*){std::lock_guard stateGuard(stateMutex);timber::prompts::Reset();timber::interaction::Reset();timber::audio::Reset();timber::marks::Reset();timber::wildfire::Reset();timber::world::Reset();worldDamage.Reset();windStorm.Reset();++worldGeneration;deferredWork.clear();saved.clear();savedTests.clear();harvestLedger.Reset();forestState={};materializedForest.clear();failedForest.clear();forestLoaded=false;forestReady=false;});
    spdlog::info("SkyTimber 0.4.2: runtime={}, controlFlagsOffset={}, Data {}",REL::Module::get().version().string(),
        *timber::runtime::ControlFlags({skse->RuntimeVersion()[0],skse->RuntimeVersion()[1],skse->RuntimeVersion()[2],skse->RuntimeVersion()[3]}),dataPath.string());
    return true;
}

extern "C" __declspec(dllexport) const SkyTimberNPCAPI::API* SkyTimber_GetNpcAPI(std::uint32_t version) noexcept {return version==1?&npcBackend::api:version==2?&npcBackend::api2.base:version==3?&npcBackend::wholeTreeAPI.base:version==SkyTimberNPCAPI::fieldHarvestVersion?&npcBackend::fieldHarvestAPI.base:nullptr;}

extern "C" __declspec(dllexport) const SkyTimberTetherAPI::API* SkyTimber_GetTetherAPI(std::uint32_t version) noexcept {return version==SkyTimberTetherAPI::version?&tetherBackend::api:nullptr;}
