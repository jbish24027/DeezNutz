#pragma once

namespace Events {
    // Hotkey handling (toggle on/off, and capture of a new key from the menu).
    void Register();

    // Menu asks for the next keyboard key press to become the hotkey.
    inline std::atomic<bool> capturingHotkey{false};

    // Same, for the detach-camera key.
    inline std::atomic<bool> capturingDetachHotkey{false};
}
