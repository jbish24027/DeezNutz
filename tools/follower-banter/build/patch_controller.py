r"""Self-check fixes for FB_Controller.psc (24 Oct). Every anchor is asserted so a miss fails loudly."""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts", "FB_Controller.psc")
s = open(p, encoding="utf-8").read()


def rep(a, b):
    global s
    assert s.count(a) == 1, "ANCHOR MISSING: " + a[:70]
    s = s.replace(a, b)


def cut(start, end, new):
    global s
    i = s.index(start)
    j = s.index(end, i)
    s = s[:i] + new + s[j:]


# declarations
rep("Int jSceneMap\nInt nTalks\n", "Int jSceneMap\nInt jTrig\nInt jCand\nInt CandMask = -1\nBool Busy\nInt nTalks\n")
# Boot: real-time cooldowns and the memo tick start fresh every load
rep("\tBooting = True\n\tPlayerRef = Game.GetPlayer()\n",
    "\tBooting = True\n\tPlayerRef = Game.GetPlayer()\n\tTick = 1\n\tNextAllowed = 0.0\n\tNextBark = 0.0\n\tBusy = False\n")
# LoadData: release what we retained last time; keep the heavy map across loads unless the data changed
cut("Bool Function LoadData()", "Form Function GetF(Int i)", '''Bool Function LoadData()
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


''')
rep("Form Function GetF(Int i)\n\tReturn JArray.getForm(jForms, i)\n",
    "Form Function GetF(Int i)\n\tIf i < 0\n\t\tReturn None\n\tEndIf\n\tReturn JArray.getForm(jForms, i)\n")
# content quests: fill aliases only on first start or when the set of resolved followers changed
cut("Function StartContentQuests()", "Function FillAliases(Quest q)", '''Function StartContentQuests()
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

''')
# memo tick: bump before any code is evaluated
rep("Event OnUpdate()\n\tPollCount += 1\n", "Event OnUpdate()\n\tTick += 1\n\tPollCount += 1\n")
rep("\tCtxKind = kind\n\tCtxForm = f\n", "\tTick += 1\n\tCtxKind = kind\n\tCtxForm = f\n")
# TryTalk + UpdateStateBaseline: candidate lists, one talk attempt at a time
cut("Function TryTalk(Int kind)", "Function StartTalk(Int t, Bool bark)", '''Function TryTalk(Int kind)
	If Busy
		Return
	EndIf
	Busy = True
	TryTalkInner(kind)
	Busy = False
EndFunction

Function TryTalkInner(Int kind)
	Float now = Utility.GetCurrentRealTime()
	If CurScene && CurScene.IsPlaying()
		Return
	EndIf
	CurScene = None
	Bool bark = (kind == K_COMBAT)
	If bark
		If now < NextBark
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

''')
rep('\tStorageUtil.IntListSet(Self, "fb_played", t, 1)\n', "\tMarkPlayed(t)\n")
# Quiet: mode 1 = in-fight bark (combat allowed), mode 2 = asked in the dialogue menu (menu allowed)
cut("Bool Function Quiet(Bool bark)", "Function ComputeFree()", '''Bool Function Quiet(Int mode)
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
	Return q
EndFunction

''')
# played state keyed by talk id (survives a rebuild that moves positions); candidate lists
cut("Bool Function Played(Int t)", "Float Function Eval(Int prog)", '''Bool Function Played(Int t)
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
			String key = JArray.getInt(jTrig, k) as String
			Int lst = JMap.getObj(jCand, key)
			If !lst
				lst = JArray.object()
				JMap.setObj(jCand, key, lst)
			EndIf
			JArray.addInt(lst, k)
		EndIf
		k += 1
	EndWhile
	CandMask = mask
	StorageUtil.SetIntValue(Self, "fb_candmask", mask)
EndFunction

''')
# played(): chain safety + the 10-game-day unblock from TRIGGERS.md section 8
rep('''	ElseIf op == 47
		Int t = JArray.getInt(prog, pc)
		If Played(t)
			Return 1.0
		EndIf
		Return B(ChainSafe(t))
''', '''	ElseIf op == 47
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
''')
# ask: "not now" until the check finishes; the dialogue menu itself must not block it; LOCCHANGE pass
cut("Function AskPrepare(Actor who)", "; called from the answer line's end fragment", '''Function AskPrepare(Actor who)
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
	st.SetValue(0.0)
	AskPick = -1
	CtxKind = K_STATE
	CtxForm = None
	CtxStr = ""
	Tick += 1
	kt.SetValue(Code(JMap.getInt(ask, "code_ktog")))
	ah.SetValue(Code(JMap.getInt(ask, "code_ashe")))
	If Quiet(2)
		Return
	EndIf
	ComputeFree()
	Int me = Math.LeftShift(1, fi)
	Int fr = JMap.getObj(jFree, FName(fi))
	If Eval(JMap.getObj(fr, "following")) == 0.0
		Return
	EndIf
	FollowMask = Math.LogicalOr(FollowMask, me)
	Int mask = Math.LogicalOr(FreeMask, me)
	If mask == me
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
	Else
		st.SetValue(1.0)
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

''')
assert "fb_played" not in s, "old played list still referenced"
assert "Quiet(False)" not in s and "Quiet(bark)" not in s
open(p, "w", encoding="utf-8").write(s)
print("controller patched:", s.count("\n"), "lines")
