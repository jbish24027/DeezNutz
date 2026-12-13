#include "Events.h"

#include "Manager.h"
#include "Settings.h"

namespace {
    class InputSink : public RE::BSTEventSink<RE::InputEvent*> {
    public:
        static InputSink* GetSingleton() {
            static InputSink instance;
            return &instance;
        }

        RE::BSEventNotifyControl ProcessEvent(RE::InputEvent* const* a_event,
                                              RE::BSTEventSource<RE::InputEvent*>*) override {
            if (!a_event) return RE::BSEventNotifyControl::kContinue;

            for (auto e = *a_event; e; e = e->next) {
                if (e->GetEventType() != RE::INPUT_EVENT_TYPE::kButton) continue;
                auto button = e->AsButtonEvent();
                if (!button || !button->IsDown()) continue;
                if (button->GetDevice() != RE::INPUT_DEVICE::kKeyboard) continue;

                const std::uint32_t key = button->GetIDCode();

                if (Events::capturingHotkey) {
                    Events::capturingHotkey = false;
                    if (key != 1) {  // Esc cancels
                        Settings::hotkey = key;
                        Settings::dirty = true;
                    }
                    continue;
                }

                if (Events::capturingDetachHotkey) {
                    Events::capturingDetachHotkey = false;
                    if (key != 1) {  // Esc cancels
                        Settings::detachHotkey = key;
                        Settings::dirty = true;
                    }
                    continue;
                }

                const bool isToggle = Settings::hotkey != 0 && key == Settings::hotkey;
                const bool isDetach = Settings::detachHotkey != 0 && key == Settings::detachHotkey;
                if (!isToggle && !isDetach) continue;
                if (auto ui = RE::UI::GetSingleton(); ui && ui->GameIsPaused()) continue;

                if (isToggle) Manager::Toggle();
                if (isDetach) Manager::ToggleDetach();
            }
            return RE::BSEventNotifyControl::kContinue;
        }
    };
}

namespace Events {
    void Register() {
        if (auto input = RE::BSInputDeviceManager::GetSingleton()) {
            input->AddEventSink(InputSink::GetSingleton());
            logger::info("Hotkey input sink registered");
        }
    }
}
