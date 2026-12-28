Scriptname IDJOToastScriptActorDead extends ReferenceAlias  

Event OnDying(Actor akKiller)
	Self.ForceRefTo(aaJorBackUpToastRef)
EndEvent

Actor Property aaJorBackUpToastRef  Auto  
