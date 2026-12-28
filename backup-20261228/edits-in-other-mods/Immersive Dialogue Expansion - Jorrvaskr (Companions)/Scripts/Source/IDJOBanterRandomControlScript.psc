Scriptname IDJOBanterRandomControlScript extends Quest  

Event OnUpdateGameTime()
	aaJorBanterGenericCooldown.Value = 0
EndEvent

Function Cooldown()
	aaJorBanterGenericCooldown.Value = 1
	RegisterForSingleUpdateGameTime(24)
EndFunction

GlobalVariable Property aaJorBanterGenericCooldown  Auto  
