;BEGIN FRAGMENT CODE - Do not edit anything between this and the end comment
;NEXT FRAGMENT INDEX 6
Scriptname TC_QF_TCWhiterunProclamation_06000009 Extends Quest Hidden

;BEGIN ALIAS PROPERTY TownCrier
;ALIAS PROPERTY TYPE ReferenceAlias
ReferenceAlias Property Alias_TownCrier Auto
;END ALIAS PROPERTY

;BEGIN FRAGMENT Fragment_0
Function Fragment_0()
;BEGIN CODE
;Debug.Notification("Reached stage 0")

; Set random int property to play random scene
; Authoria: do not restart a cry that is still playing (a second trigger during the horn cut the cry off)
Float authoriaNow = Utility.GetCurrentRealTime()
If RandomIndex >= 0 && RandomIndex < SceneArray.Length && SceneArray[RandomIndex].IsPlaying()
   If authoriaNow >= authoriaLastStart && (authoriaNow - authoriaLastStart) < 120.0
      Debug.Trace("[AuthoriaTC] Whiterun: trigger ignored, cry " + RandomIndex + " still playing")
      Return
   EndIf
   Debug.Trace("[AuthoriaTC] Whiterun: cry " + RandomIndex + " stuck for over 120s, stopping it")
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

;BEGIN FRAGMENT Fragment_2
Function Fragment_2()
;BEGIN CODE
;Debug.notification("Now in Stage 20. Starting the scene")
SceneArray[RandomIndex].start()
Debug.Trace("[AuthoriaTC] Whiterun: started cry " + RandomIndex + " of " + SceneArray.Length + " " + SceneArray[RandomIndex] + " playing=" + SceneArray[RandomIndex].IsPlaying() + " questRunning=" + IsRunning())
authoriaWatchStart = Utility.GetCurrentRealTime()
authoriaWatchIndex = RandomIndex
RegisterForSingleUpdate(0.5)
;END CODE
EndFunction
;END FRAGMENT

;END FRAGMENT CODE - Do not edit anything between this and the begin comment

Int Property randomIndex  Auto  

Scene[] Property SceneArray  Auto

Float authoriaLastStart = 0.0

Float authoriaWatchStart = 0.0
Int authoriaWatchIndex = -1

Event OnUpdate()
   If authoriaWatchIndex < 0 || authoriaWatchIndex >= SceneArray.Length
      Return
   EndIf
   Float authoriaRan = Utility.GetCurrentRealTime() - authoriaWatchStart
   If SceneArray[authoriaWatchIndex].IsPlaying() && authoriaRan < 180.0
      RegisterForSingleUpdate(0.5)
      Return
   EndIf
   Actor authoriaCrier = Alias_TownCrier.GetActorReference()
   String authoriaInfo = ""
   If authoriaCrier
      authoriaInfo = " crier=" + authoriaCrier + " voice=" + authoriaCrier.GetVoiceType() + " dist=" + authoriaCrier.GetDistance(Game.GetPlayer()) + " 3d=" + authoriaCrier.Is3DLoaded() + " combat=" + authoriaCrier.IsInCombat() + " dialogueWithPlayer=" + authoriaCrier.IsInDialogueWithPlayer()
   EndIf
   Debug.Trace("[AuthoriaTC] Whiterun: cry " + authoriaWatchIndex + " ended after " + authoriaRan + " s (horn step is about 6 s)" + authoriaInfo)
   authoriaWatchIndex = -1
EndEvent
