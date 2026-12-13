Scriptname SAO_QuiverManager extends ReferenceAlias
{Authoria 2026-10-24: quiver capacity limit removed. The original counted every arrow
added or removed and dropped the surplus one by one, which flooded Papyrus (1000 dropped
arrows froze the VM). Quivers now give a benefit through their enchantment instead
(Authoria - Quiver Benefits.esp). Functions other SAO scripts call are kept as no-ops so
SAO_QuiverData and SAO_MCM still bind; no inventory events are registered.}

Race property WerewolfBeastRace Auto
Race property DLC1VampireBeastRace Auto
Actor property PlayerRef auto
Ammo property BoundArrow auto
Ammo property BoundBodkinArrow auto
Bool Property bolts Auto
FormList Property eligibleContent Auto
Message Property statusMessage Auto

Function SetScalingFactor(Float factor)
EndFunction

Function SetQuiverCapacity(Int capacity)
EndFunction

Function RemoveQuiver()
EndFunction

Function ResetState(FormList temporary)
EndFunction

Function ShowStatus()
EndFunction
