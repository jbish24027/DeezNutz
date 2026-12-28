;BEGIN FRAGMENT CODE - Do not edit anything between this and the end comment
;NEXT FRAGMENT INDEX 4
Scriptname aaDV_QF_aaDVWELynoit_05023FE4 Extends Quest Hidden

;BEGIN ALIAS PROPERTY Cultist
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_Cultist Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY Lynoit
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_Lynoit Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY Loc
;ALIAS PROPERTY TYPE LocationAlias
LocationAlias Property Alias_Loc Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY Edge
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_Edge Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY Center
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_Center Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY Player
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_Player Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY Cultist2
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_Cultist2 Auto
;END ALIAS PROPERTY

;BEGIN FRAGMENT Fragment_1
Function Fragment_1()
;BEGIN CODE
SetObjectiveDisplayed(10)

aaDVLynoitDone.Value = 3
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_0
Function Fragment_0()
;BEGIN CODE
if PlayerRef.GetDistance(Alias_Edge.GetRef()) >= 3000 && Alias_Edge.GetRef() != None
Alias_Lynoit.GetActorRef().MoveTo(Alias_Edge.GetRef())
else
Alias_Lynoit.GetActorRef().MoveTo(Alias_Center.GetRef())
endif

Alias_Cultist.GetActorRef().MoveTo(Alias_Lynoit.GetActorRef())
Alias_Cultist2.GetActorRef().MoveTo(Alias_Lynoit.GetActorRef())

SetStage(2)
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_3
Function Fragment_3()
;BEGIN CODE
if aaDVLynoitDone.Value == 3
SetObjectiveFailed(10)
aaDVLynoitDone.Value = 2
endif
Stop()
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_2
Function Fragment_2()
;BEGIN CODE
SetObjectiveCompleted(10)

aaDVLynoitDone.Value = 1
;END CODE
EndFunction
;END FRAGMENT

;END FRAGMENT CODE - Do not edit anything between this and the begin comment

GlobalVariable Property aaDVLynoitDone  Auto  

Actor Property PlayerRef  Auto  
