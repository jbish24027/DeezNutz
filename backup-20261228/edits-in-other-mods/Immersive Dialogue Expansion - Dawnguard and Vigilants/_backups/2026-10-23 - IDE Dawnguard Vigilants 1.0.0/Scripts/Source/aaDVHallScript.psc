Scriptname aaDVHallScript extends ObjectReference  

Event OnTriggerEnter(ObjectReference akRef)
	if akRef == PlayerRef && aaDVHallSceneDone.Value == 0 && DLC1VQ01MiscObjective.GetStageDone(5) == 0 && PlayerRef.HasKeyword(Vampire) == 0
		Carcette.MoveTo(CarcetteMarker)
		PreSceneMarker.Enable()
		aaDVPreHallScene.Start()
	endif
EndEvent

GlobalVariable Property aaDVHallSceneDone  Auto  

Actor Property Carcette  Auto  

ObjectReference Property CarcetteMarker  Auto  

Scene Property aaDVPreHallScene  Auto  

Actor Property PlayerRef  Auto  

Quest Property DLC1VQ01MiscObjective  Auto  

ObjectReference Property PreSceneMarker  Auto  

Keyword Property Vampire  Auto  
