ScriptName Authoria_GoreRemiAliasFill extends Quest
{Puts Remiel into Gore's Remi alias once this quest is running. Gore itself only does this on game load.
The quest is Run Once, so OnInit fires only at game start while it is still stopped: poll until it starts.}

ReferenceAlias Property RemiAlias Auto
Actor Property RemiRef Auto
Faction Property CurrentFollowerFaction Auto

Event OnInit()
	Debug.Trace("[Authoria_GoreRemiAliasFill] " + GetID() + " waiting for quest start")
	RegisterForSingleUpdate(1.0)
EndEvent

Event OnUpdate()
	If IsRunning()
		If RemiAlias.GetReference() != RemiRef
			RemiAlias.ForceRefTo(RemiRef)
		EndIf
		Debug.Trace("[Authoria_GoreRemiAliasFill] " + GetID() + " Remi alias = " + RemiAlias.GetReference() + ", follower rank = " + RemiRef.GetFactionRank(CurrentFollowerFaction))
	ElseIf IsCompleted()
		Debug.Trace("[Authoria_GoreRemiAliasFill] " + GetID() + " already completed, stopping")
	Else
		RegisterForSingleUpdate(1.0)
	EndIf
EndEvent
