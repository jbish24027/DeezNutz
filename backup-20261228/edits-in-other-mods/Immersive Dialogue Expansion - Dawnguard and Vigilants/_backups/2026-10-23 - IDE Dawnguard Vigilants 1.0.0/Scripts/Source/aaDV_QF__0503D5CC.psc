;BEGIN FRAGMENT CODE - Do not edit anything between this and the end comment
;NEXT FRAGMENT INDEX 7
Scriptname aaDV_QF__0503D5CC Extends Quest Hidden

;BEGIN ALIAS PROPERTY Vigilant
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_Vigilant Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY VanikPre
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_VanikPre Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY Vampire
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_Vampire Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY VanikPreMarker
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_VanikPreMarker Auto
;END ALIAS PROPERTY

;BEGIN FRAGMENT Fragment_6
Function Fragment_6()
;BEGIN CODE
;vampire dead
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_0
Function Fragment_0()
;BEGIN CODE
if DLC1VQ01MiscObjective.GetStageDone(5) == 1
SetStage(40)
else
Alias_VanikPre.GetActorRef().MoveTo(VanikPreMarker)
Alias_VanikPre.GetActorRef().EvaluatePackage()
endif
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

;BEGIN FRAGMENT Fragment_1
Function Fragment_1()
;BEGIN CODE
stop()
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_4
Function Fragment_4()
;BEGIN CODE
;go in with Vanik

Alias_VanikPre.GetActorRef().EvaluatePackage()
Alias_VanikPre.GetActorRef().SetPlayerTeammate()

aaDVVanikQScene.Start()

Alias_Vigilant.GetActorRef().Enable()
Alias_Vampire.GetActorRef().Enable()
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_5
Function Fragment_5()
;BEGIN CODE
Alias_VanikPre.GetActorRef().SetPlayerTeammate(False)
Alias_VanikPre.GetActorRef().EvaluatePackage()

aaDVVanikDone.Value = 1

if aaDVPre.IsObjectiveDisplayed(20)
aaDVPre.SetObjectiveCompleted(20)
endif

if aaDVPre.IsObjectiveCompleted(30)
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

;END FRAGMENT CODE - Do not edit anything between this and the begin comment

Quest Property DLC1VQ01MiscObjective  Auto  

ObjectReference Property Marker  Auto  

GlobalVariable Property aaDVVanikDone  Auto  

Scene Property aaDVVanikQScene  Auto  

Quest Property aaDVPre  Auto  

ObjectReference Property VanikPreMarker  Auto  
