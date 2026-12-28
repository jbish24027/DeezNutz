;BEGIN FRAGMENT CODE - Do not edit anything between this and the end comment
;NEXT FRAGMENT INDEX 2
Scriptname IDJO_SF_aaToastReactionALN_0500FC70 Extends Scene Hidden

;BEGIN FRAGMENT Fragment_0
Function Fragment_0()
;BEGIN CODE
(GetOwningQuest() as IDJOToastScript).ToastStop(Speaker.GetActorRef())
if Responder.GetActorRef() != None && Responder.GetActorRef() != PlayerRef
(GetOwningQuest() as IDJOToastScript).ToastStop(Responder.GetActorRef())
endif
Speaker.Clear()
Responder.Clear()
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_1
Function Fragment_1()
;BEGIN CODE
;Debug.MessageBox("Toast reaction scene started")
;(GetOwningQuest() as IDJOToastScript).ToastTest()
;END CODE
EndFunction
;END FRAGMENT

;END FRAGMENT CODE - Do not edit anything between this and the begin comment

ReferenceAlias Property Speaker  Auto  

ReferenceAlias Property Responder  Auto  

Actor Property PlayerRef  Auto  
