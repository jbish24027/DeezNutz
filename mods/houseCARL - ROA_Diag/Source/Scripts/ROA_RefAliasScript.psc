ScriptName ROA_RefAliasScript extends ReferenceAlias

bool ROA_DebounceRunning = false
ObjectReference ROA_PendingEquipRef
ObjectReference ROA_PendingUnequipRef
bool ROA_MagicEffectWatcherEnabled = false
Form ROA_PendingUnequipForm
bool ROA_HasPendingUnequip = false
bool ROA_EventPulse = false
bool ROA_HasPendingEquip = false
Form ROA_PendingEquipForm

float Property ROA_EquipDebounceDelaySeconds = 0.2 Auto

quest Property ROA_ArcanaMainQuest Auto

globalvariable Property ROA_DBG_Sigil Auto

Function ROA_Trace(string msg)
    if !(ROA_DBG_Sigil == None) && ROA_DBG_Sigil.GetValueInt() == 1
        debug.Trace("ROA_RefAliasScript :: " + msg, 0)
    endif
EndFunction

ROA_QuestScript Function GetBrain()
    quest q = ROA_ArcanaMainQuest
    if q == None
        ROA_Trace("GetBrain() -> None (ROA_ArcanaMainQuest not filled)")
        return None
    endif
    ROA_QuestScript brain = (q as ROA_QuestScript)
    if brain == None
        ROA_Trace("GetBrain() -> cast failed (Quest exists, script missing?)")
    endif
    return brain
EndFunction

Event OnInit()
    ROA_Trace("OnInit()")
    dest_referencealiasext.RegisterForSpellTomeReadEvent((Self as ReferenceAlias))
    ROA_QuestScript brain = GetBrain()
    if !(brain == None)
        ROA_Trace("OnInit() -> Brain OK, syncing player + forwarding init")
        brain.ROA_AliasSyncPlayer(GetActorReference())
        brain.ROA_AliasOnInit()
    else
        ROA_Trace("OnInit() -> Brain=None (cannot forward)")
        if !(ROA_DBG_Sigil == None) && ROA_DBG_Sigil.GetValueInt() == 1
            debug.Notification("ROA - [Alias] Brain=None (ROA_ArcanaMainQuest not filled or script missing)")
        endif
    endif
EndEvent

Event OnPlayerLoadGame()
    ROA_Trace("OnPlayerLoadGame()")
    dest_referencealiasext.RegisterForSpellTomeReadEvent((Self as ReferenceAlias))
    ROA_QuestScript brain = GetBrain()
    if !(brain == None)
        ROA_Trace("OnPlayerLoadGame() -> Brain OK, syncing player + forwarding load-game")
        brain.ROA_AliasSyncPlayer(GetActorReference())
        brain.ROA_AliasOnPlayerLoadGame()
    else
        ROA_Trace("OnPlayerLoadGame() -> Brain=None (cannot forward)")
        if !(ROA_DBG_Sigil == None) && ROA_DBG_Sigil.GetValueInt() == 1
            debug.Notification("ROA - [Alias] OnPlayerLoadGame Brain=None")
        endif
    endif
EndEvent

Event OnSpellTomeRead(Book akBook, Spell akSpell, ObjectReference akContainer)
    ROA_Trace("OnSpellTomeRead() -> Book=" + akBook + " Spell=" + akSpell + " Container=" + akContainer)
    ROA_QuestScript brain = GetBrain()
    if !(brain == None)
        brain.ROA_AliasSyncPlayer(GetActorReference())
        brain.ROA_HandleSpellTomeRead(akBook, akSpell, akContainer)
    else
        ROA_Trace("OnSpellTomeRead() -> Brain=None (dropped)")
    endif
EndEvent

Event OnSpellCast(Form spellForm)
    ROA_Trace("OnSpellCast() -> SpellForm=" + spellForm)
    ROA_QuestScript brain = GetBrain()
    if !(brain == None)
        brain.ROA_AliasSyncPlayer(GetActorReference())
        brain.ROA_HandleSpellCast(spellForm)
    else
        ROA_Trace("OnSpellCast() -> Brain=None (dropped)")
    endif
EndEvent

Function ROA_SetMagicEffectWatcher(bool abEnable)
    ROA_MagicEffectWatcherEnabled = abEnable
    if abEnable
    endif
    ROA_GoToEquipState(ROA_DebounceRunning)
EndFunction

Function ROA_GoToEquipState(bool abBusy)
    if abBusy
        if ROA_MagicEffectWatcherEnabled
            GotoState("BusyWatching")
        else
            GotoState("Busy")
        endif
    elseif ROA_MagicEffectWatcherEnabled
        GotoState("ActiveWatching")
    else
        GotoState("Active")
    endif
EndFunction

Function ROA_ForwardMagicEffectApply(ObjectReference akCaster, MagicEffect akEffect)
    ROA_QuestScript brain = GetBrain()
    if brain == None
        ROA_Trace("OnMagicEffectApply() -> Brain=None (dropped)")
        return
    endif
    if !brain.ROA_IsRitualRunning()
        return
    endif
    ROA_Trace("OnMagicEffectApply() -> Caster=" + akCaster + " Effect=" + akEffect)
    brain.ROA_AliasSyncPlayer(GetActorReference())
    brain.ROA_HandleMagicEffectApply(akCaster, akEffect)
EndFunction

Function ROA_CaptureEquipEvent(Form akBaseObject, ObjectReference akReference)
    ROA_PendingEquipForm = akBaseObject
    ROA_PendingEquipRef = akReference
    ROA_HasPendingEquip = true
    ROA_EventPulse = true
    ROA_Trace("CaptureEquip -> HasPendingEquip=TRUE, Form=" + akBaseObject + " Ref=" + akReference)
EndFunction

Function ROA_CaptureUnequipEvent(Form akBaseObject, ObjectReference akReference)
    ROA_PendingUnequipForm = akBaseObject
    ROA_PendingUnequipRef = akReference
    ROA_HasPendingUnequip = true
    ROA_EventPulse = true
    ROA_Trace("CaptureUnequip -> HasPendingUnequip=TRUE, Form=" + akBaseObject + " Ref=" + akReference)
EndFunction

Function ROA_KickDebounceRunner()
    if ROA_DebounceRunning
        ROA_Trace("KickDebounceRunner -> already running (ignored)")
        return
    endif
    ROA_DebounceRunning = true
    ROA_Trace("KickDebounceRunner -> START (Delay=" + ROA_EquipDebounceDelaySeconds + ")")
    ROA_GoToEquipState(true)
    ROA_DebounceRunner()
EndFunction

Function ROA_DebounceRunner()
    int safety = 0
    ROA_Trace("DebounceRunner -> enter loop")
    while safety < 50
        ROA_EventPulse = false
        utility.Wait(ROA_EquipDebounceDelaySeconds)
        if ROA_EventPulse
            safety = safety + 1
            if safety <= 5 || safety % 10 == 0
                ROA_Trace("DebounceRunner -> pulse detected (safety=" + safety + "), continuing")
            endif
        else
            ROA_Trace("DebounceRunner -> quiet window achieved (safety=" + safety + "), forwarding")
            safety = 999
        endif
    endwhile
    if safety >= 50
        ROA_Trace("DebounceRunner -> safety limit reached, forcing forward")
    endif
    ROA_ForwardPendingEvents()
    ROA_DebounceRunning = false
    ROA_Trace("DebounceRunner -> END, returning to Active")
    ROA_GoToEquipState(false)
EndFunction

Function ROA_ForwardPendingEvents()
    ROA_Trace("ForwardPendingEvents -> begin (HasEquip=" + ROA_HasPendingEquip + ", HasUnequip=" + ROA_HasPendingUnequip + ")")
    ROA_QuestScript brain = GetBrain()
    if brain == None
        ROA_Trace("ForwardPendingEvents -> Brain=None, clearing pending + abort")
        if !(ROA_DBG_Sigil == None) && ROA_DBG_Sigil.GetValueInt() == 1
            debug.Notification("ROA - [Alias] ForwardPendingEvents Brain=None")
        endif
        ROA_HasPendingEquip = false
        ROA_HasPendingUnequip = false
        ROA_PendingEquipForm = None
        ROA_PendingEquipRef = None
        ROA_PendingUnequipForm = None
        ROA_PendingUnequipRef = None
        return
    endif
    brain.ROA_AliasSyncPlayer(GetActorReference())
    ROA_Trace("ForwardPendingEvents -> Brain OK, player synced")
    if ROA_HasPendingEquip
        Form fE = ROA_PendingEquipForm
        ObjectReference rE = ROA_PendingEquipRef
        ROA_HasPendingEquip = false
        ROA_PendingEquipForm = None
        ROA_PendingEquipRef = None
        if !(fE == None)
            ROA_Trace("ForwardPendingEvents -> FORWARD EQUIP: " + fE + " Ref=" + rE)
            brain.ROA_HandleObjectEquipped(fE, rE)
        else
            ROA_Trace("ForwardPendingEvents -> EQUIP pending was None (dropped)")
        endif
    endif
    if ROA_HasPendingUnequip
        Form fU = ROA_PendingUnequipForm
        ObjectReference rU = ROA_PendingUnequipRef
        ROA_HasPendingUnequip = false
        ROA_PendingUnequipForm = None
        ROA_PendingUnequipRef = None
        if !(fU == None)
            ROA_Trace("ForwardPendingEvents -> FORWARD UNEQUIP: " + fU + " Ref=" + rU)
            brain.ROA_HandleObjectUnequipped(fU, rU)
        else
            ROA_Trace("ForwardPendingEvents -> UNEQUIP pending was None (dropped)")
        endif
    endif
    ROA_Trace("ForwardPendingEvents -> end")
EndFunction

Auto State Active
    Event OnObjectUnequipped(Form akBaseObject, ObjectReference akReference)
        ROA_Trace("OnObjectUnequipped(ACTIVE) capture -> " + akBaseObject + " Ref=" + akReference)
        ROA_CaptureUnequipEvent(akBaseObject, akReference)
        ROA_KickDebounceRunner()
    EndEvent

    Event OnObjectEquipped(Form akBaseObject, ObjectReference akReference)
        ROA_Trace("OnObjectEquipped(ACTIVE) capture -> " + akBaseObject + " Ref=" + akReference)
        ROA_CaptureEquipEvent(akBaseObject, akReference)
        ROA_KickDebounceRunner()
    EndEvent

    Event OnMagicEffectApply(ObjectReference akCaster, MagicEffect akEffect)
    EndEvent

EndState

State ActiveWatching
    Event OnMagicEffectApply(ObjectReference akCaster, MagicEffect akEffect)
        ROA_ForwardMagicEffectApply(akCaster, akEffect)
    EndEvent

    Event OnObjectUnequipped(Form akBaseObject, ObjectReference akReference)
        ROA_Trace("OnObjectUnequipped(ACTIVE_WATCHING) capture -> " + akBaseObject + " Ref=" + akReference)
        ROA_CaptureUnequipEvent(akBaseObject, akReference)
        ROA_KickDebounceRunner()
    EndEvent

    Event OnObjectEquipped(Form akBaseObject, ObjectReference akReference)
        ROA_Trace("OnObjectEquipped(ACTIVE_WATCHING) capture -> " + akBaseObject + " Ref=" + akReference)
        ROA_CaptureEquipEvent(akBaseObject, akReference)
        ROA_KickDebounceRunner()
    EndEvent

EndState

State BusyWatching
    Event OnMagicEffectApply(ObjectReference akCaster, MagicEffect akEffect)
        ROA_ForwardMagicEffectApply(akCaster, akEffect)
    EndEvent

    Event OnObjectUnequipped(Form akBaseObject, ObjectReference akReference)
        ROA_Trace("OnObjectUnequipped(BUSY_WATCHING) capture -> " + akBaseObject + " Ref=" + akReference)
        ROA_CaptureUnequipEvent(akBaseObject, akReference)
    EndEvent

    Event OnObjectEquipped(Form akBaseObject, ObjectReference akReference)
        ROA_Trace("OnObjectEquipped(BUSY_WATCHING) capture -> " + akBaseObject + " Ref=" + akReference)
        ROA_CaptureEquipEvent(akBaseObject, akReference)
    EndEvent

EndState

State Busy
    Event OnObjectUnequipped(Form akBaseObject, ObjectReference akReference)
        ROA_Trace("OnObjectUnequipped(BUSY) capture -> " + akBaseObject + " Ref=" + akReference)
        ROA_CaptureUnequipEvent(akBaseObject, akReference)
    EndEvent

    Event OnObjectEquipped(Form akBaseObject, ObjectReference akReference)
        ROA_Trace("OnObjectEquipped(BUSY) capture -> " + akBaseObject + " Ref=" + akReference)
        ROA_CaptureEquipEvent(akBaseObject, akReference)
    EndEvent

    Event OnMagicEffectApply(ObjectReference akCaster, MagicEffect akEffect)
    EndEvent

EndState

