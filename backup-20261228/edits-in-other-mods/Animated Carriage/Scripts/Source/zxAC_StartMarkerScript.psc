Scriptname zxAC_StartMarkerScript extends ObjectReference  

;=======================
;PROPERTIES
;=======================
zxAC_ManagerQuestScript Property qCarriage Auto
{Must be set to zxACqCarriageManager or Alternative Quests}

Formlist Property TravelList  Auto  
{Must be set.  Travel List -> TravelType : Formlists -> Quest Lists}

Formlist Property TravelListNight  Auto  
{Optional. Use for Night Event. If None, use Above Lists.}

GlobalVariable Property gCarriageLine  Auto
{Must be set.  Flag to identify the route to be used.}  

Location Property HoldLocation  Auto  
{Must be set. Require HoldLocation of this marker.}

Faction Property CrimeFaction Auto
{Optional.Set Crime Faction of Location. If None, attacking/stealing on a passenger is not a crime.}

Bool property bAllowSprint = False Auto
{Optional. Default = False, If True, Carriage can sprint in this line.}

int property iPercentSprintOverride = 0 Auto
{Optional. Default = 0, if >= 0 , Override percent of carriage sprint change of Quests.}

Bool Property bActivateMode = False Auto
{Default : False. For Debug. Call Carriage Event by OnActivate()}

GlobalVariable Property zxACgPlayerLine Auto
{Optional : Default = None, if set, stop Travel event while this value is true.}

GlobalVariable Property zxACgEventChanceDay Auto
{Must be set, This value is used as the probability of the day event occurring.}

GlobalVariable Property zxACgEventChanceNight Auto
{Must be set, This value is used as the probability of the night event occurring.}

;=======================
;Variables
;=======================
Formlist myTravellist = None
Actor PlayerREF

;=======================
;EVENT
;=======================

Event OnCellAttach()
	PlayerREF = Game.GetPlayer()
	if bActivateMode
		return
	endif

	ObjectReference MyRef = Self
	if MyRef.IsDisabled() || gCarriageLine.GetValueInt() > 0
		return

	elseif zxACgPlayerLine
		if zxACgPlayerLine.GetValueInt() > 0
			return
		endif
	endif
	RegisterForSingleUpdate(Utility.RandomFloat())
EndEvent

Event OnActivate(ObjectReference akActionRef)
	if !bActivateMode
		return
	endif

	if gCarriageLine.GetValueInt() > 0
		;Debug.Notification("This Line is used")
		return
	endif

	myTravellist = SetTravelEvent()
	if myTravellist
		CallTravelEvent()
	endif
	utility.wait(0.01)
	myTravellist = None
EndEvent

Event OnUpdate()

	ObjectReference MyRef = Self
	if MyRef.IsDisabled() ||  gCarriageLine.GetValueInt() > 0
		return

	elseif zxACgPlayerLine
		if zxACgPlayerLine.GetValueInt() > 0
			return
		endif
	endif

	Float d = MyRef.GetDistance(Game.GetPlayer())
	
	if d < 4096 ; 1.0 cell
		if !MyRef.Is3DLoaded()
			RegisterForSingleUpdate(1.5)
			return
		else
			myTravellist = SetTravelEvent()
			if myTravellist
				CallTravelEvent()
			endif
			utility.wait(0.001)
			myTravellist = None
			return
		endif
		
	elseif d < 8192.0	; 2 cells, Stand by
		RegisterForSingleUpdate(3.0)
		return
	
	elseif d < 12000.0 ;  3 Cell, Standby
		RegisterForSingleUpdate(6.0)
		return
	endif

EndEvent

;=======================
;FUNCTIONS
;=======================

Formlist Function SetTravelEvent()
	if TravelList == None
		return None
	endif

	if !qCarriage.IsNight()
		if Utility.RandomInt(0,100) < zxACgEventChanceDay.GetValueInt()
			return Travellist
		else
			return None
		endif
	else
		if Utility.RandomInt(0,100) < zxACgEventChanceNight.GetValueInt()
			if TravelListNight == None
				return Travellist
			else
				return TravelListNight
			endif
		else
			return None
		endif
	endif
EndFunction

Function CallTravelEvent()
	Quest TravelQuest = GetTravelQuest(GetTravelType())
	if !TravelQuest
		return
	endif

	int counter = 0
	While TravelQuest.IsRunning() && counter < 5
		Counter +=1
		CheckErrorTravel(TravelQuest)
		TravelQuest = GetTravelQuest(GetTravelType())
	endWhile

	if Counter >= 5  
		return
	endif

	GoToState("Busy")
	TravelQuest.Reset()
	utility.wait(0.1)
	TravelQuest.Start()
	utility.wait(0.1)
	
	if !TravelQuest.IsRunning()
		;Debug.Notification("Failed to start Travel Quest")
		return
	else
		zxAC_RqBaseScript RqScript = TravelQuest as zxAC_RqBaseScript
		RqScript.SendStartPoint(self)
		if HoldLocation
			RqScript.SendHoldLocation(HoldLocation)
		endif
		if CrimeFaction
			RqScript.SendCrimeFaction(CrimeFaction)
		endif
		if bAllowSprint
			RqScript.OverrideSprintFlag(bAllowSprint)
			RqScript.OverrideSprintPercent(iPercentSprintOverride)
		endif
		RqScript.SetCarriageLine(gCarriageLine)
		utility.wait(0.001)
		RqScript.StartTravel()
	endif	
	GoToState("")
EndFunction

Formlist Function GetTravelType()
	Formlist TravelType = NONE
	int i = myTravellist.GetSize() - 1
	 if i<0
		return none
	elseif i== 0
		TravelType = myTravellist.GetAt(0) as formlist
	else
		TravelType = myTravellist.GetAt(Utility.RandomINT(0, i)) as formlist
	endif	
	return TravelType
EndFunction

Quest Function GetTravelQuest(Formlist mylist = None)
	if !mylist
		return None
	endif
	Quest q
	int i = mylist.GetSize() - 1
	 if i<0
		return none
	elseif i== 0
		q = mylist.GetAt(0) as Quest
	else
		q = mylist.GetAt(Utility.RandomINT(0, i)) as Quest
	endif
	return q
EndFunction

;=======================
State Busy
;=======================
Event OnCellAttach()
EndEvent
EndState

Function CheckErrorTravel(Quest Rq)
	zxAC_RqBaseScript RqScript = Rq as zxAC_RqBaseScript
	ObjectReference  CartRef = RqScript.Cart.GetReference()
	if !CartRef || CartRef.IsDisabled()
		Debug.Trace((Rq.GetID() as String) + " - has error.  Force to Stop")
		RqScript.RemoveCarriage()
	endif
EndFunction