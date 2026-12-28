Scriptname IDJOPlayerChangeLocationScript extends ReferenceAlias

Event OnLocationChange(Location akOldLoc, Location akNewLoc)
if akNewLoc == WhiterunJorrvaskrLocation && C06.IsCompleted() && aaJorC06PostDone.Value == 0
	aaJorC06PostDone.Value = 1
elseif akOldLoc == WhiterunJorrvaskrLocation && aaJorC06PostDone.Value == 0
	aaJorC06PostDone.Value = 2
endif
EndEvent

Location Property WhiterunJorrvaskrLocation  Auto  

Quest Property C06  Auto  

GlobalVariable Property aaJorC06PostDone  Auto  
