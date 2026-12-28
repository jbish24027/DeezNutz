Scriptname VoicedBooksMCMScript Extends SKI_ConfigBase

VoicedBooksPlayerAliasScript Property QuestScript Auto

;OIDs
Int _Subtitles_B
Int _AutomaticReading_B
Int _UseVolume_B
Int _Volume_F
int _StopOnClose_B
Int _RestoreVolume_B
Int _SlowerTimeScale_B
Int _KeyCodeStop_K
Int _KeyCodePause_K
Int _KeyCodeToggleSub_K
Int _KeyCodeModifier_K

;State
Bool Property bSubtitles = False Auto
Bool Property bAutomaticReading = True Auto
Bool Property bUseVolume = True Auto
Bool Property bSlowerTimeScale = False Auto
Bool Property bStopOnClose = False Auto
SoundCategory Property _scMaster Auto
Float _fVolume = 30.0
Float _fVolumeM
Int _iKeyCodeStop = 207
Int _iKeyCodePause = 197
Int _iKeyCodeToggleSub = -1
Int _iKeyCodeModifier = -1

;Pages
Event OnConfigInit()
	Pages = New String[1]
	Pages[0] = "$Settings"
EndEvent

;Build page
Event OnPageReset(String a_page)
	If (a_page == "$Settings")
		SetCursorFillMode(TOP_TO_BOTTOM)
		SetCursorPosition(0)
		If !QuestScript.bCheckOk
			AddHeaderOption("$VBoS_Disabled{$VoicedBooksOfSkyrim}")
			AddTextOption("$VBoS_ErrorPO3Short", "")
			Return
		EndIf
		AddHeaderOption("$VBoS_ActiveNonActive")
		Bool bSubReady = VBoSPapyrusExtensions.IsSubtitleAvailable()
		If (!bAutomaticReading)
			_AutomaticReading_B = AddToggleOption("$VBoS_ReadOutLoud", bAutomaticReading)
			_StopOnClose_B = AddToggleOption("$VBoS_StopOnClose", bStopOnClose, OPTION_FLAG_DISABLED)
			_SlowerTimeScale_B = AddToggleOption("$VBoS_SlowerTimeScale", bSlowerTimeScale, OPTION_FLAG_DISABLED)
			_Subtitles_B = AddToggleOption("$VBoS_Subtitles", bSubtitles, OPTION_FLAG_DISABLED)
		Else
			_AutomaticReading_B = AddToggleOption("$VBoS_ReadOutLoud", bAutomaticReading)
			_StopOnClose_B = AddToggleOption("$VBoS_StopOnClose", bStopOnClose)
			_SlowerTimeScale_B = AddToggleOption("$VBoS_SlowerTimeScale", bSlowerTimeScale)
			If (!bSubReady)
				_Subtitles_B = AddToggleOption("$VBoS_Subtitles", bSubtitles, OPTION_FLAG_DISABLED)
			Else
				_Subtitles_B = AddToggleOption("$VBoS_Subtitles", bSubtitles)
			EndIf
		EndIf
		AddEmptyOption()
		AddHeaderOption("$VBoS_Hotkey")
		If (!bAutomaticReading)
			_KeyCodeModifier_K = AddKeyMapOption("$VBoS_ModifierKey", _iKeyCodeModifier, OPTION_FLAG_DISABLED)
			_KeyCodeStop_K = AddKeyMapOption("$VBoS_StopAudio", _iKeyCodeStop, OPTION_FLAG_DISABLED)
			_KeyCodePause_K = AddKeyMapOption("$VBoS_PauseAudio", _iKeyCodePause, OPTION_FLAG_DISABLED)
		Else
			_KeyCodeModifier_K = AddKeyMapOption("$VBoS_ModifierKey", _iKeyCodeModifier)
			_KeyCodeStop_K = AddKeyMapOption("$VBoS_StopAudio", _iKeyCodeStop)
			_KeyCodePause_K = AddKeyMapOption("$VBoS_PauseAudio", _iKeyCodePause)
		EndIf
		If (!bSubReady || !bAutomaticReading)
			_KeyCodeToggleSub_K = AddKeyMapOption("$VBoS_ToggleSubtitlesKey", _iKeyCodeToggleSub, OPTION_FLAG_DISABLED)
		Else
			_KeyCodeToggleSub_K = AddKeyMapOption("$VBoS_ToggleSubtitlesKey", _iKeyCodeToggleSub)
		EndIf
		SetCursorPosition(1)
		AddHeaderOption("$VBoS_Volume")
		If (!bAutomaticReading)
			_UseVolume_B = AddToggleOption("$VBoS_UseVolume", bUseVolume, OPTION_FLAG_DISABLED)
			_Volume_F = AddSliderOption("$VBoS_SetVolume", _fVolume, "{0}%", OPTION_FLAG_DISABLED)
			AddEmptyOption()
			AddHeaderOption("$VBoS_Reset")
			_RestoreVolume_B = AddTextOption("$VBoS_RestoreVolume", "", OPTION_FLAG_DISABLED)
		ElseIf (!bUseVolume)
			_UseVolume_B = AddToggleOption("$VBoS_UseVolume", bUseVolume)
			_Volume_F = AddSliderOption("$VBoS_SetVolume", _fVolume, "{0}%", OPTION_FLAG_DISABLED)
			AddEmptyOption()
			AddHeaderOption("$VBoS_Reset")
			_RestoreVolume_B = AddTextOption("$VBoS_RestoreVolume", "")
		Else
			_UseVolume_B = AddToggleOption("$VBoS_UseVolume", bUseVolume)
			_Volume_F = AddSliderOption("$VBoS_SetVolume", _fVolume, "{0}%")
			AddEmptyOption()
			AddHeaderOption("$VBoS_Reset")
			_RestoreVolume_B = AddTextOption("$VBoS_RestoreVolume", "")
		EndIf
	EndIf
EndEvent

;Select options
Event OnOptionSelect(Int a_option)
	If !QuestScript.bCheckOk
		Return
	EndIf
	If (a_option == _AutomaticReading_B)
		bAutomaticReading = !bAutomaticReading
		SetToggleOptionValue(_AutomaticReading_B, bAutomaticReading)
		ForcePageReset()
		If (!bAutomaticReading && QuestScript.bIsPlaying)
			QuestScript.StopPlayback()
		EndIf
	ElseIf (a_option == _UseVolume_B)
		bUseVolume = !bUseVolume
		SetToggleOptionValue(_UseVolume_B, bUseVolume)
		ForcePageReset()
		If (!bUseVolume && QuestScript.bIsPlaying)
			_scMaster.SetVolume(1.0)
		ElseIf (bUseVolume && QuestScript.bIsPlaying)
			_scMaster.SetVolume(_fVolume/100)
		EndIf
	ElseIf (a_option == _StopOnClose_B)
		bStopOnClose = !bStopOnClose
		SetToggleOptionValue(_StopOnClose_B, bStopOnClose)
		ForcePageReset()
	ElseIf (a_option == _RestoreVolume_B)
		_scMaster.SetVolume(1.0)
	ElseIf (a_option == _SlowerTimeScale_B)
		bSlowerTimeScale = !bSlowerTimeScale
		SetToggleOptionValue(_SlowerTimeScale_B, bSlowerTimeScale)
		If bSlowerTimeScale
			If QuestScript.bIsPlaying
				QuestScript.SlowerTimeScale()
			EndIf
		Else
			QuestScript.ResetTimeScale()
		EndIf
		ForcePageReset()
	ElseIf (a_option == _Subtitles_B)
		bSubtitles = !bSubtitles
		SetToggleOptionValue(_Subtitles_B, bSubtitles)
		VBoSPapyrusExtensions.EnableSubtitles(bSubtitles)
		ForcePageReset()
	EndIf
EndEvent

Event OnOptionKeyMapChange(Int a_option, Int a_keyCode, String a_conflictControl, String a_conflictName)
	If !QuestScript.bCheckOk
		Return
	EndIf
	If !CheckKeyMapConflict(a_conflictControl, a_conflictName)
		Return
	EndIf
	If (a_option == _KeyCodeStop_K)
		_iKeyCodeStop = a_keyCode
		SetKeyMapOptionValue(_KeyCodeStop_K, a_keyCode)
		QuestScript.iStopKey = _iKeyCodeStop
		QuestScript.RegisterForSingleUpdate(0.5)
	ElseIf (a_option == _KeyCodePause_K)
		_iKeyCodePause = a_keyCode
		SetKeyMapOptionValue(_KeyCodePause_K, a_keyCode)
		QuestScript.iPauseKey = _iKeyCodePause
		QuestScript.RegisterForSingleUpdate(0.5)
	ElseIf (a_option == _KeyCodeToggleSub_K)
		_iKeyCodeToggleSub = a_keyCode
		SetKeyMapOptionValue(_KeyCodeToggleSub_K, a_keyCode)
		QuestScript.iToggleSubtitlesKey = _iKeyCodeToggleSub
		QuestScript.RegisterForSingleUpdate(0.5)
	ElseIf (a_option == _KeyCodeModifier_K)
		_iKeyCodeModifier = a_keyCode
		SetKeyMapOptionValue(_KeyCodeModifier_K, a_keyCode)
		QuestScript.iModifierKey = _iKeyCodeModifier
	EndIf
EndEvent

Event OnOptionSliderOpen(Int a_option)
	If !QuestScript.bCheckOk
		Return
	EndIf
	If (a_option == _Volume_F)
		SetSliderDialogStartValue(_fVolume)
		SetSliderDialogDefaultValue(30)
		SetSliderDialogRange(0, 100)
		SetSliderDialogInterval(1)
	EndIf
EndEvent

Event OnOptionSliderAccept(int a_option, float a_value)
	If !QuestScript.bCheckOk
		Return
	EndIf
	If (a_option == _Volume_F)
		_fVolume = a_value
		SetSliderOptionValue(a_option, a_value, "{0}%")
		QuestScript.fVolume = _fVolume/100
		If (QuestScript.bIsPlaying)
			_scMaster.SetVolume(_fVolume/100)
		EndIf
	EndIf
EndEvent

; Default options
Event OnOptionDefault(Int a_option)
	If !QuestScript.bCheckOk
		Return
	EndIf
	If (a_option == _KeyCodeStop_K)
		_iKeyCodeStop = 207
		SetKeyMapOptionValue(_KeyCodeStop_K, 207)
		QuestScript.iStopKey = 207
		QuestScript.RegisterForSingleUpdate(0.5)
	ElseIf (a_option == _KeyCodePause_K)
		_iKeyCodePause = 197
		SetKeyMapOptionValue(_KeyCodePause_K, 197)
		QuestScript.iPauseKey = 197
		QuestScript.RegisterForSingleUpdate(0.5)
	ElseIf (a_option == _KeyCodeToggleSub_K)
		_iKeyCodeToggleSub = -1
		SetKeyMapOptionValue(_KeyCodeToggleSub_K, -1)
		QuestScript.iToggleSubtitlesKey = -1
		QuestScript.RegisterForSingleUpdate(0.5)
	ElseIf (a_option == _KeyCodeModifier_K)
		_iKeyCodeModifier = -1
		SetKeyMapOptionValue(_KeyCodeModifier_K, -1)
		QuestScript.iModifierKey = -1
	EndIf
EndEvent

;Highlight options
Event OnOptionHighlight(Int a_option)
	If !QuestScript.bCheckOk
		If QuestScript.iCheckState == 1
			SetInfoText("$VBoS_ErrorPO3Missing")
		ElseIf QuestScript.iCheckState == 2
			SetInfoText("$VBoS_ErrorPO3Old")
		EndIf
		Return
	EndIf
	If (a_option == _AutomaticReading_B)
		SetInfoText("$VBoS_ReadOutLoud_Help")
	ElseIf (a_option == _UseVolume_B)
		SetInfoText("$VBoS_UseVolume_Help")
	ElseIf (a_option == _StopOnClose_B)
		SetInfoText("$VBoS_StopOnClose_Help")
	ElseIf (a_option == _KeyCodeStop_K)
		SetInfoText("$VBoS_StopAudio_Help")
	ElseIf (a_option == _KeyCodePause_K)
		SetInfoText("$VBoS_PauseAudio_Help")
	ElseIf (a_option == _Volume_F)
		SetInfoText("$VBoS_SetVolume_Help")
	ElseIf (a_option == _RestoreVolume_B)
		SetInfoText("$VBoS_RestoreVolume_Help")
	ElseIf (a_option == _SlowerTimeScale_B)
		SetInfoText("$VBoS_SlowerTimeScale_Help")
	ElseIf (a_option == _Subtitles_B)
		If (VBoSPapyrusExtensions.IsSubtitleAvailable())
			SetInfoText("$VBoS_Subtitles_Help")
		Else
			SetInfoText("$VBoS_Subtitles_MissingVRHelper")
		EndIf
	ElseIf (a_option == _KeyCodeToggleSub_K)
		SetInfoText("$VBoS_ToggleSubtitlesKey_Help")
	ElseIf (a_option == _KeyCodeModifier_K)
		SetInfoText("$VBoS_ModifierKey_Help")
	EndIf
EndEvent

; Helper Functions
Bool Function CheckKeyMapConflict(String a_conflictControl, String a_conflictName)
	If (a_conflictControl != "")
		String msg
		If (a_conflictName != "")
			msg = "$VBoS_KeyMapConflictName{" + a_conflictControl + "}{" + a_conflictName + "}"
		Else
			msg = "$VBoS_KeyMapConflict{" + a_conflictControl + "}"
		EndIf
		Return ShowMessage(msg, True, "$Yes", "$No")
	EndIf
	Return True
EndFunction
