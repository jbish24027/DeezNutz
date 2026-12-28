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
; ---- 12 Nov speed pass ----
Int jEvG
Int jEvP
Int jMeet
Int jGTick
Int jGVal
Int jGLast
Int jGSince
Int jSeen
Int jSG
Int jSGList
Int SGMask = -2
Int SGCursor
Int jQLive
Int jQRule
Int jQPure
Int jQRest
Int jQQuests
Int jQQRules
Int jQQDone
Int jQRun
Int jQStage
Int jQVerd
Int jQTrue
Int QCursor
Int QSweepLeft = -1
Int[] ArgN
Int LocTick = -1
Location[] LocChain
Int LocN
WorldSpace PWorld
Cell PCell
Bool PInterior
Int FlagsTick = -1
Int FollowCache
Int BusyCache
Int[] BusyRule
Bool PartyReady
Int PartyCursor
Int[] AskPool
Int AskCursor
Bool AskWaiting
Float YieldSecs
String AcqWhy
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
; 2026-12-10: when the current talk started and whether it is a fight line, so a talk that never ends can be stopped
Float CurSceneStart = 0.0
Bool CurSceneBark = False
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
	; 12 Nov speed pass: the one full read of every watched quest and busy list happens here, during the load,
	; so the first poll / event / ask does not have to pay for it
	QuietRefresh(0.0)
	PartyRefresh(0.0)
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
	; 12 Nov speed pass: event groups, quiet/quest index, caches (all rebuilt on every load)
	jEvG = JMap.getObj(t, "evg")
	jEvP = JMap.getObj(jRoot, "evp")
	jMeet = JMap.getObj(jRoot, "meet")
	Int ng = JArray.count(jEvP)
	jGTick = JValue.retain(JArray.objectWithSize(ng), "FollowerBanter")
	jGVal = JValue.retain(JArray.objectWithSize(ng), "FollowerBanter")
	jGLast = JValue.retain(JArray.objectWithSize(ng), "FollowerBanter")
	jGSince = JValue.retain(JArray.objectWithSize(ng), "FollowerBanter")
	jSeen = JValue.retain(JArray.objectWithSize(nTalks), "FollowerBanter")
	jSG = 0
	jSGList = 0
	SGMask = -2
	SGCursor = 0
	Int qx = JMap.getObj(jRoot, "qx")
	jQLive = JMap.getObj(qx, "live")
	jQRule = JMap.getObj(qx, "rule")
	jQPure = JMap.getObj(qx, "pure")
	jQRest = JMap.getObj(qx, "rest")
	jQQuests = JMap.getObj(qx, "quests")
	jQQRules = JMap.getObj(qx, "qrules")
	jQQDone = JMap.getObj(qx, "qdone")
	Int nq = JArray.count(jQQuests)
	jQRun = JValue.retain(JArray.objectWithSize(nq), "FollowerBanter")
	jQStage = JValue.retain(JArray.objectWithSize(nq), "FollowerBanter")
	jQVerd = JValue.retain(JArray.objectWithSize(JArray.count(jQRule)), "FollowerBanter")
	jQTrue = JValue.retain(JArray.object(), "FollowerBanter")
	QCursor = 0
	QSweepLeft = nq
	PartyReady = False
	PartyCursor = 0
	FollowCache = 0
	BusyCache = 0
	BusyRule = new Int[13]
	AskPool = new Int[26]
	Int ap = 0
	While ap < 26
		AskPool[ap] = -1
		ap += 1
	EndWhile
	AskCursor = 0
	AskWaiting = False
	LocChain = new Location[8]
	LocTick = -1
	FlagsTick = -1
	InitArgN()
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
	; slots 0-9 = the first ten, 10 and 11 stay empty (10 = player, 11 = target in the data), 12 = Auri (20 Dec 2026)
	Followers = new Actor[13]
	String[] names = new String[13]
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
	names[12] = "Auri"
	Int fol = JMap.getObj(jRoot, "followers")
	Int i = 0
	While i < 13
		If names[i] != ""
			Int f = JMap.getObj(fol, names[i])
			If f
				Followers[i] = GetF(JMap.getInt(f, "ref", -1)) as Actor
			EndIf
		EndIf
		i += 1
	EndWhile
EndFunction

Function StartContentQuests()
	Int rmask = 0
	Int f = 0
	While f < 13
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
			; a save made before Auri joined still holds the quest's old alias list: restart it so her slot exists
			aq.Stop()
			Float w = 0.0
			While aq.IsRunning() && w < 5.0
				Utility.Wait(0.1)
				w += 0.1
			EndWhile
			aq.Start()
			FillAliases(aq)
		EndIf
	EndIf
	StorageUtil.SetIntValue(Self, "fb_resolved", rmask)
EndFunction

Function FillAliases(Quest q)
	Int i = 0
	While i < 13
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
	YieldSecs = 0.0
	SetBuiltinFlags()
	AskYield()
	PollStats()
	AskYield()
	Float p1 = Utility.GetCurrentRealTime()
	; 12 Nov speed pass: the slow reads (quest states, busy lists) are refreshed here in time-limited slices and
	; cached; every other pass (events, the ask) reads the cache
	QuietRefresh(1.0)
	AskYield()
	Float p2 = Utility.GetCurrentRealTime()
	PartyRefresh(0.8)
	FollowMask = FollowCache
	If FollowMask != CandMask || !jCand
		RebuildCand(FollowMask)
	EndIf
	AskYield()
	Float p3 = Utility.GetCurrentRealTime()
	; 25 Oct: state-driven flag rules (set_on = on(STATE)..., WS_ENTER, OBJ_DONE) only turn on when evaluated with the
	; STATE context, which no event ever gives them - so run them here on every poll (sticky unless clear_on says otherwise),
	; then the plain poll rules (which may read flags the STATE pass just set, e.g. fair_settling after fair_enter)
	CtxKind = K_STATE
	CtxForm = None
	CtxStr = ""
	RunFlagDefs(True)
	RunFlagDefs(False)
	AskYield()
	FireInner(K_STATE, None, 0.0, "")
	If PollCount % 5 == 0
		FireInner(K_TIMER, None, 0.0, "")
	EndIf
	AskYield()
	Float p4 = Utility.GetCurrentRealTime()
	AskFill(1.2)
	FaithPoll()
	Busy = False
	Float pt = Utility.GetCurrentRealTime() - p0
	If pt > 3.0
		Debug.Trace("[FollowerBanter] slow poll: " + pt + " s (stats " + (p1 - p0) + ", quiet " + (p2 - p1) + ", party " + (p3 - p2) + ", talks " + (p4 - p3) + ", ask pool " + (pt - (p4 - p0)) + "; stepped aside for asks " + YieldSecs + ")")
	EndIf
	RegisterForSingleUpdate(60.0)
EndEvent

; 17 Nov: the lock holder steps aside for "What does everyone think?". The ask sets AskWaiting before it asks for
; the lock; the holder lets go, waits for the ask to finish, takes the lock back and restores its context.
Function AskYield()
	If !AskWaiting || !Busy
		Return
	EndIf
	Int k = CtxKind
	Form f = CtxForm
	Float nm = CtxNum
	String st = CtxStr
	Float y0 = Utility.GetCurrentRealTime()
	Busy = False
	Float w = 0.0
	While AskWaiting && !Busy && w < 2.0
		Utility.Wait(0.1)
		w += 0.1
	EndWhile
	w = 0.0
	While Busy && w < 20.0
		Utility.Wait(0.1)
		w += 0.1
	EndWhile
	Busy = True
	BusySince = Utility.GetCurrentRealTime()
	CtxKind = k
	CtxForm = f
	CtxNum = nm
	CtxStr = st
	YieldSecs += BusySince - y0
EndFunction

; the controller's one lock. Papyrus lets another thread into this script whenever a function calls out, so
; every pass that touches the shared context (CtxKind, Tick, FreeMask...) takes the lock first.
; Waits up to 20 s; at most 3 waiters (the rest are dropped, so an item flood cannot pile up stacks).
Bool Function Acquire()
	If !jRoot || Booting || !jEvP
		AcqWhy = "still booting"
		Return False
	EndIf
	If Busy
		Float bn = Utility.GetCurrentRealTime()
		If bn - BusySince > 120.0 || bn < BusySince
			Busy = False
		ElseIf Waiting >= 3 && !AskWaiting
			AcqWhy = "queue full"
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
				AcqWhy = "waited 20 s"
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
		; 2026-12-10: a talk whose speaker can not finish (fight line 12-10 played for 8 minutes) blocked every later talk.
		; Stop it after 60 s (fight line) or 360 s (talk). The clock restarts at 0 on every game load.
		If now < CurSceneStart
			CurSceneStart = now
		EndIf
		Float lim = 360.0
		If CurSceneBark
			lim = 60.0
		EndIf
		If now - CurSceneStart <= lim
			If kind == K_STATE || kind == K_TIMER
				Debug.Trace("[FollowerBanter] poll " + WhyKind(kind) + ": no new talk, one is still playing")
			EndIf
			Return
		EndIf
		Debug.Trace("[FollowerBanter] talk stopped: it was still playing after " + ((now - CurSceneStart) as Int) + " s")
		CurScene.Stop()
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
			Debug.Trace("[FollowerBanter] poll state: no new talk, pause after the last one, " + ((NextAllowed - now) as Int) + " s left")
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
		If kind == K_STATE || kind == K_TIMER
			Debug.Trace("[FollowerBanter] poll " + WhyKind(kind) + ": no new talk, quiet rule #" + QuietHit)
		EndIf
		Return
	EndIf
	ComputeFree()
	If FollowMask != CandMask || !jCand
		RebuildCand(FollowMask)
	EndIf
	If FreeMask == 0
		If kind == K_STATE || kind == K_TIMER
			Debug.Trace("[FollowerBanter] poll " + WhyKind(kind) + ": no new talk, no follower free - " + FreeWhy)
		EndIf
		Return
	EndIf
	Int bucket = JMap.getObj(jCand, kind as String)
	If !bucket
		If kind == K_STATE || kind == K_TIMER
			Debug.Trace("[FollowerBanter] poll " + WhyKind(kind) + ": no new talk, no talks listed for this party - " + FreeWhy)
		EndIf
		Return
	EndIf
	Int pick = -1
	If kind == K_STATE
		; an unplayed intro between two free followers goes first
		pick = MeetPick()
		If pick >= 0
			Debug.Trace("[FollowerBanter] intro first: " + JArray.getStr(jTid, pick))
		Else
			; by distinct condition, time-limited, resuming where the last poll stopped
			pick = StateWalk(1.5, False)
		EndIf
	ElseIf kind == K_TIMER
		; no event condition, only gates: first talk that passes from a random start, time-limited
		pick = FirstPass(bucket, FreeMask, 0, 1.5)
	Else
		Int n = JArray.count(bucket)
		Int seen = 0
		Int k = 0
		While k < n
			Int t = JArray.getInt(bucket, k)
			Int m = JArray.getInt(jMask, t)
			If Math.LogicalAnd(m, FreeMask) == m
				If EvOk(t) && Eval(JArray.getObj(jGate, t)) != 0.0
					seen += 1
					If Utility.RandomInt(1, seen) == 1
						pick = t
					EndIf
				EndIf
			EndIf
			k += 1
		EndWhile
	EndIf
	If pick >= 0
		StartTalk(pick, bark)
	ElseIf kind == K_STATE || kind == K_TIMER
		Debug.Trace("[FollowerBanter] poll " + WhyKind(kind) + ": no new talk, none of " + JArray.count(bucket) + " listed talks passed its conditions this time - " + FreeWhy)
	EndIf
EndFunction

; 2026-11-30: names for the two once-a-minute passes, used by the 'no new talk' log lines
String Function WhyKind(Int kind)
	If kind == K_TIMER
		Return "timer"
	EndIf
	Return "state"
EndFunction

Function UpdateStateBaseline()
	; keep the 'just became true' memory fresh during the cooldown, so a state that turned true
	; while talks were paused does not fire minutes later
	ComputeFree()
	If FollowMask != CandMask || !jCand
		RebuildCand(FollowMask)
	EndIf
	StateWalk(1.0, True)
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
		; 2026-11-30: say so in the log, so a talk that was picked but never played can be told from silence
		Debug.Trace("[FollowerBanter] talk " + JArray.getStr(jTid, t) + " picked but its scene did not start")
		Return
	EndIf
	CurScene = sc
	CurTalk = t
	CurSceneStart = Utility.GetCurrentRealTime()
	CurSceneBark = bark
	; 2026-11-30: one log line per talk that really starts
	If bark
		Debug.Trace("[FollowerBanter] talk " + JArray.getStr(jTid, t) + " started (fight line)")
	Else
		Debug.Trace("[FollowerBanter] talk " + JArray.getStr(jTid, t) + " started")
	EndIf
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
	If FlagsTick != Tick
		SetBuiltinFlags()
	EndIf
	If mode == 1
		SetFlag("player_in_combat", False)
	ElseIf mode == 2
		SetFlag("menu_dialogue", False)
	EndIf
	; 12 Nov speed pass. Live rules (flags, sneaking, places) are checked every time. Story rules (quest stages)
	; are judged by QuietRefresh and cached: here only the ones currently true are looked at.
	If QSweepLeft != 0
		QuietRefresh(0.0)
	EndIf
	Int hit = -1
	Int n = JArray.count(jQLive)
	Int i = 0
	While i < n && hit < 0
		Int r = JArray.getInt(jQLive, i)
		If Eval(JArray.getObj(jQuiet, r)) != 0.0
			hit = r
		EndIf
		i += 1
	EndWhile
	n = JArray.count(jQTrue)
	i = 0
	While i < n && hit < 0
		Int si = JArray.getInt(jQTrue, i)
		Int rest = JArray.getObj(jQRest, si)
		If !rest || Eval(rest) != 0.0
			hit = JArray.getInt(jQRule, si)
		EndIf
		i += 1
	EndWhile
	QuietHit = hit
	; log only when the blocking rule changes, so the 60-s poll does not flood the log (rules 0-1 are combat/menu: skip)
	If QuietHit != QuietLogged && QuietHit != 0 && QuietHit != 1
		If QuietHit < 0
			Debug.Trace("[FollowerBanter] quiet cleared")
		Else
			Debug.Trace("[FollowerBanter] quiet rule #" + QuietHit)
		EndIf
		QuietLogged = QuietHit
	EndIf
	Return hit >= 0
EndFunction

; one watched quest: re-read its state; re-judge its story rules when the state moved
Function QuestCheck(Int k)
	Quest q = GetF(JArray.getInt(jQQuests, k)) as Quest
	Int run = 1
	Int stg = -1
	If q
		stg = q.GetStage()
		If q.IsRunning()
			run = 2
		EndIf
	EndIf
	If JArray.getInt(jQRun, k) == run && JArray.getInt(jQStage, k) == stg && !(run == 2 && JArray.getInt(jQQDone, k) == 1)
		Return
	EndIf
	JArray.setInt(jQRun, k, run)
	JArray.setInt(jQStage, k, stg)
	Int lst = JArray.getObj(jQQRules, k)
	Int n = JArray.count(lst)
	Int i = 0
	While i < n
		Int si = JArray.getInt(lst, i)
		Int v = (Eval(JArray.getObj(jQPure, si)) != 0.0) as Int
		If v != JArray.getInt(jQVerd, si)
			JArray.setInt(jQVerd, si, v)
			If v == 1
				JArray.addInt(jQTrue, si)
			Else
				Int at = JArray.findInt(jQTrue, si, 0)
				If at >= 0
					JArray.eraseIndex(jQTrue, at)
				EndIf
			EndIf
		EndIf
		i += 1
	EndWhile
EndFunction

; running quests are re-read every time; the others in turn, for `budget` seconds per call.
; The first sweep after a load always runs to the end (QSweepLeft), so no story rule is missed.
Function QuietRefresh(Float budget)
	Int n = JArray.count(jQQuests)
	If n == 0
		QSweepLeft = 0
		Return
	EndIf
	Float t0 = Utility.GetCurrentRealTime()
	Int i = 0
	While i < n
		If JArray.getInt(jQRun, i) == 2
			QuestCheck(i)
		EndIf
		i += 1
	EndWhile
	Int steps = 0
	While steps < n && (QSweepLeft > 0 || (Utility.GetCurrentRealTime() - t0 < budget && !AskWaiting))
		If QCursor >= n
			QCursor = 0
		EndIf
		If JArray.getInt(jQRun, QCursor) != 2
			QuestCheck(QCursor)
		EndIf
		QCursor += 1
		If QSweepLeft > 0
			QSweepLeft -= 1
		EndIf
		steps += 1
	EndWhile
EndFunction

; 12 Nov speed pass. Who is in the party (FollowCache) and who is story-busy (BusyCache) come from PartyRefresh,
; which the poll runs. Here only the live checks run: loaded, near, not in a scene / combat / asleep / waiting.
Function ComputeFree()
	If !PartyReady
		PartyRefresh(0.0)
	EndIf
	FreeMask = 0
	FollowMask = FollowCache
	FreeWhy = ""
	Int i = 0
	While i < 13
		Int bit = Math.LeftShift(1, i)
		If Math.LogicalAnd(FollowMask, bit) != 0 && Followers[i]
			If !CommonFree(Followers[i])
				FreeWhy += FName(i) + " not ready (far, unloaded, scene, combat, sleep or waiting); "
			ElseIf Math.LogicalAnd(BusyCache, bit) != 0
				FreeWhy += FName(i) + " busy #" + BusyRule[i] + "; "
			Else
				FreeMask += bit
				FreeWhy += FName(i) + " free; "
			EndIf
		EndIf
		i += 1
	EndWhile
	SetFlag("serana_following", Math.LogicalAnd(FollowMask, 256) != 0)
	SetFlag("ashe_following", Math.LogicalAnd(FollowMask, 512) != 0)
EndFunction

; party membership for all ten (cheap), then the busy lists in turn for `budget` seconds (at least one follower)
Function PartyRefresh(Float budget)
	Float t0 = Utility.GetCurrentRealTime()
	Int fm = 0
	Int i = 0
	While i < 13
		If Followers[i]
			If Eval(JMap.getObj(JMap.getObj(jFree, FName(i)), "following")) != 0.0
				fm += Math.LeftShift(1, i)
			EndIf
		EndIf
		i += 1
	EndWhile
	FollowCache = fm
	BusyCache = Math.LogicalAnd(BusyCache, fm)
	Int steps = 0
	Int done = 0
	While steps < 13 && (!PartyReady || done == 0 || (Utility.GetCurrentRealTime() - t0 < budget && !AskWaiting))
		If PartyCursor >= 13
			PartyCursor = 0
		EndIf
		If Math.LogicalAnd(fm, Math.LeftShift(1, PartyCursor)) != 0
			BusyCheck(PartyCursor)
			done += 1
		EndIf
		PartyCursor += 1
		steps += 1
	EndWhile
	PartyReady = True
EndFunction

Function BusyCheck(Int k)
	Int bit = Math.LeftShift(1, k)
	Int blist = JMap.getObj(JMap.getObj(jFree, FName(k)), "busy")
	Int nb = JArray.count(blist)
	Int b = 0
	Bool isBusy = False
	While b < nb && !isBusy
		isBusy = Eval(JArray.getObj(blist, b)) != 0.0
		b += 1
	EndWhile
	If Math.LogicalAnd(BusyCache, bit) != 0
		BusyCache -= bit
	EndIf
	If isBusy
		BusyCache += bit
		BusyRule[k] = b - 1
	EndIf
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
	FlagsTick = Tick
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
	ElseIf i == 12
		Return "auri"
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
	AskYield()
	Faction kids = Game.GetFormFromFile(0x0183A8, "HearthFires.esm") as Faction
	Bool kid = False
	If kids
		Actor[] ks = MiscUtil.ScanCellNPCsByFaction(kids, PlayerRef, 1000.0)
		kid = ks.Length > 0
	EndIf
	SetFlag("kid_near", kid)
	AskYield()
	Int fm = 0
	While fm < 13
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
		AskYield()
		i += 1
	EndWhile
EndFunction

Function RunFlagDefs(Bool eventMode)
	Int n = JArray.count(jFlagDefs)
	Int i = 0
	While i < n
		Int d = JArray.getObj(jFlagDefs, i)
		; 12 Nov: an event rule is skipped when the current event kind cannot move it ("k", from the speed pass)
		Int ks = JMap.getObj(d, "k")
		If (JMap.getInt(d, "ev") == 1) == eventMode && (!eventMode || !ks || JArray.findInt(ks, CtxKind, 0) >= 0)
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
		AskYield()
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
	ElseIf spec == 12
		Return Followers[12]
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
	If jCand
		Int ml = JMap.getObj(jCand, "meet")
		Int ma = JArray.findInt(ml, t, 0)
		If ml && ma >= 0
			JArray.eraseIndex(ml, ma)
		EndIf
	EndIf
	If jSG && JArray.getInt(jTrig, t) == K_STATE
		Int gl = JIntMap.getObj(jSG, JArray.getInt(jEvG, t, -1))
		If gl
			Int ga = JArray.findInt(gl, t, 0)
			If ga >= 0
				JArray.eraseIndex(gl, ga)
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
	BuildMeet(mask)
EndFunction

; 12 Nov (4th pass): "meet" talks = the first-meeting talk of a pair. They used to be ordinary timer talks: one random
; pick among ~300, tried every 5 minutes, so an intro could take hours. Now an unplayed intro whose two speakers
; are both free is picked first, on the next 60 s poll.
Function BuildMeet(Int mask)
	If !jCand
		Return
	EndIf
	Int lst = JArray.object()
	JMap.setObj(jCand, "meet", lst)
	Int n = JArray.count(jMeet)
	Int k = 0
	While k < n
		Int t = JArray.getInt(jMeet, k)
		Int m = JArray.getInt(jMask, t)
		If m != 0 && Math.LogicalAnd(m, mask) == m && !Played(t)
			JArray.addInt(lst, t)
		EndIf
		k += 1
	EndWhile
EndFunction

Int Function MeetPick()
	If !jMeet || !jCand
		Return -1
	EndIf
	Int lst = JMap.getObj(jCand, "meet")
	If !lst
		BuildMeet(CandMask)
		lst = JMap.getObj(jCand, "meet")
	EndIf
	Int n = JArray.count(lst)
	Int k = 0
	While k < n
		Int t = JArray.getInt(lst, k)
		Int m = JArray.getInt(jMask, t)
		If Math.LogicalAnd(m, FreeMask) == m && AskOk(t)
			Return t
		EndIf
		k += 1
	EndWhile
	Return -1
EndFunction

Float Function Eval(Int prog)
	If !prog
		Return 1.0
	EndIf
	Float[] s = new Float[12]
	Int sp = 0
	Int pc = 0
	Int n = JArray.count(prog)
	While pc < n
		Int op = JArray.getInt(prog, pc)
		pc += 1
		If op >= 100
			If op == 115
				; A & B: A is false, skip B (and the AND that follows it)
				Int j5 = JArray.getInt(prog, pc)
				pc += 1
				If s[sp - 1] == 0.0
					pc += j5
				EndIf
			ElseIf op == 116
				; A | B: A is true, skip B
				Int j6 = JArray.getInt(prog, pc)
				pc += 1
				If s[sp - 1] != 0.0
					s[sp - 1] = 1.0
					pc += j6
				EndIf
			ElseIf op == 100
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
			If op == 50
				pc += 2 + JArray.getInt(prog, pc + 1)
			Else
				pc += ArgN[op]
			EndIf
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
	ElseIf op == 57 || op == 58 || op == 52 || op == 60 || op == 68
		Return 2
	ElseIf op == 20 || op == 21 || op == 22 || op == 31 || op == 43 || op == 44 || op == 45 || op == 46 || op == 47 || op == 48 || op == 65
		Return 1
	ElseIf op == 51 || op == 53 || op == 54 || op == 55 || op == 59 || op == 63 || op == 66 || op == 67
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
	ElseIf op == 50
		Return B(OnMatch(prog, pc))
	ElseIf op >= 11 && op <= 16 && op != 12
		Return PlaceAtom(op, JArray.getInt(prog, pc))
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
	ElseIf op == 66
		; heard(talk): really played. Unlike played(), never true just because time passed or a speaker is gone.
		Return B(Played(JArray.getInt(prog, pc)))
	ElseIf op == 67
		; sint("key"): an integer another mod (Devotion) keeps in StorageUtil; -1 = not set
		Return StorageUtil.GetIntValue(None, JArray.getStr(prog, pc), -1) as Float
	ElseIf op == 68
		; nearobj(base, distance): an enabled placed object of this kind close to the player
		Form f68 = GetF(JArray.getInt(prog, pc))
		If !f68
			Return 0.0
		EndIf
		ObjectReference r68 = Game.FindClosestReferenceOfTypeFromRef(f68, PlayerRef, JArray.getFlt(prog, pc + 1))
		Return B(r68 && !r68.IsDisabled())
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
	While i < 13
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
	; the ask goes first: every time-limited loop in the poll stops as soon as it sees AskWaiting
	AskWaiting = True
	AcqWhy = ""
	Bool got = Acquire()
	AskWaiting = False
	If !got
		Debug.Trace("[FollowerBanter] ask " + FName(fi) + ": nothing new, controller busy - " + AcqWhy + " (" + (Utility.GetCurrentRealTime() - t0) + " s)")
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
	Bool hush = Quiet(2)
	If fi == 12
		FaithSet(hush)
	EndIf
	If hush
		; 17 Nov: NOT NOW lines are danger lines. Only rule #0 (player in combat) and #2 (sneaking) are danger; any other
		; quiet rule (start quest, cutscene, story scene, OStim...) answers NOTHING NEW. Numbers: data/quiet_rules.txt
		If QuietHit == 0 || QuietHit == 2
			st.SetValue(0.0)
			Debug.Trace("[FollowerBanter] ask " + FName(fi) + ": not now, quiet rule #" + QuietHit + " (" + (Utility.GetCurrentRealTime() - t0) + " s)")
		Else
			st.SetValue(1.0)
			Debug.Trace("[FollowerBanter] ask " + FName(fi) + ": nothing new, calm quiet rule #" + QuietHit + " (" + (Utility.GetCurrentRealTime() - t0) + " s)")
		EndIf
		Return
	EndIf
	Int me = Math.LeftShift(1, fi)
	Int fr = JMap.getObj(jFree, FName(fi))
	; not following / nobody else free are not danger: answer with a NOTHING NEW line, not a NOT NOW one
	If Eval(JMap.getObj(fr, "following")) == 0.0
		st.SetValue(1.0)
		Debug.Trace("[FollowerBanter] ask " + FName(fi) + ": nothing new, not counted as following")
		Return
	EndIf
	If !PartyReady
		PartyRefresh(0.0)
	EndIf
	If Math.LogicalAnd(FollowCache, me) == 0
		; recruited since the last poll: count them now, the next poll reads their busy list
		FollowCache += me
	EndIf
	ComputeFree()
	Int mask = Math.LogicalOr(FreeMask, me)
	If mask == me
		st.SetValue(1.0)
		Debug.Trace("[FollowerBanter] ask " + FName(fi) + ": nothing new, nobody else free (" + (Utility.GetCurrentRealTime() - t0) + " s) - " + FreeWhy)
		Return
	EndIf
	; answers the poll picked in advance (AskFill): just re-check them. A short live search only if both are gone.
	String how = "ready"
	Int s = Utility.RandomInt(0, 1)
	Int tries = 0
	While tries < 2 && AskPick < 0
		Int t = AskPool[fi * 2 + s]
		If t >= 0 && !Played(t)
			Int tm = JArray.getInt(jMask, t)
			If Math.LogicalAnd(tm, mask) == tm && AskOk(t)
				AskPick = t
			EndIf
		EndIf
		s = 1 - s
		tries += 1
	EndWhile
	If AskPick < 0 && jCand
		how = "searched"
		AskPick = AskSearch(me, mask, 1.5, -1)
	EndIf
	If AskPick >= 0
		st.SetValue(2.0)
		Debug.Trace("[FollowerBanter] ask " + FName(fi) + ": picked talk " + JArray.getStr(jTid, AskPick) + ", " + how + " (" + (Utility.GetCurrentRealTime() - t0) + " s)")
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

; ---- "About my faith..." on Auri (20 Dec 2026): Luna tells her which road she walks in Devotion ----
; the telling talk for Luna's road, if Auri travels with her and has not been told yet; else -1
Int Function FaithPick()
	If !Followers[12] || Eval(JMap.getObj(JMap.getObj(jFree, "Auri"), "following")) == 0.0
		Return -1
	EndIf
	Int lst = JMap.getObj(JMap.getObj(jRoot, "ask"), "faith")
	Int n = JArray.count(lst)
	Int i = 0
	While i < n
		Int e = JArray.getObj(lst, i)
		If Code(JArray.getInt(e, 0)) != 0.0
			Return JArray.getInt(e, 1)
		EndIf
		i += 1
	EndWhile
	Return -1
EndFunction

; FB_AskFaith: 0 = the option is hidden, 1 = she listens, 2 = "not now"
Function FaithSet(Bool hush)
	GlobalVariable g = GetF(JMap.getInt(JMap.getObj(jRoot, "ask"), "fstate")) as GlobalVariable
	If !g
		Return
	EndIf
	Float v = 0.0
	If FaithPick() >= 0
		v = 1.0
		If hush
			v = 2.0
		EndIf
	EndIf
	If g.GetValue() != v
		g.SetValue(v)
	EndIf
EndFunction

; once per poll, so the option is already right when the dialogue menu opens. The caller holds the lock.
Function FaithPoll()
	CtxKind = K_STATE
	CtxForm = None
	CtxStr = ""
	If FaithPick() >= 0
		FaithSet(Quiet(2))
	Else
		FaithSet(False)
	EndIf
EndFunction

; called when the player picks "About my faith..." and Auri is ready to listen
Function FaithAsked()
	Float w = 0.0
	While UI.IsMenuOpen("Dialogue Menu") && w < 8.0
		Utility.Wait(0.1)
		w += 0.1
	EndWhile
	Utility.Wait(0.5)
	AskWaiting = True
	Bool got = Acquire()
	AskWaiting = False
	If !got
		Debug.Trace("[FollowerBanter] faith ask: controller busy - " + AcqWhy)
		Return
	EndIf
	Tick += 1
	CtxKind = K_STATE
	CtxForm = None
	CtxStr = ""
	Int t = FaithPick()
	If t >= 0
		If Quiet(0)
			Debug.Trace("[FollowerBanter] faith ask: no talk, quiet rule #" + QuietHit)
		Else
			If CurScene && CurScene.IsPlaying()
				CurScene.Stop()
				Utility.Wait(0.5)
			EndIf
			StartTalk(t, False)
			Tick += 1
			FaithSet(False)
		EndIf
	EndIf
	Busy = False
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
	ElseIf i == 12
		Return "Auri"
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
	While i < 13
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

; =====================================================================================================
; 12 Nov speed pass: helpers
; =====================================================================================================
Function SetArgs(String ops, Int n)
	String[] parts = StringUtil.Split(ops, ",")
	Int i = 0
	While i < parts.Length
		ArgN[parts[i] as Int] = n
		i += 1
	EndWhile
EndFunction

; slots that follow each atom op (op 50 is variable and handled in Eval). Mirror of ArgCount.
Function InitArgN()
	ArgN = new Int[128]
	SetArgs("1,3,4,5,6,9,10,11,12,13,14,20,21,22,31,43,44,45,46,47,48,65,51,53,54,55,59,63,66,67", 1)
	SetArgs("2,7,8,17,18,19,23,24,25,26,57,58,52,60,68", 2)
EndFunction

; the player's place, read once per pass
Function LocRefresh()
	LocTick = Tick
	PInterior = PlayerRef.IsInInterior()
	PWorld = PlayerRef.GetWorldSpace()
	PCell = PlayerRef.GetParentCell()
	LocN = 0
	Location cur = PlayerRef.GetCurrentLocation()
	While cur && LocN < 8
		LocChain[LocN] = cur
		LocN += 1
		cur = PO3_SKSEFunctions.GetParentLocation(cur)
	EndWhile
EndFunction

; ops 11 inloc, 13 world, 14 cell, 15 interior, 16 exterior
Float Function PlaceAtom(Int op, Int fi)
	If LocTick != Tick
		LocRefresh()
	EndIf
	If op == 16
		Return B(!PInterior)
	ElseIf op == 15
		Return B(PInterior)
	ElseIf op == 11
		Location l = GetF(fi) as Location
		If !l
			Return 0.0
		EndIf
		Int i = 0
		While i < LocN
			If LocChain[i] == l
				Return 1.0
			EndIf
			i += 1
		EndWhile
		Return 0.0
	ElseIf op == 13
		Return B(PWorld && PWorld == GetF(fi) as WorldSpace)
	EndIf
	Return B(PCell == GetF(fi) as Cell)
EndFunction

; one event condition shared by many talks is evaluated once per pass
Bool Function GroupVal(Int g)
	If JArray.getInt(jGTick, g) == Tick
		Return JArray.getInt(jGVal, g) != 0
	EndIf
	Bool v = Eval(JArray.getObj(jEvP, g)) != 0.0
	JArray.setInt(jGTick, g, Tick)
	JArray.setInt(jGVal, g, v as Int)
	Return v
EndFunction

Bool Function EvOk(Int t)
	Int g = JArray.getInt(jEvG, t, -1)
	Return g < 0 || GroupVal(g)
EndFunction

; STATE candidates grouped by condition (rebuilt when the candidate lists change, and once per load)
Function BuildStateGroups()
	jSG = JValue.retain(JIntMap.object(), "FollowerBanter")
	jSGList = JValue.retain(JArray.object(), "FollowerBanter")
	Int bucket = JMap.getObj(jCand, K_STATE as String)
	Int n = JArray.count(bucket)
	Int k = 0
	While k < n
		Int t = JArray.getInt(bucket, k)
		Int g = JArray.getInt(jEvG, t, -1)
		If g >= 0
			Int lst = JIntMap.getObj(jSG, g)
			If !lst
				lst = JArray.object()
				JIntMap.setObj(jSG, g, lst)
				JArray.addInt(jSGList, g)
			EndIf
			JArray.addInt(lst, t)
		EndIf
		k += 1
	EndWhile
	SGMask = CandMask
	SGCursor = 0
EndFunction

; Walks the STATE conditions for `budget` seconds, resuming where the last call stopped. A talk is "newly true"
; when its condition is true and it has not yet seen this turn-on (jGSince = the poll the condition turned on,
; jSeen = the turn-on each talk last saw while its speakers were free). baseline = only remember, start nothing.
Int Function StateWalk(Float budget, Bool baseline)
	If !jCand
		Return -1
	EndIf
	If !jSG || SGMask != CandMask
		BuildStateGroups()
	EndIf
	Int n = JArray.count(jSGList)
	Int pick = -1
	Int seen = 0
	Int steps = 0
	Float t0 = Utility.GetCurrentRealTime()
	While steps < n && Utility.GetCurrentRealTime() - t0 < budget && !AskWaiting
		If SGCursor >= n
			SGCursor = 0
		EndIf
		Int g = JArray.getInt(jSGList, SGCursor)
		SGCursor += 1
		steps += 1
		Bool v = GroupVal(g)
		If v != (JArray.getInt(jGLast, g) != 0)
			JArray.setInt(jGLast, g, v as Int)
			If v
				JArray.setInt(jGSince, g, PollSerial)
			EndIf
		EndIf
		If v
			Int since = JArray.getInt(jGSince, g)
			Int lst = JIntMap.getObj(jSG, g)
			Int m = JArray.count(lst)
			Int k = 0
			While k < m
				Int t = JArray.getInt(lst, k)
				Int tm = JArray.getInt(jMask, t)
				If Math.LogicalAnd(tm, FreeMask) == tm && JArray.getInt(jSeen, t) != since
					JArray.setInt(jSeen, t, since)
					If !baseline && Eval(JArray.getObj(jGate, t)) != 0.0
						seen += 1
						If Utility.RandomInt(1, seen) == 1
							pick = t
						EndIf
					EndIf
				EndIf
				k += 1
			EndWhile
		EndIf
	EndWhile
	Return pick
EndFunction

; first talk in the list that passes, starting at a random place, for at most `budget` seconds.
; need = a speaker bit that must be in the talk (0 = any); allow = speakers allowed.
Int Function FirstPass(Int bucket, Int allow, Int need, Float budget)
	Int n = JArray.count(bucket)
	If n == 0
		Return -1
	EndIf
	Int start = Utility.RandomInt(0, n - 1)
	Float t0 = Utility.GetCurrentRealTime()
	Int k = 0
	While k < n && Utility.GetCurrentRealTime() - t0 < budget
		Int at = start + k
		If at >= n
			at -= n
		EndIf
		Int t = JArray.getInt(bucket, at)
		Int m = JArray.getInt(jMask, t)
		If (need == 0 || Math.LogicalAnd(m, need) != 0) && Math.LogicalAnd(m, allow) == m
			If EvOk(t) && Eval(JArray.getObj(jGate, t)) != 0.0
				Return t
			EndIf
		EndIf
		k += 1
	EndWhile
	Return -1
EndFunction

; is this talk playable right now as an ask answer (its condition is true, not "just became true")
Bool Function AskOk(Int t)
	Int keep = CtxKind
	If JArray.getInt(jTrig, t) == K_LOCCHANGE
		CtxKind = K_LOCCHANGE
	Else
		CtxKind = K_STATE
	EndIf
	Bool ok = EvOk(t) && Eval(JArray.getObj(jGate, t)) != 0.0
	CtxKind = keep
	Return ok
EndFunction

; an ask answer for speaker bit `me` among `mask`: STATE talks whose condition is on, then place talks, then
; timer talks. Same order as before 12 Nov, but the first match wins and the search is time-limited.
Int Function AskSearch(Int me, Int mask, Float budget, Int skip)
	Float t0 = Utility.GetCurrentRealTime()
	CtxKind = K_STATE
	Int n = JArray.count(jSGList)
	If n > 0
		Int start = Utility.RandomInt(0, n - 1)
		Int k = 0
		While k < n && Utility.GetCurrentRealTime() - t0 < budget * 0.4
			Int at = start + k
			If at >= n
				at -= n
			EndIf
			Int g = JArray.getInt(jSGList, at)
			If JArray.getInt(jGLast, g) != 0 && GroupVal(g)
				Int lst = JIntMap.getObj(jSG, g)
				Int c = JArray.count(lst)
				Int j = 0
				While j < c
					Int t = JArray.getInt(lst, j)
					Int tm = JArray.getInt(jMask, t)
					If t != skip && Math.LogicalAnd(tm, me) != 0 && Math.LogicalAnd(tm, mask) == tm
						If Eval(JArray.getObj(jGate, t)) != 0.0
							Return t
						EndIf
					EndIf
					j += 1
				EndWhile
			EndIf
			k += 1
		EndWhile
	EndIf
	CtxKind = K_LOCCHANGE
	Int pick = FirstPass(JMap.getObj(jCand, K_LOCCHANGE as String), mask, me, budget * 0.3)
	CtxKind = K_STATE
	If pick >= 0 && pick != skip
		Return pick
	EndIf
	pick = FirstPass(JMap.getObj(jCand, K_TIMER as String), mask, me, budget * 0.3)
	If pick == skip
		Return -1
	EndIf
	Return pick
EndFunction

; keeps two ready answers per follower in the party, so the ask itself only has to re-check them.
; Runs at the end of the poll, time-limited, taking the followers in turn.
Function AskFill(Float budget)
	If !jCand || FollowCache != CandMask
		Return
	EndIf
	If !jSG || SGMask != CandMask
		BuildStateGroups()
	EndIf
	Int party = FollowCache
	Float t0 = Utility.GetCurrentRealTime()
	Int steps = 0
	While steps < 13 && Utility.GetCurrentRealTime() - t0 < budget && !AskWaiting
		If AskCursor >= 13
			AskCursor = 0
		EndIf
		Int i = AskCursor
		AskCursor += 1
		steps += 1
		Int me = Math.LeftShift(1, i)
		If Math.LogicalAnd(party, me) != 0
			Int s = 0
			While s < 2
				Int t = AskPool[i * 2 + s]
				If t >= 0
					Int tm = JArray.getInt(jMask, t)
					If Played(t) || Math.LogicalAnd(tm, party) != tm || !AskOk(t)
						t = -1
					EndIf
				EndIf
				If t < 0
					t = AskSearch(me, party, 0.6, AskPool[i * 2 + 1 - s])
				EndIf
				AskPool[i * 2 + s] = t
				s += 1
			EndWhile
		Else
			AskPool[i * 2] = -1
			AskPool[i * 2 + 1] = -1
		EndIf
	EndWhile
	CtxKind = K_STATE
EndFunction
