;BEGIN FRAGMENT CODE - Do not edit anything between this and the end comment
;NEXT FRAGMENT INDEX 8
Scriptname TC_QF_TCRiftenProclamation_0100029F Extends Quest Hidden

;BEGIN ALIAS PROPERTY TownCrier
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_TownCrier Auto
;END ALIAS PROPERTY

;BEGIN FRAGMENT Fragment_6
Function Fragment_6()
;BEGIN CODE
;Debug.notification("Now in Stage 20. Starting the scene")
SceneArray[RandomIndex].start()
Debug.Trace("[AuthoriaTC] Riften: started cry " + RandomIndex + " of " + SceneArray.Length + " " + SceneArray[RandomIndex] + " playing=" + SceneArray[RandomIndex].IsPlaying() + " questRunning=" + IsRunning())
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_4
Function Fragment_4()
;BEGIN CODE
;Debug.Notification("Reached stage 0")

; Set random int property to play random scene
; Authoria: do not restart a cry that is still playing (a second trigger during the horn cut the cry off)
Float authoriaNow = Utility.GetCurrentRealTime()
If RandomIndex >= 0 && RandomIndex < SceneArray.Length && SceneArray[RandomIndex].IsPlaying()
   If authoriaNow >= authoriaLastStart && (authoriaNow - authoriaLastStart) < 120.0
      Debug.Trace("[AuthoriaTC] Riften: trigger ignored, cry " + RandomIndex + " still playing")
      Return
   EndIf
   Debug.Trace("[AuthoriaTC] Riften: cry " + RandomIndex + " stuck for over 120s, stopping it")
   SceneArray[RandomIndex].Stop()
EndIf
authoriaLastStart = authoriaNow
RandomIndex = Utility.RandomInt(0, SceneArray.Length - 1)
;Debug.Notification("Will play scene: " + RandomIndex)

; Advancing to step 20 to trigger the scene
SetStage(20)
;END CODE
EndFunction
;END FRAGMENT

;END FRAGMENT CODE - Do not edit anything between this and the begin comment

Scene[] Property SceneArray  Auto

Int Property randomIndex  Auto

Float authoriaLastStart = 0.0
