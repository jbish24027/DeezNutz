;BEGIN FRAGMENT CODE - Do not edit anything between this and the end comment
;NEXT FRAGMENT INDEX 6
Scriptname aaDV_QF_aaDVTildeQ_0503D5A2 Extends Quest Hidden

;BEGIN ALIAS PROPERTY TildePre
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_TildePre Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY TildePreMarker
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_TildePreMarker Auto
;END ALIAS PROPERTY

;BEGIN FRAGMENT Fragment_1
Function Fragment_1()
;BEGIN CODE
stop()
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_0
Function Fragment_0()
;BEGIN CODE
if DLC1VQ01MiscObjective.GetStageDone(5) == 1 || dunFrostflowAbyssQST.GetStage() >= 5
SetStage(40)
else
Alias_TildePre.GetActorRef().MoveTo(Alias_TildePreMarker.GetRef())
Alias_TildePre.GetActorRef().EvaluatePackage()
endif
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_4
Function Fragment_4()
;BEGIN CODE
;go in with Tilde

Alias_TildePre.GetActorRef().EvaluatePackage()
Alias_TildePre.GetActorRef().SetPlayerTeammate()
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_5
Function Fragment_5()
;BEGIN CODE
Alias_TildePre.GetActorRef().SetPlayerTeammate(False)
Alias_TildePre.GetActorRef().EvaluatePackage()

aaDVTildeDone.Value = 1

if aaDVPre.IsObjectiveDisplayed(30)
aaDVPre.SetObjectiveCompleted(30)
endif

if aaDVPre.IsObjectiveCompleted(20)
aaDVPre.SetObjectiveDisplayed(40)
endif

SetStage(40)
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_3
Function Fragment_3()
;BEGIN CODE
;go in alone
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_2
Function Fragment_2()
;BEGIN CODE
;done FG
;END CODE
EndFunction
;END FRAGMENT

;END FRAGMENT CODE - Do not edit anything between this and the begin comment

Quest Property DLC1VQ01MiscObjective  Auto  

ObjectReference Property Marker  Auto  

Quest Property dunFrostflowAbyssQST  Auto  

GlobalVariable Property aaDVTildeDone  Auto  

Quest Property aaDVPre  Auto  
