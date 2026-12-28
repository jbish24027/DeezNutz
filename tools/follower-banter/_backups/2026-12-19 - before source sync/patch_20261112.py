"""12 Nov 2026 fixes to FB_Controller.psc / FB_PlayerAlias.psc (run once; keeps .bak-20261112 copies).
- one lock for every pass (events used to overwrite the poll's context and get dropped)
- pacing memories (last_<file>, last_talk, <file>_talks_this_visit, tv_hold_talks_this_entry, hold_entry_new)
- built-ins: weapon_drawn, ostim_scene, mounted_<follower>, slept_at_camp, last_player_combat, last_ride
- triggers that had talks but no source: SPELL, JAILOUT, BOUNTY
- poll-stamp key moved off the played-bit prefix"""
import os, shutil
H = os.path.dirname(os.path.abspath(__file__))


def patch(name, edits):
    p = os.path.join(H, "scripts", name)
    bak = p + ".bak-20261112"
    if not os.path.exists(bak):
        shutil.copy2(p, bak)
    s = open(p, encoding="utf-8").read()
    for old, new in edits:
        assert s.count(old) == 1, (name, old[:70], s.count(old))
        s = s.replace(old, new)
    open(p, "w", encoding="utf-8", newline="").write(s)
    print(name, "patched,", len(edits), "edits")


C = []
C.append(("Bool Busy\nInt nTalks", "Bool Busy\nInt Waiting\nFloat BusySince\nLocation LastHold\nInt nTalks"))
C.append(("Int Property K_SPELL = 13 AutoReadOnly",
          "Int Property K_SPELL = 13 AutoReadOnly\nInt Property K_JAILOUT = 15 AutoReadOnly\nInt Property K_BOUNTY = 20 AutoReadOnly"))
C.append(("\tBusy = False\n\n\tIf !LoadData()", "\tBusy = False\n\tWaiting = 0\n\n\tIf !LoadData()"))
C.append(("""Event OnUpdate()
	Tick += 1
	PollCount += 1
	PollSerial += 1
	SetBuiltinFlags()
	PollStats()""", """Event OnUpdate()
	; 12 Nov: one pass at a time. Events used to overwrite the poll's context mid-walk (and were then dropped).
	If !Acquire()
		RegisterForSingleUpdate(60.0)
		Return
	EndIf
	Float p0 = Utility.GetCurrentRealTime()
	Tick += 1
	PollCount += 1
	PollSerial += 1
	SetBuiltinFlags()
	PollStats()"""))
C.append(("""	RunFlagDefs(True)
	RunFlagDefs(False)
	Fire(K_STATE, None, 0.0, "")
	If PollCount % 5 == 0
		Fire(K_TIMER, None, 0.0, "")
	EndIf
	RegisterForSingleUpdate(60.0)
EndEvent

Function Fire(Int kind, Form f, Float num, String str)
	If !jRoot || Booting
		Return
	EndIf
	Tick += 1""", """	RunFlagDefs(True)
	RunFlagDefs(False)
	FireInner(K_STATE, None, 0.0, "")
	If PollCount % 5 == 0
		FireInner(K_TIMER, None, 0.0, "")
	EndIf
	Busy = False
	Float pt = Utility.GetCurrentRealTime() - p0
	If pt > 5.0
		Debug.Trace("[FollowerBanter] slow poll: " + pt + " s")
	EndIf
	RegisterForSingleUpdate(60.0)
EndEvent

; the controller's one lock. Papyrus lets another thread into this script whenever a function calls out, so
; every pass that touches the shared context (CtxKind, Tick, FreeMask...) takes the lock first.
; Waits up to 20 s; at most 3 waiters (the rest are dropped, so an item flood cannot pile up stacks).
Bool Function Acquire()
	If !jRoot || Booting
		Return False
	EndIf
	If Busy
		Float bn = Utility.GetCurrentRealTime()
		If bn - BusySince > 120.0 || bn < BusySince
			Busy = False
		ElseIf Waiting >= 3
			Return False
		Else
			Waiting += 1
			Float w = 0.0
			While Busy && w < 20.0
				Utility.Wait(0.25)
				w += 0.25
			EndWhile
			Waiting -= 1
			If Busy || !jRoot || Booting
				Return False
			EndIf
		EndIf
	EndIf
	Busy = True
	BusySince = Utility.GetCurrentRealTime()
	Return True
EndFunction

Function Fire(Int kind, Form f, Float num, String str)
	If !Acquire()
		Return
	EndIf
	FireInner(kind, f, num, str)
	Busy = False
EndFunction

Function FireInner(Int kind, Form f, Float num, String str)
	Tick += 1"""))
C.append(("""	If kind != K_STATE && kind != K_TIMER
		RunFlagDefs(True)
	EndIf
	TryTalk(kind)
EndFunction

Function TryTalk(Int kind)
	If Busy
		Return
	EndIf
	Busy = True
	TryTalkInner(kind)
	Busy = False
EndFunction
""", """	If kind == K_LOCCHANGE
		HoldCheck()
	EndIf
	If kind != K_STATE && kind != K_TIMER
		RunFlagDefs(True)
	EndIf
	TryTalkInner(kind)
EndFunction

; hold_entry_new / per-visit talk counters (12 Nov). Called on every location change, before the talk pick.
Function HoldCheck()
	StorageUtil.SetIntValue(Self, "fbc_in_talks_this_visit", 0)
	Keyword holdKw = Game.GetFormFromFile(0x016771, "Skyrim.esm") as Keyword
	Location cur = PlayerRef.GetCurrentLocation()
	Location hold = None
	Int guard = 0
	While holdKw && cur && !hold && guard < 8
		If cur.HasKeyword(holdKw)
			hold = cur
		EndIf
		cur = PO3_SKSEFunctions.GetParentLocation(cur)
		guard += 1
	EndWhile
	If hold && hold != LastHold
		LastHold = hold
		StorageUtil.SetIntValue(Self, "fbc_tv_hold_talks_this_entry", 0)
		SetFlag("hold_entry_new", False)
		SetFlag("hold_entry_new", True)
	Else
		SetFlag("hold_entry_new", False)
	EndIf
EndFunction

; "TV12" -> "TV"
String Function TidPrefix(String tid)
	Int i = 0
	Int n = StringUtil.GetLength(tid)
	While i < n && !StringUtil.IsDigit(StringUtil.GetNthChar(tid, i))
		i += 1
	EndWhile
	Return StringUtil.Substring(tid, 0, i)
EndFunction
"""))
C.append(("""	If StorageUtil.GetFloatValue(Self, "fbt_first_talk_day", -1.0) < 0.0
		StorageUtil.SetFloatValue(Self, "fbt_first_talk_day", gh)
	EndIf""", """	If StorageUtil.GetFloatValue(Self, "fbt_first_talk_day", -1.0) < 0.0
		StorageUtil.SetFloatValue(Self, "fbt_first_talk_day", gh)
		StorageUtil.SetIntValue(Self, "fbf_first_talk_day", 1)
	EndIf
	; 12 Nov: the pacing memories the talk files ask for: hours_since("last_TV"), hours_since("last_talk"),
	; count("in_talks_this_visit"), count("tv_hold_talks_this_entry"). Nothing kept them before.
	String pre = TidPrefix(JArray.getStr(jTid, t))
	StorageUtil.SetFloatValue(Self, "fbt_last_" + pre, gh)
	StorageUtil.SetFloatValue(Self, "fbt_last_talk", gh)
	StorageUtil.AdjustIntValue(Self, "fbc_" + pre + "_talks_this_visit", 1)
	If pre == "TV"
		StorageUtil.AdjustIntValue(Self, "fbc_tv_hold_talks_this_entry", 1)
	EndIf"""))
C.append(("""			Else
				SetFlag(fl, True)
			EndIf""", """			Else
				SetFlag(fl, True)
				StorageUtil.SetFloatValue(Self, "fbt_" + fl, gh)
			EndIf"""))
C.append(('StorageUtil.SetIntValue(Self, "fbp_" + nm, PollSerial)', 'StorageUtil.SetIntValue(Self, "fbq_" + nm, PollSerial)'))
C.append(('StorageUtil.GetIntValue(Self, "fbp_" + JArray.getStr(prog, pc), -1)',
          'StorageUtil.GetIntValue(Self, "fbq_" + JArray.getStr(prog, pc), -1)'))
C.append(("""	SetFlag("in_water", PO3_SKSEFunctions.IsActorInWater(PlayerRef))
EndFunction""", """	SetFlag("in_water", PO3_SKSEFunctions.IsActorInWater(PlayerRef))
	SetFlag("weapon_drawn", PlayerRef.IsWeaponDrawn())
	; quiet rule "ostim_scene" was read but never set (12 Nov)
	If Game.GetModByName("OStim.esp") != 255
		SetFlag("ostim_scene", OActor.IsInOStim(PlayerRef))
	EndIf
EndFunction

String Function LName(Int i)
	If i == 0
		Return "kaidan"
	ElseIf i == 1
		Return "gore"
	ElseIf i == 2
		Return "val"
	ElseIf i == 3
		Return "remi"
	ElseIf i == 4
		Return "xelzaz"
	ElseIf i == 5
		Return "inigo"
	ElseIf i == 6
		Return "lucien"
	ElseIf i == 7
		Return "redcap"
	ElseIf i == 8
		Return "serana"
	EndIf
	Return "ashe"
EndFunction

; JAILOUT / BOUNTY had talks but no trigger: watch the game's own statistics
Function StatEdge(String st, Int kind)
	Int v = Game.QueryStat(st)
	Int was = StorageUtil.GetIntValue(Self, "fbs_" + st, -1)
	StorageUtil.SetIntValue(Self, "fbs_" + st, v)
	If was >= 0 && v > was
		FireInner(kind, None, 0.0, "")
	EndIf
EndFunction"""))
C.append(("""	SetFlag("kid_near", kid)""", """	SetFlag("kid_near", kid)
	Int fm = 0
	While fm < 10
		If Followers[fm]
			SetFlag("mounted_" + LName(fm), Followers[fm].IsOnMount())
		EndIf
		fm += 1
	EndWhile
	StatEdge("Days Jailed", K_JAILOUT)
	StatEdge("Jail Escapes", K_JAILOUT)
	StatEdge("Total Lifetime Bounty", K_BOUNTY)"""))
C.append(("""	If hr >= 5.0 && hr < 10.0
		SetFlag("py_night_story_played", False)
	EndIf""", """	If hr >= 5.0 && hr < 10.0
		SetFlag("py_night_story_played", False)
	EndIf
	If hr >= 11.0 && hr < 20.0
		SetFlag("slept_at_camp", False)
	EndIf"""))
C.append(("""		If was >= 0 && v > was
			Fire(K_STAT, None, 0.0, st)
		EndIf""", """		If was >= 0 && v > was
			FireInner(K_STAT, None, 0.0, st)
		EndIf"""))
C.append(("""	Float t0 = Utility.GetCurrentRealTime()
	st.SetValue(1.0)
	AskPick = -1
""", """	Float t0 = Utility.GetCurrentRealTime()
	st.SetValue(1.0)
	AskPick = -1
	If !Acquire()
		Debug.Trace("[FollowerBanter] ask " + FName(fi) + ": nothing new, controller busy")
		Return
	EndIf
	AskPrepareInner(fi, ask, st, kt, ah, t0)
	Busy = False
EndFunction

Function AskPrepareInner(Int fi, Int ask, GlobalVariable st, GlobalVariable kt, GlobalVariable ah, Float t0)
"""))
C.append(("""	Int t = AskPick
	AskPick = -1
	AskRest()
	Utility.Wait(1.0)
	StartTalk(t, False)
	PollCount = 0""", """	Int t = AskPick
	AskPick = -1
	AskRest()
	Utility.Wait(1.0)
	If Acquire()
		StartTalk(t, False)
		PollCount = 0
		Busy = False
	EndIf"""))
patch("FB_Controller.psc", C)

A = []
A.append(("""	ElseIf InCombat
		AfterTicks = 0""", """	ElseIf InCombat
		AfterTicks = 0
		StorageUtil.SetFloatValue(c, "fbt_last_player_combat", Utility.GetCurrentGameTime() * 24.0)"""))
A.append(("""			c.Fire(c.K_DISMOUNT, None, 0.0, "")""", """			c.Fire(c.K_DISMOUNT, None, 0.0, "")
			StorageUtil.SetFloatValue(c, "fbt_last_ride", Utility.GetCurrentGameTime() * 24.0)"""))
A.append(("""Event OnSleepStop(Bool abInterrupted)
	Ctrl().Fire(Ctrl().K_SLEEP, None, 0.0, "")
EndEvent""", """Event OnSleepStop(Bool abInterrupted)
	FB_Controller c = Ctrl()
	c.SetFlag("slept_at_camp", StorageUtil.GetIntValue(c, "fbf_camp_fire_near") != 0 && !Game.GetPlayer().IsInInterior())
	c.Fire(c.K_SLEEP, None, 0.0, "")
EndEvent

; 12 Nov: the SPELL talks (PA78-PA91) had no trigger. Tags: school_<skill>, master_<skill>, reanimate, invisibility,
; conjure_dremora_atronach.
Float LastSpellFire

Event OnSpellCast(Form akSpell)
	Spell sp = akSpell as Spell
	If !sp
		Return
	EndIf
	Float now = Utility.GetCurrentRealTime()
	If now - LastSpellFire < 3.0
		Return
	EndIf
	LastSpellFire = now
	Int ci = sp.GetCostliestEffectIndex()
	MagicEffect me = sp.GetNthEffectMagicEffect(ci)
	If !me
		Return
	EndIf
	String tags = "|"
	String sk = me.GetAssociatedSkill()
	String school = ""
	If sk == "Destruction"
		school = "destruction"
	ElseIf sk == "Restoration"
		school = "restoration"
	ElseIf sk == "Conjuration"
		school = "conjuration"
	ElseIf sk == "Illusion"
		school = "illusion"
	ElseIf sk == "Alteration"
		school = "alteration"
	EndIf
	If school != ""
		tags += "school_" + school + "|"
		If me.GetSkillLevel() >= 100
			tags += "master_" + school + "|"
		EndIf
	EndIf
	String arch = PO3_SKSEFunctions.GetEffectArchetypeAsString(me)
	If arch == "Reanimate"
		tags += "reanimate|"
	ElseIf arch == "Invisibility"
		tags += "invisibility|"
	ElseIf arch == "SummonCreature"
		String nm = sp.GetName()
		If StringUtil.Find(nm, "Dremora") >= 0 || StringUtil.Find(nm, "Atronach") >= 0
			tags += "conjure_dremora_atronach|"
		EndIf
	EndIf
	FB_Controller c = Ctrl()
	c.Fire(c.K_SPELL, sp, 0.0, tags)
EndEvent"""))
patch("FB_PlayerAlias.psc", A)
