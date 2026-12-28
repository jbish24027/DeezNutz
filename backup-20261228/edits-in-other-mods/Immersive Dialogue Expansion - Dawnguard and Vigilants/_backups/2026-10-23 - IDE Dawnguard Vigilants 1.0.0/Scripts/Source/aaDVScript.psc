Scriptname aaDVScript extends Quest  

Function MoveParty(ReferenceAlias akAlias)
	if akAlias.GetActorRef().IsDead() == 0 && akAlias.GetActorRef().IsInFaction(CurrentFollowerFaction) == 0
		akAlias.GetActorRef().MoveTo(Marker)
		akAlias.GetActorRef().EvaluatePackage()
	endif
EndFunction
Faction Property CurrentFollowerFaction  Auto  

ObjectReference Property Marker  Auto  
