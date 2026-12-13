Scriptname FB_Controller extends Quest
{Follower Banter controller. Reads SKSE/Plugins/FollowerBanter/talks.json (JContainers), checks the quiet rules,
which followers are free, each talk's gate and trigger, then starts one scene. Op numbers match compile_gates.py.}

String Property DataPath = "Data/SKSE/Plugins/FollowerBanter/talks.json" Auto Hidden
String Property PluginName = "Authoria - Follower Banter.esp" Auto Hidden

; ---- data handles (JContainers ids, retained) ----
Int jRoot
Int jForms
Int jCodes
Int jQuiet
Int jFree
Int jFlagDefs
Int jGate
Int jEv
Int jMask
Int jScene
Int jAfter
Int jBark
Int jLuna
Int jTid
Int jBuckets
Int jClasses
Int jNameClasses
Int jSkills
Int jStats
Int jPlayFlags
Int jMemoTick
Int jMemoVal
Int jStateLast
Int jSceneMap
Int jTrig
Int jCand
Int CandMask = -1
Bool Busy
Int Waiting
Float BusySince
Location LastHold
Int nTalks

; ---- runtime state ----
Actor PlayerRef
Actor[] Followers
Int FreeMask
Int FollowMask
; debug (25 Oct): which rule blocked banter; numbers are looked up in data\quiet_rules.txt
Int QuietHit = -1
Int QuietLogged = -1
String FreeWhy
Int Tick
Int PollCount
Int PollSerial
Float NextAllowed
Float NextBark
Int CurTalk = -1
Scene CurScene
Actor Property LastTarget Auto Hidden
String Property LastClasses Auto Hidden
Bool Property Booting Auto Hidden


Float LastX
Float LastY
Bool Moving

; ---- event context ----
Int CtxKind
Form CtxForm
Float CtxNum
String CtxStr

Int Property K_TIMER = 0 AutoReadOnly
Int Property K_STATE = 1 AutoReadOnly
Int Property K_LOCCHANGE = 2 AutoReadOnly
Int Property K_AFTERFIGHT = 4 AutoReadOnly
Int Property K_COMBAT = 5 AutoReadOnly
Int Property K_ITEM = 7 AutoReadOnly
Int Property K_READ = 8 AutoReadOnly
Int Property K_SHOUT = 9 AutoReadOnly
Int Property K_SOUL = 10 AutoReadOnly
Int Property K_SLEEP = 11 AutoReadOnly
Int Property K_CRAFT = 12 AutoReadOnly
Int Property K_SPELL = 13 AutoReadOnly
Int Property K_JAILOUT = 15 AutoReadOnly
Int Property K_BOUNTY = 20 AutoReadOnly
Int Property K_LEVELUP = 14 AutoReadOnly
Int Property K_FASTTRAVEL = 16 AutoReadOnly
Int Property K_MOUNT = 17 AutoReadOnly
Int Property K_DISMOUNT = 18 AutoReadOnly
Int Property K_TRANSFORM = 19 AutoReadOnly
Int Property K_KILL = 22 AutoReadOnly
Int Property K_TALKED = 23 AutoReadOnly
Int Property K_BARTER = 24 AutoReadOnly
Int Property K_STAT = 25 AutoReadOnly
Int Property K_SKILLUP = 26 AutoReadOnly
Int Property K_LEAVELOC = 27 AutoReadOnly

; =====================================================================================================
; Boot
; =====================================================================================================
Event OnInit()
	Boot()
EndEvent

Function Boot()
	Booting = True
	PlayerRef = Game.GetPlayer()
	Tick = 1
	NextAllowed = 0.0
	NextBark = 0.0
	Busy = False
	Waiting = 0

	If !LoadData()
		Debug.Trace("[FollowerBanter] talks.json missing - banter is off")
		Booting = False
		Return
	EndIf
	ResolveFollowers()
	AskRest()
	StartContentQuests()
	PO3_Events_Form.RegisterForShoutAttack(Self)
	RegisterForSingleUpdate(60.0)
	Booting = False
EndFunction

Bool Function LoadData()
	JValue.releaseObjectsWithTag("FollowerBanter")
	Int r = JValue.readFromFile(DataPath)
	If !r
		Return False
	EndIf
	jRoot = JValue.retain(r, "FollowerBanter")
	jForms = JMap.getObj(jRoot, "forms")
	jCodes = JMap.getObj(jRoot, "codes")
	jQuiet = JMap.getObj(jRoot, "quiet")
	jFree = JMap.getObj(jRoot, "free")
	jFlagDefs = JMap.getObj(jRoot, "flagdefs")
	Int t = JMap.getObj(jRoot, "t")
	jGate = JMap.getObj(t, "gate")
	jEv = JMap.getObj(t, "ev")
	jMask = JMap.getObj(t, "mask")
	jScene = JMap.getObj(t, "scene")
	jAfter = JMap.getObj(t, "after")
	jBark = JMap.getObj(t, "bark")
	jLuna = JMap.getObj(t, "luna")
	jTrig = JMap.getObj(t, "trig")
	jTid = JMap.getObj(jRoot, "tid")
	jBuckets = JMap.getObj(jRoot, "buckets")
	jClasses = JMap.getObj(jRoot, "classes")
	jNameClasses = JMap.getObj(jRoot, "nameclasses")
	jSkills = JMap.getObj(jRoot, "skills")
	jStats = JMap.getObj(jRoot, "stats")
	jPlayFlags = JMap.getObj(jRoot, "playflags")
	nTalks = JArray.count(jGate)
	Int nc = JArray.count(jCodes)
	jMemoTick = JValue.retain(JArray.objectWithSize(nc), "FollowerBanter")
	jMemoVal = JValue.retain(JArray.objectWithSize(nc), "FollowerBanter")
	String h = JMap.getStr(jRoot, "datahash")
	If h != StorageUtil.GetStringValue(Self, "fb_datahash") || !JValue.isExists(jSceneMap) || !JValue.isExists(jStateLast)
		JValue.releaseObjectsWithTag("FollowerBanterKeep")
		jStateLast = JValue.retain(JArray.objectWithSize(nTalks), "FollowerBanterKeep")
		jSceneMap = JValue.retain(JFormMap.object(), "FollowerBanterKeep")
		Int i = 0
		While i < nTalks
			Form sc = GetF(JArray.getInt(jScene, i))
			If sc
				JFormMap.setInt(jSceneMap, sc, i)
			EndIf
			i += 1
		EndWhile
		jCand = 0
		CandMask = -1
		StorageUtil.SetStringValue(Self, "fb_datahash", h)
	Else
		CandMask = StorageUtil.GetIntValue(Self, "fb_candmask", -1)
		If !JValue.isExists(jCand)
			jCand = 0
			CandMask = -1
		EndIf
	EndIf
	Return True
EndFunction


Form Function GetF(Int i)
	If i < 0
		Return None
	EndIf
	Return JArray.getForm(jForms, i)
EndFunction

Function ResolveFollowers()
	Followers = new Actor[10]
	String[] names = new String[10]
	names[0] = "Kaidan"
	names[1] = "Gore"
	names[2] = "Val"
	names[3] = "Remi"
	names[4] = "Xelzaz"
	names[5] = "Inigo"
	names[6] = "Lucien"
	names[7] = "Redcap"
	names[8] = "Serana"
	names[9] = "Ashe"
	Int fol = JMap.getObj(jRoot, "followers")
	Int i = 0
	While i < 10
		Int f = JMap.getObj(fol, names[i])
		Actor a = GetF(JMap.getInt(f, "ref", -1)) as Actor
		Followers[i] = a
		i += 1
	EndWhile
EndFunction

Function StartContentQuests()
	Int rmask = 0
	Int f = 0
	While f < 10
		If Followers[f]
			rmask += Math.LeftShift(1, f)
		EndIf
		f += 1
	EndWhile
	Bool refill = StorageUtil.GetIntValue(Self, "fb_resolved", -1) != rmask
	Int qs = JMap.getObj(jRoot, "quests")
	Int i = 0
	Int n = JArray.count(qs)
	While i < n
		Quest q = GetF(JArray.getInt(qs, i)) as Quest
		If q
			If !q.IsRunning()
				q.Start()
				FillAliases(q)
			ElseIf refill
				FillAliases(q)
			EndIf
		EndIf
		i += 1
	EndWhile
	Quest aq = GetF(JMap.getInt(JMap.getObj(jRoot, "ask"), "quest")) as Quest
	If aq
		If !aq.IsRunning()
			aq.Start()
			FillAliases(aq)
		ElseIf refill
			FillAliases(aq)
		EndIf
	EndIf
	StorageUtil.SetIntValue(Self, "fb_resolved", rmask)
EndFunction

Function FillAliases(Quest q)
	Int i = 0
	While i < 10
		ReferenceAlias ra = q.GetAlias(i) as ReferenceAlias
		If ra && Followers[i]
			ra.ForceRefTo(Followers[i])
		EndIf
		i += 1
	EndWhile
EndFunction

; =====================================================================================================
; Timer / poll
; =====================================================================================================
Event OnUpdate()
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
	PollStats()
	; 25 Oct: state-driven flag rules (set_on = on(STATE)..., WS_ENTER, OBJ_DONE) only turn on when evaluated with the
	; STATE context, which no event ever gives them - so run them here on every poll (sticky unless clear_on says otherwise),
	; then the plain poll rules (which may read flags the STATE pass just set, e.g. fair_settling after fair_enter)
	CtxKind = K_STATE
	CtxForm = None
	CtxStr = ""
	RunFlagDefs(True)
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
	Tick += 1
	CtxKind = kind
	CtxForm = f
	CtxNum = num
	CtxStr = str
	If kind == K_LOCCHANGE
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

Function TryTalkInner(Int kind)
	Float now = Utility.GetCurrentRealTime()
	If CurScene && CurScene.IsPlaying()
		Return
	EndIf
	CurScene = None
	Bool bark = (kind == K_COMBAT)
	If bark
		; a fresh combat moment may bark 45 s after the last bark instead of 120 s
		If now < NextBark && !(MomentBark && now >= NextBark - 75.0)
			Return
		EndIf
	ElseIf now < NextAllowed
		If kind == K_STATE
			UpdateStateBaseline()
		EndIf
		Return
	EndIf
	; event hooks: nothing to do when the current candidate list for this kind is empty
	If kind != K_STATE && kind != K_TIMER && kind != K_LOCCHANGE && jCand
		Int pre = JMap.getObj(jCand, kind as String)
		If !pre || JArray.count(pre) == 0
			Return
		EndIf
	EndIf
	Int mode = 0
	If bark
		mode = 1
	EndIf
	If Quiet(mode)
		Return
	EndIf
	ComputeFree()
	If FollowMask != CandMask || !jCand
		RebuildCand(FollowMask)
	EndIf
	If FreeMask == 0
		Return
	EndIf
	Int bucket = JMap.getObj(jCand, kind as String)
	If !bucket
		Return
	EndIf
	Int n = JArray.count(bucket)
	Int pick = -1
	Int seen = 0
	Int k = 0
	While k < n
		Int t = JArray.getInt(bucket, k)
		Int m = JArray.getInt(jMask, t)
		If Math.LogicalAnd(m, FreeMask) == m
			Bool evOk = True
			Int ev = JArray.getObj(jEv, t)
			If ev
				evOk = Eval(ev) != 0.0
				If kind == K_STATE
					Bool last = JArray.getInt(jStateLast, t) != 0
					JArray.setInt(jStateLast, t, evOk as Int)
					evOk = evOk && !last
				EndIf
			EndIf
			If evOk && Eval(JArray.getObj(jGate, t)) != 0.0
				seen += 1
				If Utility.RandomInt(1, seen) == 1
					pick = t
				EndIf
			EndIf
		EndIf
		k += 1
	EndWhile
	If pick >= 0
		StartTalk(pick, bark)
	EndIf
EndFunction

Function UpdateStateBaseline()
	; keep the 'just became true' memory fresh during the cooldown, so a state that turned true
	; while talks were paused does not fire minutes later
	ComputeFree()
	If FollowMask != CandMask || !jCand
		RebuildCand(FollowMask)
	EndIf
	Int bucket = JMap.getObj(jCand, K_STATE as String)
	If !bucket
		Return
	EndIf
	Int n = JArray.count(bucket)
	Int k = 0
	While k < n
		Int t = JArray.getInt(bucket, k)
		Int m = JArray.getInt(jMask, t)
		If Math.LogicalAnd(m, FreeMask) == m
			Int ev = JArray.getObj(jEv, t)
			If ev
				JArray.setInt(jStateLast, t, (Eval(ev) != 0.0) as Int)
			EndIf
		EndIf
		k += 1
	EndWhile
EndFunction

Function StartTalk(Int t, Bool bark)
	Scene sc = GetF(JArray.getInt(jScene, t)) as Scene
	If !sc
		Return
	EndIf
	Quest q = sc.GetOwningQuest()
	If q && !q.IsRunning()
		q.Start()
		FillAliases(q)
	EndIf
	sc.Start()
	Utility.Wait(0.5)
	If !sc.IsPlaying()
		Return
	EndIf
	CurScene = sc
	CurTalk = t
	MarkPlayed(t)
	Float gh = Utility.GetCurrentGameTime() * 24.0
	StorageUtil.SetFloatValue(Self, "fbt_played:" + JArray.getStr(jTid, t), gh)
	If StorageUtil.GetFloatValue(Self, "fbt_first_talk_day", -1.0) < 0.0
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
	EndIf
	Int pf = JMap.getObj(jPlayFlags, t as String)
	If pf
		Int i = 0
		While i < JArray.count(pf)
			String fl = JArray.getStr(pf, i)
			If StringUtil.GetNthChar(fl, 0) == "#"
				StorageUtil.AdjustIntValue(Self, "fbc_" + StringUtil.Substring(fl, 1), 1)
			Else
				SetFlag(fl, True)
				StorageUtil.SetFloatValue(Self, "fbt_" + fl, gh)
			EndIf
			i += 1
		EndWhile
	EndIf
	Float now = Utility.GetCurrentRealTime()
	If bark
		NextBark = now + 120.0
	Else
		NextAllowed = now + 300.0
	EndIf
EndFunction

; Luna's lines: called from the shared scene fragment script at the start of her phase
Function LunaLine(Scene sc, Int phase)
	Int t = JFormMap.getInt(jSceneMap, sc, -1)
	If t < 0
		Return
	EndIf
	Int lst = JArray.getObj(jLuna, t)
	Int i = 0
	Int n = JArray.count(lst)
	While i < n
		Int e = JArray.getObj(lst, i)
		If JArray.getInt(e, 0) == phase
			Sound s = GetF(JArray.getInt(e, 1)) as Sound
			If s
				s.Play(PlayerRef)
			EndIf
			Debug.Notification("Luna: " + JArray.getStr(e, 2))
			i = n
		EndIf
		i += 1
	EndWhile
EndFunction

; =====================================================================================================
; Quiet rules and Free()
; =====================================================================================================
Bool Function Quiet(Int mode)
	SetBuiltinFlags()
	If mode == 1
		SetFlag("player_in_combat", False)
	ElseIf mode == 2
		SetFlag("menu_dialogue", False)
	EndIf
	Int n = JArray.count(jQuiet)
	Int i = 0
	Bool q = False
	While i < n && !q
		q = Eval(JArray.getObj(jQuiet, i)) != 0.0
		i += 1
	EndWhile
	QuietHit = -1
	If q
		QuietHit = i - 1
	EndIf
	; log only when the blocking rule changes, so the 60-s poll does not flood the log (rules 0-1 are combat/menu: skip)
	If QuietHit != QuietLogged && QuietHit != 0 && QuietHit != 1
		If QuietHit < 0
			Debug.Trace("[FollowerBanter] quiet cleared")
		Else
			Debug.Trace("[FollowerBanter] quiet rule #" + QuietHit)
		EndIf
		QuietLogged = QuietHit
	EndIf
	Return q
EndFunction

Function ComputeFree()
	FreeMask = 0
	FollowMask = 0
	FreeWhy = ""
	String[] names = new String[10]
	names[0] = "Kaidan"
	names[1] = "Gore"
	names[2] = "Val"
	names[3] = "Remi"
	names[4] = "Xelzaz"
	names[5] = "Inigo"
	names[6] = "Lucien"
	names[7] = "Redcap"
	names[8] = "Serana"
	names[9] = "Ashe"
	Int i = 0
	While i < 10
		Actor a = Followers[i]
		If a
			Int fr = JMap.getObj(jFree, names[i])
			; FollowMask = party membership only (the follower's "following" rule). Distance, combat, scenes,
			; sleep and the busy list decide FreeMask. Keeping FollowMask stable means the candidate lists are
			; rebuilt only when someone joins or leaves, not every time a follower wanders off or fights.
			If Eval(JMap.getObj(fr, "following")) != 0.0
				FollowMask += Math.LeftShift(1, i)
				If CommonFree(a)
					Int blist = JMap.getObj(fr, "busy")
					Int b = 0
					Int nb = JArray.count(blist)
					Bool isBusy = False
					While b < nb && !isBusy
						isBusy = Eval(JArray.getObj(blist, b)) != 0.0
						b += 1
					EndWhile
					If !isBusy
						FreeMask += Math.LeftShift(1, i)
						FreeWhy += names[i] + " free; "
					Else
						FreeWhy += names[i] + " busy #" + (b - 1) + "; "
					EndIf
				Else
					FreeWhy += names[i] + " not ready (far, unloaded, scene, combat, sleep or waiting); "
				EndIf
			EndIf
		EndIf
		i += 1
	EndWhile
	SetFlag("serana_following", Math.LogicalAnd(FollowMask, 256) != 0)
	SetFlag("ashe_following", Math.LogicalAnd(FollowMask, 512) != 0)
EndFunction

Bool Function CommonFree(Actor a)
	If a.IsDead() || a.IsDisabled() || !a.Is3DLoaded()
		Return False
	EndIf
	If a.GetCurrentScene() || a.IsInDialogueWithPlayer() || a.GetCombatState() != 0 || a.IsBleedingOut()
		Return False
	EndIf
	If a.GetSleepState() != 0 || a.GetActorValue("WaitingForPlayer") != 0.0
		Return False
	EndIf
	If a.GetWorldSpace() != PlayerRef.GetWorldSpace() || a.GetParentCell() != PlayerRef.GetParentCell() && PlayerRef.IsInInterior()
		Return False
	EndIf
	Return a.GetDistance(PlayerRef) <= 1000.0
EndFunction

; =====================================================================================================
; Flags, counters, built-in states
; =====================================================================================================
Function SetFlag(String nm, Bool on)
	Int was = StorageUtil.GetIntValue(Self, "fbf_" + nm)
	StorageUtil.SetIntValue(Self, "fbf_" + nm, on as Int)
	If on && was == 0
		StorageUtil.SetFloatValue(Self, "fbt_" + nm, Utility.GetCurrentGameTime() * 24.0)
		; 25 Oct: every flag also counts how often it turned on (count("x")) and stamps the poll it turned on (polls_since("x"))
		StorageUtil.SetIntValue(Self, "fbq_" + nm, PollSerial)
		StorageUtil.AdjustIntValue(Self, "fbc_" + nm, 1)
	EndIf
EndFunction

Function SetBuiltinFlags()
	SetFlag("player_in_combat", PlayerRef.IsInCombat())
	SetFlag("menu_dialogue", UI.IsMenuOpen("Dialogue Menu"))
	SetFlag("controls_move_off", !Game.IsMovementControlsEnabled())
	SetFlag("controls_fight_off", !Game.IsFightingControlsEnabled())
	SetFlag("in_water", PO3_SKSEFunctions.IsActorInWater(PlayerRef))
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
EndFunction

Function PollStats()
	; slow built-ins, once per 60 s poll
	Form kwA = Game.GetFormFromFile(0x031DB0, "Campfire.esm")
	Form kwB = Game.GetFormFromFile(0xCCA003, "Update.esm")
	Bool fire = False
	If kwA
		ObjectReference[] r = PO3_SKSEFunctions.FindAllReferencesWithKeyword(PlayerRef, kwA, 700.0, False)
		fire = r.Length > 0
	EndIf
	If !fire && kwB
		ObjectReference[] r2 = PO3_SKSEFunctions.FindAllReferencesWithKeyword(PlayerRef, kwB, 700.0, False)
		fire = r2.Length > 0
	EndIf
	SetFlag("camp_fire_near", fire)
	Faction kids = Game.GetFormFromFile(0x0183A8, "HearthFires.esm") as Faction
	Bool kid = False
	If kids
		Actor[] ks = MiscUtil.ScanCellNPCsByFaction(kids, PlayerRef, 1000.0)
		kid = ks.Length > 0
	EndIf
	SetFlag("kid_near", kid)
	Int fm = 0
	While fm < 10
		If Followers[fm]
			SetFlag("mounted_" + LName(fm), Followers[fm].IsOnMount())
		EndIf
		fm += 1
	EndWhile
	StatEdge("Days Jailed", K_JAILOUT)
	StatEdge("Jail Escapes", K_JAILOUT)
	StatEdge("Total Lifetime Bounty", K_BOUNTY)
	; walking / riding minutes
	Float dx = PlayerRef.GetPositionX() - LastX
	Float dy = PlayerRef.GetPositionY() - LastY
	Moving = dx * dx + dy * dy > 250000.0
	LastX = PlayerRef.GetPositionX()
	LastY = PlayerRef.GetPositionY()
	If Moving && PlayerRef.IsOnMount()
		StorageUtil.AdjustIntValue(Self, "fbc_ride_min", 1)
		StorageUtil.SetIntValue(Self, "fbc_walk_min", 0)
	ElseIf Moving && !PlayerRef.IsInInterior()
		StorageUtil.AdjustIntValue(Self, "fbc_walk_min", 1)
		StorageUtil.SetIntValue(Self, "fbc_ride_min", 0)
	Else
		StorageUtil.SetIntValue(Self, "fbc_walk_min", 0)
		StorageUtil.SetIntValue(Self, "fbc_ride_min", 0)
	EndIf
	; day change resets, morning clears the night-story flag
	Int dayNow = Utility.GetCurrentGameTime() as Int
	If StorageUtil.GetIntValue(Self, "fb_lastday") != dayNow
		StorageUtil.SetIntValue(Self, "fb_lastday", dayNow)
		StorageUtil.SetIntValue(Self, "fbc_lost_talks_today", 0)
	EndIf
	Float hr = (Utility.GetCurrentGameTime() - dayNow) * 24.0
	If hr >= 5.0 && hr < 10.0
		SetFlag("py_night_story_played", False)
	EndIf
	If hr >= 11.0 && hr < 20.0
		SetFlag("slept_at_camp", False)
	EndIf
	; stats: fire STAT when a tracked stat goes up
	Int i = 0
	Int n = JArray.count(jStats)
	While i < n
		String st = JArray.getStr(jStats, i)
		Int v = Game.QueryStat(st)
		Int was = StorageUtil.GetIntValue(Self, "fbs_" + st, -1)
		StorageUtil.SetIntValue(Self, "fbs_" + st, v)
		If was >= 0 && v > was
			FireInner(K_STAT, None, 0.0, st)
		EndIf
		i += 1
	EndWhile
EndFunction

Function RunFlagDefs(Bool eventMode)
	Int n = JArray.count(jFlagDefs)
	Int i = 0
	While i < n
		Int d = JArray.getObj(jFlagDefs, i)
		If (JMap.getInt(d, "ev") == 1) == eventMode
			String nm = JMap.getStr(d, "name")
			If Eval(JMap.getObj(d, "set")) != 0.0
				SetFlag(nm, True)
			Else
				Int cl = JMap.getObj(d, "clear")
				If cl && Eval(cl) != 0.0
					SetFlag(nm, False)
				ElseIf !cl && !eventMode
					SetFlag(nm, False)
				EndIf
			EndIf
		EndIf
		i += 1
	EndWhile
EndFunction

; =====================================================================================================
; Enemy classes (for AFTERFIGHT / COMBAT / KILL)
; =====================================================================================================
String Function ClassesOf(Actor a)
	If !a
		Return "|"
	EndIf
	String out = "|"
	Int ks = JMap.allKeys(jClasses)
	Int i = 0
	Int n = JArray.count(ks)
	While i < n
		String nm = JArray.getStr(ks, i)
		Int lst = JMap.getObj(jClasses, nm)
		Int j = 0
		Bool hit = False
		While j < JArray.count(lst) && !hit
			hit = Matches(a, GetF(JArray.getInt(lst, j)))
			j += 1
		EndWhile
		If hit
			out += nm + "|"
		EndIf
		i += 1
	EndWhile
	; 12 Nov: classes told by the enemy's name (named ranks), and "boss"
	String dn = a.GetDisplayName()
	Int nk = JMap.allKeys(jNameClasses)
	Int ni = 0
	Int nn = JArray.count(nk)
	While ni < nn
		String cn = JArray.getStr(nk, ni)
		Int words = JMap.getObj(jNameClasses, cn)
		Int wj = 0
		Bool nh = False
		While wj < JArray.count(words) && !nh
			nh = StringUtil.Find(dn, JArray.getStr(words, wj)) >= 0
			wj += 1
		EndWhile
		If nh
			out += cn + "|"
		EndIf
		ni += 1
	EndWhile
	If a.GetLevel() >= PlayerRef.GetLevel() + 5 || StringUtil.Find(out, "|draugrboss|") >= 0 || StringUtil.Find(out, "|banditchief|") >= 0 || StringUtil.Find(out, "|necromaster|") >= 0 || StringUtil.Find(out, "|dragonpriest|") >= 0 || StringUtil.Find(out, "|dremoralord|") >= 0
		out += "boss|"
	EndIf
	Return out
EndFunction

Bool Function Matches(Actor a, Form f)
	If !a || !f
		Return False
	EndIf
	Keyword kw = f as Keyword
	If kw
		Return a.HasKeyword(kw) || a.GetRace().HasKeyword(kw)
	EndIf
	Race rc = f as Race
	If rc
		Return a.GetRace() == rc
	EndIf
	Faction fc = f as Faction
	If fc
		Return a.IsInFaction(fc)
	EndIf
	Return False
EndFunction

; =====================================================================================================
; The gate interpreter (stack machine; numbers = compile_gates.py OPS)
; =====================================================================================================
Float Function B(Bool v)
	If v
		Return 1.0
	EndIf
	Return 0.0
EndFunction

Actor Function ActorOf(Int spec)
	If spec >= 0 && spec < 10
		Return Followers[spec]
	ElseIf spec == 10
		Return PlayerRef
	ElseIf spec == 11
		Return LastTarget
	ElseIf spec >= 1000
		Return GetF(spec - 1000) as Actor
	EndIf
	Return None
EndFunction

Float Function Code(Int ci)
	If JArray.getInt(jMemoTick, ci) == Tick
		Return JArray.getFlt(jMemoVal, ci)
	EndIf
	JArray.setInt(jMemoTick, ci, Tick)
	JArray.setFlt(jMemoVal, ci, 0.0)
	Float v = Eval(JArray.getObj(jCodes, ci))
	JArray.setFlt(jMemoVal, ci, v)
	Return v
EndFunction

Bool Function Played(Int t)
	Return StorageUtil.GetIntValue(Self, "fbp_" + JArray.getStr(jTid, t)) != 0
EndFunction

Function MarkPlayed(Int t)
	StorageUtil.SetIntValue(Self, "fbp_" + JArray.getStr(jTid, t), 1)
	If jCand
		Int lst = JMap.getObj(jCand, JArray.getInt(jTrig, t) as String)
		If lst
			Int at = JArray.findInt(lst, t, 0)
			If at >= 0
				JArray.eraseIndex(lst, at)
			EndIf
		EndIf
	EndIf
EndFunction

; candidate lists: per trigger kind, the unplayed talks whose speakers are all in the party right now.
; Rebuilt only when the party changes (or the data file changed), so a poll walks hundreds, not thousands.
Function RebuildCand(Int mask)
	If jCand
		JValue.release(jCand)
	EndIf
	jCand = JValue.retain(JMap.object(), "FollowerBanterKeep")
	Int k = 0
	While k < nTalks
		Int m = JArray.getInt(jMask, k)
		If m != 0 && Math.LogicalAnd(m, mask) == m && !Played(k)
			String tk = JArray.getInt(jTrig, k) as String
			Int lst = JMap.getObj(jCand, tk)
			If !lst
				lst = JArray.object()
				JMap.setObj(jCand, tk, lst)
			EndIf
			JArray.addInt(lst, k)
		EndIf
		k += 1
	EndWhile
	CandMask = mask
	StorageUtil.SetIntValue(Self, "fb_candmask", mask)
EndFunction

Float Function Eval(Int prog)
	If !prog
		Return 1.0
	EndIf
	Float[] s = new Float[48]
	Int sp = 0
	Int pc = 0
	Int n = JArray.count(prog)
	While pc < n
		Int op = JArray.getInt(prog, pc)
		pc += 1
		If op >= 100
			If op == 100
				s[sp - 1] = B(s[sp - 1] == 0.0)
			ElseIf op == 112
				sp -= 2
				s[sp - 1] = B(s[sp - 1] >= s[sp] && s[sp - 1] <= s[sp + 1])
			ElseIf op == 113
				Int cnt = JArray.getInt(prog, pc)
				pc += 1
				sp -= cnt
				Float v = s[sp - 1]
				Bool hit = False
				Int q = 0
				While q < cnt
					hit = hit || v == s[sp + q]
					q += 1
				EndWhile
				s[sp - 1] = B(hit)
			Else
				sp -= 1
				Float a = s[sp - 1]
				Float b2 = s[sp]
				If op == 101
					s[sp - 1] = B(a != 0.0 && b2 != 0.0)
				ElseIf op == 102
					s[sp - 1] = B(a != 0.0 || b2 != 0.0)
				ElseIf op == 103
					s[sp - 1] = B(a == b2)
				ElseIf op == 104
					s[sp - 1] = B(a != b2)
				ElseIf op == 105
					s[sp - 1] = B(a >= b2)
				ElseIf op == 106
					s[sp - 1] = B(a <= b2)
				ElseIf op == 107
					s[sp - 1] = B(a > b2)
				ElseIf op == 108
					s[sp - 1] = B(a < b2)
				ElseIf op == 109
					s[sp - 1] = a + b2
				ElseIf op == 110
					s[sp - 1] = a - b2
				ElseIf op == 111
					s[sp - 1] = a * b2
				EndIf
			EndIf
		Else
			s[sp] = Atom(op, prog, pc)
			pc += ArgCount(op, prog, pc)
			sp += 1
		EndIf
	EndWhile
	If sp < 1
		Return 0.0
	EndIf
	Return s[sp - 1]
EndFunction

; how many array slots follow each atom op
Int Function ArgCount(Int op, Int prog, Int pc)
	If op == 1 || op == 3 || op == 4 || op == 5 || op == 6 || op == 9 || op == 10 || op == 11 || op == 12 || op == 13 || op == 14
		Return 1
	ElseIf op == 2 || op == 7 || op == 8 || op == 17 || op == 18 || op == 19 || op == 23 || op == 24 || op == 25 || op == 26
		Return 2
	ElseIf op == 57 || op == 58 || op == 52 || op == 60
		Return 2
	ElseIf op == 20 || op == 21 || op == 22 || op == 31 || op == 43 || op == 44 || op == 45 || op == 46 || op == 47 || op == 48 || op == 65
		Return 1
	ElseIf op == 51 || op == 53 || op == 54 || op == 55 || op == 59 || op == 63
		Return 1
	ElseIf op == 50
		Return 2 + JArray.getInt(prog, pc + 1)
	EndIf
	Return 0
EndFunction

Float Function Atom(Int op, Int prog, Int pc)
	If op == 1
		Return JArray.getFlt(prog, pc)
	ElseIf op == 48
		Return Code(JArray.getInt(prog, pc))
	ElseIf op == 47
		Int t = JArray.getInt(prog, pc)
		If Played(t) || ChainSafe(t)
			Return 1.0
		EndIf
		String wk = "fbw_" + JArray.getStr(jTid, t)
		Float first = StorageUtil.GetFloatValue(Self, wk, -1.0)
		Float gh = Utility.GetCurrentGameTime() * 24.0
		If first < 0.0
			StorageUtil.SetFloatValue(Self, wk, gh)
			Return 0.0
		EndIf
		Return B(gh - first >= 240.0)
	ElseIf op == 44
		Return StorageUtil.GetIntValue(Self, "fbf_" + JArray.getStr(prog, pc)) as Float
	ElseIf op == 45
		String cn = JArray.getStr(prog, pc)
		If StringUtil.Find(cn, "stat:") == 0
			Return Game.QueryStat(StatName(StringUtil.Substring(cn, 5))) as Float
		EndIf
		Return StorageUtil.GetIntValue(Self, "fbc_" + cn) as Float
	ElseIf op == 46
		Float at = StorageUtil.GetFloatValue(Self, "fbt_" + JArray.getStr(prog, pc), -1.0)
		If at < 0.0
			Return -1.0
		EndIf
		Return Utility.GetCurrentGameTime() * 24.0 - at
	ElseIf op == 65
		; polls_since("flag"): 60-s polls since the flag last turned on; -1 = never (PollSerial is never reset, unlike PollCount)
		Int ps65 = StorageUtil.GetIntValue(Self, "fbq_" + JArray.getStr(prog, pc), -1)
		If ps65 < 0
			Return -1.0
		EndIf
		Return (PollSerial - ps65) as Float
	ElseIf op == 64
		Return 1.0
	ElseIf op == 49
		Return 0.0
	ElseIf op == 2
		Quest q = GetF(JArray.getInt(prog, pc)) as Quest
		Return B(q && q.GetStageDone(JArray.getFlt(prog, pc + 1) as Int))
	ElseIf op == 3
		Quest q3 = GetF(JArray.getInt(prog, pc)) as Quest
		If q3
			Return q3.GetStage() as Float
		EndIf
		Return -1.0
	ElseIf op == 4
		Quest q4 = GetF(JArray.getInt(prog, pc)) as Quest
		Return B(q4 && q4.IsRunning())
	ElseIf op == 5
		Quest q5 = GetF(JArray.getInt(prog, pc)) as Quest
		Return B(q5 && q5.IsCompleted())
	ElseIf op == 57
		Quest q57 = GetF(JArray.getInt(prog, pc)) as Quest
		Return B(q57 && q57.IsObjectiveDisplayed(JArray.getFlt(prog, pc + 1) as Int))
	ElseIf op == 58
		Quest q58 = GetF(JArray.getInt(prog, pc)) as Quest
		Return B(q58 && q58.IsObjectiveCompleted(JArray.getFlt(prog, pc + 1) as Int))
	ElseIf op == 6
		GlobalVariable g = GetF(JArray.getInt(prog, pc)) as GlobalVariable
		If g
			Return g.GetValue()
		EndIf
		Return -9999.0
	ElseIf op == 7 || op == 8
		Actor a7 = ActorOf(JArray.getInt(prog, pc))
		Faction f7 = GetF(JArray.getInt(prog, pc + 1)) as Faction
		If !a7 || !f7
			If op == 7
				Return -2.0
			EndIf
			Return 0.0
		EndIf
		If op == 7
			Return a7.GetFactionRank(f7) as Float
		EndIf
		Return B(a7.IsInFaction(f7))
	ElseIf op == 9
		Int spec = JArray.getInt(prog, pc)
		Actor a9 = ActorOf(spec)
		If a9
			Return B(a9.IsDead())
		EndIf
		ActorBase ab = GetF(spec - 1000) as ActorBase
		Return B(ab && ab.GetDeadCount() > 0)
	ElseIf op == 10
		ObjectReference r10 = GetF(JArray.getInt(prog, pc)) as ObjectReference
		Return B(r10 && r10.IsDisabled())
	ElseIf op == 11
		Location l11 = GetF(JArray.getInt(prog, pc)) as Location
		Return B(l11 && PlayerRef.IsInLocation(l11))
	ElseIf op == 12
		Keyword k12 = GetF(JArray.getInt(prog, pc)) as Keyword
		Location cur = PlayerRef.GetCurrentLocation()
		Bool hit = False
		Int guard = 0
		While k12 && cur && !hit && guard < 8
			hit = cur.HasKeyword(k12)
			cur = PO3_SKSEFunctions.GetParentLocation(cur)
			guard += 1
		EndWhile
		Return B(hit)
	ElseIf op == 13
		Return B(PlayerRef.GetWorldSpace() == GetF(JArray.getInt(prog, pc)) as WorldSpace && PlayerRef.GetWorldSpace())
	ElseIf op == 14
		Return B(PlayerRef.GetParentCell() == GetF(JArray.getInt(prog, pc)) as Cell)
	ElseIf op == 15
		Return B(PlayerRef.IsInInterior())
	ElseIf op == 16
		Return B(!PlayerRef.IsInInterior())
	ElseIf op == 17
		ObjectReference r17 = GetF(JArray.getInt(prog, pc)) as ObjectReference
		Return B(r17 && r17.Is3DLoaded() && PlayerRef.GetDistance(r17) <= JArray.getFlt(prog, pc + 1))
	ElseIf op == 18 || op == 19
		Return B(NearScan(op, GetF(JArray.getInt(prog, pc)), JArray.getFlt(prog, pc + 1)))
	ElseIf op == 20
		Return B(Math.LogicalAnd(FollowMask, Math.LeftShift(1, JArray.getInt(prog, pc))) != 0)
	ElseIf op == 55
		Actor a55 = ActorOf(JArray.getInt(prog, pc))
		Return B(a55 && a55.IsPlayerTeammate())
	ElseIf op == 21
		Form f21 = GetF(JArray.getInt(prog, pc))
		If f21
			Return PlayerRef.GetItemCount(f21) as Float
		EndIf
		Return 0.0
	ElseIf op == 22
		Form f22 = GetF(JArray.getInt(prog, pc))
		Return B(f22 && PlayerRef.HasSpell(f22))
	ElseIf op == 23
		Actor a23 = ActorOf(JArray.getInt(prog, pc))
		Keyword k23 = GetF(JArray.getInt(prog, pc + 1)) as Keyword
		Return B(a23 && k23 && (a23.HasKeyword(k23) || a23.WornHasKeyword(k23)))
	ElseIf op == 24
		Actor a24 = ActorOf(JArray.getInt(prog, pc))
		Return B(a24 && a24.GetRace() == GetF(JArray.getInt(prog, pc + 1)) as Race)
	ElseIf op == 25 || op == 26
		Actor a25 = ActorOf(JArray.getInt(prog, pc))
		If !a25
			Return 0.0
		EndIf
		If op == 25
			Return a25.GetActorValue(JArray.getStr(prog, pc + 1))
		EndIf
		Return a25.GetActorValuePercentage(JArray.getStr(prog, pc + 1))
	ElseIf op >= 27 && op <= 30
		Weather w = Weather.GetCurrentWeather()
		If !w || PlayerRef.IsInInterior()
			Return 0.0
		EndIf
		Int cls = w.GetClassification()
		If op == 27
			Return B(cls == 2)
		ElseIf op == 28
			Return B(cls == 3)
		ElseIf op == 29
			Return B(cls == 0)
		EndIf
		Return B(cls == 1)
	ElseIf op == 31
		Return B(Weather.GetCurrentWeather() == GetF(JArray.getInt(prog, pc)) as Weather)
	ElseIf op == 32
		Weather w32 = Weather.GetCurrentWeather()
		If w32
			Return PO3_SKSEFunctions.GetWindSpeedAsFloat(w32)
		EndIf
		Return 0.0
	ElseIf op == 33
		Float gt = Utility.GetCurrentGameTime()
		Return (gt - (gt as Int)) * 24.0
	ElseIf op == 34
		Return (Game.GetFormFromFile(0x36, "Skyrim.esm") as GlobalVariable).GetValue()
	ElseIf op == 35
		Return (Game.GetFormFromFile(0x37, "Skyrim.esm") as GlobalVariable).GetValue()
	ElseIf op == 36
		Return B(PlayerRef.IsSneaking())
	ElseIf op == 37
		Return B(PlayerRef.IsOnMount())
	ElseIf op == 38
		Return B(PlayerRef.IsSwimming())
	ElseIf op == 39
		Return B(PlayerRef.GetSleepState() != 0)
	ElseIf op == 40
		Keyword vk = Game.GetFormFromFile(0x0A82BB, "Skyrim.esm") as Keyword
		Return B(PlayerRef.HasKeyword(vk) || PlayerRef.GetRace().HasKeyword(vk))
	ElseIf op == 41
		Return B(PlayerRef.GetRace() == Game.GetFormFromFile(0x0CDD84, "Skyrim.esm") as Race)
	ElseIf op == 42
		Return PlayerRef.GetLevel() as Float
	ElseIf op == 43
		String pn = JArray.getStr(prog, pc)
		Return B(Game.GetModByName(pn) != 255 || Game.GetLightModByName(pn) != 65535)
	ElseIf op == 50
		Return B(OnMatch(prog, pc))
	ElseIf op == 51
		Actor a51 = ActorOf(JArray.getInt(prog, pc))
		Return B(a51 && a51.GetCurrentScene())
	ElseIf op == 52
		Actor a52 = ActorOf(JArray.getInt(prog, pc))
		Return B(a52 && a52.GetCurrentPackage() == GetF(JArray.getInt(prog, pc + 1)) as Package)
	ElseIf op == 53
		; restrained(A): Papyrus has no GetRestrained; Kaidan's shackled start is already outside his "following" rule
		Return 0.0
	ElseIf op == 54
		Actor a54 = ActorOf(JArray.getInt(prog, pc))
		Return B(a54 && a54.GetSitState() >= 3)
	ElseIf op == 59
		Form f59 = GetF(JArray.getInt(prog, pc))
		Return B(f59 && PlayerRef.IsEquipped(f59))
	ElseIf op == 60
		Actor a60 = ActorOf(JArray.getInt(prog, pc))
		Return B(a60 && StringUtil.Find(a60.GetDisplayName(), JArray.getStr(prog, pc + 1)) >= 0)
	ElseIf op == 61
		Return B(LastTarget && LastTarget.GetLevel() >= PlayerRef.GetLevel() + 5)
	ElseIf op == 62
		Return B(Moving)
	ElseIf op == 63
		MagicEffect m63 = GetF(JArray.getInt(prog, pc)) as MagicEffect
		Return B(m63 && PlayerRef.HasMagicEffect(m63))
	EndIf
	Return 0.0
EndFunction

; "dragon souls collected" -> "Dragon Souls Collected": the gate compiler lower-cases names, Game.QueryStat wants Title Case
String Function StatName(String lower)
	String[] parts = StringUtil.Split(lower, " ")
	String built = ""
	Int i = 0
	While i < parts.Length
		String w = parts[i]
		If StringUtil.GetLength(w) > 0
			Int o = StringUtil.AsOrd(StringUtil.GetNthChar(w, 0))
			If o >= 97 && o <= 122
				w = StringUtil.AsChar(o - 32) + StringUtil.Substring(w, 1)
			EndIf
		EndIf
		If i > 0
			built += " "
		EndIf
		built += w
		i += 1
	EndWhile
	Return built
EndFunction

; chain safety: a chained talk unblocks when every speaker of its predecessor is missing or dead
Bool Function ChainSafe(Int t)
	Int m = JArray.getInt(jMask, t)
	Int i = 0
	While i < 10
		If Math.LogicalAnd(m, Math.LeftShift(1, i)) != 0
			If Followers[i] && !Followers[i].IsDead()
				Return False
			EndIf
		EndIf
		i += 1
	EndWhile
	Return m != 0
EndFunction

Bool Function NearScan(Int op, Form f, Float d)
	If !f
		Return False
	EndIf
	Actor[] near = MiscUtil.ScanCellNPCs(PlayerRef, d)
	Int i = 0
	While i < near.Length
		Actor a = near[i]
		If a && a != PlayerRef
			If op == 18
				If a.GetActorBase() == f || a.GetLeveledActorBase() == f || a == f
					Return True
				EndIf
			ElseIf Matches(a, f)
				Return True
			EndIf
		EndIf
		i += 1
	EndWhile
	Return False
EndFunction

Bool Function OnMatch(Int prog, Int pc)
	Int kind = JArray.getInt(prog, pc)
	Int n = JArray.getInt(prog, pc + 1)
	If kind != CtxKind
		Return False
	EndIf
	If n == 0
		Return True
	EndIf
	Int i = 0
	While i < n
		Int at = pc + 2 + i
		Int vt = JArray.valueType(prog, at)
		If vt == 6
			String s = JArray.getStr(prog, at)
			If CtxStr == s || StringUtil.Find(CtxStr, "|" + s + "|") >= 0
				Return True
			EndIf
		ElseIf vt == 2
			Form f = GetF(JArray.getInt(prog, at))
			If f && ArgFormMatch(kind, f)
				Return True
			EndIf
		EndIf
		i += 1
	EndWhile
	Return False
EndFunction

Bool Function ArgFormMatch(Int kind, Form f)
	If kind == K_LOCCHANGE
		Return PlayerRef.IsInLocation(f as Location)
	ElseIf kind == K_LEAVELOC
		Location old = CtxForm as Location
		Location tgt = f as Location
		Return old && tgt && (old == tgt || old.IsChild(tgt)) && !PlayerRef.IsInLocation(tgt)
	ElseIf kind == K_AFTERFIGHT || kind == K_COMBAT || kind == K_KILL
		Return Matches(LastTarget, f)
	EndIf
	If f == CtxForm
		Return True
	EndIf
	FormList fl = f as FormList
	If fl && CtxForm
		Return fl.HasForm(CtxForm)
	EndIf
	Actor ca = CtxForm as Actor
	If ca
		Return ca.GetActorBase() == f || ca.GetLeveledActorBase() == f
	EndIf
	Return False
EndFunction

; =====================================================================================================
; Engine hooks on the quest itself
; =====================================================================================================
Event OnPlayerShoutAttack(Shout akShout)
	Fire(K_SHOUT, akShout, 0.0, "")
EndEvent

String Function SkillName(Int aiSkill)
	Int i = aiSkill
	If i >= 6
		i -= 6
	EndIf
	If i >= 0 && i < JArray.count(jSkills)
		Return JArray.getStr(jSkills, i)
	EndIf
	Return ""
EndFunction

; =====================================================================================================
; "What does everyone think?" (TRIGGERS.md section 7)
; =====================================================================================================
Int AskPick = -1

; 11 Nov: the resting answer is NOTHING NEW (1), never NOT NOW (0). The global starts at 0 in the plugin and the
; work below takes seconds, so a quick click used to read 0 and play a danger line in a quiet inn.
Function AskRest()
	If !jRoot
		Return
	EndIf
	GlobalVariable st = GetF(JMap.getInt(JMap.getObj(jRoot, "ask"), "state")) as GlobalVariable
	If st
		st.SetValue(1.0)
	EndIf
EndFunction

; called when the dialogue menu opens on one of our followers: decides which answer group can play
Function AskPrepare(Actor who)
	If !jRoot || !who
		Return
	EndIf
	Int fi = Followers.Find(who)
	If fi < 0
		Return
	EndIf
	Int ask = JMap.getObj(jRoot, "ask")
	GlobalVariable st = GetF(JMap.getInt(ask, "state")) as GlobalVariable
	GlobalVariable kt = GetF(JMap.getInt(ask, "ktog")) as GlobalVariable
	GlobalVariable ah = GetF(JMap.getInt(ask, "ashe")) as GlobalVariable
	Float t0 = Utility.GetCurrentRealTime()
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
	CtxKind = K_STATE
	CtxForm = None
	CtxStr = ""
	Tick += 1
	kt.SetValue(Code(JMap.getInt(ask, "code_ktog")))
	ah.SetValue(Code(JMap.getInt(ask, "code_ashe")))
	If Quiet(2)
		st.SetValue(0.0)
		Debug.Trace("[FollowerBanter] ask " + FName(fi) + ": not now, quiet rule #" + QuietHit + " (" + (Utility.GetCurrentRealTime() - t0) + " s)")
		Return
	EndIf
	ComputeFree()
	Int me = Math.LeftShift(1, fi)
	Int fr = JMap.getObj(jFree, FName(fi))
	; not following / nobody else free are not danger: answer with a NOTHING NEW line, not a NOT NOW one
	If Eval(JMap.getObj(fr, "following")) == 0.0
		st.SetValue(1.0)
		Debug.Trace("[FollowerBanter] ask " + FName(fi) + ": nothing new, not counted as following")
		Return
	EndIf
	FollowMask = Math.LogicalOr(FollowMask, me)
	Int mask = Math.LogicalOr(FreeMask, me)
	If mask == me
		st.SetValue(1.0)
		Debug.Trace("[FollowerBanter] ask " + FName(fi) + ": nothing new, nobody else free - " + FreeWhy)
		Return
	EndIf
	If FollowMask != CandMask || !jCand
		RebuildCand(FollowMask)
	EndIf
	AskPick = AskFind(K_STATE, me, mask)
	If AskPick < 0
		CtxKind = K_LOCCHANGE
		AskPick = AskFind(K_LOCCHANGE, me, mask)
		CtxKind = K_STATE
	EndIf
	If AskPick < 0
		AskPick = AskFind(K_TIMER, me, mask)
	EndIf
	If AskPick >= 0
		st.SetValue(2.0)
		Debug.Trace("[FollowerBanter] ask " + FName(fi) + ": picked talk " + AskPick + " (" + (Utility.GetCurrentRealTime() - t0) + " s)")
	Else
		st.SetValue(1.0)
		Debug.Trace("[FollowerBanter] ask " + FName(fi) + ": nothing new (" + (Utility.GetCurrentRealTime() - t0) + " s) - " + FreeWhy)
	EndIf
EndFunction

Int Function AskFind(Int kind, Int me, Int mask)
	Int bucket = JMap.getObj(jCand, kind as String)
	If !bucket
		Return -1
	EndIf
	Int n = JArray.count(bucket)
	Int pick = -1
	Int seen = 0
	Int k = 0
	While k < n
		Int t = JArray.getInt(bucket, k)
		Int m = JArray.getInt(jMask, t)
		If Math.LogicalAnd(m, me) != 0 && Math.LogicalAnd(m, mask) == m
			Int ev = JArray.getObj(jEv, t)
			If (!ev || Eval(ev) != 0.0) && Eval(JArray.getObj(jGate, t)) != 0.0
				seen += 1
				If Utility.RandomInt(1, seen) == 1
					pick = t
				EndIf
			EndIf
		EndIf
		k += 1
	EndWhile
	Return pick
EndFunction

; called from the answer line's end fragment
Function AskAnswered()
	If AskPick < 0
		Return
	EndIf
	Int t = AskPick
	AskPick = -1
	AskRest()
	Utility.Wait(1.0)
	If Acquire()
		StartTalk(t, False)
		PollCount = 0
		Busy = False
	EndIf
EndFunction

String Function FName(Int i)
	If i == 0
		Return "Kaidan"
	ElseIf i == 1
		Return "Gore"
	ElseIf i == 2
		Return "Val"
	ElseIf i == 3
		Return "Remi"
	ElseIf i == 4
		Return "Xelzaz"
	ElseIf i == 5
		Return "Inigo"
	ElseIf i == 6
		Return "Lucien"
	ElseIf i == 7
		Return "Redcap"
	ElseIf i == 8
		Return "Serana"
	EndIf
	Return "Ashe"
EndFunction


; =====================================================================================================
; Combat moments (12 Nov). The talk files read flag("moment:<name>"); nothing set them.
; FB_PlayerAlias calls CombatBegin() when a fight starts, CombatTick() every 3 s of the fight,
; KillMoments() on every kill and Moment() from spell casts. All flags clear at the next fight's start.
; Not detectable without hit events (left silent): spell/fire misses, friendly hits, arrow hits, traps,
; enemy shouts / swarm / steam / animal call, cliff.
; =====================================================================================================
String MomentList = "|"
Bool MomentNew
Bool MomentBark
Float FightMinHp
Int FightMaxFoes
Float FightAloneAt
Float FightBossMin
Int FightWraiths

Function Moment(String nm)
	If StorageUtil.GetIntValue(Self, "fbf_moment:" + nm) == 0
		SetFlag("moment:" + nm, True)
		MomentList += nm + "|"
		MomentNew = True
	EndIf
EndFunction

Function CombatBegin()
	If !jRoot || Booting
		Return
	EndIf
	String[] old = StringUtil.Split(MomentList, "|")
	Int i = 0
	While i < old.Length
		If old[i] != ""
			SetFlag("moment:" + old[i], False)
		EndIf
		i += 1
	EndWhile
	MomentList = "|"
	MomentNew = False
	FightMinHp = 1.0
	FightMaxFoes = 0
	FightAloneAt = 0.0
	FightBossMin = 1.0
	FightWraiths = 0
	; caught with weapons away = ambushed
	If !PlayerRef.IsWeaponDrawn() && !PlayerRef.IsSneaking()
		Moment("ambush")
	EndIf
EndFunction

Bool Function InClass(Actor a, String cls)
	Int lst = JMap.getObj(jClasses, cls)
	Int j = 0
	Int n = JArray.count(lst)
	While j < n
		If Matches(a, GetF(JArray.getInt(lst, j)))
			Return True
		EndIf
		j += 1
	EndWhile
	Return False
EndFunction

Bool Function BackToBack(Actor a, Actor b)
	If !a || !b || !a.Is3DLoaded() || !b.Is3DLoaded() || !a.IsInCombat() || !b.IsInCombat()
		Return False
	EndIf
	If a.GetDistance(b) > 220.0
		Return False
	EndIf
	Float d = Math.Abs(a.GetAngleZ() - b.GetAngleZ())
	If d > 180.0
		d = 360.0 - d
	EndIf
	Return d >= 130.0
EndFunction

Bool Function IsCasting(Actor a)
	Return a.GetAnimationVariableBool("IsCastingRight") || a.GetAnimationVariableBool("IsCastingLeft") || a.GetAnimationVariableBool("IsCastingDual")
EndFunction

Bool Function InFight(Int i)
	Actor a = Followers[i]
	Return a && a.Is3DLoaded() && !a.IsDead() && a.IsPlayerTeammate()
EndFunction

; returns True when this tick turned a new moment on
Bool Function CombatTick(Int ticks)
	If !jRoot || Booting
		Return False
	EndIf
	MomentNew = False
	Float now = Utility.GetCurrentRealTime()
	Float hp = PlayerRef.GetActorValuePercentage("Health")
	If hp < FightMinHp
		FightMinHp = hp
	EndIf
	If hp < 0.5
		Moment("player_below_half")
	EndIf
	If hp < 0.25
		Moment("player_below_quarter")
		Moment("hardfight")
	EndIf
	If ticks >= 20
		Moment("combat_lasted_60_s_or_more")
		Moment("hardfight")
	EndIf
	If PlayerRef.IsSwimming() || PO3_SKSEFunctions.IsActorInWater(PlayerRef)
		Moment("water")
	EndIf
	If PlayerRef.GetLightLevel() < 25.0
		Moment("dark")
	EndIf
	Keyword ward = Game.GetFormFromFile(0x01EA69, "Skyrim.esm") as Keyword
	If ward && PlayerRef.HasEffectKeyword(ward)
		Moment("player_holding_a_ward")
	EndIf
	Weather w = Weather.GetCurrentWeather()
	If w && !PlayerRef.IsInInterior() && w.GetClassification() == 3
		Moment("in_the_cold")
	EndIf

	; ---- the enemy side
	Actor[] foes = PO3_SKSEFunctions.GetCombatTargets(PlayerRef)
	Int alive = 0
	Int witches = 0
	Int wisps = 0
	Int f = 0
	While f < foes.Length
		Actor e = foes[f]
		If e && !e.IsDead()
			alive += 1
			If InClass(e, "witch") || InClass(e, "hagraven")
				witches += 1
			EndIf
			If InClass(e, "wisp")
				wisps += 1
			EndIf
		EndIf
		f += 1
	EndWhile
	If alive > FightMaxFoes
		FightMaxFoes = alive
	EndIf
	If witches >= 2
		Moment("2_witch_hagraven_hostiles")
	EndIf
	If wisps >= 2
		Moment("wispmother_splits_into_copies")
	EndIf
	If alive == 1 && FightMaxFoes >= 3
		Moment("last")
		If FightAloneAt == 0.0
			FightAloneAt = now
		ElseIf now - FightAloneAt >= 20.0
			Moment("last_happened_and_that_enemy_survived_20_s_or_more")
		EndIf
	EndIf
	If hp < 0.3 && alive >= 2
		Moment("retreat")
	EndIf
	Actor tgt = PlayerRef.GetCombatTarget()
	If !tgt
		tgt = LastTarget
	EndIf
	If tgt && !tgt.IsDead() && tgt.Is3DLoaded()
		Float tp = tgt.GetActorValuePercentage("Health")
		If tp < 0.5
			Moment("phase")
		EndIf
		If tp < FightBossMin
			FightBossMin = tp
		EndIf
		If FightBossMin < 0.35 && tp > FightBossMin + 0.2
			Moment("phase_second_wind")
		EndIf
		If tgt.GetActorValue("Invisibility") > 0.0
			Moment("goes_invisible")
		EndIf
		If tgt.IsCommandedActor()
			Moment("someone_summoned_it")
		EndIf
		Actor[] cm = PO3_SKSEFunctions.GetCommandedActors(tgt)
		If cm.Length > 0
			Moment("target_has_a_summon")
			Moment("keeps_raising_the_dead")
		EndIf
		If ward && tgt.HasEffectKeyword(ward)
			Moment("has_a_ward_up")
		EndIf
		Race tr = tgt.GetRace()
		If tr == Game.GetFormFromFile(0x0131FB, "Skyrim.esm") as Race
			Moment("hagravenrace_target")
		ElseIf tr == Game.GetFormFromFile(0x013208, "Skyrim.esm") as Race
			Moment("wispmotherrace_target")
			Moment("wispmotherrace")
		EndIf
		If PlayerRef.GetPositionZ() - tgt.GetPositionZ() > 250.0
			Moment("highground")
		EndIf
	EndIf

	; ---- the party
	Int i = 0
	While i < 10
		If InFight(i)
			Actor a = Followers[i]
			If a.GetAnimationVariableBool("IsBlocking")
				Moment("block_" + LName(i))
			EndIf
			If PO3_SKSEFunctions.GetActorKnockState(a) != 0 || a.IsBleedingOut()
				Moment("knockdown_" + LName(i))
			EndIf
			If PO3_SKSEFunctions.HasMagicEffectWithArchetype(a, "Demoralize")
				Moment("fear_" + LName(i))
			EndIf
			If i == 0 && a.GetActorValuePercentage("Health") < 0.95
				Moment("kaidan_was_hit")
			EndIf
			If i == 6
				Actor[] lc = PO3_SKSEFunctions.GetCommandedActors(a)
				If lc.Length > 0
					Moment("lucien_summons")
				EndIf
				If IsCasting(a)
					Keyword kFire = Game.GetFormFromFile(0x01CEAD, "Skyrim.esm") as Keyword
					Keyword kFrost = Game.GetFormFromFile(0x01CEAE, "Skyrim.esm") as Keyword
					Spell ls = a.GetEquippedSpell(1)
					If !ls
						ls = a.GetEquippedSpell(0)
					EndIf
					If ls && ls.HasKeyword(kFire)
						Moment("lucien_casts_a_fire_spell")
					ElseIf ls && ls.HasKeyword(kFrost)
						Moment("lucien_casts_a_frost_spell")
					EndIf
				EndIf
			EndIf
			If i == 8 && IsCasting(a)
				Spell ss = a.GetEquippedSpell(1)
				If !ss
					ss = a.GetEquippedSpell(0)
				EndIf
				If ss && StringUtil.Find(ss.GetName(), "Drain") >= 0
					Moment("serana_casting_vampiric_drain_on_a_hostile")
				EndIf
			EndIf
		EndIf
		i += 1
	EndWhile
	If InFight(0) && InFight(1) && BackToBack(Followers[0], Followers[1])
		Moment("backtoback_kaidan_gore")
	EndIf
	If InFight(2) && InFight(3) && BackToBack(Followers[2], Followers[3])
		Moment("backtoback_val_remi")
	EndIf
	If InFight(5) && InFight(4) && BackToBack(Followers[5], Followers[4])
		Moment("backtoback_inigo_xelzaz")
	EndIf
	If InFight(6) && BackToBack(Followers[6], PlayerRef)
		Moment("backtoback_lucien_player")
	EndIf
	If InFight(0) && InFight(1)
		Actor kt = Followers[0].GetCombatTarget()
		If kt && kt == Followers[1].GetCombatTarget() && Followers[0].GetDistance(kt) < 300.0 && Followers[1].GetDistance(kt) < 300.0
			Moment("kaidan_and_gore_both_hit_the_same_target_within_1_")
		EndIf
	EndIf
	Return MomentNew
EndFunction

Function KillMoments(Actor victim, Actor killer)
	If !jRoot || Booting || !victim
		Return
	EndIf
	MomentNew = False
	If StringUtil.Find(victim.GetDisplayName(), "Briarheart") >= 0
		Moment("a_briarheart_died_this_fight")
	EndIf
	If victim.GetRace() == Game.GetFormFromFile(0x0131FE, "Skyrim.esm") as Race
		FightWraiths += 1
		If FightWraiths >= 2
			Moment("2_ice_wraiths_this_fight")
		EndIf
	EndIf
	Int ki = -1
	If killer
		ki = Followers.Find(killer)
	EndIf
	If ki == 6
		Moment("lucien_got_a_kill")
	EndIf
	If ki == 7 && InFight(1) && Followers[1].GetCombatTarget() == victim
		Moment("steal_redcap_gore_s_target")
	EndIf
	If ki == 2 && InFight(3) && Followers[3].GetCombatTarget() == victim
		Moment("steal_val_remi_s_target")
	EndIf
	If ki == 0 && InFight(5) && Followers[5].GetCombatTarget() == victim
		Moment("steal_kaidan_inigo_s_target")
	EndIf
	If killer == PlayerRef && InFight(8) && Followers[8].GetCombatTarget() == victim
		Moment("steal_player_serana_s_target")
	EndIf
	If ki == 2 && InFight(0) && victim.GetDistance(Followers[0]) < 350.0
		Moment("val_s_bolt_kills_an_enemy_next_to_kaidan")
	EndIf
	MomentFlush()
EndFunction

; a new moment gets its own bark chance
Function MomentFlush()
	If !MomentNew
		Return
	EndIf
	MomentNew = False
	MomentBark = True
	Fire(K_COMBAT, LastTarget, 0.0, LastClasses)
	MomentBark = False
EndFunction
