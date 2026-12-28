Scriptname aaDVWEDisableScript extends ReferenceAlias   

Event OnLocationChange(Location akOldLoc, Location akNewLoc)
if GetOwningQuest().GetStage() >= 2
	GetOwningQuest().SetStage(30)
endif
EndEvent