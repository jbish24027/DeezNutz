Scriptname IDJOHarbingerScript extends Quest  

Function Task(Actor akActor, Int akInt)
	if akInt == 1
		akActor.AddToFaction(aaJorTask1Faction)
	elseif akInt == 2
		akActor.AddToFaction(aaJorTask2Faction)
	elseif akInt == 3
		akActor.AddToFaction(aaJorTask3Faction)
	elseif akInt == 4
		akActor.AddToFaction(aaJorTask4Faction)
	elseif akInt == 5
		akActor.AddToFaction(aaJorTask5Faction)
	endif
	akActor.EvaluatePackage()
EndFunction

Function ClearFaction(Actor akActor, Int akInt)
	if akInt == 1
		akActor.RemoveFromFaction(aaJorTask1DoneFaction)
	elseif akInt == 2
		akActor.RemoveFromFaction(aaJorTask2DoneFaction)
	elseif akInt == 3
		akActor.RemoveFromFaction(aaJorTask3DoneFaction)
	elseif akInt == 4
		akActor.RemoveFromFaction(aaJorTask4DoneFaction)
	elseif akInt == 5
		akActor.RemoveFromFaction(aaJorTask5DoneFaction)
	endif
EndFunction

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
