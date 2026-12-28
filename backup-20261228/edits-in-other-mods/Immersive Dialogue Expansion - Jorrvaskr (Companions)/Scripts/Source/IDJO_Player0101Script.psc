Scriptname IDJO_Player0101Script extends ReferenceAlias  

Event OnLocationChange(Location akOldLoc, Location akNewLoc)
	if akOldLoc == WhiterunJorrvaskrLocation
		aaJorIsToasting.Value = 1
	endif
EndEvent

GlobalVariable Property aaJorIsToasting  Auto  

Location Property WhiterunJorrvaskrLocation  Auto  
