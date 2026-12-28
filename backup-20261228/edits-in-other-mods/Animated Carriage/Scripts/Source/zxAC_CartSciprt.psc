Scriptname zxAC_CartSciprt extends ObjectReference  

;================
;Properties
;================
Bool Property bRidable = false Auto
{Default:False}
Actor property PlayerRef Auto
zxAC_ManagerQuestScript property qCarriage Auto

;================
;Variables
;================
ObjectReference MyRef ; Persistent
Quest qOwner = NONE
zxAC_RqBaseScript RqScript
float fSprintPower = 1.0
float fRidableHeight = 80.0

;================
;EVENT
;================
Event OnInit()
	MyRef = Self
EndEvent

Event OnCellDetach()
	Cleaning()
endEvent

Event onUnload()
	if qOwner
		RqScript.SetCartMoving(False)
	endif
EndEvent

Event OnTranslationAlmostComplete()
	if !Is3DLoaded() || IsDisabled() || !RqScript.CartIsMoving() 
		return
	endif
	RqScript.UpdateCartMoving()
EndEvent

Event OnActivate(ObjectReference akActionRef)
	if   !bRidable || akActionRef != PlayerRef
		return
	endif

	if  PlayerRef.GetPositionZ() - GetPositionZ() < fRidableHeight
		RqScript.MoveOnCart(PlayerRef)
		utility.wait(0.5)
		PlayerRef.StopTranslation()
	endif
EndEvent

Event OnUpdate()
	if !qOwner || !RqScript || IsDisabled()
		GoToState("END")
		return
	elseif !qOwner.IsRunning()
		;Debug.Notifcation("Cart : Owener Quest is already stop")
		GoToState("END")
		return
	endif

	float d = Self.GetDistance(PlayerRef)
	if d<384.0
		Game.ShakeCamera(self, 0.02*fSprintPower, 1.0)
		Game.ShakeController(0.02*fSprintPower, 0.02*fSprintPower, 1.0)	
		RegisterForSingleUpdate(1.1)	
		return

	elseif d<784.0
		Game.ShakeCamera(self, 0.01*fSprintPower, 0.5)
		Game.ShakeController(0.01*fSprintPower, 0.01*fSprintPower, 0.5)
		RegisterForSingleUpdate(2.2)
		return

	elseif d<1800.0
		RegisterForSingleUpdate(3.3)
		return

	elseif d< 6144.0  ;1.5 cells. 
		RegisterForSingleUpdate(6.6)
		return

	else
		Cleaning()
		return
	endif

EndEvent

;========================
;Function
;========================
;Initialize
Function SetCartDataFrom(Quest q)
	qOwner = q
	RqScript = q as zxAC_RqBaseScript
	 if qCarriage.IsCarriageSprinting(Self)
		fSprintPower = 1.5
	endif
	int CartIndex = qCarriage.GetCartType(self)
	if CartIndex == 0
		fRidableHeight = 100.0
	endif
EndFunction

Function Cleaning()
	GoToState("END")
	StopTranslation()
	RqScript.SetCartMoving(False)
	
	if qOwner && RqScript
	if qOwner.IsRunning() && RqScript.Cart.GetReference() == Self
		;Debug.Trace(qOwner.GetID() + " : Clean up Quest and Cart")
		RqScript.RemoveCarriage()
		MyRef = NONE
		qOwner = None
		RqScript = None
		return
	endif
	endif
	
	;Debug.Trace("Orphan cart is found. Try to Delete...")
	Disable()
	Delete()
	MyRef = NONE
	qOwner = None
	RqScript = None

EndFunction


;=============================
State Stop
;=============================

Event OnTranslationAlmostComplete()
EndEvent

Event OnActivate(ObjectReference akActionRef)
EndEvent

Event OnUpdate()
EndEvent

EndState

;=============================
State END
;=============================
Event onUnload()
EndEvent

Event OnTranslationAlmostComplete()
EndEvent

Event OnActivate(ObjectReference akActionRef)
EndEvent

Event OnUpdate()
EndEvent

EndState
