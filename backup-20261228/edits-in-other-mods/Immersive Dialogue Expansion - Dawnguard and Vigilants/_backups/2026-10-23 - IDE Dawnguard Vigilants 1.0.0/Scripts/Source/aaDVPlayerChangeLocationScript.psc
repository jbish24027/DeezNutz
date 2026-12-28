Scriptname aaDVPlayerChangeLocationScript extends ReferenceAlias  

Event OnLocationChange(Location akOldLoc, Location akNewLoc)
	if aaDVPartySceneDone.Value == 0 && DLC1VQ08.IsCompleted() && DLC1HunterBaseIntro.IsCompleted() && akNewLoc == FortDawnguard
		aaDVParty.Start()
		GetOwningQuest().SetObjectiveDisplayed(10)
	endif
EndEvent
Scene Property aaDVParty  Auto  

Quest Property DLC1VQ08  Auto  

Location Property FortDawnguard  Auto  

Quest Property DLC1HunterBaseIntro  Auto  

GlobalVariable Property aaDVPartySceneDone  Auto  
