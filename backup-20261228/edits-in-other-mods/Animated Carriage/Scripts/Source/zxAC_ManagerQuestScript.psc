Scriptname zxAC_ManagerQuestScript extends Quest  

;===================
;Properties
;===================
;-------------------------------------------------------------
;Cart Idle Animation
;-------------------------------------------------------------
Idle Property IdleCartDriverIdle  Auto  
Idle Property IdleCartPrisonerAIdle  Auto  
Idle Property IdleCartPrisonerBIdle  Auto  
Idle Property IdleCartPrisonerCIdle  Auto  
Idle Property IdleCartPrisonerDIdle  Auto 
 
;Cart Way Animation
Idle Property IdleCartDriverSway  Auto 
Idle Property IdleCartPrisonerASway  Auto 
Idle Property IdleCartPrisonerBSway  Auto 
Idle Property IdleCartPrisonerCSway  Auto 
Idle Property IdleCartPrisonerDSway  Auto 

;Exit Animation
Idle Property IdleCartDriverExit  Auto  
Idle Property IdleCartPrisonerAExit  Auto  
Idle Property IdleCartPrisonerBExit  Auto  
Idle Property IdleCartPrisonerCExit  Auto  
Idle Property IdleCartPrisonerDExit  Auto 
Idle Property IdleReset  Auto 

;-------------------------------------------------------------
;Keyword
;-------------------------------------------------------------
Keyword Property kwTerminalObj  Auto  
{Keyword of Activator. Is Object generated at EndMarker or not.}

Keyword Property kwTerminalEnd  Auto  
{Keyword of Activator. Is EndMarker or not.}

Keyword Property kwTerminalStart  Auto  
{Keyword of Activator. Is StartMarker or not.}

Keyword Property kwCarriageRunning  Auto 
{Keyword of Activator. Is sprinting model or not.}

Keyword Property kwJustPlaceOnCart Auto
{Keyword for Npc just on cart}

Keyword Property kwAlternativePath Auto  
{Default:LinkCustom01, Cart has50% Chance to chose thie path}

Keyword Property kwActorTypeGoods Auto  
{Keyword for Dummy Container NPC}

Keyword Property kwActorTypeCartFollower Auto 
{Keyword for Npc following Cart}

;-------------------------------------------------------------
;Formlist
;-------------------------------------------------------------
Formlist Property ListCarriageType Auto
{List of Animated cart ID corresponding to the numbers in "KeyListCartType".}

FormList Property ListCarriageStatic  Auto  
{List of static cart ID corresponding to the numbers in "KeyListCartType".}

FormList Property ListHorseSkin  Auto
{List of skins corresponding to the numbers in "KeyListHorseColor".}  

FormList Property KeyListHorseColor  Auto
{A list of keywords to identify the horse skin/color of Cart Reference.}

FormList Property KeyListCartType  Auto
{A list of keywords to identify the cart type of Cart Reference.}


;-------------------------------------------------------------
;Misc
;-------------------------------------------------------------
ActorBase Property HorseBase Auto
{This horse is generated when the carriage arrives.}

Activator Property HorseEndMarker Auto
{Marker to fix the coordinates of the living horse.}

GlobalVariable Property Gamehour Auto
{This is gamehour. You know.}

MiscObject Property TokenPassenger  Auto  
{Token is used for conditon of Passenger AI.}

Actor Property PlayerRef Auto
{This is Player Reference. You know}

Activator Property FXEmptyMarker  Auto 
{Markers to place on nodes in the model to check distances.}

;===================
;Variables
;===================

;===================
;Condition
;===================
Bool Function IsCarriageEndMarker(ObjectReference obMarker)
	Return obMarker.HasKeyword(kwTerminalEnd)
EndFunction

Bool Function IsCarriageStartMarker(ObjectReference obMarker)
	Return obMarker.HasKeyword(kwTerminalStart)
EndFunction

Bool Function IsTerminalObj(ObjectReference obMarker)
	Return obMarker.HasKeyword(kwTerminalObj)
EndFunction

Bool Function IsCarriageSprinting(ObjectReference obCart)
	Return obCart.HasKeyword(kwCarriageRunning)
EndFunction

Bool Function IsDummyContainer(ObjectReference obTarget)
	Return obTarget.HasKeyword(kwActorTypeGoods )
EndFunction

Bool Function IsNight()
	float CurrentTime = Gamehour.GetValue()
	Return (CurrentTime > 19.0 || CurrentTime < 5.0)
EndFunction

;=======================
; Animation
;=======================
Function ResetIdle(Actor Target)
	Target.PlayIdle(IdleReset)  ;Debug.SendAnimationEvent(Target, "IdleForceDefaultState")
EndFunction

Function SetOnCarriageWay(Actor Target, int Seat = 0, ObjectReference obCart)
	if !Target || Target.IsDead() || Target.IsDisabled()
		return
	elseif Target.HasKeyword(kwActorTypeCartFollower)
		return
	elseif Target.HasKeyword(kwJustPlaceOnCart)
		Target.MoveToNode(obCart, "RidingNode" + (Seat as string) )
		return
	elseif Target.HasKeyword(kwActorTypeGoods)
		Seat = 0
	endif

	int counter = 0
	While !Target.Is3DLoaded() && counter < 100
		Utility.wait(0.1)
		Counter += 1
	endWhile
	if counter>= 100
		Debug.Notification("zxAC: Time out. Over 10 seconds to load NPC: " +  Target.GetLeveledActorBase().GetName())
		return
	endif

	Target.SetVehicle(obCart)
	Utility.Wait(0.1)
	
	Idle pSwayAnim = None
	if seat == 0
		pSwayAnim = IdleCartDriverSway
	elseif seat == 1
		pSwayAnim = IdleCartPrisonerASway
	elseif seat == 2
		pSwayAnim = IdleCartPrisonerBSway
	elseif seat == 3
		pSwayAnim = IdleCartPrisonerDSway
	elseif seat == 4
		pSwayAnim = IdleCartPrisonerCSway ; For Player - 1stperson, not for NPC
	endif
	
	if !pSwayAnim
		Return
	endif
	
	if Target.PlayIdle(pSwayAnim)
		Return
	else
		Utility.Wait(0.1)
		Target.PlayIdle(pSwayAnim)
		Return
	endif
EndFunction

function StopSway(Actor Target, int seat = 0)
	if !Target || Target.IsDead() || Target.IsDisabled() || !Target.Is3DLoaded()
		return
	elseif Target.HasKeyword(kwJustPlaceOnCart) || Target.HasKeyword(kwActorTypeGoods) || Target.HasKeyword(kwActorTypeCartFollower)
		return
	endif

	Idle pStepOffAnim = None
	if seat == 0
		pStepOffAnim = IdleCartDriverIdle
	elseif seat == 1
		pStepOffAnim = IdleCartPrisonerAIdle
	elseif seat == 2
		pStepOffAnim = IdleCartPrisonerBIdle
	elseif seat == 3
		pStepOffAnim = IdleCartPrisonerDIdle
	elseif seat == 4
		pStepOffAnim = IdleCartPrisonerCIdle ; For Player - 1stperson, not for NPC
	endif

	if !pStepOffAnim
		Return
	endif
	
	if Target.PlayIdle(pStepOffAnim)
		Return
	else
		Utility.Wait(0.1)
		Target.PlayIdle(pStepOffAnim)
		Return
	endif
endFunction

function ExitCart(Actor Target, int seat = 0)
	if !Target || Target.IsDead() || Target.IsDisabled() || !Target.Is3DLoaded()
		return
	elseif Target.HasKeyword(kwJustPlaceOnCart) || Target.HasKeyword(kwActorTypeGoods) || Target.HasKeyword(kwActorTypeCartFollower)
		return
	endif

	if Target.IsInCombat()
		Target.StopCombat()
	endif
	
	Idle pExitAnim = None
	if seat == 0
		pExitAnim = IdleCartDriverExit
	elseif seat == 1
		pExitAnim = IdleCartPrisonerAExit
	elseif seat == 2
		pExitAnim = IdleCartPrisonerBExit
	elseif seat == 3
		pExitAnim = IdleCartPrisonerDExit
	elseif seat == 4
		pExitAnim = IdleCartPrisonerCExit ; For Player - 1stperson, not for NPC
	endif
	
	if !pExitAnim
		Return
	endif
	
	if Target.PlayIdle(pExitAnim)
		Return
	else
		Utility.Wait(0.1)
		Target.PlayIdle(pExitAnim)
		Return
	endif
endFunction

;=======================
; LIST
;=======================

Formlist Function GetCartList(int CartType)
	int iSize = ListCarriageType.GetSize()
	if iSize == 0
		Debug.Notification("CarriageManger : Cart Type List is empty")
		return None
	elseif  CartType>= iSize
		Debug.Notification("CarriageManger : Cart Type number is invalid")	
		return None
	else
		return (ListCarriageType.GetAt(CartType) as Formlist)
	endif
EndFunction

int Function GetHorseType(ObjectReference obCart)
	Form[] KwList = KeyListHorseColor.ToArray()
	int ListSize = KwList.Length
	int index = 0
	int HorseColor = -1
	Keyword kw = NONE
	
	While index < ListSize
		kw =KwList[index] as Keyword
		if kw
			if obCart.HasKeyword(kw)
				HorseColor = index
				index += ListSize
			endif
		endif
		index += 1
	endwhile
	if HorseColor == -1
		Debug.Notification("Cart has no HorseType Keyword")
		return 0
	else
		return HorseColor
	endif
EndFunction


int Function GetCartType(ObjectReference obCart)
	Form[] KwList = KeyListCartType.ToArray()
	int ListSize = KwList.Length
	int index = 0
	int CartType = -1
	Keyword kw = NONE
	
	While index < ListSize
		kw =KwList[index] as Keyword
		if kw
			if obCart.HasKeyword(kw)
				CartType = index
				index += ListSize
			endif
		endif
		index += 1
	endwhile

	if CartType == -1
		Debug.Notification("Cart has no CartType Keyword")
		return 0
	else
		return CartType
	endif
EndFunction

;=======================
; Array
;=======================

Function EnablePassenger(Bool bRandom = False, ReferenceAlias[] rA)
	int counter = 0
	int iSize = rA.Length
	ReferenceAlias rTmp
	ObjectReference tmp

	While counter < iSize
		rTmp = rA[counter]
		tmp = rTmp.GetReference()
		if tmp
			if bRandom && counter > 0
				if Utility.RandomInt(0, 1000) < Utility.RandomInt(750, 900)
					tmp.Enable()
				else
					tmp.Disable()
				endif
			else
				;Debug.Notification("Seat :" + counter + " - Enable")
				tmp.Enable()
			endif
			counter +=1
		endif
	endWhile
EndFunction

Function MovePassengerTo(ObjectReference obCart, ReferenceAlias[] rA)
	int counter = 0
	int iSize = rA.Length
	ReferenceAlias rTmp
	ObjectReference tmp

	While counter < iSize
		rTmp = rA[counter]
		tmp = rTmp.GetReference()
		if tmp
			tmp.Disable()
			tmp.MoveTo(PlayerRef)
			Utility.wait(0.0001)
			if tmp.HasKeyword(kwActorTypeCartFollower)
				tmp.MoveToNode(obCart,"FollowerNode")
			else
				tmp.MoveTo(obCart)
			endif
		endif
		counter += 1
	endwhile
EndFunction

;=======================
; Radiant Quest -> Cart
;=======================

ObjectReference Function GenerateCart(ObjectReference CreateMarker, int CartType = 0, int iMode = 0, int iHorseType = 0)
	return CreateMarker.PlaceAtMe((GetCartList(CartType).GetAt(iMode) as Formlist).GetAt(iHorseType))
EndFunction


;=======================
; Radiant Quest Alias
;=======================

Function DeletePassenger(ReferenceAlias[] rA)
	int counter = 0
	int iSize = rA.Length
	ReferenceAlias rTmp
	ObjectReference tmp

	While counter < iSize
		rTmp = rA[counter]
		tmp = rTmp.GetReference()
		if tmp
			if tmp.GetBaseObject().GetType() == 43
				(tmp as Actor).SetVehicle(NONE)
			endif
			if tmp.Is3DLoaded()
				tmp.StopTranslation()
			endif
			tmp.Disable()
			if Math.LogicalAnd(tmp.GetFormID(), 0xFF000000) == 0xFF000000 ; Temporray Ref !tmp.GetActorBase().IsUnique() ;
				tmp.Delete()
				rTmp.Clear()
				;Debug.Notification("Seat :" + counter + " - Deleted")
			else
				ResetTokenP(tmp)
				tmp.MoveToMyEditorLocation()
				tmp.Enable()
				;Debug.Notification("Seat :" + counter + " - Move to Home")
			endif
		endif
		counter +=1
	endwhile
EndFunction

;================================
; Passenger References
;================================

Function SetPassengerOn(ObjectReference obCart, ReferenceAlias[] rA)
	int counter = 0
	int iSize = rA.Length
	ReferenceAlias rTmp
	ObjectReference tmp

	While counter < iSize
		rTmp = rA[counter]
		tmp = rTmp.GetReference()
		if tmp
			if tmp.GetBaseObject().GetType() == 43
				SetOnCarriageWay((tmp as Actor), counter, obCart)
			endif
		endif
		counter += 1
	endWhile
EndFunction


Function ReplaceVehicle(ObjectReference obCart01, ObjectReference obCart02, ReferenceAlias[] rA) ; obcart01 -> obCart02
	int counter = 0
	int iSize = rA.Length
	ReferenceAlias rTmp
	ObjectReference tmp

	While counter < iSize
		rTmp = rA[counter]
		tmp = rTmp.GetReference()
		if tmp
			if tmp.GetBaseObject().GetType() == 43
				if !(tmp as Actor).IsDead() && !(tmp as Actor).IsDisabled()
				if !tmp.HasKeyword(kwJustPlaceOnCart) && !tmp.HasKeyword(kwActorTypeCartFollower)
					(tmp as Actor).SetVehicle(obCart02)
				endif
				endif
			endif
		endif
		counter += 1
	endwhile
EndFunction

Function ExitPassenger(ObjectReference obCart,  ReferenceAlias[] rA)
	int counter = 0
	int iSize = rA.Length
	ReferenceAlias rTmp
	ObjectReference tmp

	While Counter < iSize
		rTmp = rA[counter]
		tmp = rTmp.GetReference()
		if tmp
			if tmp.GetBaseObject().GetType() == 43
				StopSway((tmp as Actor), counter)
				ExitCart((tmp as Actor), counter)
			endif
		endif
		Counter += 1
	endWhile
EndFunction

;================================
; END Marker Reference
;================================
ObjectReference Function FindEndMarkerRefFrom(ObjectReference StartMarker, keyword kw = None,  int max = 128)
	ObjectReference CurrentLink = StartMarker
	ObjectReference NewLink
	ObjectReference ENDMarker = NONE
	int counter = 0
 	while !ENDMarker && counter <= max
		NewLink = CurrentLink.GetLinkedRef(kw)
		if NewLink
			currentLink = NewLink
			if IsCarriageEndMarker(NewLink)
				ENDMarker = NewLink
			endif
			counter +=1
		Else
			ENDMarker = CurrentLink
		EndIf
	endWhile

	if counter > max
		return CurrentLink
	else
		return ENDMarker
	endif
endFunction

ObjectReference Function GenerateStaticCartAt(ObjectReference TerminalMarker, int CartType = 0)
	Return  TerminalMarker.PlaceAtMe(ListCarriageStatic.GetAt(CartType)) 
EndFunction

ObjectReference Function GenerateHorseMarkerAt(ObjectReference TerminalMarker)
	ObjectReference HorseMarker = NONE
	HorseMarker = TerminalMarker.PlaceAtMe(HorseEndMarker) 
	HorseMarker.MoveToNode(TerminalMarker, "HorsePosition")
	int counter = 0
	While !HorseMarker.Is3DLoaded() && Counter < 100
		Utility.wait(0.025)
		counter += 1
	endWhile	
	Return HorseMarker
EndFunction

Actor Function GenerateLivingHorseAt(ObjectReference HorseMarker, int HorseType = 0)
	if HorseMarker == None
		return NONE
	endif
	Actor NewHorse = NONE
	Outfit HorseSkin = ListHorseSkin.GetAt(HorseType) as Outfit
	NewHorse = HorseMarker.PlaceAtMe(HorseBase) as Actor
	NewHorse.SetOutfit(HorseSkin)
	int counter = 0
	While !NewHorse.Is3DLoaded() && Counter < 100
		Utility.wait(0.1)
		counter += 1
	endWhile
	if counter >= 100
		Debug.Notification("zxAC: Time out. Over 10 seconds to load Horse")
	endif
	NewHorse.SetVehicle(HorseMarker)
	Return NewHorse
EndFunction


Function ResetTokenP(ObjectReference o)
	int count = o.GetItemCount(TokenPassenger)
	if count > 0
		o.RemoveItem(TokenPassenger, count)
	endif
EndFunction

Function AddTokenP(ObjectReference o, int num)
	o.AddItem(TokenPassenger, num)
EndFunction

 


