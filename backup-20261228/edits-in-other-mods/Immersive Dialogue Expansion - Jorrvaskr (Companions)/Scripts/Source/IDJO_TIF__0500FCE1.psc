;BEGIN FRAGMENT CODE - Do not edit anything between this and the end comment
;NEXT FRAGMENT INDEX 3
Scriptname IDJO_TIF__0500FCE1 Extends TopicInfo Hidden

;BEGIN FRAGMENT Fragment_2
Function Fragment_2(ObjectReference akSpeakerRef)
Actor akSpeaker = akSpeakerRef as Actor
;BEGIN CODE
aaJorToastA.Value = 1
aaJorToastL.Value = 1
aaJorToastM.Value = 0
aaJorToastN.Value = 1
aaJorAelaSkjor1Done.Value = 1
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_0
Function Fragment_0(ObjectReference akSpeakerRef)
Actor akSpeaker = akSpeakerRef as Actor
;BEGIN CODE
(GetOwningQuest() as IDJOToastScript).ToastAnim(akSpeaker)
;END CODE
EndFunction
;END FRAGMENT

;END FRAGMENT CODE - Do not edit anything between this and the begin comment
GlobalVariable Property aaJorToastA  Auto  

GlobalVariable Property aaJorToastL  Auto  

GlobalVariable Property aaJorToastM  Auto  

GlobalVariable Property aaJorToastN  Auto  

GlobalVariable Property aaJorAelaSkjor1Done  Auto  
