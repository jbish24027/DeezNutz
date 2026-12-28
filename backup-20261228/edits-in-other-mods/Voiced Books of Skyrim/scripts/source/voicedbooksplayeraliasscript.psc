ScriptName VoicedBooksPlayerAliasScript Extends ReferenceAlias

VoicedBooksMCMScript Property MCMScript Auto

;Properties
Actor Property PlayerRef Auto
Bool Property bCheckOk Auto
Bool Property bIsPlaying = False Auto
Float Property fVolume = 0.3 Auto
GlobalVariable Property TimeScale Auto
Int Property iCheckState = 0 Auto
Int Property iPauseKey = 197 Auto
Int Property iSoundPlayInstance = -1 Auto
Int Property iStopKey = 207 Auto
Int Property iToggleSubtitlesKey = -1 Auto
Int Property iModifierKey = -1 Auto
Keyword Property LocTypePlayerHouse Auto
SoundCategory Property scMaster Auto
SoundCategory Property scSoundDescriptor Auto
SoundDescriptor Property sdTemplate Auto

;Variables
Book pendingBook = None
Bool bIsPaused = False
Bool bIsKillcamPaused = False
Bool bModifierHeld = False
Bool bStopKeyValid = False
Bool bTimeScaleModified = False
Float fOriginalMasterVolume = 1.0 
Float iOriginalTimeScale = 20.0
Int iSlowerTimeScale = 6

;Events
Event OnInit()
	OnPlayerLoadGame()
EndEvent

Event OnPlayerLoadGame()
	If VersionCheck()
		StopPlayback()
		bModifierHeld = False
		UnregisterForAllKeys()
		RegisterForKey(iStopKey)
		RegisterForKey(iPauseKey)
		If iToggleSubtitlesKey != -1
			RegisterForKey(iToggleSubtitlesKey)
		EndIf
		If iModifierKey != -1
			RegisterForKey(iModifierKey)
		EndIf
		PO3_Events_Alias.RegisterForBookRead(Self)
		RegisterForMenu("Book Menu")
		RegisterForCameraState()
		iOriginalTimeScale = TimeScale.GetValue()
		VBoSPapyrusExtensions.EnableSubtitles(MCMScript.bSubtitles)
	Else
		DisableMod()
	EndIf
EndEvent

Event OnUpdate()
	If !bCheckOk
		Return
	EndIf
	bModifierHeld = False
	UnregisterForAllKeys()
	RegisterForKey(iStopKey)
	RegisterForKey(iPauseKey)
	If iToggleSubtitlesKey != -1
		RegisterForKey(iToggleSubtitlesKey)
	EndIf
	If iModifierKey != -1
		RegisterForKey(iModifierKey)
	EndIf
EndEvent

Event OnLocationChange(Location akOldLoc, Location akNewLoc)
	If !MCMScript.bSlowerTimeScale || !bCheckOk
		Return
	EndIf
	If bTimeScaleModified
		If !akNewLoc || !akNewLoc.HasKeyword(LocTypePlayerHouse)
			ResetTimeScale()
		EndIf
	ElseIf bIsPlaying
		If akNewLoc && akNewLoc.HasKeyword(LocTypePlayerHouse)
			SlowerTimeScale()
		EndIf
	EndIf
EndEvent

Event OnBookRead(Book akBook)
	If bCheckOk && MCMScript.bAutomaticReading
		StopPlayback()
		StartNewBook(akBook)
	EndIf
EndEvent

Event OnKeyDown(Int KeyCode)
	If !bCheckOk
		Return
	EndIf
	If KeyCode == iModifierKey
		bModifierHeld = True
		Return
	EndIf
	If iModifierKey != -1 && !bModifierHeld
		Return
	EndIf
	If KeyCode == iToggleSubtitlesKey
		If VBoSPapyrusExtensions.IsSubtitleAvailable()
			MCMScript.bSubtitles = !MCMScript.bSubtitles
			VBoSPapyrusExtensions.EnableSubtitles(MCMScript.bSubtitles)
		EndIf
	EndIf
	If !bIsPlaying || !MCMScript.bAutomaticReading
		Return
	EndIf
	If KeyCode == iStopKey
		If !bIsPaused && !bIsKillcamPaused
			bStopKeyValid = True
			StopPlayback()
		EndIf
	ElseIf KeyCode == iPauseKey
		TogglePause()
	EndIf
EndEvent

Event OnKeyUp(Int KeyCode, Float HoldTime)
	If KeyCode == iModifierKey
		bModifierHeld = False
	ElseIf KeyCode == iStopKey
		If bStopKeyValid
			bStopKeyValid = False
			If HoldTime >= 1.0
				VBoSPapyrusExtensions.ResetLastBook()
			EndIf
		EndIf
	EndIf
EndEvent

Event OnMenuClose(String MenuName)
	If !bCheckOk
		Return
	EndIf
	If MenuName == "Book Menu"
		bModifierHeld = False
	EndIf
	If MCMScript.bAutomaticReading && MCMScript.bStopOnClose && bIsPlaying && MenuName == "Book Menu"
		StopPlayback()
	EndIf
EndEvent

Event OnSoundFinish(Form playedBook, Int instanceID)
	If bIsPlaying && instanceID == iSoundPlayInstance
		StopPlayback()
	EndIf
EndEvent

Event OnPlayerCameraState(int oldState, int newState)
	If !bIsPlaying
		Return
	EndIf
	If !bIsPaused
		If oldState != 2 && newState == 2
			SetPlaybackPaused(True)
			bIsKillcamPaused = True
		ElseIf oldState == 2 && newState != 2 && bIsKillcamPaused
			SetPlaybackPaused(False)
			bIsKillcamPaused = False
		EndIf
	EndIf
EndEvent

;Functions
Function DisableMod()
	UnregisterForAllKeys()
	UnregisterForMenu("Book Menu")
	PO3_Events_Alias.UnregisterForBookRead(Self)
	UnregisterForCameraState()
	If bIsPlaying
		StopPlayback()
	EndIf
	ResetTimeScale()
EndFunction

Function StopPlayback()
	If iSoundPlayInstance != -1
		Sound.StopInstance(iSoundPlayInstance)
	Endif
	VBoSPapyrusExtensions.StopSubtitles()
	bIsPlaying = False
	iSoundPlayInstance = -1
	scSoundDescriptor.UnPause()
	bIsPaused = False
	bIsKillcamPaused = False
	If MCMScript.bUseVolume
		scMaster.SetVolume(1.0)
	Endif
	If MCMScript.bSlowerTimeScale
		ResetTimeScale()
	Endif
EndFunction

Function StartNewBook(Book akBook)
	Int newInstance = VBoSPapyrusExtensions.PlaySound(akBook, sdTemplate, 1.0, PlayerRef)
	If newInstance != -1
		iSoundPlayInstance = newInstance
		bIsPlaying = True
		If MCMScript.bUseVolume
			scMaster.SetVolume(fVolume)
		EndIf
		If MCMScript.bSlowerTimeScale
			SlowerTimeScale()
		EndIf
	Else
		Return
	EndIf
EndFunction

Function SetPlaybackPaused(Bool bPause)
	If bPause
		scSoundDescriptor.Pause()
		VBoSPapyrusExtensions.SetSubtitlesPaused(True)
		If MCMScript.bUseVolume
			scMaster.SetVolume(1.0)
		EndIf
	Else
		scSoundDescriptor.UnPause()
		VBoSPapyrusExtensions.SetSubtitlesPaused(False)
		If MCMScript.bUseVolume
			scMaster.SetVolume(fVolume)
		EndIf
	EndIf
EndFunction

Function TogglePause()
	If bIsKillcamPaused 
		Return
	EndIf
	If !bIsPaused
		SetPlaybackPaused(True)
		bIsPaused = True
	Else
		SetPlaybackPaused(False)
		bIsPaused = False
	EndIf
EndFunction

Function SlowerTimeScale()
	Location currentLocation = PlayerRef.GetCurrentLocation()
	Cell currentCell = PlayerRef.GetParentCell()
	If currentLocation && currentCell && currentCell.IsInterior() && currentLocation.HasKeyword(LocTypePlayerHouse)
		iOriginalTimeScale = TimeScale.GetValue()
		If iOriginalTimeScale > iSlowerTimeScale
			TimeScale.SetValue(iSlowerTimeScale)
			bTimeScaleModified = True
		EndIf
	EndIf
EndFunction

Function ResetTimeScale()
	If bTimeScaleModified
		TimeScale.SetValue(iOriginalTimeScale)
		bTimeScaleModified = False
	EndIf
EndFunction

Bool Function VersionCheck()
	Int[] version = PO3_SKSEFunctions.GetPapyrusExtenderVersion()
	bCheckOk = False
	If !version || version.Length < 1
		Debug.Notification("$VBoS_NotePO3Missing{$VoicedBooksOfSkyrim}")
		iCheckState = 1
	ElseIf version[0] < 5
		Debug.Notification("$VBoS_NotePO3Old{$VoicedBooksOfSkyrim}")
		iCheckState = 2
	Else
		bCheckOk = True
		iCheckState = 0
	EndIf
	Return bCheckOk
EndFunction
