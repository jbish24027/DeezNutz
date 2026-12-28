Scriptname zxAC_RqBaseScript extends Quest  

;==============================
;PROPERTIES
;==============================
 zxAC_ManagerQuestScript  Property qCarriage Auto
{Must be set. zxACqCarriageManager or alternative quests.}

ReferenceAlias[] Property Passenger  Auto  
{0:Driver, 1 : PassengerA, 2: PassengerB, 3:PassengerC}

ReferenceAlias Property Cart  Auto
{Alias to allocate cart reference}  

ReferenceAlias Property ContainerRef Auto
{Optional : Alias to allocate actual Container}

ReferenceAlias Property StartMarker  Auto  
{Alias to allocate Start Marker, It does not necessarily coincide with the marker that activated the quest.}  

Int Property CartType = 0 Auto
{Default :0. Check Formlist -> zxACKeyListCartType / zxACListCartTypeMain}

LocationAlias Property HoldLocation  Auto 
{Received from Start Marker because it is not allocated well in the wilderness.} 

Bool Property bOverrideCrimeFaction = True Auto
{Default: True, Override CrimeFaction of Passenger with Faction registered in Start Marker.}

Bool Property bCartSprintable = false Auto
{Default: False, Very jerky and buggy. Use for linear path between two points. For example, StartMarker to ENDMarker}

Int Property iPercentCartSprint = 10 Auto
{Default :10}

Bool Property bRandomPassenger = True Auto
{Default : True. Enable Passenger Randomly}

Bool Property bPassengerIsCriminal = False Auto
{Default : fals. if True, CrimeFaction of PassengersA,B,C is not set. but, CrimeFaction of Driver is still set.}

Bool Property bIsEnemy = False Auto
{Default : false. if True, Passenger is  hostile when cart is stop in any reason.}

Bool Property bDriverOwnContainer = False Auto
{Deufalt : false. if True, Driver(Passenger[0]) become Owner of Container reference. Higher priory than crimefaction.}

Int Property HorseType = -1 Auto
{Default : -1 Random. 0:Brown, 1:Black, 2:Black and White, 3:Grey, 4:Palomina, 5:Shadowmere}

Bool Property  bGetOffAtEnd = True Auto
{Default : True . Passengers get off at the terminal.}

;==============================
;VARIABLES
;==============================

;Passenger
Faction CrimeFaction

;Cart
GlobalVariable gLineNum = NONE
ObjectReference StartPoint = None
float fSpeed = 100.0
Bool bCartIsMoving = True
Bool bCartIsGoaled = False
Bool bCartIsInterrupted = False
Bool bCartIsSprint = False
Bool bCartSprintableOverride = False
int iPercentSprintOverride = 0
ObjectReference CartRef = NONE
ObjectReference TerminalRef = NONE
ObjectReference LivingHorseRef = NONE
ObjectReference HorseMarkerRef = NONE
ObjectReference NextMarker = NONE


;==============================
;FUNCTIONS
;==============================
Function StartTravel()
	GoToState("Ready")

	CartRef = CreateCart()
	if CartRef == NONE
		Debug.Trace((GetID() as String) + " - failed to create cart reference")
		RemoveCarriage()	
		return
	endif

	Cart.ForceRefTo(CartRef)
	gLineNum.SetValueInt(1)

	int counter = 0
	While !CartRef.Is3dLoaded() && counter < 100
		utility.wait(0.1)
		counter += 1	
	endWhile

	if counter >= 100
		RemoveCarriage()	
		return
	else
		(CartRef as zxAC_CartSciprt).SetCartDataFrom(self)
		if StartCarriage()
			GoToState("ON")
			return
		else
			RemoveCarriage()
			Debug.Trace((GetID() as String) + " - Error of MoveTo(), Aborting this events")
			return				
		endif
	endif
EndFunction

;------------------------------------------------
;Start Marker -> Quest
;------------------------------------------------
Function SetCarriageLine(GlobalVariable gv)
	gLineNum = gv
EndFunction

Function SendStartPoint(ObjectReference obMarker)
	StartPoint = obMarker
EndFunction

Function SendHoldLocation(Location NewLoc)
	HoldLocation.ForceLocationTo(NewLoc)
EndFunction

Function SendCrimeFaction(Faction CF)
	CrimeFaction = CF
EndFunction

Function OverrideSprintFlag(bool b)
	bCartSprintableOverride = b
EndFunction

Function OverrideSprintPercent(int i)
	iPercentSprintOverride = i
EndFunction

ObjectReference Function CreatePositionMarker(ObjectReference o)
	Return o.PlaceAtMe(qCarriage.FXEmptyMarker)
EndFunction

ObjectReference Function CreateCart()
	if !glineNum || !StartPoint
		return None
	endif

	NextMarker = StartPoint

	int iMode = 0
	if bCartSprintable || bCartSprintableOverride
		int iPercent = iPercentCartSprint
		if iPercentSprintOverride > 0
			 iPercent = iPercentSprintOverride
		endif
		if Utility.RandomInt(0,100) < iPercent
			iMode = 1
			bCartIsSprint = True
		endif
	endif
	SetCartSpeed()
	if HorseType == -1
		HorseType = Utility.RandomInt(0,4) ; Normal Horse
	endif

	return qCarriage.GenerateCart(StartPoint, CartType, iMode, HorseType)
EndFunction

;------------------------------------------------
;Cart Control Setting
;------------------------------------------------
Float Function GetCartSpeed()
	return fSpeed
EndFunction

Function SetCartSpeed()
	if bCartIsSprint
		 fSpeed =  400.0
	else
		fSpeed =  80.0
	endif	
EndFunction

Bool Function CartIsMoving()
	return bCartIsMoving
EndFunction

Bool Function CartIsGoaled()
	return bCartIsGoaled
EndFunction

Bool Function CartIsInterrupted()
	return bCartIsInterrupted
EndFunction

Function SetCartMoving(bool flag)
	bCartIsMoving = flag
EndFunction

Function SetCartGoaled(bool flag)
	bCartIsGoaled = flag
EndFunction

Function SetCartInterrupted(bool flag)
	bCartIsInterrupted = flag
EndFunction

ReferenceAlias[] Function GetPassengerList()
		Return Passenger
EndFunction

;------------------------------------------------
;QuestAlias 
;------------------------------------------------
Function SetPassengerCrimeFaction(Actor Target, int index = 0)
	if !bOverrideCrimeFaction || !CrimeFaction
		return
	endif

	if index > 0 && bPassengerIsCriminal
		return
	else
		Target.SetCrimeFaction(CrimeFaction)
		return
	endif
EndFunction

Actor Function FindDummyContainerRef()
	int iSize = Passenger.Length
	int counter = 0
	ObjectReference tmp = None
	Actor DummyRef = None

	While counter < iSize
		tmp = Passenger[counter].GetReference()
		if qCarriage.IsDummyContainer(tmp)
			DummyRef = tmp as Actor
		endif
		counter += 1
	endwhile

	return DummyRef
EndFunction


;--------------------------------------------------
;Cart Control
;--------------------------------------------------
Bool Function StartCarriage()
	if !CartRef || CartRef.IsDisabled() || !CartRef.Is3DLoaded()
		gLineNum.SetValueInt(0)
		RemoveCarriage()
		return false
	endif

	Debug.Trace((GetID() as String) + " - Activated. Cart is ready.")
	bCartIsMoving = True
	qCarriage.MovePassengerTo(CartRef, Passenger)
	qCarriage.EnablePassenger(bRandomPassenger, Passenger)
	qCarriage.SetPassengerOn(CartRef, Passenger)
	utility.wait(0.001)
	GoToNextMarker()
	CartRef.RegisterForSingleUpdate(1.1)
	return True
EndFunction

Function StopCartAtCurrentLoc()
	GoToState("ForceStop")
	CartRef.GoToState("Stop")
	if CartRef.Is3DLoaded()
		CartRef.StopTranslation()
		utility.wait(0.0001)
	endif
	bCartIsGoaled = true
	bCartIsMoving = False
	bCartIsInterrupted = true

	TerminalRef = qCarriage.GenerateStaticCartAt(CartRef, CartType)
	HorseMarkerRef = qCarriage.GenerateHorseMarkerAt(CartRef)
	LivingHorseRef = qCarriage.GenerateLivingHorseAt(HorseMarkerRef, HorseType)
	ReplaceCarriage(True)
	if ContainerRef
		ReplaceContainer(FindDummyContainerRef())
	endif
	Debug.Trace((GetID() as String) + " - Player stop Cart")
EndFunction

Function UpdateCartMoving()
	if !qCarriage.IsCarriageEndMarker(NextMarker)
		GoToNextMarker()
		return
	else
		GoToState("Goal")
		CartRef.GoToState("Stop")
		bCartIsGoaled = true
		bCartIsMoving = False
		TerminalRef = qCarriage.GenerateStaticCartAt(NextMarker, CartType)
		HorseMarkerRef = qCarriage.GenerateHorseMarkerAt(NextMarker)
		LivingHorseRef = qCarriage.GenerateLivingHorseAt(HorseMarkerRef, HorseType)
		ReplaceCarriage(bGetOffAtEnd)
		if ContainerRef
			ReplaceContainer(FindDummyContainerRef())
		endif
		Debug.Trace((GetID() as String) + " - The cart arrives at the end of the line.")
		return
	endif
EndFunction

Function ReplaceCarriage(Bool bExit = true)

	if !TerminalRef
		Debug.Notification("Teminal ref is not exist")
		return
	else
		int counter = 0
		while !TerminalRef.Is3DLoaded() && counter < 50
			Utility.wait(0.1)
			Counter += 1
		endwhile
	endif

	if CartRef.Is3DLoaded()
		CartRef.StopTranslation()
		Utility.wait(0.001)
	endif
	qCarriage.ReplaceVehicle(CartRef, TerminalRef, Passenger)
	CartRef.DisableNoWait()
	if bExit
		Utility.wait(1.0)
		qCarriage.ExitPassenger(CartRef, Passenger)
		return
	endif
EndFunction

Function ReplaceContainer(ObjectReference Dummy)
	if !Dummy || !TerminalRef
		return
	endif
	ObjectReference myContainer = ContainerRef.GetReference()

	Dummy.RemoveAllItems(myContainer, True)
	(Dummy as Actor).SetVehicle(None)
	Dummy.DisableNoWait()
	myContainer.MoveTo(TerminalRef)
	if bDriverOwnContainer
		Actor tmp = Passenger[0].GetActorRef()
		myContainer.SetActorOwner(tmp.GetActorBase())
	elseif CrimeFaction
		myContainer.SetFactionOwner(CrimeFaction)
	else
		myContainer.SetFactionOwner(NONE)
	endif
	myContainer.Enable(True)
EndFunction


Function GoToNextMarker()
	SetNextMarker()
	if NextMarker == NONE
		return
	endif

	if !bCartIsSprint
		CartRef.TranslateToRef(NextMarker, fSpeed, fSpeed*0.333)
		return
	else	
		CartRef.TranslateToRef(NextMarker, fSpeed, fSpeed*0.111)
		return
	endif
EndFunction

Function SetNextMarker()
	If NextMarker == None
		return
	endif

	ObjectReference CurrentPath = NextMarker.GetLinkedRef()
	if CurrentPath
		NextMarker = CurrentPath
	endif

	ObjectReference AltPath = NextMarker.GetLinkedRef(qCarriage.kwAlternativePath)	
	if AltPath &&  Utility.RandomInt(0,100) < 50
		NextMarker = AltPath
	endif
EndFunction

;-----------------------------------
;Passenger Sync
;-----------------------------------
Bool Function IsOnCart(ObjectReference Target)
	Return !(Target.GetPositionZ() - CartRef.GetPositionZ() < 60.0 || Target.GetDistance(CartRef) > 275.0)
EndFunction

Function SyncNode(ObjectReference Target, int iSeat = 1, ObjectReference PositionMarker, String NodeName)
	if !Target || !PositionMarker || !NodeName
		return
	endif

	if !CartRef.HasNode(NodeName)
		Debug.Trace((GetID() as String)  + ":" + NodeName + "  - Invalid Node Name or cannot find node.")
		return
	else
		PositionMarker.MoveToNode(CartRef, NodeName)
		if Math.abs(Target.GetAngleZ()- PositionMarker.GetAngleZ())> 15.0
			Target.SetAngle(0, 0, PositionMarker.GetAngleZ())
		endif
		float d = Target.GetDistance(PositionMarker)
		if d < 128.0
			Target.SplineTranslateToRefNode(CartRef, NodeName, 1.0, (fSpeed + fSpeed*d*0.0625*0.01), 0.01)
			return
		else
			Target.SplineTranslateToRefNode(CartRef, NodeName, 1.0, fSpeed*10.0, 0.01)
			return
		endif
	endif
EndFunction

Function MoveOnCart(ObjectReference Target, int iSeat = 1)
	String NodeName ="RidingNode" + (iSeat as String)
	if CartRef.HasNode(NodeName)
		Target.SplineTranslateToRefNode(CartRef, NodeName, 1.0, fSpeed*1000.0, 0.01)
		return
	endif
EndFunction

;-------------------------------
;Clean Up
;--------------------------------

Function RemoveCarriage()
	GoTOState("END")
	gLineNum.SetValueInt(0)
	bCartIsMoving = False
	DeleteContainerRef()
	DeleteLivingHorseRef()
	DeleteHorseMarkerRef()
	DeleteTerminalRef()
	qCarriage.DeletePassenger(Passenger)
	DeleteCart()
	Utility.Wait(0.01)
	SetCarriageLine(None)
	SendStartPoint(None)
	SendCrimeFaction(None)
	OverrideSprintFlag(False)
	OverrideSprintPercent(0)
	HoldLocation.Clear()
	NextMarker = None
	
	Debug.Trace((GetID() as String) + " - Stop.")
	Stop()
EndFunction

Function DeleteCart()
	Cart.Clear()
	if CartRef
		CartRef.StopTranslation()
		CartRef.Disable()
		CartRef.Delete()
		CartRef = NONE
	endif
EndFunction

Function DeleteContainerRef()
	if !ContainerRef
		return
	endif
	ObjectReference ob = ContainerRef.GetReference()
	if ob
		ob.Disable()
		ob.Delete()
		ContainerRef.Clear()
	endif
EndFunction

Function DeleteTerminalRef()
	if TerminalRef
		TerminalRef.Disable()
		TerminalRef.Delete()
		TerminalRef = None
		return
	endif
EndFunction

Function DeleteLivingHorseRef()
	if LivingHorseRef
		(LivingHorseRef as Actor).SetVehicle(NONE)
		LivingHorseRef.Disable()
		LivingHorseRef.Delete()
		LivingHorseRef = None
		return
	endif
EndFunction

Function DeleteHorseMarkerRef()
	if HorseMarkerRef
		HorseMarkerRef.Disable()
		HorseMarkerRef.Delete()
		HorseMarkerRef = None
		return
	endif
EndFunction

;-----------------------------
State Ready
;-----------------------------
Function StartTravel()
EndFunction

EndState

;-----------------------------
State ON
;-----------------------------
Function StartTravel()
EndFunction

EndState

;-----------------------------
State OFF
;-----------------------------
Function StartTravel()
EndFunction

Function StopCartAtCurrentLoc()
EndFunction

Function UpdateCartMoving()
EndFunction

EndState

;-----------------------------
State ForceStop
;-----------------------------
Function StartTravel()
EndFunction

Function StopCartAtCurrentLoc()
EndFunction

Function UpdateCartMoving()
EndFunction

EndState

;-----------------------------
State Goal
;-----------------------------
Function StartTravel()
EndFunction

Function StopCartAtCurrentLoc()
EndFunction

Function UpdateCartMoving()
EndFunction

EndState






