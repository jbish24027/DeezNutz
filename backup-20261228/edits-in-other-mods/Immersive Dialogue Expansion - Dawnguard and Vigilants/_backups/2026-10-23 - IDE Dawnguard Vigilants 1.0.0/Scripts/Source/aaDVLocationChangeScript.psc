Scriptname aaDVLocationChangeScript extends ReferenceAlias  

Event OnLocationChange(Location akOldLoc, Location akNewLoc)
	if DLC1VQ01MiscObjective.GetStageDone(5) == 1 && DLC1HunterBaseIntro.GetStageDone(60) == 0 && GetOwningQuest().GetStage() < 30
		GetOwningQuest().SetStage(30)
	elseif DLC1HunterBaseIntro.GetStageDone(20) == 1
		GetOwningQuest().SetStage(40)
	endif

	if akNewLoc == StendarrsBeaconLocation && aaDVBeaconFlorentiusDone.Value == 0 && DLC1HunterBaseIntro.GetStageDone(30) == 0
		MoricPre.Enable()
		aaDVBeaconFlorentiusDone.Value = 1
	elseif aaDVBeaconFlorentiusDone.Value == 2 || DLC1HunterBaseIntro.GetStageDone(30) == 1
		MoricPre.Disable()
	endif
EndEvent

Quest Property DLC1VQ01MiscObjective  Auto  

Quest Property DLC1HunterBaseIntro  Auto  

Location Property StendarrsBeaconLocation  Auto  

GlobalVariable Property aaDVBeaconFlorentiusDone  Auto  

Actor Property MoricPre  Auto  
