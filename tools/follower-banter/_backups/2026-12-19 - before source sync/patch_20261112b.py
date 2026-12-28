"""12 Nov 2026 (second pass): combat moments + missing enemy classes.
- compile_gates.py: 24 more race classes, name-told classes (data key "nameclasses")
- FB_Controller.psc: name classes + "boss" in ClassesOf, Moment()/CombatBegin()/CombatTick()/KillMoments()/MomentFlush()
- FB_PlayerAlias.psc: calls them from the 3 s combat loop, kills and spell casts
Run once. Keeps .bak-20261112b copies."""
import os, shutil
H = os.path.dirname(os.path.abspath(__file__))


def patch(rel, edits):
    p = os.path.join(H, rel)
    bak = p + ".bak-20261112b"
    if not os.path.exists(bak):
        shutil.copy2(p, bak)
    s = open(p, encoding="utf-8").read()
    for old, new in edits:
        assert s.count(old) == 1, (rel, old[:70], s.count(old))
        s = s.replace(old, new)
    open(p, "w", encoding="utf-8", newline="").write(s)
    print(rel, "patched,", len(edits), "edits")


# ------------------------------------------------------------------ compile_gates.py
G = []
G.append(('''    "hunter": ["003375:Dawnguard.esm"]}''', '''    "hunter": ["003375:Dawnguard.esm"],
    # 12 Nov: classes the fight talks name but nothing defined (135 talks could never match)
    "thalmor": ["039F26:Skyrim.esm"], "dragonpriest": ["0131EF:Skyrim.esm"], "icewraith": ["0131FE:Skyrim.esm"],
    "centurion": ["0131F1:Skyrim.esm"], "sphere": ["0131F2:Skyrim.esm"], "vampirelord": ["00283A:Dawnguard.esm"],
    "sprigganmatron": ["0F3903:Skyrim.esm", "013B77:Dawnguard.esm"],
    "spriggan": ["013204:Skyrim.esm", "0F3903:Skyrim.esm", "09AA44:Skyrim.esm", "013B77:Dawnguard.esm"],
    "chaurushunter": ["0051FB:Dawnguard.esm"], "horker": ["0131FC:Skyrim.esm"], "mudcrab": ["0BA545:Skyrim.esm"],
    "skeever": ["013201:Skyrim.esm", "0C3EDF:Skyrim.esm"],
    "sabrecat": ["013200:Skyrim.esm", "013202:Skyrim.esm", "00D0B6:Dawnguard.esm"],
    "bear": ["0131E7:Skyrim.esm", "0131E8:Skyrim.esm", "0131E9:Skyrim.esm"],
    "atronach": ["0131F5:Skyrim.esm", "0131F6:Skyrim.esm", "0131F7:Skyrim.esm"],
    "slaughterfish": ["013203:Skyrim.esm"], "mammoth": ["0131FF:Skyrim.esm"], "wolf": ["01320A:Skyrim.esm"],
    "wisp": ["013208:Skyrim.esm", "013209:Skyrim.esm", "0F1182:Skyrim.esm"], "wispmother": ["013208:Skyrim.esm"],
    "chicken": ["0A919D:Skyrim.esm"], "horse": ["0131FD:Skyrim.esm"]}
# classes told by a word in the enemy's display name (FB_Controller.ClassesOf)
NAMECLASSES = {
    "draugrboss": ["Deathlord", "Overlord", "Scourge"], "deathlord": ["Deathlord"],
    "banditchief": ["Bandit Chief", "Chief"], "necromaster": ["Master Necromancer", "Arch Necromancer"],
    "justiciar": ["Justiciar"], "falmershadow": ["Shadowmaster"], "dremoralord": ["Valkynaz", "Markynaz", "Dremora Lord"],
    "frostgiant": ["Frost Giant"], "briarheart": ["Briarheart"], "guard": ["Guard"], "ogre": ["Ogre"],
    "dragon:blood": ["Blood Dragon"], "dragon:frost": ["Frost Dragon"], "dragon:elder": ["Elder Dragon"],
    "dragon:ancient": ["Ancient Dragon"], "dragon:revered": ["Revered Dragon"], "dragon:legendary": ["Legendary Dragon"]}'''))
G.append(('''    data["classes"] = {k: [c.form(f) for f in v] for k, v in CLASSES.items()}''',
          '''    data["classes"] = {k: [c.form(f) for f in v] for k, v in CLASSES.items()}
    data["nameclasses"] = NAMECLASSES'''))
patch("compile_gates.py", G)

# ------------------------------------------------------------------ FB_Controller.psc
C = []
C.append(("Int jClasses\n", "Int jClasses\nInt jNameClasses\n"))
C.append(('''	jClasses = JMap.getObj(jRoot, "classes")''', '''	jClasses = JMap.getObj(jRoot, "classes")
	jNameClasses = JMap.getObj(jRoot, "nameclasses")'''))
C.append(('''		i += 1
	EndWhile
	Return out
EndFunction''', '''		i += 1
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
EndFunction'''))
C.append(('''	If bark
		If now < NextBark
			Return
		EndIf''', '''	If bark
		; a fresh combat moment may bark 45 s after the last bark instead of 120 s
		If now < NextBark && !(MomentBark && now >= NextBark - 75.0)
			Return
		EndIf'''))
patch(os.path.join("scripts", "FB_Controller.psc"), C)

NEWFUNCS = '''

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
'''
p = os.path.join(H, "scripts", "FB_Controller.psc")
s = open(p, encoding="utf-8").read()
assert "Function CombatTick" not in s
open(p, "w", encoding="utf-8", newline="").write(s.rstrip("\n") + "\n" + NEWFUNCS)
print("controller: moment functions appended")

# ------------------------------------------------------------------ FB_PlayerAlias.psc
A = []
A.append(('''		If !InCombat
			CombatTicks = 0
			StorageUtil.SetIntValue(c, "fbf_lowhp_fight", 0)
		EndIf
		CombatTicks += 1''', '''		If !InCombat
			CombatTicks = 0
			StorageUtil.SetIntValue(c, "fbf_lowhp_fight", 0)
			c.CombatBegin()
		EndIf
		CombatTicks += 1
		Bool mNew = c.CombatTick(CombatTicks)'''))
A.append(('''		If CombatTicks == 2
			c.LastClasses = c.ClassesOf(c.LastTarget)
			c.Fire(c.K_COMBAT, c.LastTarget, 0.0, c.LastClasses)
		EndIf''', '''		If CombatTicks == 2
			c.LastClasses = c.ClassesOf(c.LastTarget)
			c.Fire(c.K_COMBAT, c.LastTarget, 0.0, c.LastClasses)
		ElseIf CombatTicks > 2 && mNew
			c.MomentFlush()
		EndIf'''))
A.append(('''	If akKiller == Game.GetPlayer()
		FB_Controller c = Ctrl()
		c.Fire(c.K_KILL, akVictim, 0.0, c.ClassesOf(akVictim))
	EndIf''', '''	FB_Controller c = Ctrl()
	If InCombat
		c.KillMoments(akVictim, akKiller)
	EndIf
	If akKiller == Game.GetPlayer()
		c.Fire(c.K_KILL, akVictim, 0.0, c.ClassesOf(akVictim))
	EndIf'''))
A.append(('''	FB_Controller c = Ctrl()
	c.Fire(c.K_SPELL, sp, 0.0, tags)''', '''	FB_Controller c = Ctrl()
	If InCombat
		Int lvl = me.GetSkillLevel()
		If lvl >= 75
			c.Moment("player_casting_a_master_or_expert_spell")
			c.Moment("player_cast_a_master_or_expert_spell_this_fight")
		EndIf
		If lvl >= 100
			c.Moment("player_casting_a_master_spell")
		EndIf
		Keyword kShock = Game.GetFormFromFile(0x01CEAF, "Skyrim.esm") as Keyword
		If kShock && (sp.HasKeyword(kShock) || me.HasKeyword(kShock))
			c.Moment("player_casting_lightning")
		EndIf
		If arch == "Frenzy"
			c.Moment("player_casts_an_illusion_frenzy_spell")
		EndIf
		c.MomentFlush()
	EndIf
	c.Fire(c.K_SPELL, sp, 0.0, tags)'''))
patch(os.path.join("scripts", "FB_PlayerAlias.psc"), A)
