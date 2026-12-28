Scriptname AuthCarryMeQuest extends Quest
{Authoria - Carry Me. Keeps Piggyback Ride dialogue-only (takes the "Can I Ride You?" power off the player)
and lets Kaidan walk up and offer to carry Luna when she is hurt or tired.}

Actor Property PlayerRef Auto
GlobalVariable Property AuthCarryOfferPending Auto
{0 = no offer, 1 = hurt offer, 2 = tired offer. Kaidan's Hello lines and Luna's yes/no topics read it.}
GlobalVariable Property PBR_EnableDialog Auto
Spell Property PBR_CanIRideYouSpell Auto

Float Property CheckSeconds = 20.0 Auto
Float Property HurtHealthPct = 0.34 Auto
Float Property CooldownDays = 1.0 Auto
Float Property OfferRange = 1500.0 Auto

Float LastOfferDay = -10.0
Actor Kaidan
MagicEffect Weary
MagicEffect Exhausted

Event OnInit()
	RegisterForSingleUpdate(5.0)
EndEvent

Event OnUpdate()
	Tick()
	RegisterForSingleUpdate(CheckSeconds)
EndEvent

Function Tick()
	if PlayerRef.HasSpell(PBR_CanIRideYouSpell)
		PlayerRef.RemoveSpell(PBR_CanIRideYouSpell)
	endif
	if PBR_EnableDialog.GetValueInt() != 1
		PBR_EnableDialog.SetValueInt(1)		; the carry is only ever started from dialogue now
	endif
	if !Kaidan
		Kaidan = Game.GetFormFromFile(0x002F9C, "0Kaidan.esp") as Actor
		Weary = Game.GetFormFromFile(0x021E36, "SunHelmSurvival.esp") as MagicEffect
		Exhausted = Game.GetFormFromFile(0x021E37, "SunHelmSurvival.esp") as MagicEffect
	endif
	if !Kaidan || AuthCarryOfferPending.GetValueInt() != 0
		return
	endif
	if Utility.GetCurrentGameTime() - LastOfferDay < CooldownDays
		return
	endif

	int why = 0
	if PlayerRef.GetActorValuePercentage("Health") < HurtHealthPct
		why = 1
	elseif (Weary && PlayerRef.HasMagicEffect(Weary)) || (Exhausted && PlayerRef.HasMagicEffect(Exhausted))
		why = 2
	endif
	if why == 0 || !CanOffer()
		return
	endif

	LastOfferDay = Utility.GetCurrentGameTime()
	AuthCarryOfferPending.SetValueInt(why)
	if Kaidan.GetDistance(PlayerRef) > 250.0
		Kaidan.PathToReference(PlayerRef, 0.6)
	endif
	if Kaidan.GetDistance(PlayerRef) < 400.0 && CanOffer()
		Kaidan.Activate(PlayerRef)		; opens dialogue with Kaidan; his offer plays as the greeting
		int i = 0
		while i < 10 && !UI.IsMenuOpen("Dialogue Menu")
			Utility.Wait(0.2)
			i += 1
		endwhile
		i = 0
		while i < 120 && UI.IsMenuOpen("Dialogue Menu")
			Utility.Wait(0.5)
			i += 1
		endwhile
	endif
	AuthCarryOfferPending.SetValueInt(0)
EndFunction

bool Function CanOffer()
	if Kaidan.IsDead() || Kaidan.IsUnconscious() || !Kaidan.Is3DLoaded() || !Kaidan.IsPlayerTeammate()
		return false
	endif
	if Kaidan.IsInCombat() || PlayerRef.IsInCombat() || Kaidan.GetActorValue("WaitingForPlayer") > 0
		return false
	endif
	if Kaidan.GetCurrentScene() || PlayerRef.IsOnMount() || Kaidan.IsOnMount() || PlayerRef.GetSitState() != 0
		return false
	endif
	if Piggyback.IsAttached(PlayerRef) || Utility.IsInMenuMode() || UI.IsMenuOpen("Dialogue Menu")
		return false
	endif
	return Kaidan.GetDistance(PlayerRef) <= OfferRange
EndFunction
