Scriptname AuthRideHorseNearQuest extends Quest
{Authoria - Ride Along Near Horse. Keeps AuthRideHorseNear = 1 only while the player is riding, or their horse
is within Range, so Ride Along's "Ride with me." / front / shoulders / "Take me somewhere" lines only show then.}

Actor Property PlayerRef Auto
GlobalVariable Property AuthRideHorseNear Auto
Float Property Range = 1500.0 Auto
{Same as Ride Along's own hotkey Range in RideAlong.ini}
Float Property CheckSeconds = 2.0 Auto

Event OnInit()
	RegisterForSingleUpdate(2.0)
EndEvent

Event OnUpdate()
	int near = 0
	if PlayerRef.IsOnMount()
		near = 1
	else
		Actor horse = Game.GetPlayersLastRiddenHorse()
		if horse && !horse.IsDead() && !horse.IsDisabled() && horse.GetDistance(PlayerRef) <= Range
			near = 1
		endif
	endif
	if AuthRideHorseNear.GetValueInt() != near
		AuthRideHorseNear.SetValueInt(near)
	endif
	RegisterForSingleUpdate(CheckSeconds)
EndEvent
