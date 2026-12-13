#include "Events.h"
#include "MCP.h"
#include "Manager.h"
#include "Settings.h"
#include "logger.h"

void OnMessage(SKSE::MessagingInterface::Message* message) {
    switch (message->type) {
        case SKSE::MessagingInterface::kDataLoaded:
            Settings::Load();
            MCP::Register();
            Manager::StartTimer();
            break;
        case SKSE::MessagingInterface::kInputLoaded:
            Events::Register();
            break;
        case SKSE::MessagingInterface::kPreLoadGame:
            Manager::OnGameUnloading();
            break;
        case SKSE::MessagingInterface::kNewGame:
        case SKSE::MessagingInterface::kPostLoadGame:
            Manager::OnGameLoaded();
            break;
        default:
            break;
    }
}

SKSEPluginLoad(const SKSE::LoadInterface* skse) {
    SKSE::Init(skse);
    SetupLog();
    logger::info("Plugin loaded");
    SKSE::GetMessagingInterface()->RegisterListener(OnMessage);
    return true;
}
