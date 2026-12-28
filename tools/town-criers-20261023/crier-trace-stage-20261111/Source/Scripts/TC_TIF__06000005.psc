;BEGIN FRAGMENT CODE - Do not edit anything between this and the end comment
;NEXT FRAGMENT INDEX 3
Scriptname TC_TIF__06000005 Extends TopicInfo Hidden

;BEGIN FRAGMENT Fragment_2
Function Fragment_2(ObjectReference akSpeakerRef)
Actor akSpeaker = akSpeakerRef as Actor
;BEGIN CODE
Debug.Trace("[AuthoriaTC] idle trigger from " + akSpeaker + " for " + Proclamation + " running=" + Proclamation.IsRunning() + " stage=" + Proclamation.GetStage())
if (!Proclamation.IsRunning())
   ;Debug.Notification("Starting the WR Proclamation")
   Proclamation.start()
endif
;Debug.Notification("Setting Quest to Stage 0")
Proclamation.SetStage(0)
;END CODE
EndFunction
;END FRAGMENT

;END FRAGMENT CODE - Do not edit anything between this and the begin comment

Quest Property Proclamation  Auto  
