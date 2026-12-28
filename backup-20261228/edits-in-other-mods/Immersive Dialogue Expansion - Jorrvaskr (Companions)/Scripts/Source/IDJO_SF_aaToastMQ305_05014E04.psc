;BEGIN FRAGMENT CODE - Do not edit anything between this and the end comment
;NEXT FRAGMENT INDEX 4
Scriptname IDJO_SF_aaToastMQ305_05014E04 Extends Scene Hidden

;BEGIN FRAGMENT Fragment_3
Function Fragment_3()
;BEGIN CODE
(GetOwningQuest() as IDJOToastScript).ToastStop(Speaker.GetActorRef())
Speaker.Clear()
Responder.Clear()
;END CODE
EndFunction
;END FRAGMENT

;END FRAGMENT CODE - Do not edit anything between this and the begin comment

Scene Property aaToastReaction  Auto  

ReferenceAlias Property Speaker  Auto  

ReferenceAlias Property Responder  Auto  
