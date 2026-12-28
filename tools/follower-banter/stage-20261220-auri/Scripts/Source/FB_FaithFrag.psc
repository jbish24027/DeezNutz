Scriptname FB_FaithFrag extends TopicInfo Hidden
{"About my faith..." on Auri: when the option is picked, start the talk where Luna tells her road.}

Function Fragment_0(ObjectReference akSpeakerRef)
	FB_Controller c = Game.GetFormFromFile(0x800, "Authoria - Follower Banter.esp") as FB_Controller
	If c
		c.FaithAsked()
	EndIf
EndFunction
