Scriptname FB_AskFrag extends TopicInfo Hidden
{"What does everyone think?" answer lines: when the line ends, start the talk the controller picked.}

Function Fragment_0(ObjectReference akSpeakerRef)
	FB_Controller c = Game.GetFormFromFile(0x800, "Authoria - Follower Banter.esp") as FB_Controller
	If c
		c.AskAnswered()
	EndIf
EndFunction
