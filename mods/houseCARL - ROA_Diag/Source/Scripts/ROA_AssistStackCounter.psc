ScriptName ROA_AssistStackCounter extends ActiveMagicEffect

int MyEpoch = 0
bool bCounted = false

globalvariable Property ROA_AssistStacks_Current Auto

globalvariable Property ROA_AssistStacks_Epoch Auto

Event OnEffectStart(Actor akTarget, Actor akCaster)
    if !(ROA_AssistStacks_Epoch == None)
        MyEpoch = ROA_AssistStacks_Epoch.GetValueInt()
    else
        MyEpoch = 0
    endif
    if !(ROA_AssistStacks_Current == None)
        int cur = ROA_AssistStacks_Current.GetValueInt()
        cur = cur + 1
        if cur < 0
            cur = 0
        elseif cur > 250
            cur = 250
        endif
        ROA_AssistStacks_Current.SetValueInt(cur)
    endif
    SendModEvent("ROA_AssistStackDelta", MyEpoch, 1.0)
    bCounted = true
EndEvent

Event OnEffectFinish(Actor akTarget, Actor akCaster)
    if !bCounted
        return
    endif
    int curEpoch = 0
    if !(ROA_AssistStacks_Epoch == None)
        curEpoch = ROA_AssistStacks_Epoch.GetValueInt()
    endif
    if !(curEpoch == MyEpoch)
        return
    endif
    SendModEvent("ROA_AssistStackDelta", MyEpoch, -1.0)
EndEvent

