Scriptname AR_QuestScript extends Quest  

Perk Property AO_AnimPerk Auto

Formlist property AO_FormList Auto
Formlist property AO_FormShrines Auto
Formlist property Interact_FirewoodMedium Auto
Formlist property Interact_FirewoodSmall Auto
Formlist property Interact_FirewoodLarge Auto
Formlist property Interact_FirewoodHuge Auto
Formlist property Interact_MeadKeg Auto
Formlist property AR_Interact_Dummys Auto
Formlist property Interact_LightedFire Auto
Formlist property Interact_AlreadyUsed Auto
Formlist property Interact_SupportedItems Auto
Formlist property Interact_Hay Auto
Formlist property Interact_FloorStuff Auto
Formlist property Interact_Bars Auto
Formlist property Interact_Chains Auto
Formlist property Interact_Levers Auto
Formlist property Interact_Buttons Auto
Formlist property Interact_Pillars Auto
Formlist property Interact_Puzzle Auto
Formlist property Interact_Claw Auto
Formlist property AR_Interact_PuzzleSM Auto
Formlist property AR_Interact_PuzzleLarge Auto
Formlist property AR_Interact_Barrels Auto
formlist property AR_Interact_MissiveBoard auto
formlist property AR_SmallDogs Auto
formlist property AR_Interact_CustomContainers Auto

idle property idlepickup_ground auto
idle property idledoglay auto
idle property dogbarktalk auto
idle property IdleBowHeadAtGrave_02 auto
idle property IdleBowHeadAtGrave_01 auto
idle property idlepointclose auto
idle property idlechildapologize auto
idle property idlegreybeardwordteach auto
idle property idlechildtaunt3 auto
idle property idlegreybeardmeditateexit auto
idle property idleSearchingChest auto
idle property pa_huga auto
Idle Property IdleStop_Loose Auto
Idle Property idlesearchbody Auto
Idle Property idleSearchingTable Auto
Idle Property idlewave Auto
Idle Property idlesalute Auto
Idle Property idletake Auto
Idle Property dogbarklaytalk Auto
idle property idlesnaptoattention auto
idle property IdleLockPick Auto
idle property idlewoodpickupenter Auto
idle property idlestudy auto
idle property IdleSearchChestExit auto
Potion Property AR_Energized Auto
Potion Property FoodMead Auto
Potion Property BYOHFoodMilk Auto

Spell Property AR_ReduceStressSpell Auto

Sound Property ITMGenericUp Auto
Sound Property AR_KissSoundMarker auto
sound property TRPPressurePlateMetalSD auto
sound property AR_Moo auto
Race property Horse Auto
MiscObject Property Firewood01 Auto
MiscObject property BYOHMaterialStraw Auto
static property MeadBarrel01 auto
race property racecow auto

GlobalVariable Property AR_SlowAlchemy Auto
GlobalVariable Property AR_SkyrimSouls Auto
GlobalVariable Property AR_ThirdPerson Auto
GlobalVariable Property AR_DogUp Auto
GlobalVariable Property CWPlayerAllegiance Auto
GlobalVariable Property AR_HugSpouse Auto
GlobalVariable Property AR_HugFollower Auto
GlobalVariable Property AR_deadfriends Auto
GlobalVariable Property AR_PickUpBooks Auto
GlobalVariable Property AR_PutOutFire Auto
GlobalVariable Property AR_Dummys Auto
GlobalVariable Property AR_NoFirstPerson Auto
GlobalVariable Property AR_DisplayMessages Auto
GlobalVariable Property AR_Firewood Auto
GlobalVariable Property AR_Kegs Auto
GlobalVariable Property AR_PickUpAngles Auto
GlobalVariable Property AR_SlowChest Auto
GlobalVariable Property AR_ReturnTo1st Auto
GlobalVariable Property AR_welltimed Auto
Actor Property PlayerRef Auto	

bool busy
bool busySpecial
bool returntofirstperson
form Knocking
form HB_TokenA
form HB_TokenB
form HB_TokenC
Bool bContainerOpen
bool bisDoingFavor
bool KnockKnock

; Integration Patch variables
Perk DA_DissectPerk
GlobalVariable VampireFeed
Faction DLC1ThrallFaction
Faction GatherWheatTempOwnerFaction
GlobalVariable Survival_ModeEnabled
GlobalVariable Survival_ShrineGoldOfferingAmount
FormList Survival_BlessingAltars
Message Survival_ShrineGoldOfferingMessage
Message Survival_ShrineNotEnoughGoldMessage
MiscObject Gold001
GlobalVariable PlayerFollowerMenu
Faction CurrentFollowerExtendedFaction
Perk AlchemyHarvester
Perk AlchemyHerbalist
Formlist SynergyAlchemyCritter
Formlist SynergyAlchemyNest
Formlist SynergyAlchemyFlora
Bool bJustKnock

import Debug
;import Quickloot 

Event Oninit()
	LootingMaint()
EndEvent

Event OnPlayerLoadGame()
    LootingMaint()
EndEvent

Function LootingMaint()
	RegisterForControl("Activate")
	PlayerREF = Game.getPlayer()
	PlayerREF.AddPerk(AO_AnimPerk)
	
	; Hunternborn and SimpleHunterborn integration
	HB_TokenA = None
	HB_TokenB = None
	HB_TokenC = None
	
	If Game.IsPluginInstalled("Hunterborn.esp")
		If !Game.IsPluginInstalled("SimpleHunterborn.esp") 
			HB_TokenA = Game.GetFormFromFile(0x0501b483, "Hunterborn.esp") as MiscObject
			HB_TokenB = Game.GetFormFromFile(0x0500fb59, "Hunterborn.esp") as MiscObject
			HB_TokenC = Game.GetFormFromFile(0x05027763, "Hunterborn.esp") as MiscObject
		EndIf
	EndIf
	
	; The Dark Arts prompt
	If Game.IsPluginInstalled("The Dark Arts.esp")
		DA_DissectPerk = Game.GetFormFromFile(0x002902F, "The Dark Arts.esp") as Perk
	Else
		DA_DissectPerk = None
	EndIf
	
	; Better Vampires Prompt
	If Game.IsPluginInstalled("Better Vampires.esp")
		VampireFeed = Game.GetFormFromFile(0x0049459, "Better Vampires.esp") as GlobalVariable
		DLC1ThrallFaction = Game.GetFormFromFile(0x00162F7, "Dawnguard.esm") as Faction
	Else
		VampireFeed = None
		DLC1ThrallFaction = None
	EndIf
	
	; Survival Mode shrines prompt
	If Game.IsPluginInstalled("ccQDRSSE001-SurvivalMode.esl")
		Survival_ModeEnabled = Game.GetFormFromFile(0x0000826, "ccQDRSSE001-SurvivalMode.esl") as GlobalVariable
		Survival_ShrineGoldOfferingAmount = Game.GetFormFromFile(0x0000827, "ccQDRSSE001-SurvivalMode.esl") as GlobalVariable
		Survival_ShrineGoldOfferingMessage = Game.GetFormFromFile(0x00008BE, "ccQDRSSE001-SurvivalMode.esl") as Message
		Survival_ShrineNotEnoughGoldMessage = Game.GetFormFromFile(0x00008B9, "ccQDRSSE001-SurvivalMode.esl") as Message
		Survival_BlessingAltars = Game.GetFormFromFile(0x0000884, "ccQDRSSE001-SurvivalMode.esl") as FormList
		Gold001 = Game.GetForm(0x00000F) as MiscObject
	Else
		Survival_ModeEnabled = None
		Survival_ShrineGoldOfferingAmount = None
		Survival_ShrineGoldOfferingMessage = None
		Survival_ShrineNotEnoughGoldMessage = None
		Survival_BlessingAltars = None
	EndIf
	
	; Jobs Favor Overhaul
	If Game.IsPluginInstalled("Favor Jobs Overhaul.esp")
		GatherWheatTempOwnerFaction = Game.GetFormFromFile(0xD76, "Favor Jobs Overhaul.esp") as Faction
	Else
		GatherWheatTempOwnerFaction = None
	EndIf
	
	; Extensible Follower Framework
	If Game.IsPluginInstalled("EFFCore.esm")
		CurrentFollowerExtendedFaction = Game.GetFormFromFile(0xF05, "EFFCore.esm") as Faction
		PlayerFollowerMenu = Game.GetFormFromFile(0xF09, "EFFCore.esm") as GlobalVariable
	Else
		CurrentFollowerExtendedFaction = None
		PlayerFollowerMenu = None
	EndIf
	
	; Synergy
	If Game.IsPluginInstalled("Synergy.esp")
		AlchemyHarvester = Game.GetForm(0x00C07CB) as Perk
		AlchemyHerbalist = Game.GetForm(0x00C07CA) as Perk
		SynergyAlchemyCritter = Game.GetFormFromFile(0x38B03C, "Synergy.esp") as FormList
		SynergyAlchemyNest = Game.GetFormFromFile(0x45AA24, "Synergy.esp") as FormList
		SynergyAlchemyFlora = Game.GetFormFromFile(0x45AA23, "Synergy.esp") as FormList
	Else
		AlchemyHarvester = None
		AlchemyHerbalist = None
		SynergyAlchemyCritter = None
		SynergyAlchemyNest = None
		SynergyAlchemyFlora = None
	EndIf
	
	; Just Knock - Reversed.esp
	If Game.IsPluginInstalled("Just Knock - Reversed.esp")
		bJustKnock = True
	Else
		bJustKnock = False
	EndIf
EndFunction

Function ftake(Actor akActor, ObjectReference akTargetRef)
	;/ This doesn't do anything
	If akTargetRef.GetActorOwner() == !None && akTargetRef.GetActorOwner() == !PlayerRef || akTargetRef.GetParentCell().GetActorOwner() == !None && akTargetRef.GetParentCell().GetActorOwner() == !PlayerRef

	EndIf /;
	
	If busy == False 
		If bisDoingFavor == False
			busy = true
			bool notfirst =  !Game.GetCameraState() == 0 
			bool angles = AR_PickUpAngles.GetValue() == 1
			bool welltimed = AR_WellTimed.GetValue() == 1
			If angles == True && notfirst == True
				float playerobjectposition = (akTargetRef.GetPositionZ() -  playerRef.GetPositionZ()) / 100						
				If PlayerRef.IsSneaking() == False && playerobjectposition < 0.35
					AR_DogUp.SetValue(6)	
					PlayerREF.PlayIdle(idlepickup_ground)
					utility.wait(0.1)
					AR_DogUp.SetValue(0)	
					busy = False
					If welltimed == 1
						utility.wait(0.4)
						Book maybebook 
						maybebook = akTargetRef.GetBaseObject() as Book
						
						If Game.GetFormFromFile(0x0080C, "AlwaysPickUpBooks.esp") && maybebook as Book
						Else
							FJOActivate(akTargetRef, akActor)
							utility.wait(0.7)
						EndIf
					EndIf
				ElseIf playerobjectposition  > 1.2 
					AR_DogUp.SetValue(6)	
					Debug.SendanimationEvent(akActor, "AO_IdleTake")
					utility.wait(0.1)
					AR_DogUp.SetValue(0)	
					busy = False
					If welltimed == 1
						utility.wait(0.7)
						Book maybebook 
						maybebook = akTargetRef.GetBaseObject() as Book
						
						If Game.GetFormFromFile(0x0080C, "AlwaysPickUpBooks.esp") && maybebook as Book
						Else
							FJOActivate(akTargetRef, akActor)
							utility.wait(0.7)
						EndIf
					Else
						utility.wait(1.5)
					EndIf
					Debug.SendAnimationEvent(akActor, "OffsetStop")
				Else
					Debug.SendanimationEvent(akActor, "AO_IdleTake")
					If welltimed == 1
						utility.wait(0.6)
						Book maybebook 
						maybebook = akTargetRef.GetBaseObject() as Book
						
						If Game.GetFormFromFile(0x0080C, "AlwaysPickUpBooks.esp") && maybebook as Book
						Else
							FJOActivate(akTargetRef, akActor)
							utility.wait(0.5)
						EndIf
					Else
						utility.wait(0.8)
					EndIf
					Debug.SendAnimationEvent(akActor, "OffsetStop")
					busy = False
				EndIf
			Else
				Debug.SendanimationEvent(akActor, "AO_IdleTake")
				If welltimed == 1
					utility.wait(0.6)
					Book maybebook 
					maybebook = akTargetRef.GetBaseObject() as Book
					
					If Game.GetFormFromFile(0x0080C, "AlwaysPickUpBooks.esp") && maybebook as Book
					Else
						FJOActivate(akTargetRef, akActor)
					EndIf
					
					utility.wait(0.8)
				EndIf
				utility.wait(0.8)
				Debug.SendAnimationEvent(akActor, "OffsetStop")
				busy = False
			EndIf
		EndIf
	EndIf
EndFunction

Function fOpen(Actor akActor, ObjectReference akTargetRef)
	If bJustKnock && akTargetRef.GetBaseObject().GetType() == 29 && !PlayerRef.IsSneaking()
		If (Quest.GetQuest("_SimplyKnockMainQuest") as SimplyKnockConditions).IsKnockableDoor && akTargetRef.IsLocked()
			Return
		EndIf
	EndIf
	
	If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
		;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
		If Utility.IsInMenuMode() == False
			akTargetRef.Activate(akActor)
		EndIf
	ElseIf busy == False && bisDoingFavor == False
		busy = true
		If akTargetRef.IsLocked() 
			If Utility.IsInMenuMode() == True
				;nothing, player has encountered a menu from another mod.
				Utility.wait(3)
				busy = False
			Else
				IsPlayerIn3rd()
				If akActor.GetItemCount(akTargetRef.GetKey())
					AR_DogUp.SetValue(1)
					PlayerRef.PlayIdle(IdleLockPick)
					Utility.wait(1.5)
				ElseIf playerRef.IsSneaking()	
					Debug.SendanimationEvent(akActor, "AO_IdleLockPick")
					Utility.wait(2.2)
				Else
					PlayerRef.PlayIdle(IdleLockPick)
					Utility.wait(2.2)
				EndIf	

				akTargetRef.Activate(akActor)

				If AR_SkyrimSouls.GetValue() == 1 && akActor.GetItemCount(akTargetRef.GetKey()) == false
					AR_DogUp.SetValue(6)
					Utility.Wait(0.1)

					If playerRef.IsSneaking()					
						Debug.SendAnimationEvent(akActor, "idlesilentbow")
					Else
						Debug.SendAnimationEvent(akActor, "idlesearchchestenter")
					EndIf

					While Utility.IsInMenuMode() == True
					EndWhile

					If playerRef.IsSneaking()					
						PlayerRef.PlayIdle(idlestop_loose)
					Else
						PlayerRef.PlayIdle(IdleSearchChestExit) 
						Utility.Wait(0.5)
						Debug.SendanimationEvent(PlayerRef, "IdleForceDefaultState")
					EndIf
				Else
					utility.wait(1.6)
					If playerRef.IsSneaking()					
						Debug.SendAnimationEvent(akActor, "OffsetStop")
					Else
						Debug.SendanimationEvent(PlayerRef, "IdleForceDefaultState")
					EndIf
				EndIf

				AR_DogUp.SetValue(0)
				utility.wait(0.5)
				Returnto1st()
				busy = False
			EndIf
		ElseIf akTargetRef.GetBaseObject() as Container	&& AR_SlowChest.GetValue() == 1 || AR_Interact_CustomContainers.HasForm(akTargetRef.GetBaseObject())
			IsPlayerIn3rd()
			Utility.Wait(0.1)
			float playerobjectposition = (akTargetRef.GetPositionZ() -  playerRef.GetPositionZ()) / 100

			If playerref.issneaking()
				If playerobjectposition > 0.45 || AR_Interact_Barrels.HasForm(akTargetRef.GetBaseObject())
					AR_DogUp.SetValue(4)
				ElseIf playerobjectposition < 0.25
					AR_DogUp.SetValue(3)
				EndIf
				Utility.Wait(0.1)
				Playerref.PlayIdle(idleSearchingChest)

			ElseIf playerobjectposition > 0.40 || AR_Interact_Barrels.HasForm(akTargetRef.GetBaseObject())
				AR_DogUp.SetValue(3)
				Playerref.PlayIdle(idleSearchingTable)
			Else
				AR_DogUp.SetValue(3)
				PlayerRef.PlayIdle(idleSearchBody)
			EndIf
			utility.wait(0.5)
			akTargetRef.Activate(akActor)
			utility.wait(0.8)
			If AR_SkyrimSouls.GetValue() == 1
				utility.wait(0.5)
				If Utility.IsInMenuMode() == True
				;		Is the player still in the menu?
				EndIf
				While Utility.IsInMenuMode() == True
				;inmenu
				EndWhile
			Else
				utility.wait(0.7)
			EndIf
			AR_DogUp.SetValue(0)
			PlayerRef.PlayIdle(IdleStop_Loose)
			busy = False
			Returnto1st()
		Else
			Debug.SendanimationEvent(akActor, "AO_OpenDoor") 
			utility.wait(0.4)
			akTargetRef.Activate(akActor)
			Debug.SendAnimationEvent(akActor, "OffsetStop")
			utility.wait(0.2)
			busy = False
		EndIf	
	Else
		akTargetRef.Activate(akActor)
	EndIf	
EndFunction

Function fpuzzle(Actor akActor, ObjectReference akTargetRef)
	ObjectReference TempRef = akTargetRef

	If SynergyAlchemyCritter
		If !SynergyActivate(akTargetRef)
			Return
		EndIf
	EndIf
	
	If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
		;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
		FJOActivate(akTargetRef, akActor)
	ElseIf busy == False && bisDoingFavor == False
		busy = true
		If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0
			FJOActivate(akTargetRef, akActor)
		Else
			If Interact_FloorStuff.HasForm(akTargetRef.GetBaseObject())
				IsPlayerIn3rd()
				PlayerREF.PlayIdle(idlepickup_ground)
				Utility.Wait(0.8)
				FJOActivate(akTargetRef, akActor)
				Utility.Wait(1.5)
				Returnto1st()
				busy = False

			ElseIf Interact_Bars.HasForm(akTargetRef.GetBaseObject())

				If Interact_AlreadyUsed.HasForm(akTargetRef)
					akTargetRef.Activate(akActor)
					busy = False
					Interact_AlreadyUsed.RemoveAddedForm(akTargetRef)
				Else

					IsPlayerIn3rd()
					AR_DogUp.SetValue(6)
					Utility.Wait(0.1)
					PlayerREF.PlayIdle(idlegreybeardwordteach)
					Utility.Wait(0.95)
					akTargetRef.Activate(akActor)
					Interact_AlreadyUsed.AddForm(akTargetRef)
					Utility.Wait(1.5)
					Returnto1st()
					AR_DogUp.SetValue(0)
					busy = False
				EndIf

			ElseIf Interact_Chains.HasForm(akTargetRef.GetBaseObject())

				IsPlayerIn3rd()
				AR_DogUp.SetValue(6)
				Utility.Wait(0.1)
				
				PlayerRef.PlayIdle(IdleLockPick)
				Utility.Wait(0.6)
				akTargetRef.Activate(akActor)
				Utility.Wait(1)
				AR_DogUp.SetValue(0)
				Returnto1st()
				busy = False

			ElseIf Interact_Levers.HasForm(akTargetRef.GetBaseObject())

				IsPlayerIn3rd()
				akTargetRef.Activate(akActor, true)
				Utility.Wait(2.0)
				akTargetRef.Activate(akActor)
				busy = False
				Utility.Wait(2)
				Returnto1st()

			ElseIf Interact_Buttons.HasForm(akTargetRef.GetBaseObject())

				IsPlayerIn3rd()
				AR_DogUp.SetValue(4)
				Utility.Wait(0.1)
				PlayerREF.PlayIdle(idlewave)
				Utility.Wait(1.1)
				akTargetRef.Activate(akActor)
				int instanceID = TRPPressurePlateMetalSD.play(PlayerRef)     
				Sound.SetInstanceVolume(instanceID, 0.9)
				Utility.Wait(1)
				AR_DogUp.SetValue(0)
				Returnto1st()
				busy = False

			ElseIf Interact_Pillars.HasForm(akTargetRef.GetBaseObject())

				IsPlayerIn3rd()
				AR_DogUp.SetValue(5)
				Utility.Wait(0.1)
				PlayerREF.PlayIdle(idlewave)
				Utility.Wait(1)
				akTargetRef.Activate(akActor)
				Utility.Wait(1.5)
				Returnto1st()
				AR_DogUp.SetValue(0)
				busy = False

			ElseIf Interact_Puzzle.HasForm(akTargetRef.GetBaseObject())

				IsPlayerIn3rd()
				AR_DogUp.SetValue(4)
				Utility.Wait(0.1)
				PlayerREF.PlayIdle(idlegreybeardwordteach)
				Utility.Wait(0.35)
				akTargetRef.Activate(akActor)
				Utility.Wait(2.2)
				Returnto1st()
				AR_DogUp.SetValue(0)
				busy = False

			ElseIf AR_Interact_PuzzleSM.HasForm(akTargetRef.GetBaseObject())

				IsPlayerIn3rd()
				AR_DogUp.SetValue(4)
				Utility.Wait(0.1)
				PlayerREF.PlayIdle(idlepickup_ground)
				Utility.Wait(0.35)
				akTargetRef.Activate(akActor)
				Utility.Wait(2.2)
				Returnto1st()
				AR_DogUp.SetValue(0)
				busy = False

			ElseIf AR_Interact_PuzzleLarge.HasForm(akTargetRef.GetBaseObject())
				IsPlayerIn3rd()
				AR_DogUp.SetValue(5)
				Utility.Wait(0.1)
				PlayerREF.PlayIdle(idlegreybeardwordteach)
				Utility.Wait(0.35)
				akTargetRef.Activate(akActor)
				Utility.Wait(2.2)
				Returnto1st()
				AR_DogUp.SetValue(0)
				busy = False

			ElseIf Interact_Claw.HasForm(akTargetRef.GetBaseObject())

				IsPlayerIn3rd()

				If Game.GetFormFromFile(0x00000805, "Dragon Claws Auto-Unlock.esp") && (Game.GetFormFromFile(0x00000806, "Dragon Claws Auto-Unlock.esp") as GlobalVariable).GetValue() != 3
					AR_DogUp.SetValue(5)
					PlayerREF.PlayIdle(idletake)
					Utility.Wait(1.3)
					akTargetRef.Activate(akActor)
				Else
					PlayerREF.PlayIdle(idlegreybeardwordteach)
					Utility.Wait(0.4)
					akTargetRef.Activate(akActor)
				EndIf
				Utility.Wait(2.2)
				AR_DogUp.SetValue(0)
				busy = False
				Returnto1st()
			Else
				akTargetRef.Activate(akActor)
			EndIf
		EndIf
	EndIf
endfunction

Function fHarvest(Actor akActor, ObjectReference akTargetRef)
	ObjectReference TempRef = akTargetRef
	
	If SynergyAlchemyCritter
		If !SynergyActivate(akTargetRef)
			Return
		EndIf
	EndIf
	
	If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
		;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
		FJOActivate(akTargetRef, akActor)
	ElseIf busy == False && bisDoingFavor == False
		busy = true
		If TempRef.HasKeywordString("AR_WoodPile")
			Game.DisablePlayerControls(false, false, true, false, false, false, false)	
			Debug.SendanimationEvent(PlayerRef, "idlewoodpickupenter")						
			utility.wait(6)
			TempRef.Activate(akActor)
			utility.wait(0.5)
			Debug.SendanimationEvent(PlayerRef, "offsetstop")
			Game.EnablePlayerControls()
			busy = False
			Return
		ElseIf TempRef.HasKeywordString("AR_MeadBarrel")
			Game.DisablePlayerControls(false, false, true, false, false, false, false)	
			Debug.SendanimationEvent(PlayerRef, "idleTG03UseMeadBarrel")						
			Utility.Wait(2.8)
			TempRef.Activate(akActor)
			Utility.Wait(0.5)
			Debug.SendanimationEvent(PlayerRef, "IdleForceDefaultState")	
			Game.EnablePlayerControls()
			busy = False
			Return
		ElseIf TempRef.HasKeywordString("AR_HayBale")
			Game.DisablePlayerControls(false, false, true, false, false, false, false)	
			Debug.SendanimationEvent(PlayerRef, "idlepickup_ground")						
			Utility.Wait(1.5)
			TempRef.Activate(akActor)
			Utility.Wait(1.8)
			Debug.SendanimationEvent(PlayerRef, "IdleForceDefaultState")	
			Game.EnablePlayerControls()
			busy = False
			Return		
		EndIf
		If AO_FormList.HasForm(akTargetRef.GetBaseObject())
			Debug.SendanimationEvent(akActor, "AO_IdleTake")
			utility.wait(0.7)
			FJOActivate(akTargetRef, akActor)
			Debug.SendAnimationEvent(akActor, "OffsetStop")
			busy = False
		Else
			If AR_SlowAlchemy.GetValue() == 2
				Debug.SendanimationEvent(akActor, "AO_IdleTake")
				utility.wait(0.7)
				Debug.SendAnimationEvent(akActor, "OffsetStop")
			Else
				Float CurrentAlch = PlayerRef.GetActorValue("Alchemy")
				Float AlchSpeed
				If CurrentAlch < 15
					AlchSpeed = 3.0
				ElseIf CurrentAlch > 14 && CurrentAlch < 35
					AlchSpeed = 2.5
				ElseIf CurrentAlch > 34 && CurrentAlch < 50
					AlchSpeed = 2.0
				ElseIf CurrentAlch >49 && CurrentAlch < 65
					AlchSpeed = 1.6
				ElseIf CurrentAlch > 65 && CurrentAlch < 85
					AlchSpeed = 1.3
				ElseIf CurrentAlch > 84
					AlchSpeed = 1.0
				EndIf
				IsPlayerIn3rd()
				PlayerRef.PlayIdle(idleSearchBody)
				utility.wait(AlchSpeed)
			EndIf
				akActor.AddItem(TempRef, 1, True)
				FJOActivate(akTargetRef, akActor)

				If akActor.GetItemCount(TempRef.GetBaseObject()) !=1
					akActor.RemoveItem(TempRef, 1, True)
				EndIf
				
				PlayerRef.PlayIdle(IdleStop_Loose)
				Returnto1st()
				utility.wait(0.2)
				busy = False
		EndIf
	Else
		FJOActivate(akTargetRef, akActor)
	EndIf
EndFunction

Function fSearch(Actor akActor, ObjectReference akTargetRef)
	If HB_TokenA
		Utility.wait(0.1)
		If akTargetRef.GetItemCount(HB_TokenA) >=1 || akTargetRef.GetItemCount(HB_TokenB) >=1 || akTargetRef.GetItemCount(HB_TokenC) >=1 
			Return
		EndIf
	EndIf
	; Checks If The Dark Arts is installed and uses the same conditions as the Dissect perk to determine If the animation from II-AA should be played or not
	If DA_DissectPerk
		If PlayerRef.HasPerk(DA_DissectPerk) && PlayerRef.IsSneaking() && !akTargetRef.HasKeywordString("ActorTypeDragon") && !akTargetRef.HasKeywordString("ActorTypeDwarven")
			Return
		EndIf
	EndIf
	Actor  Body = akTargetRef as Actor
	If Body.IsDead() == True
		If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
		;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
		akTargetRef.Activate(akActor)
		ElseIf busy == False
			If bisDoingFavor == False 
				busy = true
				IsPlayerIn3rd()
				AR_DogUp.SetValue(7)
				utility.wait(0.1)
				Debug.SendanimationEvent(akActor, "AO_Tan") ; AO_CannibalC
				utility.wait(1.5)
				akTargetRef.Activate(akActor)
				While Utility.IsInMenuMode() == True
					;Debug.notIfication("InMenuMode")
				EndWhile
				utility.wait(0.7)
				;Debug.notIfication("Playing exit animation")
				Debug.SendAnimationEvent(akActor, "idlesilentbow")
				Utility.Wait(0.6)
				AR_DogUp.SetValue(0)
				;Debug.notIfication("forcing exit")
				Debug.SendanimationEvent(PlayerRef, "IdleForceDefaultState")
				Returnto1st()
				busy = False
			Else
				akTargetRef.Activate(akActor)
			EndIf	
		EndIf
	Else
		akTargetRef.Activate(akActor)
	EndIf
EndFunction

Function fSearchNPC(Actor akActor, ObjectReference akTargetRef)
	If HB_TokenA
		Utility.wait(0.1)
		If akTargetRef.GetItemCount(HB_TokenA) >=1 || akTargetRef.GetItemCount(HB_TokenB) >=1 || akTargetRef.GetItemCount(HB_TokenC) >=1 
			Return
		EndIf
	EndIf
	; Checks If The Dark Arts is installed and uses the same conditions as the Dissect perk to determine If the animation from II-AA should be played or not
	If DA_DissectPerk
		If PlayerRef.HasPerk(DA_DissectPerk) && PlayerRef.IsSneaking() && !akTargetRef.HasKeywordString("ActorTypeDragon") && !akTargetRef.HasKeywordString("ActorTypeDwarven")
			Return
		EndIf
	EndIf
	; Checks If Better Vampires is installed and uses the same(almost) conditions as the VampireFeed perk to determine If the animation from II-AA should be played or not
	If VampireFeed
		If VampireFeed.GetValue() < 20000 && PlayerRef.IsSneaking() && PlayerRef.HasKeywordString("Vampire") && !akTargetRef.HasKeywordString("ActorTypeGhost") && !akTargetRef.HasKeywordString("ActorTypeUndead") && !akTargetRef.HasKeywordString("ActorTypeDaedra") && (akTargetRef as Actor).GetActorValue("Variable08") != 9	
			Return
		EndIf
	EndIf
	
	Actor deadfriend = akTargetRef as Actor
	If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
		;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
		akTargetRef.Activate(akActor)
	ElseIf deadfriend.GetRelationshipRank(PlayerRef) > 1 && !Interact_AlreadyUsed.Hasform(deadfriend) && AR_deadfriends.GetValue() == 1
		IsPlayerIn3rd()
		PlayerRef.PlayIdle(IdleBowHeadAtGrave_01)
		Utility.Wait(3)
		PlayerRef.PlayIdle(IdleStop_Loose)
		Interact_AlreadyUsed.AddForm(deadfriend)
		Returnto1st()
	ElseIf busy == False && bisDoingFavor == False
		busy = true
		IsPlayerIn3rd()
		If PlayerRef.IsSneaking()
			AR_DogUp.SetValue(3)
			Utility.Wait(0.1)
			Playerref.PlayIdle(idleSearchingChest)
			Utility.Wait(0.1)
			AR_DogUp.SetValue(0)
		Else
			PlayerRef.PlayIdle(idleSearchBody)
		EndIf
		utility.wait(0.8)
		akTargetRef.Activate(akActor)
		If AR_SkyrimSouls.GetValue() == 1
			While Utility.IsInMenuMode() == True
			EndWhile
		Else
			utility.wait(0.4)
		EndIf
		PlayerRef.PlayIdle(IdleStop_Loose)
		Returnto1st()
		busy = False
	Else
		akTargetRef.Activate(akActor)
	EndIf
EndFunction

Function fPray(Actor akActor, ObjectReference akTargetRef)
	; ---- Survival mode implementation here
	If Survival_ModeEnabled
		If !akActor.GetCurrentLocation().HasKeywordString("Survival_LocTypeFreeShrineUse") && Survival_ModeEnabled.GetValue() == 1 ; Won't ask for money in specIfic places like player homes and If Survival mode is not enabled
			If Survival_BlessingAltars.HasForm(akTargetRef.GetBaseObject()) ; Only ask for money in specIfic shrines in the survival mode formlist
				Int offeringAmount = Survival_ShrineGoldOfferingAmount.GetValueInt()
				Int choice = Survival_ShrineGoldOfferingMessage.Show(offeringAmount as Float, 0.000000, 0.000000, 0.000000, 0.000000, 0.000000, 0.000000, 0.000000, 0.000000)
				If choice == 0
					If akActor.GetItemCount(Gold001) < offeringAmount
						Survival_ShrineNotEnoughGoldMessage.Show(0.000000, 0.000000, 0.000000, 0.000000, 0.000000, 0.000000, 0.000000, 0.000000, 0.000000)
						Return 
					EndIf
					akActor.RemoveItem(Gold001, offeringAmount, False, None)
				Else
					Return
				EndIf
			EndIf
		EndIf
	EndIf
	; -----
	If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
		;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
		akTargetRef.Activate(akActor)
	ElseIf busy == False && bisDoingFavor == False
		busy = true
		ObjectReference TempRef = akTargetRef
		IsPlayerIn3rd()
		Debug.SendAnimationEvent(akActor, "IdleGreybeardMeditateEnter")
		utility.wait(5.0)
		TempRef.Activate(akActor)
		utility.wait(0.4)
		playerref.playidle(idlegreybeardmeditateexit)
		busy = False
		utility.wait(2)
		Returnto1st()
	Else
		akTargetRef.Activate(akActor)
	EndIf
EndFunction

Function fwavehorse(Actor akActor, ObjectReference akTargetRef)

	If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
		;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
		akTargetRef.Activate(akActor)
	ElseIf busy == False && bisDoingFavor == False
		Actor horsey = akTargetRef as Actor
		Float horseyDistance
		busy = true
		horseyDistance = horsey.GetDistance(PlayerRef)
		
		IsPlayerIn3rd()
																													
		If Interact_AlreadyUsed.HasForm(horsey)
			Debug.NotIfication("This cow is out of milk!")
		ElseIf horsey.getrace() == RaceCow
			If GatherWheatTempOwnerFaction
				Return
			EndIf
			Playerref.PlayIdle(idleSearchingChest)
			horsey.SetDontMove()
			Utility.Wait(0.4)
			int instanceID = AR_Moo.play(PlayerRef)     
			Sound.SetInstanceVolume(instanceID, 0.8)
			Interact_AlreadyUsed.AddForm(horsey)
			Utility.Wait(2.2)
			playerref.AddItem(BYOHFoodMilk, 2)
			Utility.Wait(0.2)
			PlayerRef.PlayIdle(IdleStop_Loose)
			horsey.SetDontMove(false)

		Else
			; Dynamic Horse Petting Animations
			if (horseyDistance < 80 as Float)
				PlayerRef.ClearLookAt()
				PlayerRef.SetLookAt(Horsey)
				horsey.SetHeadTracking(false)
				horsey.SetDontMove()
				AR_DogUp.SetValue(10)
			elseif (80 < horseyDistance as Float && horseyDistance < 160 as Float)
				PlayerRef.ClearLookAt()
				PlayerRef.SetLookAt(Horsey)
				horsey.SetHeadTracking(false)
				horsey.SetDontMove()		
				AR_DogUp.SetValue(11)
			else
				AR_DogUp.SetValue(2)
			endif
			; ------
			
			PlayerRef.PlayIdle(idlewave)
			utility.wait(2)
			horsey.SetDontMove(false)
			PlayerRef.ClearLookAt()
			horsey.ClearLookAt()
		EndIf
		
		Returnto1st()
		utility.wait(3)
		busy = False
		AR_DogUp.SetValue(0)
	Else
		akTargetRef.Activate(akActor)
	EndIf
EndFunction

Function fwavestone(Actor akActor, ObjectReference akTargetRef)

If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
If akTargetRef.IsActivationBlocked() && AR_Interact_MissiveBoard.HasForm(akTargetRef.GetBaseObject()) ; Authoria 2026-11-30
Debug.Notification("The board is being updated. Try again in a moment.")
EndIf
akTargetRef.Activate(akActor)

ElseIf busy == False && bisDoingFavor == False

				If AR_Interact_MissiveBoard.HasForm(akTargetRef.GetBaseObject())
			IsPlayerIn3rd()
			busy = true
			PlayerRef.Playidle(idlestudy)
			utility.wait(0.5)
			If akTargetRef.IsActivationBlocked() ; Authoria 2026-11-30: Missives locks the board while it fills
			Debug.Notification("The board is being updated. Try again in a moment.")
			EndIf
			akTargetRef.Activate(akActor)

		If AR_SkyrimSouls.GetValue() == 1
utility.wait(0.5)
			If Utility.IsInMenuMode() == True
;Is the player still in the menu?
			EndIf
			While Utility.IsInMenuMode() == True
;inmenu
				EndWhile
			Else
		utility.wait(1)
		EndIf
			PlayerRef.PlayIdle(IdleStop_Loose)
			Returnto1st()
			busy = false

				Else
			IsPlayerIn3rd()
			busy = true
			AR_DogUp.SetValue(2)
			;Debug.SendanimationEvent(akActor, "idlewave")
			PlayerRef.PlayIdle(idlewave)
			utility.wait(2.5)
			akTargetRef.Activate(akActor)

			Returnto1st()
			utility.wait(5)
			busy = False
			AR_DogUp.SetValue(0)
				EndIf
		Else
			akTargetRef.Activate(akActor)
	EndIf
EndFunction


Function fpetdog(Actor akActor, ObjectReference akTargetRef)

If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
akTargetRef.Activate(akActor)

ElseIf busy == False && bisDoingFavor == False
			busy = true

	Actor Dog = akTargetRef as Actor

IsPlayerIn3rd()

	int UporDown = Utility.RandomInt(1,3)
	Dog.SetDontMove()	
	AR_ReduceStressSpell.Cast(PlayerRef, PlayerRef)

If AR_SmallDogs.HasForm(Dog.GetBaseObject())
UporDown = 2
EndIf

	If UporDown == 1 ;DOG UP!!
	AR_DogUp.SetValue(1)
	Dog.PlayIdle(dogbarktalk)
	utility.wait(0.3)
	PlayerRef.PlayIdle(idleSearchBody)
	utility.wait(2.5)
	PlayerRef.PlayIdle(IdleStop_Loose)

	ElseIf UporDown == 2 
	AR_DogUp.SetValue(2)
	Dog.PlayIdle(idledoglay)
	utility.wait(0.3)
	Dog.PlayIdle(dogbarklaytalk)
	PlayerRef.PlayIdle(idleSearchBody)
	utility.wait(2.5)
	PlayerRef.PlayIdle(IdleStop_Loose)
	
	ElseIf UporDown == 3
	AR_DogUp.SetValue(1)
	Dog.PlayIdle(dogbarktalk)
	utility.wait(0.3)
	PlayerRef.PlayIdle(idlegreybeardwordteach)
	utility.wait(2.5)
	EndIf
	Dog.SetDontMove(false)	
			utility.wait(2)

Returnto1st()
			busy = False
		Else
			akTargetRef.Activate(akActor)
	EndIf
	AR_DogUp.SetValue(0)

EndFunction




Function fsaluteguard(Actor akActor, ObjectReference akTargetRef)

If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
akTargetRef.Activate(akActor)

ElseIf busy == False && bisDoingFavor == False && PlayerRef.IsSneaking() == False
			busy = true
			Actor Guard = akTargetRef as Actor
			Guard.SetLookAt(PlayerRef, true)
If !Game.GetCameraState() == 0 
			Game.DisablePlayerControls(false, false, true, false, false, false, false)
			Debug.SendanimationEvent(akActor, "idlesalute")
EndIf
			akTargetRef.Activate(akActor)
			utility.wait(0.5)
			Guard.PlayIdle(idlesnaptoattention)
			utility.wait(3)
			Guard.ClearLookAt()
			Game.EnablePlayerControls()
			utility.wait(5)
			busy = False
		Else
			akTargetRef.Activate(akActor)
	EndIf
EndFunction



Function fsalutechild(Actor akActor, ObjectReference akTargetRef)

If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
akTargetRef.Activate(akActor)

ElseIf busy == False && bisDoingFavor == False
			busy = true

			Actor Child = akTargetRef as Actor
			Child.SetLookAt(PlayerRef, true)
			AR_DogUp.SetValue(1)
			Utility.wait(0.1)
If !Game.GetCameraState() == 0 
			;Debug.SendanimationEvent(akActor, "idlewave")
			Game.DisablePlayerControls(false, false, true, false, false, false, false)
			PlayerRef.PlayIdle(idlewave)
EndIf
					Utility.wait(0.4)
				AR_DogUp.SetValue(0)
				akTargetRef.Activate(akActor)
int chance = Utility.RandomInt(1,5)
				If chance == 1
				Child.PlayIdle(idlewave)
				ElseIf chance == 2
				Child.PlayIdle(idlepointclose)
				ElseIf chance == 3
			Child.PlayIdle(idlechildapologize)
				ElseIf chance == 4
			Child.PlayIdle(idlechildtaunt3)
				ElseIf chance == 5
			Child.PlayIdle(IdleBowHeadAtGrave_02)
			Utility.Wait(2)
			Child.PlayIdle(IdleStop_Loose)
				EndIf


			Child.ClearLookAt()			
			utility.wait(1)
			Game.EnablePlayerControls()
			busy = False
		Else
			akTargetRef.Activate(akActor)
	EndIf
EndFunction



Function fsalutecommander(Actor akActor, ObjectReference akTargetRef)

If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
akTargetRef.Activate(akActor)

ElseIf busy == False && bisDoingFavor == False

IsPlayerIn3rd()

			busy = true
	If CWPlayerAllegiance.GetValue() == 2
			Debug.SendanimationEvent(akActor, "idlesalute")
	Else
			PlayerRef.PlayIdle(idlesnaptoattention)
	EndIf
			Actor Guard = akTargetRef as Actor
			utility.wait(0.4)
			Debug.SendanimationEvent(Guard, "idlesalute")
			akTargetRef.Activate(akActor)
			utility.wait(3)

Returnto1st()
			busy = False
		Else
			akTargetRef.Activate(akActor)
	EndIf
EndFunction




Function fsalutejarl(Actor akActor, ObjectReference akTargetRef)

If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
akTargetRef.Activate(akActor)

ElseIf busy == False && bisDoingFavor == False

IsPlayerIn3rd()

		busy = true
			Debug.SendanimationEvent(akActor, "idlesalute")
			utility.wait(0.5)
			akTargetRef.Activate(akActor)
			utility.wait(3)

Returnto1st()
			busy = False
		Else
			akTargetRef.Activate(akActor)
	EndIf
EndFunction




Function fapplaud(Actor akActor, ObjectReference akTargetRef)


If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
akTargetRef.Activate(akActor)

ElseIf busy == False && bisDoingFavor == False

IsPlayerIn3rd()

			busy = true
			Debug.SendanimationEvent(akActor, "idleapplaud2")
			AR_ReduceStressSpell.Cast(PlayerRef, PlayerRef)
			utility.wait(2)
			busy = False

Returnto1st()

		Else
			akTargetRef.Activate(akActor)
	EndIf
EndFunction




Function ffollower(Actor akActor, ObjectReference akTargetRef)
	;This is currently used for pickpocketing, despite the name

If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
akTargetRef.Activate(akActor)


ElseIf busy == False && bisDoingFavor == False && PlayerRef.IsSneaking() == True
			IsPlayerIn3rd()
			busy = true
			Debug.SendanimationEvent(akActor, "AO_IdleLockPick")
			utility.wait(2.2)
			akTargetRef.Activate(akActor)
			utility.wait(0.2)
		Debug.SendAnimationEvent(akActor, "OffsetStop")

Returnto1st()
			utility.wait(0.2)
			busy = False
	Else
			akTargetRef.Activate(akActor)
		EndIf

EndFunction

Function ffriend(Actor akActor, ObjectReference akTargetRef)
	;This is used for followers and spouses
	If VampireFeed
		If (akTargetRef as Actor).IsInFaction(DLC1ThrallFaction)
			Return
		EndIf
	EndIf
	
	If AR_NoFirstPerson.GetValue() == 1 && Game.GetCameraState() == 0 && bisDoingFavor == False
		;Player is in first person and first person activations are disabled, they activate object immediately like in vanilla. No animation.
		EFFActivate(akTargetRef, akActor)
		Actor follower = akTargetRef as Actor

		while follower.IsInDialogueWithPlayer()
			;nothing happens, player talking.
		EndWhile
		
		utility.wait(1.5)
		
		while follower.IsDoingFavor()
			;favor ongoing. 
			bisDoingFavor = True
		EndWhile
		
		bisDoingFavor = False
	ElseIf busySpecial == False && bisDoingFavor == False
		Actor friend = akTargetRef as Actor
		busySpecial = true
		Int chance = Utility.RandomInt(1,15)

		If friend.GetRelationshipRank(PlayerRef) == 3 && AR_HugFollower.GetValue() == 1  && AR_HugSpouse.	GetValue() == 1 

			If chance > 14
				IsPlayerIn3rd()
				friend.SetExpressionOverride(2, 70)
				playerref.PlayIdleWithTarget(pa_huga, friend)
				utility.wait(5)
				AR_ReduceStressSpell.Cast(PlayerRef, PlayerRef)
				friend.ClearExpressionOverride()
				Returnto1st()
				utility.wait(5)
				busySpecial = False
			Else
				Debug.SendanimationEvent(friend, "idlesalute")
				utility.wait(0.2)
				EFFActivate(akTargetRef, akActor)
				utility.wait(1)
				Actor follower = akTargetRef as Actor
				
				while follower.IsInDialogueWithPlayer()
					;nothing happens, player talking. NotIfication below empty because otherwise it won't work.
				EndWhile
				
				utility.wait(1.5)
				
				while follower.IsDoingFavor()
					;favor ongoing. NotIfication below empty because otherwise it won't work.
					bisDoingFavor = True
				EndWhile
				bisDoingFavor = False
			EndIf
			
			utility.wait(5)
			busySpecial = False
		ElseIf friend.GetRelationshipRank(PlayerRef) == 4 && AR_HugSpouse.GetValue() == 1
			If chance > 11
				IsPlayerIn3rd()
				friend.SetExpressionOverride(2, 70)
				playerref.PlayIdleWithTarget(pa_huga, friend)
				;	int instanceID = AR_KissSoundMarker.play(PlayerRef)     
				;	Sound.SetInstanceVolume(instanceID, 0.7)
				utility.wait(5)
				Returnto1st()
				friend.ClearExpressionOverride()
				utility.wait(10)

			Else
				EFFActivate(akTargetRef, akActor)
				Actor follower = akTargetRef as Actor
				
				while follower.IsInDialogueWithPlayer()
				EndWhile
				
				utility.wait(1.5)
				
				while follower.IsDoingFavor()
					bisDoingFavor = True
				EndWhile
			
				bisDoingFavor = False
				utility.wait(10)
				busySpecial = False
			EndIf

		Else
			EFFActivate(akTargetRef, akActor)
			Actor follower = akTargetRef as Actor
			
			while follower.IsInDialogueWithPlayer()
			EndWhile
			
			while follower.IsDoingFavor()
				bisDoingFavor = True
			EndWhile
			
			bisDoingFavor = False
			busySpecial = False
		EndIf
	Else
		EFFActivate(akTargetRef, akActor)
		Actor follower = akTargetRef as Actor
		
		while follower.IsInDialogueWithPlayer()
		EndWhile
		
		while follower.IsDoingFavor()
			bisDoingFavor = True
		EndWhile
		
		bisDoingFavor = False
		busySpecial = False
	EndIf
EndFunction

Event OnControlUp(string control, float HoldTime)
	If control == "Activate" && HoldTime > 0.5 && (Game.GetCurrentCrosshairRef() as Actor)
		Actor tempActor = Game.GetCurrentCrosshairRef() as Actor
		If TempActor.IsPlayerTeammate() 
			Utility.Wait(0.5)
			If tempActor.IsDoingFavor()
				bisDoingFavor = True
				while tempActor.IsDoingFavor()
				EndWhile
				bisDoingFavor = False
				tempActor = None
			EndIf
		EndIf
	ElseIf control == "Activate" && HoldTime > 1.0 && (Game.GetCurrentCrosshairRef() as Actor) == None && PlayerRef.IsWeaponDrawn() == 0 && Game.GetPlayerGrabbedRef() == none
		ObjectReference StaticItem
		StaticItem = Game.FindClosestReferenceOfAnyTypeInList(Interact_SupportedItems, PlayerRef.GetPositionX(), PlayerRef.GetPositionY(), PlayerRef.GetPositionZ(), 200.0)
		If StaticItem == None
			If AR_DisplayMessages.GetValue() == 1
				Debug.NotIfication("No nearby items to interact with")
			EndIf
		ElseIf Interact_FirewoodSmall.HasForm(StaticItem.GetBaseObject()) && !Interact_AlreadyUsed.HasForm(StaticItem) && AR_Firewood.GetValue() == 1
			Game.ForceThirdPerson()
			Game.DisablePlayerControls(false, false, true, false, false, false, false)	
			Debug.SendanimationEvent(PlayerRef, "idlewoodpickupenter")						
			utility.wait(6)
			PlayerRef.additem(Firewood01, 2)
			utility.wait(0.5)
			Debug.SendanimationEvent(PlayerRef, "offsetstop")
			Interact_AlreadyUsed.AddForm(StaticItem)
			StaticItem.disable()
			Game.EnablePlayerControls()
			;	StaticItem.Delete()
		ElseIf Interact_FirewoodMedium.HasForm(StaticItem.GetBaseObject()) && !Interact_AlreadyUsed.HasForm(StaticItem) && AR_Firewood.GetValue() == 1
			Game.ForceThirdPerson()
			Game.DisablePlayerControls(false, false, true, false, false, false, false)	
			Debug.SendanimationEvent(PlayerRef, "idlewoodpickupenter")						
			utility.wait(6)
			PlayerRef.additem(Firewood01, 4)
			utility.wait(0.5)
			Debug.SendanimationEvent(PlayerRef, "offsetstop")
			Game.EnablePlayerControls()	
			Interact_AlreadyUsed.AddForm(StaticItem)
			StaticItem.disable()
			;	StaticItem.Delete()
		ElseIf Interact_FirewoodLarge.HasForm(StaticItem.GetBaseObject()) && !Interact_AlreadyUsed.HasForm(StaticItem) && AR_Firewood.GetValue() == 1
			Game.ForceThirdPerson()
			Game.DisablePlayerControls(false, false, true, false, false, false, false)
			Debug.SendanimationEvent(PlayerRef, "idlewoodpickupenter")						
			utility.wait(6)
			PlayerRef.additem(Firewood01, 8)
			utility.wait(0.5)
			Debug.SendanimationEvent(PlayerRef, "offsetstop")
			Game.EnablePlayerControls()	
			Interact_AlreadyUsed.AddForm(StaticItem)
			StaticItem.disable()
		;	StaticItem.Delete()
		ElseIf Interact_FirewoodHuge.HasForm(StaticItem.GetBaseObject()) && !Interact_AlreadyUsed.HasForm(StaticItem) && AR_Firewood.GetValue() == 1
			Game.ForceThirdPerson()
			Game.DisablePlayerControls(false, false, true, false, false, false, false)
			Debug.SendanimationEvent(PlayerRef, "idlewoodpickupenter")						
			utility.wait(6)
			PlayerRef.additem(Firewood01, 6)
			utility.wait(0.5)
			Debug.SendanimationEvent(PlayerRef, "offsetstop")
			Game.EnablePlayerControls()						
			;huge piles are infinite!
		ElseIf Interact_MeadKeg.HasForm(StaticItem.GetBaseObject()) && AR_Kegs.GetValue() == 1
			If  Interact_AlreadyUsed.HasForm(StaticItem)
				Debug.NotIfication("This keg is empty!")
			Else
			Game.ForceThirdPerson()
			Game.DisablePlayerControls(false, false, true, false, false, false, false)	
			Debug.SendanimationEvent(PlayerRef, "idleTG03UseMeadBarrel")						
			Utility.Wait(2.8)
			PlayerRef.additem(FoodMead, 2)
			Utility.Wait(0.5)
			Debug.SendanimationEvent(PlayerRef, "IdleForceDefaultState")	
			Interact_AlreadyUsed.AddForm(StaticItem)
			Game.EnablePlayerControls()
			EndIf
		ElseIf Interact_Hay.HasForm(StaticItem.GetBaseObject()) && AR_PickUpBooks.GetValue() == 1
			If  Interact_AlreadyUsed.HasForm(StaticItem)
				Debug.NotIfication("There's no more usable straw in this bale!")
			Else
				Game.ForceThirdPerson()
				Game.DisablePlayerControls(false, false, true, false, false, false, false)	
				Debug.SendanimationEvent(PlayerRef, "idlepickup_ground")						
				Utility.Wait(1.5)
				PlayerRef.additem(BYOHMaterialStraw, 2)
				Utility.Wait(1.8)
				Debug.SendanimationEvent(PlayerRef, "IdleForceDefaultState")	
				Game.EnablePlayerControls()
				Interact_AlreadyUsed.AddForm(StaticItem)
			EndIf
		ElseIf Interact_LightedFire.HasForm(StaticItem.GetBaseObject()) && !Interact_AlreadyUsed.HasForm(StaticItem) && AR_PutOutFire.GetValue() == 1
			Game.ForceThirdPerson()
			Game.DisablePlayerControls(false, false, true, false, false, false, false)	
			Interact_AlreadyUsed.AddForm(StaticItem)
			Debug.SendanimationEvent(PlayerRef, "idlecarrybucketpourenter")						
			Utility.Wait(1.7)
			StaticItem.disable()	
			;StaticItem.Delete()
			Fire()
			Utility.Wait(2.3)
			PlayerRef.additem(Firewood01, 4)
			Debug.SendanimationEvent(PlayerRef, "IdleForceDefaultState")	
			Utility.Wait(0.1)
			Game.EnablePlayerControls()
		ElseIf AR_Interact_Dummys.HasForm(StaticItem.GetBaseObject()) && AR_Dummys.GetValue() == 1
			Game.ForceThirdPerson()
			Game.DisablePlayerControls(false, false, true, false, false, false, false)
			AR_DogUp.SetValue(2)
			utility.wait(0.3)
			;playerref.SetAngle( playerref.GetAngleX(), playerref.GetAngleY(), playerref.GetAngleZ() - 25  )
			PlayerRef.PlayIdle(idlegreybeardwordteach)
			Utility.Wait(16)
			Playerref.EquipItem(AR_Energized, false, true)
			Debug.notIfication("Feeling energized!")
			Debug.SendanimationEvent(PlayerRef, "IdleForceDefaultState")	
			AR_DogUp.SetValue(0)
			Game.EnablePlayerControls()
		Else 
			If AR_DisplayMessages.GetValue() == 1 && Game.GetPlayerGrabbedRef() == none
				Debug.NotIfication("No nearby items to interact with")
				Game.EnablePlayerControls()
			EndIf
		EndIf
	EndIf
EndEvent

Function Fire()
	Int FireList = 1
	While Firelist < 27
		ObjectReference Fire = Game.FindClosestReferenceOfType(Interact_LightedFire.GetAt(FireList), 0.0, 0.0, 0.0, 200.0)
		If Fire == None
		Else
			Interact_AlreadyUsed.AddForm(Fire)
			Fire.disable()	
		;	Fire.Delete()
		EndIf
	FireList = FireList +1
	EndWhile
endfunction

Function IsPlayerIn3rd()
	If AR_ThirdPerson.GetValue() == 1 && Game.GetCameraState() == 0
	Game.ForceThirdPerson()
	Game.DisablePlayerControls(false, false, true, false, false, false, false)
	returntofirstperson = true
	Else
	Game.DisablePlayerControls(false, false, true, false, false, false, false)
	EndIf
Endfunction

Function Returnto1st()
				If returntofirstperson == true && AR_ReturnTo1st.GetValue() == 1
					If playerref.issneaking() == false
					Debug.SendanimationEvent(PlayerRef, "IdleForceDefaultState")	
					EndIf
				returntofirstperson = false
				Game.ForceFirstPerson()
				Game.EnablePlayerControls()
				Else
				Game.EnablePlayerControls()
				EndIf
endfunction

; For harvest function from Favor Jobs Overhaul
; This must replace all akTargetRef.Activate() when the object being activated can be a crop									 
Function FJOActivate(ObjectReference akTargetRef, Actor akActor)
	If GatherWheatTempOwnerFaction
		If akTargetRef.GetFactionOwner() == GatherWheatTempOwnerFaction
			(Game.GetFormFromFile(0xA8007, "Skyrim.esm") as FavorJobsGatherWheatScript).ProcessCrop(akTargetRef)
		Else
			akTargetRef.Activate(akActor)
		EndIf
	Else
		akTargetRef.Activate(akActor)
	EndIf
EndFunction

; For follower function from Extensible Follower Framework
; This must replace all akTargetRef.Activate() when the EFF menu can be triggered for the follower
Function EFFActivate(ObjectReference akTargetRef, Actor akActor)
	If CurrentFollowerExtendedFaction && (akTargetRef as Actor).IsInFaction(CurrentFollowerExtendedFaction)
		If PlayerFollowerMenu.GetValue() == 0
			akTargetRef.Activate(akActor)
		EndIf
	Else
		akTargetRef.Activate(akActor)
	EndIf
EndFunction

; For harvest function from Synergy
; This checks if the player has the Harvester or Herbalist perks before trying to harvest.

Bool Function SynergyActivate(ObjectReference akTargetRef)
	If SynergyAlchemyFlora.HasForm(akTargetRef.GetBaseObject())
		If PlayerRef.HasPerk(AlchemyHerbalist)
			Return True 
		Else
			Return False
		EndIf
	ElseIf SynergyAlchemyCritter.HasForm(akTargetRef.GetBaseObject()) || SynergyAlchemyNest.HasForm(akTargetRef.GetBaseObject())
		If PlayerRef.HasPerk(AlchemyHarvester)
			Return True 
		Else
			Return False
		EndIf
	EndIf
	
	Return True
EndFunction
