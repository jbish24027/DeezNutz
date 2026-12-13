Scriptname FB_PlayerAlias extends ReferenceAlias
{Follower Banter: player hooks. Game load, location change, a light 3 s loop for combat/mount/transform,
and the SKSE/PO3 events. Everything is handed to FB_Controller.Fire().}

Bool InCombat
Int CombatTicks
Int AfterTicks = -1
Bool Mounted
Race LastRace
ObjectReference TalkTarget

FB_Controller Function Ctrl()
	Return GetOwningQuest() as FB_Controller
EndFunction

Event OnInit()
	Register()
EndEvent

Event OnPlayerLoadGame()
	Ctrl().Boot()
	Register()
EndEvent

Function Register()
	PO3_Events_Alias.RegisterForBookRead(Self)
	PO3_Events_Alias.RegisterForItemCrafted(Self)
	PO3_Events_Alias.RegisterForLevelIncrease(Self)
	PO3_Events_Alias.RegisterForDragonSoulGained(Self)
	PO3_Events_Alias.RegisterForActorKilled(Self)
	PO3_Events_Alias.RegisterForSkillIncrease(Self)
	RegisterForMenu("Dialogue Menu")
	RegisterForMenu("BarterMenu")
	RegisterForSleep()
	LastRace = Game.GetPlayer().GetRace()
	RegisterForSingleUpdate(3.0)
EndFunction

Event OnUpdate()
	Actor p = Game.GetPlayer()
	FB_Controller c = Ctrl()
	Bool now = p.IsInCombat()
	If now
		Actor t = p.GetCombatTarget()
		If t
			c.LastTarget = t
		EndIf
		If !InCombat
			CombatTicks = 0
			StorageUtil.SetIntValue(c, "fbf_lowhp_fight", 0)
		EndIf
		CombatTicks += 1
		If p.GetActorValuePercentage("Health") < 0.25
			c.SetFlag("lowhp_fight", True)
		EndIf
		If CombatTicks == 2
			c.LastClasses = c.ClassesOf(c.LastTarget)
			c.Fire(c.K_COMBAT, c.LastTarget, 0.0, c.LastClasses)
		EndIf
		AfterTicks = -1
	ElseIf InCombat
		AfterTicks = 0
	ElseIf AfterTicks >= 0
		AfterTicks += 1
		If AfterTicks >= 3
			AfterTicks = -1
			c.LastClasses = c.ClassesOf(c.LastTarget)
			c.Fire(c.K_AFTERFIGHT, c.LastTarget, 0.0, c.LastClasses)
		EndIf
	EndIf
	InCombat = now
	Bool m = p.IsOnMount()
	If m != Mounted
		Mounted = m
		If m
			c.Fire(c.K_MOUNT, None, 0.0, "")
		Else
			c.Fire(c.K_DISMOUNT, None, 0.0, "")
		EndIf
	EndIf
	Race r = p.GetRace()
	If r != LastRace
		LastRace = r
		c.Fire(c.K_TRANSFORM, r, 0.0, "")
	EndIf
	RegisterForSingleUpdate(3.0)
EndEvent

Event OnLocationChange(Location akOldLoc, Location akNewLoc)
	Ctrl().Fire(Ctrl().K_LEAVELOC, akOldLoc, 0.0, "")
	Ctrl().Fire(Ctrl().K_LOCCHANGE, akNewLoc, 0.0, "")
EndEvent

Float LastItemFire

Event OnItemAdded(Form akBaseItem, Int aiItemCount, ObjectReference akItemReference, ObjectReference akSourceContainer)
	Float now = Utility.GetCurrentRealTime()
	If now - LastItemFire < 1.0
		Return
	EndIf
	LastItemFire = now
	FB_Controller c = Ctrl()
	Actor src = akSourceContainer as Actor
	c.SetFlag("item_from_container", akSourceContainer != None)
	c.SetFlag("item_from_dead", src && src.IsDead())
	c.Fire(c.K_ITEM, akBaseItem, 0.0, "")
EndEvent

Event OnPlayerFastTravelEnd(Float afTravelGameTimeHours)
	Ctrl().Fire(Ctrl().K_FASTTRAVEL, None, afTravelGameTimeHours, "")
EndEvent

Event OnSleepStop(Bool abInterrupted)
	Ctrl().Fire(Ctrl().K_SLEEP, None, 0.0, "")
EndEvent

Event OnMenuOpen(String menuName)
	If menuName == "Dialogue Menu"
		TalkTarget = Game.GetDialogueTarget()
		Ctrl().AskPrepare(TalkTarget as Actor)
	EndIf
EndEvent

Event OnMenuClose(String menuName)
	FB_Controller c = Ctrl()
	Actor a = TalkTarget as Actor
	If menuName == "Dialogue Menu" && a
		c.Fire(c.K_TALKED, a, 0.0, "")
	ElseIf menuName == "BarterMenu" && a
		c.Fire(c.K_BARTER, a, 0.0, "")
	EndIf
EndEvent

Event OnBookRead(Book akBook)
	FB_Controller c = Ctrl()
	c.SetFlag("book_read_recent", True)
	c.Fire(c.K_READ, akBook, 0.0, "")
EndEvent

Event OnItemCrafted(ObjectReference akBench, Location akLocation, Form akCreatedItem)
	String kind = "smith"
	Potion pot = akCreatedItem as Potion
	If pot
		kind = "alchemy"
		If pot.IsFood()
			kind = "cook"
		EndIf
	EndIf
	Ctrl().Fire(Ctrl().K_CRAFT, akCreatedItem, 0.0, kind)
EndEvent

Event OnLevelIncrease(Int aiLevel)
	Ctrl().Fire(Ctrl().K_LEVELUP, None, aiLevel as Float, "")
EndEvent

Event OnDragonSoulGained(Float afSouls)
	Ctrl().Fire(Ctrl().K_SOUL, None, afSouls, "")
EndEvent

Event OnActorKilled(Actor akVictim, Actor akKiller)
	If akKiller == Game.GetPlayer()
		FB_Controller c = Ctrl()
		c.Fire(c.K_KILL, akVictim, 0.0, c.ClassesOf(akVictim))
	EndIf
EndEvent

Event OnSkillIncrease(Int aiSkill)
	FB_Controller c = Ctrl()
	c.Fire(c.K_SKILLUP, None, aiSkill as Float, c.SkillName(aiSkill))
EndEvent
