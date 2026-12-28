Scriptname IDJOHarbingerTaskDoingScript extends ReferenceAlias  

Event OnUnload()
	Actor Ref = Self.GetActorRef()
	if Ref.IsInFaction(aaJorTask1Faction) || Ref.IsInFaction(aaJorTask2Faction) || Ref.IsInFaction(aaJorTask3Faction) || Ref.IsInFaction(aaJorTask4Faction) || Ref.IsInFaction(aaJorTask5Faction)
		Self.GetActorRef().Disable()
		RegisterForSingleUpdateGameTime(24)
	endif
EndEvent

Event OnUpdateGameTime()
	Actor Ref = Self.GetActorRef()
	Ref.Enable()
	ChangeFaction(aaJorTask1Faction, aaJorTask1DoneFaction)
	ChangeFaction(aaJorTask2Faction, aaJorTask2DoneFaction)
	ChangeFaction(aaJorTask3Faction, aaJorTask3DoneFaction)
	ChangeFaction(aaJorTask4Faction, aaJorTask4DoneFaction)
	ChangeFaction(aaJorTask5Faction, aaJorTask5DoneFaction)
	Ref.EvaluatePackage()
EndEvent

Function ChangeFaction(Faction akFaction, Faction akDoneFaction)
	Actor Ref  = Self.GetActorRef()
	if Ref.IsInFaction(akFaction)
		Ref.AddToFaction(akDoneFaction)
		Ref.RemoveFromFaction(akFaction)
	endif
EndFunction

Event OnDying(Actor akKiller)
	;Self.ForceRefTo(aaJorBackUpToastRef)
EndEvent

Faction Property aaJorTask1Faction  Auto  

Faction Property aaJorTask2Faction  Auto  

Faction Property aaJorTask3Faction  Auto  

Faction Property aaJorTask4Faction  Auto  

Faction Property aaJorTask5Faction  Auto  

Faction Property aaJorTask1DoneFaction  Auto  

Faction Property aaJorTask2DoneFaction  Auto  

Faction Property aaJorTask3DoneFaction  Auto  

Faction Property aaJorTask4DoneFaction  Auto  

Faction Property aaJorTask5DoneFaction  Auto  

Actor Property aaJorBackUpToastRef  Auto  
