Scriptname FBT_AuriTestHelper extends Quest
{TEST ONLY (Auri faith banter, step 3, 20 Dec 2026). Not for play saves.
Console: set FBT_Arg to <n>, then set FBT_Cmd to <c>. The helper runs it within 2 s, logs the result and resets FBT_Cmd to 0.
 1 Bosmer road = Arg (0 Old Contract, 1 Living Story, 2 Exchange, 3 Bandit Road)
 2 Breton tradition = Arg (0 Knight's Road, 1 Hidden Art, 2 Green Way); needs origin Breton first
 3 origin race = Arg (2 Breton, 4 Bosmer)
 4 piety of the active patron god = Arg (0 to 200; level follows)
 5 Bosmer service count = Arg    6 Green Way count = Arg    7 Knightly vow count = Arg
 8 Hidden Art count = Arg        9 patron state = Arg (0 unset, 1 broad, 2 patron)
 10 report only}

GlobalVariable Property FBT_Cmd Auto
GlobalVariable Property FBT_Arg Auto

Event OnInit()
	RegisterForSingleUpdate(5.0)
EndEvent

Event OnUpdate()
	Int c = FBT_Cmd.GetValueInt()
	If c != 0
		FBT_Cmd.SetValue(0.0)
		RunCmd(c, FBT_Arg.GetValue())
	EndIf
	RegisterForSingleUpdate(2.0)
EndEvent

Function RunCmd(Int c, Float a)
	PDV__ManagerQuest m = Game.GetFormFromFile(0x00C325, "Devotion.esp") as PDV__ManagerQuest
	If !m
		Debug.Trace("[AuriTest] Devotion manager quest not found")
		Return
	EndIf
	Int n = a as Int
	If c == 1
		m.DebugSetBosmerPathState(n)
	ElseIf c == 2
		m.DebugSetBretonTradition(n)
	ElseIf c == 3
		m.DebugSetCurseProofOriginRace(n)
	ElseIf c == 4
		Int di = (Game.GetFormFromFile(0x00945C, "Devotion.esp") as GlobalVariable).GetValueInt()
		If di < 0
			Debug.Trace("[AuriTest] no active patron god, piety not set")
		Else
			m.DebugForceSetPietyByIndex(di, a)
		EndIf
	ElseIf c == 5
		StorageUtil.SetIntValue(None, "PDV.Bosmer.Favor.SignalCount", n)
	ElseIf c == 6
		StorageUtil.SetIntValue(None, "PDV.Breton.GreenWayCount", n)
	ElseIf c == 7
		StorageUtil.SetIntValue(None, "PDV.Breton.KnightlyVowCount", n)
	ElseIf c == 8
		StorageUtil.SetIntValue(None, "PDV.Breton.HiddenArtCount", n)
	ElseIf c == 9
		StorageUtil.SetIntValue(None, "PDV.PatronState", n)
	EndIf
	Report(c, a)
EndFunction

Float Function G(Int id)
	Return (Game.GetFormFromFile(id, "Devotion.esp") as GlobalVariable).GetValue()
EndFunction

Function Report(Int c, Float a)
	String s = "[AuriTest] cmd " + c + " arg " + a + " -> race " + G(0x02C5C6) + ", bosmer road " + G(0x0499D1) + ", tier " + G(0x00945B) + ", god " + G(0x00945C) + ", piety " + G(0x00945A)
	s += ", bosmer set " + StorageUtil.GetIntValue(None, "PDV.Bosmer.SetupComplete") + ", breton set " + StorageUtil.GetIntValue(None, "PDV.Breton.SetupComplete") + ", tradition " + StorageUtil.GetIntValue(None, "PDV.Breton.Tradition", -1)
	s += ", patron state " + StorageUtil.GetIntValue(None, "PDV.PatronState") + ", counts bos " + StorageUtil.GetIntValue(None, "PDV.Bosmer.Favor.SignalCount") + " green " + StorageUtil.GetIntValue(None, "PDV.Breton.GreenWayCount") + " knight " + StorageUtil.GetIntValue(None, "PDV.Breton.KnightlyVowCount") + " hidden " + StorageUtil.GetIntValue(None, "PDV.Breton.HiddenArtCount")
	s += ", auri recruited " + (Game.GetFormFromFile(0x508FC3, "018Auri.esp") as GlobalVariable).GetValue() + ", game day " + Utility.GetCurrentGameTime()
	Debug.Trace(s)
	Debug.Notification("AuriTest: cmd " + c + " done")
EndFunction
