;BEGIN FRAGMENT CODE - Do not edit anything between this and the end comment
;NEXT FRAGMENT INDEX 1
Scriptname aaDV_TIF__0501EE81 Extends TopicInfo Hidden

;BEGIN FRAGMENT Fragment_0
Function Fragment_0(ObjectReference akSpeakerRef)
Actor akSpeaker = akSpeakerRef as Actor
;BEGIN CODE
PlayerRef.AddItem(aaDVVigilantMace, 1)
aaDVCarcatteHallSO.Value = 3
akSpeaker.SetRelationshipRank(PlayerRef, 1)
GetOwningQuest().SetObjectiveCompleted(40)
;END CODE
EndFunction
;END FRAGMENT

;END FRAGMENT CODE - Do not edit anything between this and the begin comment

WEAPON Property aaDVVigilantMace  Auto  

Actor Property PlayerRef  Auto  

GlobalVariable Property aaDVCarcatteHallSO  Auto  
