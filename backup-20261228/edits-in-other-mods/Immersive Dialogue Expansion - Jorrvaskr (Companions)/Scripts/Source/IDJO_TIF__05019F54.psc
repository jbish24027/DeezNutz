;BEGIN FRAGMENT CODE - Do not edit anything between this and the end comment
;NEXT FRAGMENT INDEX 2
Scriptname IDJO_TIF__05019F54 Extends TopicInfo Hidden

;BEGIN FRAGMENT Fragment_0
Function Fragment_0(ObjectReference akSpeakerRef)
Actor akSpeaker = akSpeakerRef as Actor
;BEGIN CODE
(GetOwningQuest() as IDJOToastScript).ToastAnim(akSpeaker)
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_1
Function Fragment_1(ObjectReference akSpeakerRef)
Actor akSpeaker = akSpeakerRef as Actor
;BEGIN CODE
aaJorToastA.Value = 1
aaJorToastL.Value = 0
aaJorToastM.Value = 1
aaJorToastN.Value = 0
aaJorrvaskrKodlakToast2Done.Value = 1
;END CODE
EndFunction
;END FRAGMENT

;END FRAGMENT CODE - Do not edit anything between this and the begin comment

GlobalVariable Property aaJorToastA  Auto  

GlobalVariable Property aaJorToastL  Auto  

GlobalVariable Property aaJorToastM  Auto  

GlobalVariable Property aaJorToastN  Auto  

GlobalVariable Property aaJorrvaskrKodlakToast2Done  Auto  
