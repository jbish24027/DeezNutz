;BEGIN FRAGMENT CODE - Do not edit anything between this and the end comment
;NEXT FRAGMENT INDEX 3
Scriptname aaDV_QF__0500FB0B Extends Quest Hidden

;BEGIN ALIAS PROPERTY MoricPre
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_MoricPre Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY Isran
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_Isran Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY Lylanos
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_Lylanos Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY IsranPre
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_IsranPre Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY TildePre
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_TildePre Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY VanikPre
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_VanikPre Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY FlorentiusPre
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_FlorentiusPre Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY Carcette
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_Carcette Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY Player
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_Player Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY CelannPre
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_CelannPre Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY VoriPre
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_VoriPre Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY VolkPre
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_VolkPre Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY TolanPre
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_TolanPre Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY Erandur
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_Erandur Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY Steinolf
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_Steinolf Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY LynoitPre
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_LynoitPre Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY AdalvaldPre
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_AdalvaldPre Auto
;END ALIAS PROPERTY

;BEGIN ALIAS PROPERTY Vanik
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_Vanik Auto
;END ALIAS PROPERTY

;BEGIN FRAGMENT Fragment_0
Function Fragment_0()
;BEGIN CODE
if DLC1VQ01MiscObjective.GetStageDone(5) == 0
Alias_VoriPre.GetActorRef().Enable()
Alias_Steinolf.GetActorRef().Enable()
endif
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_2
Function Fragment_2()
;BEGIN CODE
;HunterBaseIntro 60, disable Tilde, Vori, Vanik, move Steinolf, Lylanos

HallMarker.Disable()
Alias_TildePre.GetActorRef().Disable()
Alias_VoriPre.GetActorRef().Disable()
Alias_VanikPre.GetActorRef().Disable()
Alias_LynoitPre.GetActorRef().Disable()
Alias_MoricPre.GetActorRef().Disable()

Alias_Vanik.GetActorRef().Enable()
Alias_Vanik.GetActorRef().MoveTo(Alias_Isran.GetActorRef())
Alias_Lylanos.GetActorRef().Enable()
Alias_Lylanos.GetActorRef().MoveTo(Alias_Isran.GetActorRef())

Alias_Steinolf.GetActorRef().Enable()
Alias_Steinolf.GetActorRef().MoveTo(Beacon)

Stop()
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_1
Function Fragment_1()
;BEGIN CODE
;VQ01MiscObjective 5, disable all world encounters

HallMarker.Disable()
Alias_VoriPre.GetActorRef().MoveTo(Beacon)
Alias_Steinolf.GetActorRef().Enable()
Alias_Steinolf.GetActorRef().MoveTo(Beacon)
Alias_LynoitPre.GetActorRef().MoveTo(Beacon)
Alias_TildePre.GetActorRef().MoveTo(Beacon)
Alias_VanikPre.GetActorRef().Disable()
aaDVTildeQ.SetStage(40)
aaDVVanikQ.SetStage(40)

if IsObjectiveDisplayed(20)
SetObjectiveFailed(20)
endif

if IsObjectiveDisplayed(30)
SetObjectiveFailed(30)
endif

if IsObjectiveDisplayed(40)
SetObjectiveFailed(40)
endif
;END CODE
EndFunction
;END FRAGMENT

;END FRAGMENT CODE - Do not edit anything between this and the begin comment

ObjectReference Property HallMarker  Auto  

Quest Property DLC1VQ01MiscObjective  Auto  

ObjectReference Property Beacon  Auto  

Quest Property aaDVTildeQ  Auto  

Quest Property aaDVVanikQ  Auto  
