"""17 Nov logic-recheck fixes for FB_Controller.psc (run once; makes a .bak-20261117 first).
1. The 60-s poll steps aside for "What does everyone think?": AskYield() between the poll's fixed steps and inside
   the PollStats / RunFlagDefs loops (it used to only stop the time-limited walks, so an ask waited up to ~14 s).
   The ask also skips the 3-waiter limit, and the "controller busy" trace now says why (booting / queue full / timeout).
2. Only danger quiet rules (#0 player in combat, #2 sneaking) give NOT NOW; every other quiet rule (start quests,
   cutscenes, story scenes, OStim...) answers NOTHING NEW."""
import os, shutil

H = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(H, "scripts", "FB_Controller.psc")
shutil.copy2(P, P + ".bak-20261117")
s = open(P, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:80])
    s = s.replace(old, new)


rep("Bool AskWaiting\n", "Bool AskWaiting\nFloat YieldSecs\nString AcqWhy\n")

rep("""Bool Function Acquire()
	If !jRoot || Booting || !jEvP
		Return False
	EndIf
	If Busy
		Float bn = Utility.GetCurrentRealTime()
		If bn - BusySince > 120.0 || bn < BusySince
			Busy = False
		ElseIf Waiting >= 3
			Return False
		Else""", """Bool Function Acquire()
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
		Else""")
rep("""			Waiting -= 1
			If Busy || !jRoot || Booting
				Return False
			EndIf""", """			Waiting -= 1
			If Busy || !jRoot || Booting
				AcqWhy = "waited 20 s"
				Return False
			EndIf""")

rep("""; the controller's one lock.""", """; 17 Nov: the lock holder steps aside for "What does everyone think?". The ask sets AskWaiting before it asks for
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

; the controller's one lock.""")

# poll: yield points between the fixed steps
rep("""	PollSerial += 1
	SetBuiltinFlags()
	PollStats()
	Float p1 = Utility.GetCurrentRealTime()""", """	PollSerial += 1
	YieldSecs = 0.0
	SetBuiltinFlags()
	AskYield()
	PollStats()
	AskYield()
	Float p1 = Utility.GetCurrentRealTime()""")
rep("""	QuietRefresh(1.0)
	Float p2 = Utility.GetCurrentRealTime()
	PartyRefresh(0.8)""", """	QuietRefresh(1.0)
	AskYield()
	Float p2 = Utility.GetCurrentRealTime()
	PartyRefresh(0.8)""")
rep("""		RebuildCand(FollowMask)
	EndIf
	Float p3 = Utility.GetCurrentRealTime()""", """		RebuildCand(FollowMask)
	EndIf
	AskYield()
	Float p3 = Utility.GetCurrentRealTime()""")
rep("""	RunFlagDefs(True)
	RunFlagDefs(False)
	FireInner(K_STATE, None, 0.0, "")""", """	RunFlagDefs(True)
	RunFlagDefs(False)
	AskYield()
	FireInner(K_STATE, None, 0.0, "")""")
rep("""	Float p4 = Utility.GetCurrentRealTime()
	AskFill(1.2)""", """	AskYield()
	Float p4 = Utility.GetCurrentRealTime()
	AskFill(1.2)""")
rep("""", ask pool " + (pt - (p4 - p0)) + ")")""", """", ask pool " + (pt - (p4 - p0)) + "; stepped aside for asks " + YieldSecs + ")")""")

# inside the longer loops
rep("""	SetFlag("camp_fire_near", fire)
""", """	SetFlag("camp_fire_near", fire)
	AskYield()
""")
rep("""	SetFlag("kid_near", kid)
""", """	SetFlag("kid_near", kid)
	AskYield()
""")
rep("""		If was >= 0 && v > was
			FireInner(K_STAT, None, 0.0, st)
		EndIf
		i += 1
	EndWhile""", """		If was >= 0 && v > was
			FireInner(K_STAT, None, 0.0, st)
		EndIf
		AskYield()
		i += 1
	EndWhile""")
rep("""				ElseIf !cl && !eventMode
					SetFlag(nm, False)
				EndIf
			EndIf
		EndIf
		i += 1
	EndWhile""", """				ElseIf !cl && !eventMode
					SetFlag(nm, False)
				EndIf
			EndIf
		EndIf
		AskYield()
		i += 1
	EndWhile""")

# ask: say why the lock was not had
rep("""": nothing new, controller busy (\"""", """": nothing new, controller busy - " + AcqWhy + " (\"""")
rep("""	Bool got = Acquire()
	AskWaiting = False""", """	AcqWhy = ""
	Bool got = Acquire()
	AskWaiting = False""")

# 2. danger-only NOT NOW
rep("""	If Quiet(2)
		st.SetValue(0.0)
		Debug.Trace("[FollowerBanter] ask " + FName(fi) + ": not now, quiet rule #" + QuietHit + " (" + (Utility.GetCurrentRealTime() - t0) + " s)")
		Return
	EndIf""", """	If Quiet(2)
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
	EndIf""")

open(P, "w", encoding="utf-8", newline="").write(s)
print("patched", P)
