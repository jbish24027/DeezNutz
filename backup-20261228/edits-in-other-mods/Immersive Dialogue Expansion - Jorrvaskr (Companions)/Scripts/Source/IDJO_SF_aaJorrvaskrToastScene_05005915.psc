;BEGIN FRAGMENT CODE - Do not edit anything between this and the end comment
;NEXT FRAGMENT INDEX 6
Scriptname IDJO_SF_aaJorrvaskrToastScene_05005915 Extends Scene Hidden

;BEGIN FRAGMENT Fragment_2
Function Fragment_2()
;BEGIN CODE
Speaker.ForceRefTo(Kodlak.GetActorRef())
Responder.ForceRefTo(Skjor.GetActorRef())
aaToastReactionA.Start()
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_1
Function Fragment_1()
;BEGIN CODE
;aaJorrvaskrToastAffirmativeKeyword.SendStoryEvent(akRef1 = Kodlak.GetActorRef(), akRef2 = Skjor.GetActorRef())
;END CODE
EndFunction
;END FRAGMENT

;END FRAGMENT CODE - Do not edit anything between this and the begin comment

Keyword Property aaJorrvaskrToastAffirmativeKeyword  Auto  

ReferenceAlias Property Kodlak  Auto  

ReferenceAlias Property Skjor  Auto  

Scene Property aaToastReactionA  Auto  

ReferenceAlias Property Speaker  Auto  

ReferenceAlias Property Responder  Auto  
