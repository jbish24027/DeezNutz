ScriptName SkyrimFairStallCounter extends ObjectReference
{A stall's counter (FairShops.cs): an activator with the counter's own model, named for the
stall. The keepers stand behind deep counters and tall goods hide them, so from the street
they could be out of reach (2026-09-25). Using the counter opens its keeper's barter menu.
2026-10-24: a barter menu opened straight from the world drew nothing under Skyrim Souls
(blur only), while trade from a conversation works. The counter now starts a conversation
with the keeper first and opens the barter menu inside it, like a vendor's trade line does.}

float Property Reach = 280.0 Auto
{How far from the counter the keeper may be.}

int Property KeeperRefId Auto

string Property KeeperPlugin Auto
{The keeper's own reference (its FormID in the plugin), looked up when the counter is used.}

actorbase Property Keeper Auto
{Retired: a keeper's reference runs on a copy of this record made at load (their faces come
from a leveled list), so a search by it found nobody (2026-09-25). KeeperRefId is used now.}

Event OnActivate(ObjectReference akActionRef)
    actor player = game.GetPlayer()
    if !(akActionRef == player)
        return
    endif
    actor k = None
    if KeeperRefId > 0 && !(KeeperPlugin == "")
        k = (game.GetFormFromFile(KeeperRefId, KeeperPlugin) as actor)
    endif
    if !k
        debug.Trace("SkyrimFairStallCounter: no keeper for " + Self + " (" + KeeperRefId + ")", 0)
        return
    endif
    if k.IsDead() || !k.Is3DLoaded()
        return
    endif
    ; Talk first: the keeper's conversation is the path vendor trade normally takes.
    k.Activate(player)
    float waited = 0.0
    while !UI.IsMenuOpen("Dialogue Menu") && waited < 2.0
        Utility.WaitMenuMode(0.1)
        waited += 0.1
    endwhile
    debug.Trace("SkyrimFairStallCounter: " + k + " dialogue=" + UI.IsMenuOpen("Dialogue Menu") + " after " + waited + "s")
    k.ShowBarterMenu()
EndEvent
