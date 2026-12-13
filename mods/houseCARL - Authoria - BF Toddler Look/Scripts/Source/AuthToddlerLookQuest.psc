Scriptname AuthToddlerLookQuest extends Quest
{Authoria 2026-10-23 (v2): toddler stage for Beeing Female children, per the user's spec.
- Race: while the player's baby is still a sling item, its recorded race is set to the player's own race, so
  BF spawns the child from the player's race pool (BF otherwise takes the father's race).
- Growth: BF's own growth is switched off for each child ("FW.AddOn.StartGrowing" = 0) and this script grows it
  instead, from SmallScale at birth to FullScale at ToddlerDays, then it stays a child.
- Shape: while small, a bigger head on a shorter neck, a wider tummy and shorter, chubbier limbs, blended out as
  the child grows. NiOverride node scales under one key; a segment is widened by scaling its node up and its
  child node back down, so only that segment changes. They persist in the SKSE co-save.
Runs every in-game hour over BF's "FW.Babys" list.}

String Property TransformKey = "AuthToddlerLook" AutoReadOnly
Float Property SmallScale = 0.7 Auto
Float Property FullScale = 1.0 Auto
Float Property ToddlerDays = 180.0 Auto
Float Property HeadAtSmall = 1.22 Auto
Float Property NeckAtSmall = 0.8 Auto
Float Property TummyAtSmall = 1.1 Auto
Float Property LimbUpperAtSmall = 1.05 Auto
Float Property LimbLowerAtSmall = 0.86 Auto
Float Property UpperArmAtSmall = 1.0 Auto


Event OnInit()
	RegisterForUpdateGameTime(1.0)
	ApplyAll()
EndEvent

Event OnUpdateGameTime()
	ApplyAll()
EndEvent

Function ApplyAll()
	Actor player = Game.GetPlayer()
	FixBabyRaces(player)
	Int n = StorageUtil.FormListCount(None, "FW.Babys")
	Int i = 0
	While i < n
		Actor kid = StorageUtil.FormListGet(None, "FW.Babys", i) as Actor
		If kid && !kid.IsDead()
			Grow(kid)
			If kid.Is3DLoaded()
				Shape(kid)
			EndIf
		EndIf
		i += 1
	EndWhile
EndFunction

Function FixBabyRaces(Actor player)
	Race mine = player.GetRace()
	Int n = StorageUtil.FormListCount(player, "FW.BabyItemRace")
	Int i = 0
	While i < n
		If StorageUtil.FormListGet(player, "FW.BabyItemRace", i) != mine
			StorageUtil.FormListSet(player, "FW.BabyItemRace", i, mine)
		EndIf
		i += 1
	EndWhile
	n = StorageUtil.FormListCount(player, "FW.ChildFatherRace")
	i = 0
	While i < n
		If StorageUtil.FormListGet(player, "FW.ChildFatherRace", i) != mine
			StorageUtil.FormListSet(player, "FW.ChildFatherRace", i, mine)
		EndIf
		i += 1
	EndWhile
EndFunction

Function Grow(Actor kid)
	Float dob = StorageUtil.GetFloatValue(kid, "FW.Child.DOB", 0.0)
	If dob <= 0.0
		Return
	EndIf
	StorageUtil.SetIntValue(kid, "FW.AddOn.StartGrowing", 0)
	Float f = (Utility.GetCurrentGameTime() - dob) / ToddlerDays
	If f > 1.0
		f = 1.0
	ElseIf f < 0.0
		f = 0.0
	EndIf
	Float want = SmallScale + (FullScale - SmallScale) * f
	If Math.abs(kid.GetScale() - want) > 0.002
		kid.SetScale(want)
	EndIf
EndFunction

Function Shape(Actor kid)
	Float t = (FullScale - kid.GetScale()) / (FullScale - SmallScale)
	If t > 1.0
		t = 1.0
	ElseIf t < 0.0
		t = 0.0
	EndIf
	Bool female = kid.GetLeveledActorBase().GetSex() == 1
	Float neck = Lerp(NeckAtSmall, t)
	SetNode(kid, female, "NPC Neck [Neck]", neck)
	SetNode(kid, female, "NPC Head [Head]", Lerp(HeadAtSmall, t) / neck)
	Float tummy = Lerp(TummyAtSmall, t)
	SetNode(kid, female, "NPC Spine [Spn0]", tummy)
	SetNode(kid, female, "NPC Spine1 [Spn1]", 1.0 / tummy)
	Float up = Lerp(LimbUpperAtSmall, t)
	Float low = Lerp(LimbLowerAtSmall, t)
	Limb(kid, female, "NPC L Thigh [LThg]", "NPC L Calf [LClf]", "NPC L Foot [Lft ]", up, low)
	Limb(kid, female, "NPC R Thigh [RThg]", "NPC R Calf [RClf]", "NPC R Foot [Rft ]", up, low)
	Limb(kid, female, "NPC L UpperArm [LUar]", "NPC L Forearm [LLar]", "NPC L Hand [LHnd]", up * Lerp(UpperArmAtSmall, t), low)
	Limb(kid, female, "NPC R UpperArm [RUar]", "NPC R Forearm [RLar]", "NPC R Hand [RHnd]", up * Lerp(UpperArmAtSmall, t), low)
EndFunction

; Upper segment grows (thicker), lower segment shrinks relative to it (shorter), the end node is restored.
Function Limb(Actor kid, Bool female, String upper, String lower, String tip, Float up, Float low)
	SetNode(kid, female, upper, up)
	SetNode(kid, female, lower, low / up)
	SetNode(kid, female, tip, 1.0 / low)
EndFunction

Float Function Lerp(Float atSmall, Float t)
	Return 1.0 + (atSmall - 1.0) * t
EndFunction

Function SetNode(Actor kid, Bool female, String node, Float s)
	If s > 0.999 && s < 1.001
		If NiOverride.HasNodeTransformScale(kid, False, female, node, TransformKey)
			NiOverride.RemoveNodeTransformScale(kid, False, female, node, TransformKey)
			NiOverride.UpdateNodeTransform(kid, False, female, node)
		EndIf
		Return
	EndIf
	NiOverride.AddNodeTransformScale(kid, False, female, node, TransformKey, s)
	NiOverride.UpdateNodeTransform(kid, False, female, node)
EndFunction
