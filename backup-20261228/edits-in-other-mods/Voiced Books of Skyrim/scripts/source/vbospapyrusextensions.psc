Scriptname VBoSPapyrusExtensions Hidden

Import Sound
Import ObjectReference

Int Function PlaySound(Book akBook, SoundDescriptor akTemplateDescriptor, Float volume = 1.0, Form eventReceiverForm) Global Native

Function SetSubtitlesPaused(Bool bPaused) Global Native
Function EnableSubtitles(Bool bEnable) Global Native
Function StopSubtitles() Global Native
Function ResetLastBook() Global Native
Bool Function IsSubtitleAvailable() Global Native

Event OnSoundFinish(Form akSound, Int instanceID)
EndEvent
