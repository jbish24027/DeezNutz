"""12 Nov 2026, third pass: SPEED. The play log showed 23-74 s polls and 4 of 5 asks turned away 'controller busy'.
- stack machine: short-circuit ops 115/116, 12-slot stack, arg-count table, cached player place per pass
- quiet rules: story (quest) verdicts cached, quests re-read hot-first + a time-limited rolling sweep
- party: following/busy lists cached by the poll; only the live checks (distance, combat...) run per pass
- STATE talks: walked by distinct condition, time-limited, resuming where the last poll stopped
- TIMER talks: first passing talk from a random start, time-limited
- ask: answers pre-picked by the poll (2 per follower), re-verified at ask time; the ask makes the poll yield
Run once from build\\. Sources are backed up as *.bak-20261112c by hand before this runs."""
import os, re
H = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(H, "scripts", "FB_Controller.psc")
s = open(P, encoding="utf-8").read()
NL = "\r\n" if "\r\n" in s else "\n"
s = s.replace("\r\n", "\n")
assert "jEvP" not in s, "already patched"


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:70])
    s = s.replace(old, new)


def func(name, new):
    """replace a whole Function/Event block"""
    global s
    m = re.search(r"^(?:\w+ )?(?:Function|Event) " + re.escape(name) + r"\(.*?^End(?:Function|Event)\n", s, re.S | re.M)
    assert m, name
    s = s[:m.start()] + new.strip("\n") + "\n" + s[m.end():]


# ---------------------------------------------------------------- variables
rep("Int jCand\n", """Int jCand
; ---- 12 Nov speed pass ----
Int jEvG
Int jEvP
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
""")

# ---------------------------------------------------------------- LoadData
rep("""	jMemoVal = JValue.retain(JArray.objectWithSize(nc), "FollowerBanter")
""", """	jMemoVal = JValue.retain(JArray.objectWithSize(nc), "FollowerBanter")
	; 12 Nov speed pass: event groups, quiet/quest index, caches (all rebuilt on every load)
	jEvG = JMap.getObj(t, "evg")
	jEvP = JMap.getObj(jRoot, "evp")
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
	BusyRule = new Int[10]
	AskPool = new Int[20]
	Int ap = 0
	While ap < 20
		AskPool[ap] = -1
		ap += 1
	EndWhile
	AskCursor = 0
	AskWaiting = False
	LocChain = new Location[8]
	LocTick = -1
	FlagsTick = -1
	InitArgN()
""")

# ---------------------------------------------------------------- OnUpdate
func("OnUpdate", """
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
	Float p1 = Utility.GetCurrentRealTime()
	; 12 Nov speed pass: the slow reads (quest states, busy lists) are refreshed here in time-limited slices and
	; cached; every other pass (events, the ask) reads the cache
	QuietRefresh(1.0)
	Float p2 = Utility.GetCurrentRealTime()
	PartyRefresh(0.8)
	FollowMask = FollowCache
	If FollowMask != CandMask || !jCand
		RebuildCand(FollowMask)
	EndIf
	Float p3 = Utility.GetCurrentRealTime()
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
	Float p4 = Utility.GetCurrentRealTime()
	AskFill(1.2)
	Busy = False
	Float pt = Utility.GetCurrentRealTime() - p0
	If pt > 3.0
		Debug.Trace("[FollowerBanter] slow poll: " + pt + " s (stats " + (p1 - p0) + ", quiet " + (p2 - p1) + ", party " + (p3 - p2) + ", talks " + (p4 - p3) + ", ask pool " + (pt - (p4 - p0)) + ")")
	EndIf
	RegisterForSingleUpdate(60.0)
EndEvent
""")

rep("""	If !jRoot || Booting
		Return False
	EndIf
	If Busy
		Float bn""", """	If !jRoot || Booting || !jEvP
		Return False
	EndIf
	If Busy
		Float bn""")

# ---------------------------------------------------------------- TryTalkInner: the walk
rep("""	Int n = JArray.count(bucket)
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
""", """	Int pick = -1
	If kind == K_STATE
		; by distinct condition, time-limited, resuming where the last poll stopped
		pick = StateWalk(1.5, False)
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
	EndIf
EndFunction
""")

func("UpdateStateBaseline", """
Function UpdateStateBaseline()
	; keep the 'just became true' memory fresh during the cooldown, so a state that turned true
	; while talks were paused does not fire minutes later
	ComputeFree()
	If FollowMask != CandMask || !jCand
		RebuildCand(FollowMask)
	EndIf
	StateWalk(1.0, True)
EndFunction
""")

# ---------------------------------------------------------------- Quiet / ComputeFree
func("Quiet", """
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
""")

func("ComputeFree", """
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
	While i < 10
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
	While i < 10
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
	While steps < 10 && (!PartyReady || done == 0 || (Utility.GetCurrentRealTime() - t0 < budget && !AskWaiting))
		If PartyCursor >= 10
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
""")

# ---------------------------------------------------------------- flags
rep("""Function SetBuiltinFlags()
""", """Function SetBuiltinFlags()
	FlagsTick = Tick
""")

rep("""		Int d = JArray.getObj(jFlagDefs, i)
		If (JMap.getInt(d, "ev") == 1) == eventMode
""", """		Int d = JArray.getObj(jFlagDefs, i)
		; 12 Nov: an event rule is skipped when the current event kind cannot move it ("k", from the speed pass)
		Int ks = JMap.getObj(d, "k")
		If (JMap.getInt(d, "ev") == 1) == eventMode && (!eventMode || !ks || JArray.findInt(ks, CtxKind, 0) >= 0)
""")

# ---------------------------------------------------------------- MarkPlayed
rep("""			If at >= 0
				JArray.eraseIndex(lst, at)
			EndIf
		EndIf
	EndIf
EndFunction
""", """			If at >= 0
				JArray.eraseIndex(lst, at)
			EndIf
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
""")

# ---------------------------------------------------------------- Eval
rep("	Float[] s = new Float[48]\n", "	Float[] s = new Float[12]\n")
rep("""		If op >= 100
			If op == 100
				s[sp - 1] = B(s[sp - 1] == 0.0)
""", """		If op >= 100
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
""")
rep("""			s[sp] = Atom(op, prog, pc)
			pc += ArgCount(op, prog, pc)
			sp += 1
""", """			s[sp] = Atom(op, prog, pc)
			If op == 50
				pc += 2 + JArray.getInt(prog, pc + 1)
			Else
				pc += ArgN[op]
			EndIf
			sp += 1
""")
rep("""	ElseIf op == 48
		Return Code(JArray.getInt(prog, pc))
	ElseIf op == 47
""", """	ElseIf op == 48
		Return Code(JArray.getInt(prog, pc))
	ElseIf op == 50
		Return B(OnMatch(prog, pc))
	ElseIf op >= 11 && op <= 16 && op != 12
		Return PlaceAtom(op, JArray.getInt(prog, pc))
	ElseIf op == 47
""")

# ---------------------------------------------------------------- Ask
func("AskPrepare", """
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
	Bool got = Acquire()
	AskWaiting = False
	If !got
		Debug.Trace("[FollowerBanter] ask " + FName(fi) + ": nothing new, controller busy (" + (Utility.GetCurrentRealTime() - t0) + " s)")
		Return
	EndIf
	AskPrepareInner(fi, ask, st, kt, ah, t0)
	Busy = False
EndFunction
""")

func("AskPrepareInner", """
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
""")

# ---------------------------------------------------------------- new functions
s = s.rstrip("\n") + """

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
	SetArgs("1,3,4,5,6,9,10,11,12,13,14,20,21,22,31,43,44,45,46,47,48,65,51,53,54,55,59,63", 1)
	SetArgs("2,7,8,17,18,19,23,24,25,26,57,58,52,60", 2)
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
	While steps < 10 && Utility.GetCurrentRealTime() - t0 < budget && !AskWaiting
		If AskCursor >= 10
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
"""
open(P, "w", encoding="utf-8", newline="").write(s.replace("\n", NL))
print("FB_Controller.psc patched")

# ---------------------------------------------------------------- python mirrors
p = os.path.join(H, "compile_gates.py")
c = open(p, encoding="utf-8").read()
a = "        return 1 if op == 113 else 0\n"
assert c.count(a) == 1
c = c.replace(a, "        return 1 if op in (113, 115, 116) else 0\n")
open(p, "w", encoding="utf-8", newline="").write(c)
p = os.path.join(H, "audit_data.py")
c = open(p, encoding="utf-8").read()
a = "NAME = {v: k for k, v in OPS.items()}\n"
assert c.count(a) == 1
c = c.replace(a, a + "NAME[115] = 'JZ'; NAME[116] = 'JNZ'  # 12 Nov short-circuit jumps (opt_pass.py)\n")
a = "            elif op == 113:\n"
assert c.count(a) == 1
c = c.replace(a, "            elif op in (115, 116):\n                pc += 1; need, delta = 1, 0\n" + a)
open(p, "w", encoding="utf-8", newline="").write(c)
print("python mirrors patched")
