#pragma once
#include <RE/Skyrim.h>
#include <SKSE/SKSE.h>
#include <spdlog/sinks/basic_file_sink.h>

// Authoria 2026-12-10: FindCollidableRef crashed (SkyrimSE+0E82760 / +0E8C256) when a ray pick
// returned a collidable whose owner is not a normal world object. Guard it instead of crashing.
#include <atomic>
namespace timber {
inline std::atomic<unsigned> guardedCollidableFaults{0};
inline RE::TESObjectREFR* SafeCollidableRefRaw(const RE::hkpCollidable* c,bool* faulted) noexcept {
    __try {return RE::TESHavokUtilities::FindCollidableRef(*c);}
    __except(1) {*faulted=true;return nullptr;}
}
inline RE::TESObjectREFR* SafeCollidableRef(const RE::hkpCollidable& c) {
    bool faulted=false;auto* ref=SafeCollidableRefRaw(&c,&faulted);
    if(faulted&&guardedCollidableFaults.fetch_add(1)<8) spdlog::warn("Guarded a bad collidable lookup (crash avoided)");
    return ref;
}
}
