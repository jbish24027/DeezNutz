#pragma once
#include <string>

// Core logic: periodically scan for hostile actors around the player and make the player fight them.
namespace Manager {
    // Called from the game's main thread only.
    void Tick();

    // Starts the background timer that queues Tick() on the main thread. Call once.
    void StartTimer();

    // Game state transitions (new game / load / before load).
    void OnGameLoaded();
    void OnGameUnloading();

    // Hand control of the player back immediately (safe to call from the main thread, e.g. an input event).
    void ReleaseControl(const char* reason);

    // Flip Settings::enabled and release control if turning off.
    void Toggle();

    // Flip Settings::detachCamera; if the auto-pilot is running, the camera is detached / re-attached right away.
    void ToggleDetach();

    // For the menu.
    std::string GetStatus();
    int GetCandidateCount();
    bool IsControllingPlayer();
}
