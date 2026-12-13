ScriptName ROA_QuestScript extends Quest

bool bDBG_Conduit = false
float DestructionSkillLevel
float HealthRateMultAV
bool bPlayerCancelledRitual = false
float CostMultCached = 1.0
float LastClassDiscountFrac = 0.0
float AssistCadenceMult = 1.0
float MaxAVHealth
float RollIntensity2 = -1.0
int AssistStacks_ActiveEpoch = 0
float HealthRateAV
float RitualRunTime
float BaseAVStamina
bool bAssistStackDeltaRegistered = false
int ROA_TierCached = 1
bool DisableFailTutorial = false
int ROA_REQ_MASTER_MIN = 90
int ROA_RitualSerial = 0
float EffectiveMagCached
float RollFrac2
float RollCostBase3
float RitualEndMagickaPctPreOutcome = 0.0
float IllusionSkillLevel
float MagickaRateMultAV
float RollMag3
float ROA_TIER5_POINTS_MIN = 14.5
float RitualBaseIntensityCached = -1.0
float RollMag2
int AssistStacks_Peak = 0
float CurrentAVStamina
magiceffect ROA_CachedPrimaryEffect
float RitualStartMagickaPctForXP = 1.0
int RitualPotionEscalationRecastCount = 0
float ROA_BandLowCached = 0.7
int ROA_PenaltySpellMaxDurationCached = -1
bool bDBG_Tribunal = false
float RollFrac1
float ConjurationSkillLevel
float ROA_BandHighCached = 1.2
float RollCostFinal3
float MagickaRatioSoftKnee = 0.35
bool bDBG_Warden = false
float Assist_HealthCostPerSecond
int PlayerLevel
float RollMag1
int LastClassReqTier = 0
float ROA_PenaltySpellMaxMagnitudeCached = -1.0
float RollTimestamp
float RollTime1
float RollAssistDur1
float MagickaRateAV
int RitualPotionHealthDamageAppliedCount = 0
float RitualBaseTotalDrainCached = 0.0
float StaminaPctAV
float RollIntensity1 = -1.0
spell RollSpell3
float HealthPctAV
float StoredSchoolSkillFrac
bool bPotionEscalationUseDuplicate = true
spell ROA_CachedPrimarySpell
int RitualPotionEscalationRecastGraceTicks = 0
bool bSkillCacheValid = false
float RitualEndMagickaPreOutcome
float EnchantingSkillLevel
int RollHint3 = 0
float RollTime3
float AlterationSkillLevel
float ROA_POI_LastSuccessGameTime
string StoredSpellSchool
float ROA_BandFracCached = 0.0
float ROA_TIER3_POINTS_MIN = 6.5
float StoredCostRatio
float PreviewMagnitude
objectreference FXFollowMotesSpawnRef
float UnexplainedMagickaSurplusEMA
bool AssistPeakEMA_Init = false
float MaxAVStamina
bool bDBG_Any = false
float RollFrac3
int ROA_REQ_APPRENTICE_MIN = 25
int ROA_REQ_NOVICE_MIN = 0
float Magnitude
int LastClassReq = 0
float RestorationSkillLevel
int RollHint2 = 0
int RollHint1 = 0
bool bIsRitualRunning = false
int ROA_CachedPrimaryBestReq = -1
int ROA_POI_LastPenaltyCountRolled = -1
int ROA_PenaltySpellEffectIndexCached = -1
bool bRearmCheckInProgress = false
float ROA_TIER6_POINTS_MIN = 18.5
float RollAssistDur2
float RollCostFinal1
float StaminaRateMultAV
int RitualPotionEscalationCooldownTicks = 0
float ROA_TIER2_POINTS_MIN = 1.5
bool bDBG_Sigil = false
int RitualMagickaPotionEscalatedCount = 0
int RitualMagickaPotionCount = 0
bool Final_Outcome_Pass = false
float RollCostFinal2
float LearntSpellCostBASE
int RitualRunTimeInt
int RitualActiveSpellSide = -1
int AssistStacks_Live = 0
int AssistPeakEMA_Samples = 0
int ROA_REQ_ADEPT_MIN = 50
int TotalMagicSkillSumINT = 0
float ConcentrationMult
float RollCostBase1
float RollAssistDur3
bool bDBG_Reliquary = false
spell RollSpell2
int ROA_REQ_EXPERT_MIN = 75
int SpellToLearnCastType
float BaseAVMagicka
float CurrentAVMagicka
float LearntSpellRawCost
float RitualCurrentIntensityCached = -1.0
float AssistDurMaxCached
Form FXFollowMotesForm
float RollCostBase2
float CurrentAVHealth
float AssistSpellDurationSec
float AssistDurMinCached
float ROA_TargetTotalCached = 0.0
float MaxAVMagicka
float RollIntensity3 = -1.0
bool bPotionEscalationPending = false
float Assist_MagRestorePerSecond
float LearnFinalMag
bool UnexplainedSurplusEMA_Init = false
float RitualStartHealthPctForXP = 1.0
float ROA_TIER4_POINTS_MIN = 10.5
float LearntSpellCost
float RollTime2
float RitualStartMagicka
float BaselineRitualTime
float StaminaRateAV
float MagickaPctAV
bool ImpossibleSpell = false
float CurrentAVCarryWeight
float MagickaRatioSoftCap = 125.0
float RitualEndHealthPctPreOutcome = 0.0
float RitualPotionHealthDamageBaseMagnitude = 0.0
float BaseAVHealth
spell RollSpell1
float AssistPeakEMA = 0.0

formlist Property ROA_FailureSpells_Destruction_FLST Auto

globalvariable Property ROA_RitualDifficultyClass_GV Auto

int Property ROA_PotionHealthDamageMaxBatchCasts = 5 Auto

formlist Property ROA_FailureSpells_Restoration_FLST Auto

formlist Property ROA_Ignorance_Messages_FLST Auto

spell Property ROA_PotionHealthDamage Auto

formlist Property ROA_FailureSpells_Alteration_FLST Auto

globalvariable Property ROA_ArcaneConfluence_ProbMult Auto

globalvariable Property ROA_IsLearning Auto

keyword Property MagicAlchRestoreMagicka Auto

spell Property ROA_success_spell Auto

globalvariable Property ROA_AssistSpellDur_Max Auto

globalvariable Property ROA_TutorialFlags Auto

globalvariable Property ROA_DBG_Warden Auto

spell Property LearnedSpell Auto

magiceffect Property ROA_PenaltySpell_MagickaRate Auto

float Property ROA_PotionHealthDamageMinMagnitude = 1.0 Auto

message Property ROA_forget_message Auto

float Property RitualMaxTime Auto

globalvariable Property ROA_DBG_Conduit Auto

int Property ROA_PotionHealthDamageBaseDuration = 5 Auto

objectreference Property ReturnAnchorRef Auto

globalvariable Property ROA_AssistPeak_Last Auto

formlist Property ROA_FailureSpells_Generic_FLST Auto

globalvariable Property ROA_CurrentDifficultyTier_GV Auto

spell Property ROA_PlacesOfInterestSpell_TRIGGER Auto

spell Property ROA_SpellToLearn Auto

objectreference Property ReturnAnchorHome Auto

globalvariable Property ROA_AssistPeak_Epoch Auto

float Property ROA_PotionHealthDamageHealthFraction = 0.0125 Auto

globalvariable Property ROA_DBG_Sigil Auto

globalvariable Property ROA_DBG_Reliquary Auto

spell Property ROA_PenaltySpell Auto

spell Property ROA_learning_spell_Duplicate Auto

globalvariable Property ROA_RitualOutcome Auto

float Property ROA_POI_SuccessCooldownHours = 24.0 Auto

globalvariable Property ROA_PenaltySpell_Count Auto

int Property FLAG_TUT_RITUAL_OUTCOME_FAIL = 8 AutoReadOnly

globalvariable Property ROA_force_3rd_person_toggle Auto

referencealias Property ROA_PlayerAlias Auto

formlist Property ROA_FailureSpells_Conjuration_FLST Auto

int Property FLAG_TUT_RITUAL_INTRO_1 = 1 AutoReadOnly

magiceffect Property ROA_Learning_damage_magicka Auto

globalvariable Property ROA_GrantedXP_Mult Auto

globalvariable Property ROA_PenaltySpell_toggle Auto

Quest Property ROA_ArcanaMainQuest Auto

float Property RitualMinTime Auto

globalvariable Property ROA_cost_mult Auto

actor Property PlayerRef Auto

message Property ROA_cancel_message Auto

formlist Property ROA_FailureSpells_Illusion_FLST Auto

spell Property ROA_learning_spell Auto

spell Property ROA_LearningPersistentVFXSpell Auto

globalvariable Property ROA_DBG_Tribunal Auto

spell Property ROA_LearningEquipSpell Auto

globalvariable Property ROA_AssistStacks_Epoch Auto

float Property ROA_PotionHealthDamageMaxMagnitude = 25.0 Auto

int Property FLAG_TUT_RITUAL_INTRO_2 = 2 AutoReadOnly

int Property FLAG_TUT_RITUAL_OUTCOME_PASS = 4 AutoReadOnly

magiceffect Property ROA_PlacesOfInterestSpellMGEFF_MAGICKA Auto

globalvariable Property ROA_AssistStacks_Current Auto

globalvariable Property ROA_RitualMaxTime Auto

int Property RitualPotionEscalationRecastGraceMaxTicks = 15 Auto

globalvariable Property ROA_AssistSpellDur_Min Auto

int Property RitualPotionEscalationCooldownMaxTicks = 20 Auto

float Property RollResetTime = 30.0 Auto

int Property ROA_PotionHealthDamageDurationPerExtraPotion = 1 Auto

int Property ROA_PotionHealthDamageMinDuration = 5 Auto

globalvariable Property ROA_RitualMinTime Auto

int Property FLAG_TUT_ARCANE_CONFLUENCE = 16 AutoReadOnly

formlist Property ROA_Difficulty_Messages_FLST Auto

message Property ROA_Start_Message Auto

Function ROA_Log(string msg, globalvariable dbgGate, bool doNotify)
    bool gateOn = false
    if !(dbgGate == None)
        gateOn = dbgGate.GetValueInt() == 1
    else
        gateOn = bDBG_Any
    endif
    if !gateOn
        return
    endif
    debug.Trace("[ROA] " + msg, 0)
    if doNotify
        debug.Notification(msg)
    endif
EndFunction

Function ROA_Trace(string msg)
    ROA_Log(msg, None, false)
EndFunction

Function ROA_RefreshDebugCache()
    bDBG_Sigil = !(ROA_DBG_Sigil == None) && ROA_DBG_Sigil.GetValueInt() == 1
    bDBG_Warden = !(ROA_DBG_Warden == None) && ROA_DBG_Warden.GetValueInt() == 1
    bDBG_Conduit = !(ROA_DBG_Conduit == None) && ROA_DBG_Conduit.GetValueInt() == 1
    bDBG_Tribunal = !(ROA_DBG_Tribunal == None) && ROA_DBG_Tribunal.GetValueInt() == 1
    bDBG_Reliquary = !(ROA_DBG_Reliquary == None) && ROA_DBG_Reliquary.GetValueInt() == 1
    bDBG_Any = bDBG_Sigil || bDBG_Warden || bDBG_Conduit || bDBG_Tribunal || bDBG_Reliquary
EndFunction

Function ROA_AliasSyncPlayer(actor akPlayer)
    if bDBG_Sigil
        ROA_Log("ROA_AliasSyncPlayer fired | akPlayer=" + akPlayer, ROA_DBG_Sigil, false)
    endif
    if !(akPlayer == None)
        PlayerRef = akPlayer
    endif
    if PlayerRef == None
        PlayerRef = game.GetPlayer()
    endif
EndFunction

bool Function ROA_IsRitualRunning()
    return bIsRitualRunning
EndFunction

Function ROA_SetAliasMagicEffectWatcher(bool abEnable)
    if ROA_PlayerAlias == None
        return
    endif
    roa_refaliasscript aliasScript = (ROA_PlayerAlias as roa_refaliasscript)
    if aliasScript == None
        return
    endif
    aliasScript.ROA_SetMagicEffectWatcher(abEnable)
EndFunction

Function ROA_AliasOnInit()
    if bDBG_Sigil
        ROA_Log("ROA_AliasOnInit fired", ROA_DBG_Sigil, false)
    endif
    if ROA_ArcanaMainQuest == None
        ROA_ArcanaMainQuest = (Self as Quest)
    endif
    if ROA_ArcanaMainQuest.GetStageDone(200)
        if bDBG_Sigil
            ROA_Log("ROA_AliasOnInit -> stage200 detected, calling ROA_InternalHardReset()", ROA_DBG_Sigil, false)
        endif
        ROA_InternalHardReset()
        return
    endif
    ROA_ArcanaMainQuest.SetStage(20)
    RitualMaxTime = ROA_RitualMaxTime.GetValue()
    RitualMinTime = ROA_RitualMinTime.GetValue()
    RegisterForSingleUpdate(15.0)
    CostMultCached = ROA_cost_mult.GetValue()
    if CostMultCached <= 0.0
        CostMultCached = 1.0
    endif
    if bDBG_Reliquary
        ROA_Log("ROA_[reliquary] ROA_AliasOnInit: CostMult=" + ((CostMultCached * 100.0) as int) + "%", ROA_DBG_Reliquary, true)
    endif
    debug.Notification("Rite of Arcana v4.5.7 loaded")
EndFunction

Function ROA_AliasOnPlayerLoadGame()
    if bDBG_Reliquary
        if bDBG_Sigil
            ROA_Log("ROA_AliasOnPlayerLoadGame fired", ROA_DBG_Sigil, false)
        endif
    endif
    if ROA_ArcanaMainQuest == None
        ROA_ArcanaMainQuest = (Self as Quest)
    endif
    if ROA_ArcanaMainQuest.GetStageDone(200)
        if bDBG_Reliquary
            if bDBG_Sigil
                ROA_Log("ROA_AliasOnPlayerLoadGame -> stage200 detected, calling ROA_InternalHardReset()", ROA_DBG_Sigil, false)
            endif
        endif
        ROA_InternalHardReset()
        return
    endif
    RitualMaxTime = ROA_RitualMaxTime.GetValue()
    RitualMinTime = ROA_RitualMinTime.GetValue()
    CostMultCached = ROA_cost_mult.GetValue()
    if CostMultCached <= 0.0
        CostMultCached = 1.0
    endif
    RegisterForSingleUpdate(15.0)
    bool bLoadHadRitualResidue = ROA_ShouldCleanRitualResidueOnLoad()
    bIsRitualRunning = false
    ROA_SetLearningFlag(false)
    ROA_SetRitualMenuWatcher(false)
    ROA_ResetPotionEscalationState()
    if !(ReturnAnchorRef == None) && !(ReturnAnchorHome == None)
        ReturnAnchorRef.MoveTo(ReturnAnchorHome, 0.0, 0.0, 0.0, true)
    endif
    bPlayerCancelledRitual = false
    Final_Outcome_Pass = false
    ImpossibleSpell = false
    DisableFailTutorial = false
    bRearmCheckInProgress = false
    ROA_ClearCurrentDifficultyTier()
    ROA_RepairPenaltyStackCounter()
    if bLoadHadRitualResidue
        ROA_CleanupRitualResidueOnLoad()
    elseif bDBG_Sigil
        ROA_Log("ROA_AliasOnPlayerLoadGame: no active/stale ROA ritual residue found; skipping hand/spell cleanup", ROA_DBG_Sigil, false)
    endif
    float now = utility.GetCurrentRealTime()
    if !(RollSpell1 == None) || !(RollSpell2 == None) || !(RollSpell3 == None)
        RollTimestamp = now
    else
        RollTimestamp = 0.0
    endif
    if bDBG_Reliquary
        ROA_Log("ROA_[reliquary] ROA_AliasOnPlayerLoadGame: CostMult=" + ((CostMultCached * 100.0) as int) + "%", ROA_DBG_Reliquary, true)
    endif
EndFunction

bool Function ROA_ShouldCleanRitualResidueOnLoad()
    if bIsRitualRunning
        return true
    endif
    if !(ROA_IsLearning.GetValueInt() == 0)
        return true
    endif
    spell leftSpell = PlayerRef.GetEquippedSpell(0)
    spell rightSpell = PlayerRef.GetEquippedSpell(1)
    if leftSpell == ROA_LearningEquipSpell || rightSpell == ROA_LearningEquipSpell
        return true
    endif
    if PlayerRef.HasMagicEffect(ROA_Learning_damage_magicka)
        return true
    endif
    if PlayerRef.HasSpell(ROA_LearningEquipSpell)
        return true
    endif
    if PlayerRef.HasSpell(ROA_learning_spell)
        return true
    endif
    if PlayerRef.HasSpell(ROA_learning_spell_Duplicate)
        return true
    endif
    if PlayerRef.HasSpell(ROA_LearningPersistentVFXSpell)
        return true
    endif
    if PlayerRef.HasSpell(ROA_PotionHealthDamage)
        return true
    endif
    return false
EndFunction

Function ROA_CleanupRitualResidueOnLoad()
    spell leftSpell = PlayerRef.GetEquippedSpell(0)
    spell rightSpell = PlayerRef.GetEquippedSpell(1)
    if leftSpell == ROA_LearningEquipSpell
        PlayerRef.UnequipSpell(ROA_LearningEquipSpell, 0)
    endif
    if rightSpell == ROA_LearningEquipSpell
        PlayerRef.UnequipSpell(ROA_LearningEquipSpell, 1)
    endif
    PlayerRef.DispelSpell(ROA_learning_spell)
    PlayerRef.RemoveSpell(ROA_learning_spell)
    PlayerRef.DispelSpell(ROA_learning_spell_Duplicate)
    PlayerRef.RemoveSpell(ROA_learning_spell_Duplicate)
    PlayerRef.DispelSpell(ROA_LearningPersistentVFXSpell)
    PlayerRef.RemoveSpell(ROA_LearningPersistentVFXSpell)
    PlayerRef.DispelSpell(ROA_PotionHealthDamage)
    PlayerRef.RemoveSpell(ROA_PotionHealthDamage)
    PlayerRef.DispelSpell(ROA_LearningEquipSpell)
    PlayerRef.RemoveSpell(ROA_LearningEquipSpell)
    if bDBG_Sigil
        ROA_Log("ROA_AliasOnPlayerLoadGame: cleaned stale ROA ritual residue", ROA_DBG_Sigil, false)
    endif
EndFunction

Function ROA_HandleSpellTomeRead(Book akBook, spell akSpell, objectreference akContainer)
    ROA_RefreshDebugCache()
    if bDBG_Sigil
        ROA_Log("ROA_HandleSpellTomeRead fired | akBook=" + akBook + " akSpell=" + akSpell + " akContainer=" + akContainer, ROA_DBG_Sigil, false)
    endif
    RitualMaxTime = ROA_RitualMaxTime.GetValue()
    RitualMinTime = ROA_RitualMinTime.GetValue()
    CostMultCached = ROA_cost_mult.GetValue()
    if CostMultCached <= 0.0
        CostMultCached = 1.0
    endif
    ROA_SpellToLearn = akSpell
    if bDBG_Sigil
        ROA_Log("ROA_[sigil] ROA_HandleSpellTomeRead: Tome " + ROA_SpellToLearn.GetName(), ROA_DBG_Sigil, true)
    endif
    DisableFailTutorial = false
    BaselineRitualTime = (RitualMinTime + RitualMaxTime) * 0.5
    if bIsRitualRunning
        debug.Notification("I'm already attempting to learn a spell!")
        return
    endif
    if !(PlayerRef.GetSitState() == 0)
        debug.Notification("I should stand before learning any spell.")
        return
    endif
    if PlayerRef.HasSpell(ROA_SpellToLearn)
        forget_spell(ROA_SpellToLearn)
        return
    endif
    if PlayerRef.GetEquippedSpell(0) == ROA_LearningEquipSpell || PlayerRef.GetEquippedSpell(1) == ROA_LearningEquipSpell
        int c = ROA_cancel_message.Show(0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)
        if c == 1
            DisableFailTutorial = true
            SpellRemove()
            return
        endif
        return
    endif
    magiceffect primaryEff = GetPrimaryMagicEffectSafe(ROA_SpellToLearn)
    if primaryEff == None
        debug.Messagebox("This tome's magic feels... incomplete. I cannot interpret it.")
        return
    endif
    if !(ROA_RitualDifficultyClass_GV == None)
        int reqTier = primaryEff.GetSkillLevel()
        ROA_RitualDifficultyClass_GV.SetValueInt(ROA_ClassIntFromReq(reqTier))
    endif
    if bDBG_Sigil
        ROA_DumpDifficultySnapshot("TOME_EARLY", ROA_SpellToLearn, primaryEff)
    endif
    SpellToLearnCastType = primaryEff.GetCastingType()
    float now = utility.GetCurrentRealTime()
    if RollTimestamp > 0.0
        float dtRoll = now - RollTimestamp
        if dtRoll < 0.0
            RollSpell1 = None
            RollSpell2 = None
            RollSpell3 = None
            RollTime1 = 0.0
            RollTime2 = 0.0
            RollTime3 = 0.0
            RollAssistDur1 = 0.0
            RollAssistDur2 = 0.0
            RollAssistDur3 = 0.0
            RollMag1 = 0.0
            RollMag2 = 0.0
            RollMag3 = 0.0
            RollCostBase1 = 0.0
            RollCostBase2 = 0.0
            RollCostBase3 = 0.0
            RollCostFinal1 = 0.0
            RollCostFinal2 = 0.0
            RollCostFinal3 = 0.0
            RollFrac1 = 0.0
            RollFrac2 = 0.0
            RollFrac3 = 0.0
            RollIntensity1 = -1.0
            RollIntensity2 = -1.0
            RollIntensity3 = -1.0
            RollHint1 = 0
            RollHint2 = 0
            RollHint3 = 0
            RollTimestamp = 0.0
        elseif dtRoll > RollResetTime
            RollSpell1 = None
            RollSpell2 = None
            RollSpell3 = None
            RollTime1 = 0.0
            RollTime2 = 0.0
            RollTime3 = 0.0
            RollAssistDur1 = 0.0
            RollAssistDur2 = 0.0
            RollAssistDur3 = 0.0
            RollMag1 = 0.0
            RollMag2 = 0.0
            RollMag3 = 0.0
            RollCostBase1 = 0.0
            RollCostBase2 = 0.0
            RollCostBase3 = 0.0
            RollCostFinal1 = 0.0
            RollCostFinal2 = 0.0
            RollCostFinal3 = 0.0
            RollFrac1 = 0.0
            RollFrac2 = 0.0
            RollFrac3 = 0.0
            RollIntensity1 = -1.0
            RollIntensity2 = -1.0
            RollIntensity3 = -1.0
            RollHint1 = 0
            RollHint2 = 0
            RollHint3 = 0
            RollTimestamp = 0.0
        endif
    endif
    PlayerLevel = PlayerRef.GetLevel()
    ROA_RefreshPlayerStats(false, true, false, false, false)
    if !bSkillCacheValid
        ROA_RefreshPlayerStats(false, false, false, true, false)
    endif
    StoredSpellSchool = primaryEff.GetAssociatedSkill()
    float _schoolSkill = 0.0
    if !(StoredSpellSchool == "")
        _schoolSkill = PlayerRef.GetAV(StoredSpellSchool)
    endif
    if _schoolSkill <= 0.0
        float avgSkill = (AlterationSkillLevel + ConjurationSkillLevel + DestructionSkillLevel + IllusionSkillLevel + RestorationSkillLevel) / 5.0
        _schoolSkill = avgSkill
    endif
    StoredSchoolSkillFrac = _schoolSkill / 100.0
    if StoredSchoolSkillFrac < 0.0
        StoredSchoolSkillFrac = 0.0
    elseif StoredSchoolSkillFrac > 1.0
        StoredSchoolSkillFrac = 1.0
    endif
    float _cachedCostBase = 0.0
    float _cachedCostFinal = 0.0
    if ROA_SpellToLearn == RollSpell1 && RollCostFinal1 > 0.0
        _cachedCostBase = RollCostBase1
        _cachedCostFinal = RollCostFinal1
    elseif ROA_SpellToLearn == RollSpell2 && RollCostFinal2 > 0.0
        _cachedCostBase = RollCostBase2
        _cachedCostFinal = RollCostFinal2
    elseif ROA_SpellToLearn == RollSpell3 && RollCostFinal3 > 0.0
        _cachedCostBase = RollCostBase3
        _cachedCostFinal = RollCostFinal3
    endif
    float rawEffCost = 0.0
    if _cachedCostFinal > 0.0
        rawEffCost = _cachedCostBase
    else
        rawEffCost = ROA_SpellToLearn.GetEffectiveMagickaCost(PlayerRef)
    endif
    LearntSpellRawCost = ROA_SpellToLearn.GetMagickaCost()
    if bDBG_Sigil
        ROA_Log("COST[TOME] rawEffCost=" + rawEffCost, ROA_DBG_Sigil, false)
    endif
    LearntSpellCostBASE = rawEffCost
    LearntSpellCost = LearntSpellCostBASE
    if _cachedCostFinal > 0.0
        LearntSpellCost = _cachedCostFinal
        if SpellToLearnCastType == 2
            if LearntSpellCostBASE > 0.0
                ConcentrationMult = LearntSpellCost / LearntSpellCostBASE
            else
                ConcentrationMult = 1.0
            endif
        else
            ConcentrationMult = 1.0
        endif
    endif
    if SpellToLearnCastType == 2
        if _cachedCostFinal <= 0.0
            ConcentrationMult = CalcConcentrationMult(ROA_SpellToLearn)
            LearntSpellCost = LearntSpellCostBASE * ConcentrationMult
        endif
    endif
    float ratioMag = SoftCapMagickaForRatio(MaxAVMagicka)
    StoredCostRatio = LearntSpellCost / ratioMag
    if MaxAVMagicka <= 0.0
        ImpossibleSpell = true
    else
        ImpossibleSpell = LearntSpellCost > MaxAVMagicka
    endif
    float HealthDominance = 0.0
    if MaxAVHealth > MaxAVMagicka && MaxAVHealth > 0.0
        HealthDominance = (MaxAVHealth - MaxAVMagicka) / MaxAVHealth
    endif
    if HealthDominance < 0.0
        HealthDominance = 0.0
    elseif HealthDominance > 1.0
        HealthDominance = 1.0
    endif
    float RollBias = 1.0 - HealthDominance * 0.08
    int rollSlot = 0
    if ROA_SpellToLearn == RollSpell1
        rollSlot = 1
        RitualRunTime = RollTime1
        RitualBaseIntensityCached = RollIntensity1
        RollTimestamp = now
    elseif ROA_SpellToLearn == RollSpell2
        rollSlot = 2
        RitualRunTime = RollTime2
        RitualBaseIntensityCached = RollIntensity2
        RollTimestamp = now
    elseif ROA_SpellToLearn == RollSpell3
        rollSlot = 3
        RitualRunTime = RollTime3
        RitualBaseIntensityCached = RollIntensity3
        RollTimestamp = now
    elseif RollSpell1 == None
        rollSlot = 1
        RollSpell1 = ROA_SpellToLearn
        RollTimestamp = now
        RitualRunTime = calculate_ritual_time(ROA_SpellToLearn)
        RollTime1 = RitualRunTime
        RollIntensity1 = RitualBaseIntensityCached
    elseif RollSpell2 == None
        rollSlot = 2
        RollSpell2 = ROA_SpellToLearn
        RollTimestamp = now
        RitualRunTime = calculate_ritual_time(ROA_SpellToLearn)
        RollTime2 = RitualRunTime
        RollIntensity2 = RitualBaseIntensityCached
    elseif RollSpell3 == None
        rollSlot = 3
        RollSpell3 = ROA_SpellToLearn
        RollTimestamp = now
        RitualRunTime = calculate_ritual_time(ROA_SpellToLearn)
        RollTime3 = RitualRunTime
        RollIntensity3 = RitualBaseIntensityCached
    else
        debug.Messagebox("Still weighing the dangers...\n\nI should wait before attempting another spell.")
        DisableFailTutorial = true
        return
    endif
    if rollSlot == 1
        RollCostBase1 = LearntSpellCostBASE
        RollCostFinal1 = LearntSpellCost
    elseif rollSlot == 2
        RollCostBase2 = LearntSpellCostBASE
        RollCostFinal2 = LearntSpellCost
    elseif rollSlot == 3
        RollCostBase3 = LearntSpellCostBASE
        RollCostFinal3 = LearntSpellCost
    endif
    SyncAssistDurationConfig()
    if rollSlot == 1
        if RollAssistDur1 > 0.0
            AssistSpellDurationSec = RollAssistDur1
        else
            if AssistSpellDurationSec <= 0.0
                calculate_ritual_time(ROA_SpellToLearn)
            endif
            RollAssistDur1 = AssistSpellDurationSec
        endif
    elseif rollSlot == 2
        if RollAssistDur2 > 0.0
            AssistSpellDurationSec = RollAssistDur2
        else
            if AssistSpellDurationSec <= 0.0
                calculate_ritual_time(ROA_SpellToLearn)
            endif
            RollAssistDur2 = AssistSpellDurationSec
        endif
    elseif rollSlot == 3
        if RollAssistDur3 > 0.0
            AssistSpellDurationSec = RollAssistDur3
        else
            if AssistSpellDurationSec <= 0.0
                calculate_ritual_time(ROA_SpellToLearn)
            endif
            RollAssistDur3 = AssistSpellDurationSec
        endif
    endif
    if RitualRunTime < RitualMinTime
        RitualRunTime = RitualMinTime
    elseif RitualRunTime > RitualMaxTime
        RitualRunTime = RitualMaxTime
    endif
    if RitualBaseIntensityCached < 0.0
        RitualBaseIntensityCached = ROA_Warden_EstimateIntensityFromRitualTime(RitualRunTime)
    endif
    if rollSlot == 1
        RollTime1 = RitualRunTime
        RollIntensity1 = RitualBaseIntensityCached
    elseif rollSlot == 2
        RollTime2 = RitualRunTime
        RollIntensity2 = RitualBaseIntensityCached
    elseif rollSlot == 3
        RollTime3 = RitualRunTime
        RollIntensity3 = RitualBaseIntensityCached
    endif
    int _rt = (RitualRunTime as int)
    if RitualRunTime - _rt >= 0.5
        _rt = _rt + 1
    endif
    if _rt < 1
        _rt = 1
    endif
    RitualRunTimeInt = _rt
    RitualRunTime = _rt
    if bDBG_Sigil
        ROA_Log("ROA - [OnSpellTomeRead] RitualTime=" + RitualRunTimeInt, ROA_DBG_Sigil, false)
    endif
    ConfigureHandheldSpell()
    PreviewMagnitude = 0.0
    float cachedPrevMag = 0.0
    if rollSlot == 1
        cachedPrevMag = RollMag1
    elseif rollSlot == 2
        cachedPrevMag = RollMag2
    elseif rollSlot == 3
        cachedPrevMag = RollMag3
    endif
    if cachedPrevMag > 0.0
        PreviewMagnitude = cachedPrevMag
        if rollSlot == 1
            ROA_BandFracCached = RollFrac1
        elseif rollSlot == 2
            ROA_BandFracCached = RollFrac2
        elseif rollSlot == 3
            ROA_BandFracCached = RollFrac3
        endif
    else
        PreviewMagnitude = calculate_ritual_magnitude(ROA_SpellToLearn, RitualRunTime, true)
    endif
    int diffMsg = 0
    if rollSlot == 1
        diffMsg = RollHint1
    elseif rollSlot == 2
        diffMsg = RollHint2
    elseif rollSlot == 3
        diffMsg = RollHint3
    endif
    if diffMsg == 0
        diffMsg = ShowDifficultyHint(ROA_SpellToLearn, false)
        if rollSlot == 1
            RollHint1 = diffMsg
        elseif rollSlot == 2
            RollHint2 = diffMsg
        elseif rollSlot == 3
            RollHint3 = diffMsg
        endif
    endif
    message chosenMsg = None
    if diffMsg >= 101
        int idxIgn = diffMsg - 101
        if !(ROA_Ignorance_Messages_FLST == None)
            chosenMsg = (ROA_Ignorance_Messages_FLST.GetAt(idxIgn) as message)
        endif
    else
        int idxTier = diffMsg - 1
        if !(ROA_Difficulty_Messages_FLST == None)
            int maxIdx = ROA_Difficulty_Messages_FLST.GetSize() - 1
            if idxTier > maxIdx
                idxTier = maxIdx
            endif
            chosenMsg = (ROA_Difficulty_Messages_FLST.GetAt(idxTier) as message)
        endif
    endif
    if chosenMsg == None
        return
    endif
    if chosenMsg.Show(0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0) == 0
        return
    endif
    Magnitude = PreviewMagnitude
    if Magnitude <= 0.0
        Magnitude = calculate_ritual_magnitude(ROA_SpellToLearn, RitualRunTime, false)
        PreviewMagnitude = Magnitude
    endif
    if bDBG_Sigil
        int mangled_reqtier_0 = 0
        if !(primaryEff == None)
            mangled_reqtier_0 = primaryEff.GetSkillLevel()
        endif
        string className = ROA_ClassNameFromReq(mangled_reqtier_0)
        int tierNow = ROA_TierCached
        ROA_Log("ROA_[sigil] ROA_RefreshTierBand: T=" + tierNow + " B=" + ((ROA_BandLowCached * 100.0) as int) + "-" + ((ROA_BandHighCached * 100.0) as int) + " P=" + ((ROA_BandFracCached * 100.0) as int), ROA_DBG_Sigil, true)
    endif
    if diffMsg >= 101
        ROA_ApplyIgnoranceVolatileIntensity(ROA_SpellToLearn, rollSlot, diffMsg)
    endif
    ArcaneConfluenceDurationCalc(ROA_SpellToLearn)
    if bDBG_Sigil
        ROA_DumpDifficultySnapshot("TOME_READY", ROA_SpellToLearn, primaryEff)
    endif
    int dTome = (Magnitude as int)
    if bDBG_Conduit
        ROA_Log("ROA_[conduit] ROA_HandleSpellTomeRead: TomeMPS=" + dTome, ROA_DBG_Conduit, true)
    endif
    if rollSlot == 1
        RollMag1 = Magnitude
        RollFrac1 = ROA_BandFracCached
    elseif rollSlot == 2
        RollMag2 = Magnitude
        RollFrac2 = ROA_BandFracCached
    elseif rollSlot == 3
        RollMag3 = Magnitude
        RollFrac3 = ROA_BandFracCached
    endif
    ROA_POI_OnSpellTomeRead(ROA_SpellToLearn, diffMsg)
    PlayerRef.DispelSpell(ROA_learning_spell)
    PlayerRef.RemoveSpell(ROA_learning_spell)
    ROA_ConfigureRitualSpellDrain(ROA_learning_spell, Magnitude, RitualRunTimeInt)
    ROA_ConfigureRitualSpellDrain(ROA_learning_spell_Duplicate, Magnitude, RitualRunTimeInt)
    ConfigureRitualCarryWeightPenalty(RitualRunTimeInt)
    ROA_NotifyRitualDrainSnapshot("TOME_READY")
    PlayerRef.EquipSpell(ROA_LearningEquipSpell, 0)
    PlayerRef.EquipSpell(ROA_LearningEquipSpell, 1)
    PlayerRef.DrawWeapon()
    ROA_CloseTomeReadMenus()
    ROA_ShowRitualIntroTutorials()
EndFunction

Function ROA_RefreshPlayerStats(bool bHealth, bool bMagicka, bool bStamina, bool bSkills, bool bCarryWeight)
    if bHealth
        MaxAVHealth = PlayerRef.GetAVMax("Health")
        CurrentAVHealth = PlayerRef.GetAV("Health")
        BaseAVHealth = PlayerRef.GetBaseActorValue("Health")
        HealthPctAV = PlayerRef.GetAVPercentage("Health")
        HealthRateAV = PlayerRef.GetAV("HealRate")
        HealthRateMultAV = PlayerRef.GetAV("HealRateMult")
    endif
    if bMagicka
        MaxAVMagicka = PlayerRef.GetAVMax("Magicka")
        CurrentAVMagicka = PlayerRef.GetAV("Magicka")
        BaseAVMagicka = PlayerRef.GetBaseActorValue("Magicka")
        MagickaPctAV = PlayerRef.GetAVPercentage("Magicka")
        MagickaRateAV = PlayerRef.GetAV("MagickaRate")
        MagickaRateMultAV = PlayerRef.GetAV("MagickaRateMult")
    endif
    if bStamina
        MaxAVStamina = PlayerRef.GetAVMax("Stamina")
        CurrentAVStamina = PlayerRef.GetAV("Stamina")
        BaseAVStamina = PlayerRef.GetBaseActorValue("Stamina")
        StaminaPctAV = PlayerRef.GetAVPercentage("Stamina")
        StaminaRateAV = PlayerRef.GetAV("StaminaRate")
        StaminaRateMultAV = PlayerRef.GetAV("StaminaRateMult")
    endif
    if bCarryWeight
        CurrentAVCarryWeight = PlayerRef.GetAV("CarryWeight")
    endif
    if bSkills
        PlayerSkillCheck()
    endif
EndFunction

Function ROA_ApplyIgnoranceVolatileIntensity(spell akSpell, int rollSlot, int diffMsg)
    float lockedTotal = Magnitude * RitualRunTime
    if lockedTotal <= 0.0
        if ROA_TargetTotalCached > 0.0
            lockedTotal = ROA_TargetTotalCached
        endif
    endif
    if lockedTotal <= 0.0
        lockedTotal = 1.0
    endif
    float intensity = ROA_Warden_RollIgnoranceIntensity01()
    float dur = ROA_Warden_MapIntensityToRitualTimeFromIntensity(intensity)
    if dur < RitualMinTime
        dur = RitualMinTime
    elseif dur > RitualMaxTime
        dur = RitualMaxTime
    endif
    RitualRunTime = dur
    int _rt = (RitualRunTime as int)
    if RitualRunTime - _rt >= 0.5
        _rt = _rt + 1
    endif
    if _rt < 1
        _rt = 1
    endif
    RitualRunTimeInt = _rt
    RitualRunTime = _rt
    RitualBaseIntensityCached = intensity
    RitualCurrentIntensityCached = intensity
    if rollSlot == 1
        RollTime1 = RitualRunTime
        RollIntensity1 = intensity
        RollAssistDur1 = AssistSpellDurationSec
    elseif rollSlot == 2
        RollTime2 = RitualRunTime
        RollIntensity2 = intensity
        RollAssistDur2 = AssistSpellDurationSec
    elseif rollSlot == 3
        RollTime3 = RitualRunTime
        RollIntensity3 = intensity
        RollAssistDur3 = AssistSpellDurationSec
    endif
    float T = RitualRunTime
    if T <= 0.1
        T = 0.1
    endif
    float mps = lockedTotal / T
    float calm = ROA_ExperienceCalm()
    float inv = 1.0 - calm
    if inv < 0.0
        inv = 0.0
    elseif inv > 1.0
        inv = 1.0
    endif
    mps = ROA_ApplyAssistFloorTiered(mps, T, inv, ROA_TierCached)
    Magnitude = mps
    PreviewMagnitude = mps
    ROA_TargetTotalCached = mps * T
    if rollSlot == 1
        RollMag1 = Magnitude
    elseif rollSlot == 2
        RollMag2 = Magnitude
    elseif rollSlot == 3
        RollMag3 = Magnitude
    endif
    if bDBG_Sigil
        ROA_Log("ROA_[warden] IGNORANCE VOLATILITY: diffMsg=" + diffMsg + " Intensity=" + intensity + " => T=" + RitualRunTimeInt + " LockedTotal=" + lockedTotal + " => MPS=" + (Magnitude as int), ROA_DBG_Sigil, false)
    endif
EndFunction

float Function ROA_Warden_RollIgnoranceIntensity01()
    float biasHigh = 0.55
    float VOL_POWER = 2.2
    float side = utility.RandomFloat(0.0, 1.0)
    float u = utility.RandomFloat(0.0, 1.0)
    float x = math.Pow(u, VOL_POWER)
    if side <= biasHigh
        return 1.0 - x
    else
        return x
    endif
EndFunction

float Function ROA_Warden_MapIntensityToRitualTimeFromIntensity(float intensity)
    float range = RitualMaxTime - RitualMinTime
    if range <= 0.1
        return RitualMinTime
    endif
    if intensity < 0.0
        intensity = 0.0
    elseif intensity > 1.0
        intensity = 1.0
    endif
    float calmFrac = 1.0 - intensity
    float INTENSITY_CURVE = 2.6
    float eased = calmFrac
    if INTENSITY_CURVE > 0.01 && !(INTENSITY_CURVE == 1.0)
        eased = math.Pow(calmFrac, INTENSITY_CURVE)
    endif
    float dur = RitualMinTime + range * eased
    if dur < RitualMinTime
        dur = RitualMinTime
    elseif dur > RitualMaxTime
        dur = RitualMaxTime
    endif
    float ASSIST_PIVOT_TIME = 15.0
    float ASSIST_SCALE_AT_MIN = 2.0
    float ASSIST_SCALE_AT_MAX = 0.5
    float CURVE_TIME = 2.6
    float _minT = RitualMinTime
    float _maxT = RitualMaxTime
    if _minT < 1.0
        _minT = 1.0
    endif
    if _maxT < _minT
        _maxT = _minT
    endif
    float _pivot = ASSIST_PIVOT_TIME
    if _pivot < _minT
        _pivot = _minT
    elseif _pivot > _maxT
        _pivot = _maxT
    endif
    float _calm = calmFrac
    if _calm < 0.0
        _calm = 0.0
    elseif _calm > 1.0
        _calm = 1.0
    endif
    float _eased = _calm
    if CURVE_TIME > 0.01 && !(CURVE_TIME == 1.0)
        _eased = math.Pow(_calm, CURVE_TIME)
    endif
    float _ritT = _minT + (_maxT - _minT) * _eased
    if _ritT < _minT
        _ritT = _minT
    elseif _ritT > _maxT
        _ritT = _maxT
    endif
    float _scale = 1.0
    if _ritT <= _pivot
        float _denA = _pivot - _minT
        if _denA <= 0.001
            _scale = ASSIST_SCALE_AT_MIN
        else
            float _fracA = (_ritT - _minT) / _denA
            if _fracA < 0.0
                _fracA = 0.0
            elseif _fracA > 1.0
                _fracA = 1.0
            endif
            _scale = ASSIST_SCALE_AT_MIN - _fracA * (ASSIST_SCALE_AT_MIN - 1.0)
        endif
    else
        float _denB = _maxT - _pivot
        if _denB <= 0.001
            _scale = 1.0
        else
            float _fracB = (_ritT - _pivot) / _denB
            if _fracB < 0.0
                _fracB = 0.0
            elseif _fracB > 1.0
                _fracB = 1.0
            endif
            _scale = 1.0 - _fracB * (1.0 - ASSIST_SCALE_AT_MAX)
        endif
    endif
    if _scale < ASSIST_SCALE_AT_MAX
        _scale = ASSIST_SCALE_AT_MAX
    elseif _scale > ASSIST_SCALE_AT_MIN
        _scale = ASSIST_SCALE_AT_MIN
    endif
    AssistCadenceMult = _scale
    SyncAssistDurationConfig()
    float _aMin = AssistDurMinCached
    float _aMax = AssistDurMaxCached
    float _aRange = _aMax - _aMin
    if _aRange <= 0.001
        AssistSpellDurationSec = _aMin
    else
        AssistSpellDurationSec = _aMin + _aRange * _eased
        if AssistSpellDurationSec < _aMin
            AssistSpellDurationSec = _aMin
        elseif AssistSpellDurationSec > _aMax
            AssistSpellDurationSec = _aMax
        endif
    endif
    return dur
EndFunction

Function ROA_DumpDifficultySnapshot(string tag, spell akSpell, magiceffect primaryEff)
    if PlayerRef == None
        PlayerRef = game.GetPlayer()
    endif
    if PlayerRef == None || akSpell == None
        if bDBG_Conduit
            if bDBG_Sigil
                ROA_Log("ROA_DumpDifficultySnapshot[" + tag + "] abort (PlayerRef or akSpell None)", ROA_DBG_Sigil, false)
            endif
        endif
        return
    endif
    string school = StoredSpellSchool
    if school == "" && !(primaryEff == None)
        school = primaryEff.GetAssociatedSkill()
    endif
    float schoolAV = 0.0
    float schoolBaseAV = 0.0
    if !(school == "")
        schoolAV = PlayerRef.GetAV(school)
        schoolBaseAV = PlayerRef.GetBaseActorValue(school)
    endif
    int req = -1
    if !(primaryEff == None)
        req = primaryEff.GetSkillLevel()
    endif
    ROA_RefreshPlayerStats(true, true, false, false, false)
    float curMag = CurrentAVMagicka
    float maxMag = MaxAVMagicka
    float maxHP = MaxAVHealth
    float effCost = akSpell.GetEffectiveMagickaCost(PlayerRef)
    if bDBG_Conduit
        ROA_Trace("SNAP[" + tag + "] Spell=" + akSpell.GetName() + " | School=" + school + " | SchoolAV=" + schoolAV + " BaseAV=" + schoolBaseAV + " | Req=" + req + " | curMag=" + curMag + " maxMag=" + maxMag + " maxHP=" + maxHP + " | EffCost=" + effCost + " | LearntBase=" + LearntSpellCostBASE + " LearntFinal=" + LearntSpellCost + " | Ratio=" + StoredCostRatio + " | T=" + RitualRunTime + " MagPerSec(P)=" + PreviewMagnitude + " MagPerSec(F)=" + LearnFinalMag + " | AssistMagPS=" + Assist_MagRestorePerSecond + " AssistHPS=" + Assist_HealthCostPerSecond + " | AssistDur=" + AssistSpellDurationSec)
    endif
EndFunction

Function ROA_POI_OnSpellTomeRead(spell akSpell, int diffMsg)
    bool success
    if akSpell == None
        return
    endif
    actor p = PlayerRef
    if p == None
        p = game.GetPlayer()
    endif
    if p == None
        return
    endif
    if ImpossibleSpell
        if bDBG_Conduit
            if bDBG_Sigil
                ROA_Log("[POI] Blocked: ImpossibleSpell", ROA_DBG_Sigil, false)
            endif
        endif
        return
    endif
    int tier = 0
    if diffMsg >= 1 && diffMsg <= 6
        tier = diffMsg
    endif
    bool doRoll = true
    string blockReason = ""
    if ROA_POI_IsBuffActive(p)
        doRoll = false
        blockReason = "Buff already active"
    else
        int penaltyCount = 0
        if !(ROA_PenaltySpell_Count == None)
            penaltyCount = ROA_PenaltySpell_Count.GetValueInt()
        endif
        if penaltyCount < 0
            penaltyCount = 0
        endif
        if penaltyCount < ROA_POI_LastPenaltyCountRolled
            ROA_POI_LastPenaltyCountRolled = penaltyCount
        endif
        if penaltyCount <= ROA_POI_LastPenaltyCountRolled
            doRoll = false
            blockReason = "PenaltyCount not increased (" + penaltyCount + " <= " + ROA_POI_LastPenaltyCountRolled + ")"
        elseif !ROA_POI_IsSuccessCooldownReady(ROA_POI_SuccessCooldownHours)
            doRoll = false
            blockReason = "Success cooldown not ready (" + ROA_POI_SuccessCooldownHours + "h)"
        else
            float finalChance = ROA_POI_ComputeFinalChancePercent(p, penaltyCount)
            if finalChance <= 0.0
                doRoll = false
                blockReason = "FinalChance <= 0 (" + finalChance + ")"
            else
                ROA_POI_LastPenaltyCountRolled = penaltyCount
                if finalChance > 100.0
                    finalChance = 100.0
                endif
                if bDBG_Conduit
                    if bDBG_Sigil
                        ROA_Log("[POI] Chance=" + finalChance + "% | Pen=" + penaltyCount + " | Tier=" + tier + " | Lvl=" + p.GetLevel(), ROA_DBG_Sigil, false)
                    endif
                endif
                success = finalChance >= 100.0
                string outcome = "FAIL"
                if success
                    int poiChanceI = (finalChance as int)
                    if bDBG_Sigil
                        ROA_Log("ROA_[sigil] ROA_POI_OnSpellTomeRead: PASS Pen=" + penaltyCount + " Tier=" + tier + " Ch=" + poiChanceI + "%", ROA_DBG_Sigil, true)
                    endif
                    outcome = "PASS"
                endif
                if bDBG_Sigil
                    ROA_Log("[POI] Chance=" + finalChance + " => " + outcome, ROA_DBG_Sigil, false)
                endif
                if success
                    if !(ROA_PlacesOfInterestSpell_TRIGGER == None)
                        ROA_PlacesOfInterestSpell_TRIGGER.Cast(p, p)
                        ROA_POI_LastSuccessGameTime = utility.GetCurrentGameTime()
                    endif
                endif
            endif
        endif
    endif
    if !doRoll
        if bDBG_Sigil
            ROA_Log("[POI] Blocked: " + blockReason, ROA_DBG_Sigil, false)
        endif
        return
    endif
EndFunction

bool Function ROA_POI_IsBuffActive(actor akPlayer)
    if akPlayer == None
        return false
    endif
    if ROA_PlacesOfInterestSpellMGEFF_MAGICKA == None
        return false
    endif
    return akPlayer.HasMagicEffect(ROA_PlacesOfInterestSpellMGEFF_MAGICKA)
EndFunction

bool Function ROA_POI_IsSuccessCooldownReady(float requiredHours)
    if requiredHours <= 0.0
        return true
    endif
    if ROA_POI_LastSuccessGameTime <= 0.0
        return true
    endif
    float nowDays = utility.GetCurrentGameTime()
    float requiredDays = requiredHours / 24.0
    return nowDays - ROA_POI_LastSuccessGameTime >= requiredDays
EndFunction

float Function ROA_POI_ComputeFinalChancePercent(actor akPlayer, int penaltyCount)
    float baseChance = ROA_POI_GetPenaltyBaseChance(penaltyCount)
    if baseChance <= 0.0
        return baseChance
    endif
    int lvl = 1
    if !(akPlayer == None)
        lvl = akPlayer.GetLevel()
    endif
    float levelMult = ROA_POI_GetLevelMultiplier(lvl)
    float chance = baseChance * levelMult
    if !(ROA_ArcaneConfluence_ProbMult == None)
        float extMult = ROA_ArcaneConfluence_ProbMult.GetValue()
        if extMult < 0.0
            extMult = 0.0
        endif
        if chance > 0.0
            chance = chance * extMult
        endif
    endif
    return chance
EndFunction

float Function ROA_POI_GetPenaltyBaseChance(int penaltyCount)
    if penaltyCount <= 0
        return 0.0
    endif
    if penaltyCount > 5
        penaltyCount = 5
    endif
    float total = 0.0
    float add = 1.0
    int i = 0
    while i < penaltyCount
        total = total + add
        add = add * 2.0
        i = i + 1
    endwhile
    return total
EndFunction

float Function ROA_POI_GetLevelMultiplier(int lvl)
    if lvl < 1
        lvl = 1
    elseif lvl > 100
        lvl = 100
    endif
    float T = (lvl - 1) / 99.0
    return 0.85 + T * 0.3
EndFunction

Function ROA_HandleSpellCast(Form spellForm)
    ROA_RefreshDebugCache()
    ROA_RefreshPlayerStats(true, true, false, false, false)
    if bDBG_Sigil
        ROA_Log("ROA_HandleSpellCast fired | spellForm=" + spellForm, ROA_DBG_Sigil, false)
    endif
    if ROA_ArcanaMainQuest.GetStageDone(200)
        if bDBG_Reliquary
            ROA_Log("ROA_[reliquary] ROA_HandleSpellCast: HardReset", ROA_DBG_Reliquary, true)
        endif
        ROA_InternalHardReset()
        return
    endif
    if spellForm == ROA_LearningEquipSpell && !bIsRitualRunning
        bIsRitualRunning = true
        ROA_SetLearningFlag(true)
        ROA_SetRitualMenuWatcher(true)
        RitualStartMagicka = CurrentAVMagicka
        RitualStartMagickaPctForXP = ROA_GetStartMagickaPctForXP(CurrentAVMagicka, MaxAVMagicka)
        RitualStartHealthPctForXP = ROA_GetStartHealthPctForXP(CurrentAVHealth, MaxAVHealth)
        if bDBG_Tribunal
            ROA_Log("ROA_[tribunal] XP readiness snapshot | startMag=" + RitualStartMagicka + " maxMag=" + MaxAVMagicka + " startMagPct=" + RitualStartMagickaPctForXP + " startHealth=" + CurrentAVHealth + " maxHealth=" + MaxAVHealth + " startHealthPct=" + RitualStartHealthPctForXP, ROA_DBG_Tribunal, false)
        endif
        ResetAssistStackCounter()
        RitualMaxTime = ROA_RitualMaxTime.GetValue()
        RitualMinTime = ROA_RitualMinTime.GetValue()
        CostMultCached = ROA_cost_mult.GetValue()
        if CostMultCached <= 0.0
            CostMultCached = 1.0
        endif
        if bDBG_Sigil
            ROA_Log("ROA_[sigil] ROA_HandleSpellCast: Cast " + ROA_SpellToLearn.GetName(), ROA_DBG_Sigil, true)
        endif
        SyncAssistDurationConfig()
        bool usedCachedAssistDur = false
        float nowAssist = utility.GetCurrentRealTime()
        if RollTimestamp > 0.0
            float dtA = nowAssist - RollTimestamp
            if dtA >= 0.0 && dtA <= RollResetTime
                if ROA_SpellToLearn == RollSpell1 && RollAssistDur1 > 0.0
                    AssistSpellDurationSec = RollAssistDur1
                    usedCachedAssistDur = true
                elseif ROA_SpellToLearn == RollSpell2 && RollAssistDur2 > 0.0
                    AssistSpellDurationSec = RollAssistDur2
                    usedCachedAssistDur = true
                elseif ROA_SpellToLearn == RollSpell3 && RollAssistDur3 > 0.0
                    AssistSpellDurationSec = RollAssistDur3
                    usedCachedAssistDur = true
                endif
            endif
        endif
        if !usedCachedAssistDur
            calculate_ritual_time(ROA_SpellToLearn)
            if ROA_SpellToLearn == RollSpell1
                RollAssistDur1 = AssistSpellDurationSec
            elseif ROA_SpellToLearn == RollSpell2
                RollAssistDur2 = AssistSpellDurationSec
            elseif ROA_SpellToLearn == RollSpell3
                RollAssistDur3 = AssistSpellDurationSec
            endif
        endif
        BaselineRitualTime = (RitualMinTime + RitualMaxTime) * 0.5
        PlayerLevel = PlayerRef.GetLevel()
        MaxAVMagicka = PlayerRef.GetAVMax("Magicka")
        MaxAVHealth = MaxAVHealth
        if ROA_SpellToLearn == None
            SpellRemove()
            return
        endif
        magiceffect primaryEff = GetPrimaryMagicEffectSafe(ROA_SpellToLearn)
        if primaryEff == None
            debug.Messagebox("This tome's magic feels... incomplete. I cannot interpret it.")
            SpellRemove()
            return
        endif
        if bDBG_Sigil
            ROA_DumpDifficultySnapshot("CAST_EARLY", ROA_SpellToLearn, primaryEff)
        endif
        SpellToLearnCastType = primaryEff.GetCastingType()
        ROA_RefreshPlayerStats(false, false, false, true, false)
        StoredSpellSchool = primaryEff.GetAssociatedSkill()
        float _schoolSkill = 0.0
        if !(StoredSpellSchool == "")
            _schoolSkill = PlayerRef.GetAV(StoredSpellSchool)
        endif
        if _schoolSkill <= 0.0
            if !bSkillCacheValid
                if !bSkillCacheValid
                    ROA_RefreshPlayerStats(false, false, false, true, false)
                endif
            endif
            _schoolSkill = (AlterationSkillLevel + ConjurationSkillLevel + DestructionSkillLevel + IllusionSkillLevel + RestorationSkillLevel) / 5.0
        endif
        StoredSchoolSkillFrac = _schoolSkill / 100.0
        if StoredSchoolSkillFrac < 0.0
            StoredSchoolSkillFrac = 0.0
        elseif StoredSchoolSkillFrac > 1.0
            StoredSchoolSkillFrac = 1.0
        endif
        float _cachedCostBase = 0.0
        float _cachedCostFinal = 0.0
        if ROA_SpellToLearn == RollSpell1 && RollCostBase1 > 0.0
            _cachedCostBase = RollCostBase1
            _cachedCostFinal = RollCostFinal1
        elseif ROA_SpellToLearn == RollSpell2 && RollCostBase2 > 0.0
            _cachedCostBase = RollCostBase2
            _cachedCostFinal = RollCostFinal2
        elseif ROA_SpellToLearn == RollSpell3 && RollCostBase3 > 0.0
            _cachedCostBase = RollCostBase3
            _cachedCostFinal = RollCostFinal3
        endif
        float rawEffCost = 0.0
        if _cachedCostBase > 0.0
            rawEffCost = _cachedCostBase
        else
            rawEffCost = ROA_SpellToLearn.GetEffectiveMagickaCost(PlayerRef)
        endif
        LearntSpellRawCost = ROA_SpellToLearn.GetMagickaCost()
        if bDBG_Sigil
            ROA_Log("COST[CAST] rawEffCost=" + rawEffCost, ROA_DBG_Sigil, false)
        endif
        LearntSpellCostBASE = rawEffCost
        LearntSpellCost = LearntSpellCostBASE
        ConcentrationMult = 0.0
        if _cachedCostFinal > 0.0
            LearntSpellCost = _cachedCostFinal
            if SpellToLearnCastType == 2
                if LearntSpellCostBASE > 0.0
                    ConcentrationMult = LearntSpellCost / LearntSpellCostBASE
                else
                    ConcentrationMult = 1.0
                endif
            else
                ConcentrationMult = 1.0
            endif
        endif
        if SpellToLearnCastType == 2
            if _cachedCostFinal <= 0.0
                ConcentrationMult = CalcConcentrationMult(ROA_SpellToLearn)
                LearntSpellCost = LearntSpellCostBASE * ConcentrationMult
            endif
        endif
        float ratioMag = SoftCapMagickaForRatio(MaxAVMagicka)
        StoredCostRatio = LearntSpellCost / ratioMag
        if MaxAVMagicka <= 0.0
            ImpossibleSpell = true
        elseif LearntSpellCost > MaxAVMagicka
            ImpossibleSpell = true
        else
            ImpossibleSpell = false
        endif
        float nowCommit = utility.GetCurrentRealTime()
        bool usedCachedTime = false
        if RollTimestamp > 0.0
            float dtRoll = nowCommit - RollTimestamp
            if dtRoll >= 0.0 && dtRoll <= RollResetTime
                if ROA_SpellToLearn == RollSpell1
                    RitualRunTime = RollTime1
                    RitualBaseIntensityCached = RollIntensity1
                    usedCachedTime = true
                elseif ROA_SpellToLearn == RollSpell2
                    RitualRunTime = RollTime2
                    RitualBaseIntensityCached = RollIntensity2
                    usedCachedTime = true
                elseif ROA_SpellToLearn == RollSpell3
                    RitualRunTime = RollTime3
                    RitualBaseIntensityCached = RollIntensity3
                    usedCachedTime = true
                endif
            endif
        endif
        if !usedCachedTime
            RitualRunTime = calculate_ritual_time(ROA_SpellToLearn)
        endif
        if RitualBaseIntensityCached < 0.0
            RitualBaseIntensityCached = ROA_Warden_EstimateIntensityFromRitualTime(RitualRunTime)
        endif
        if RitualRunTime < RitualMinTime
            RitualRunTime = RitualMinTime
        elseif RitualRunTime > RitualMaxTime
            RitualRunTime = RitualMaxTime
        endif
        int _rtCast = (RitualRunTime as int)
        if RitualRunTime - _rtCast >= 0.5
            _rtCast = _rtCast + 1
        endif
        if _rtCast < 1
            _rtCast = 1
        endif
        RitualRunTimeInt = _rtCast
        RitualRunTime = _rtCast
        if bDBG_Sigil
            ROA_Log("ROA - [OnSpellCast] RitualTime=" + RitualRunTimeInt, ROA_DBG_Sigil, false)
        endif
        ConfigureHandheldSpell()
        Magnitude = calculate_ritual_magnitude(ROA_SpellToLearn, RitualRunTime, false)
        int dCast = (Magnitude as int)
        if bDBG_Conduit
            ROA_Log("ROA_[conduit] ROA_HandleSpellCast: CastMPS=" + dCast, ROA_DBG_Conduit, true)
        endif
        PreviewMagnitude = Magnitude
        LearnFinalMag = Magnitude
        ROA_CacheActiveRitualCadence(RitualBaseIntensityCached, LearnFinalMag, RitualRunTime)
        if bDBG_Sigil
            ROA_DumpDifficultySnapshot("CAST_READY", ROA_SpellToLearn, primaryEff)
        endif
        ROA_ConfigureRitualSpellDrain(ROA_learning_spell, Magnitude, RitualRunTimeInt)
        ROA_ConfigureRitualSpellDrain(ROA_learning_spell_Duplicate, Magnitude, RitualRunTimeInt)
        ROA_ResetPotionEscalationState()
        ROA_NotifyRitualDrainSnapshot("CAST_READY")
        ROA_SetCurrentDifficultyTier()
        if ROA_RitualOutcome
            ROA_RitualOutcome.SetValueInt(0)
        endif
        ROA_SetAliasMagicEffectWatcher(true)
        RitualActiveSpellSide = 0
        ROA_CastLearningSpell()
        wait_for_ritual()
        execute_ritual_outcome()
        if !Final_Outcome_Pass
            play_failure_animation()
        endif
    endif
EndFunction

Function ROA_CastLearningSpell()
    ROA_CastConfiguredRitualSpell(ROA_learning_spell)
EndFunction

Function ROA_CastConfiguredRitualSpell(spell akSpell)
    if ReturnAnchorRef == None || PlayerRef == None || akSpell == None
        return
    endif
    ReturnAnchorRef.MoveTo(PlayerRef, 0.0, 0.0, 0.0, true)
    ROA_AdvanceRitualSerial()
    akSpell.RemoteCast(ReturnAnchorRef, PlayerRef, PlayerRef)
EndFunction

Function ROA_AdvanceRitualSerial()
    ROA_RitualSerial = ROA_RitualSerial + 1
EndFunction

int Function ROA_GetRitualSerial()
    return ROA_RitualSerial
EndFunction

Function ROA_ConfigureRitualSpellDrain(spell akSpell, float afMagnitude, int aiDuration)
    if akSpell == None
        return
    endif
    if aiDuration < 1
        aiDuration = 1
    endif
    int detectorDuration = ROA_GetRitualMaxTimeDurationInt()
    if akSpell == ROA_learning_spell
        akSpell.SetNthEffectMagnitude(1, afMagnitude)
        akSpell.SetNthEffectDuration(1, aiDuration)
        akSpell.SetNthEffectDuration(3, aiDuration)
        akSpell.SetNthEffectDuration(4, detectorDuration)
        akSpell.SetNthEffectDuration(5, detectorDuration)
    else
        akSpell.SetNthEffectMagnitude(0, afMagnitude)
        akSpell.SetNthEffectDuration(0, aiDuration)
        akSpell.SetNthEffectDuration(2, aiDuration)
        akSpell.SetNthEffectDuration(3, detectorDuration)
        akSpell.SetNthEffectDuration(4, detectorDuration)
    endif
EndFunction

int Function ROA_GetRitualMaxTimeDurationInt()
    float maxTime = ROA_RitualMaxTime.GetValue()
    int maxTimeInt = (maxTime as int)
    if maxTime - maxTimeInt >= 0.5
        maxTimeInt = maxTimeInt + 1
    endif
    if maxTimeInt < 1
        maxTimeInt = 1
    endif
    return maxTimeInt
EndFunction

Function ROA_ResetPotionEscalationState()
    RitualMagickaPotionCount = 0
    RitualMagickaPotionEscalatedCount = 0
    RitualPotionEscalationRecastCount = 0
    RitualPotionHealthDamageAppliedCount = 0
    RitualPotionEscalationCooldownTicks = 0
    RitualPotionEscalationRecastGraceTicks = 0
    RitualActiveSpellSide = -1
    bPotionEscalationPending = false
    bPotionEscalationUseDuplicate = true
EndFunction

Function ROA_HandleMagicEffectApply(objectreference akCaster, magiceffect akEffect)
    if !bIsRitualRunning
        return
    endif
    if akEffect == None || MagicAlchRestoreMagicka == None
        return
    endif
    if !akEffect.HasKeyword(MagicAlchRestoreMagicka)
        return
    endif
    RitualMagickaPotionCount = RitualMagickaPotionCount + 1
    bPotionEscalationPending = true
    RitualPotionEscalationCooldownTicks = RitualPotionEscalationCooldownMaxTicks
    if bDBG_Warden
        ROA_Log("ROA_[warden] Potion escalation detected | akCaster=" + akCaster + " akEffect=" + akEffect + " Count=" + RitualMagickaPotionCount, ROA_DBG_Warden, true)
    endif
EndFunction

float Function ROA_Warden_MapIntensityToRitualTimeDurationOnly(float intensity)
    float range = RitualMaxTime - RitualMinTime
    if range <= 0.1
        return RitualMinTime
    endif
    if intensity < 0.0
        intensity = 0.0
    elseif intensity > 1.0
        intensity = 1.0
    endif
    float calmFrac = 1.0 - intensity
    float INTENSITY_CURVE = 2.6
    float eased = calmFrac
    if INTENSITY_CURVE > 0.01 && !(INTENSITY_CURVE == 1.0)
        eased = math.Pow(calmFrac, INTENSITY_CURVE)
    endif
    float dur = RitualMinTime + range * eased
    if dur < RitualMinTime
        dur = RitualMinTime
    elseif dur > RitualMaxTime
        dur = RitualMaxTime
    endif
    return dur
EndFunction

float Function ROA_Warden_EstimateIntensityFromRitualTime(float afDuration)
    float range = RitualMaxTime - RitualMinTime
    if range <= 0.1
        return 0.5
    endif
    float pos = (afDuration - RitualMinTime) / range
    if pos < 0.0
        pos = 0.0
    elseif pos > 1.0
        pos = 1.0
    endif
    float INTENSITY_CURVE = 2.6
    float calmFrac = pos
    if INTENSITY_CURVE > 0.01 && !(INTENSITY_CURVE == 1.0)
        calmFrac = math.Pow(pos, 1.0 / INTENSITY_CURVE)
    endif
    float intensity = 1.0 - calmFrac
    if intensity < 0.0
        intensity = 0.0
    elseif intensity > 1.0
        intensity = 1.0
    endif
    return intensity
EndFunction

int Function ROA_RoundDurationToInt(float afDuration)
    int durInt = (afDuration as int)
    if afDuration - durInt >= 0.5
        durInt = durInt + 1
    endif
    if durInt < 1
        durInt = 1
    endif
    return durInt
EndFunction

Function ROA_CacheActiveRitualCadence(float afIntensity, float afMagnitude, float afDuration)
    if afIntensity < 0.0
        afIntensity = ROA_Warden_EstimateIntensityFromRitualTime(afDuration)
    endif
    if afIntensity < 0.0
        afIntensity = 0.0
    elseif afIntensity > 1.0
        afIntensity = 1.0
    endif
    RitualBaseIntensityCached = afIntensity
    RitualCurrentIntensityCached = afIntensity
    RitualBaseTotalDrainCached = afMagnitude * afDuration
    if RitualBaseTotalDrainCached <= 0.0
        RitualBaseTotalDrainCached = ROA_TargetTotalCached
    endif
    if RitualBaseTotalDrainCached <= 0.0
        RitualBaseTotalDrainCached = 1.0
    endif
EndFunction

Function ROA_ClearRitualCadenceCache()
    RitualBaseIntensityCached = -1.0
    RitualCurrentIntensityCached = -1.0
    RitualBaseTotalDrainCached = 0.0
EndFunction

float Function ROA_GetPotionEscalatedIntensity()
    float baseIntensity = RitualBaseIntensityCached
    if baseIntensity < 0.0
        baseIntensity = ROA_Warden_EstimateIntensityFromRitualTime(RitualRunTime)
    endif
    float POTION_INTENSITY_STEP = 0.05
    float POTION_INTENSITY_BONUS_MAX = 0.3
    float potionBonus = RitualMagickaPotionCount * POTION_INTENSITY_STEP
    if potionBonus > POTION_INTENSITY_BONUS_MAX
        potionBonus = POTION_INTENSITY_BONUS_MAX
    elseif potionBonus < 0.0
        potionBonus = 0.0
    endif
    float boostedIntensity = baseIntensity + potionBonus
    if boostedIntensity < 0.0
        boostedIntensity = 0.0
    elseif boostedIntensity > 1.0
        boostedIntensity = 1.0
    endif
    return boostedIntensity
EndFunction

float Function ROA_GetPotionEscalationRecastTax(int aiRecastIndex)
    if aiRecastIndex < 1
        return 0.0
    endif
    float exponent = aiRecastIndex - 1
    return 0.5 * math.Pow(2.0, exponent)
EndFunction

Function ROA_ProcessPendingPotionEscalation()
    if !bIsRitualRunning
        return
    endif
    if !bPotionEscalationPending
        return
    endif
    if RitualPotionEscalationCooldownTicks > 0
        return
    endif
    bool bNeedsEscalationRecast = RitualMagickaPotionCount > RitualMagickaPotionEscalatedCount
    bool bNeedsHealthDamage = RitualMagickaPotionCount > RitualPotionHealthDamageAppliedCount
    if !bNeedsEscalationRecast && !bNeedsHealthDamage
        bPotionEscalationPending = false
        return
    endif
    if bNeedsEscalationRecast
        if !(ROA_learning_spell_Duplicate == None)
            spell spellToCast = ROA_learning_spell_Duplicate
            int nextSpellSide = 1
            int escalationRecastIndex = RitualPotionEscalationRecastCount + 1
            float escalationRecastTax = ROA_GetPotionEscalationRecastTax(escalationRecastIndex)
            float escalationIntensity = ROA_GetPotionEscalatedIntensity()
            float escalationDurFloat = ROA_Warden_MapIntensityToRitualTimeDurationOnly(escalationIntensity)
            float lockedTotal = RitualBaseTotalDrainCached
            if lockedTotal <= 0.0
                lockedTotal = LearnFinalMag * RitualRunTime
            endif
            if lockedTotal <= 0.0
                lockedTotal = 1.0
            endif
            float escalationMag = lockedTotal / escalationDurFloat
            escalationMag = escalationMag + escalationRecastTax
            escalationDurFloat = escalationDurFloat + escalationRecastTax
            int escalationDur = ROA_RoundDurationToInt(escalationDurFloat)
            if escalationMag < 0.1
                escalationMag = 0.1
            endif
            RitualCurrentIntensityCached = escalationIntensity
            RitualRunTimeInt = escalationDur
            RitualRunTime = escalationDur
            Magnitude = escalationMag
            LearnFinalMag = escalationMag
            ROA_ConfigureRitualSpellDrain(spellToCast, escalationMag, escalationDur)
            ROA_CastConfiguredRitualSpell(spellToCast)
            RitualActiveSpellSide = nextSpellSide
            RitualPotionEscalationRecastCount = escalationRecastIndex
            RitualPotionEscalationRecastGraceTicks = RitualPotionEscalationRecastGraceMaxTicks
            if RitualPotionEscalationRecastGraceTicks < 1
                RitualPotionEscalationRecastGraceTicks = 1
            endif
            RitualMagickaPotionEscalatedCount = RitualMagickaPotionCount
            if bDBG_Warden
                ROA_Log("ROA_[warden] Potion escalation applied | Spell=" + spellToCast + " Intensity=" + escalationIntensity + " Tax=" + escalationRecastTax + " Recast=" + escalationRecastIndex + " GraceTicks=" + RitualPotionEscalationRecastGraceTicks + " Mag=" + escalationMag + " Dur=" + escalationDur + " Count=" + RitualMagickaPotionCount, ROA_DBG_Warden, true)
            endif
        else
            RitualMagickaPotionEscalatedCount = RitualMagickaPotionCount
            if bDBG_Warden
                ROA_Log("ROA_[warden] Potion escalation skipped: ROA_learning_spell_Duplicate property is None", ROA_DBG_Warden, true)
            endif
        endif
    endif
    if bNeedsHealthDamage
        ROA_CastPendingPotionHealthDamageBatch()
    endif
    if RitualMagickaPotionCount > RitualPotionHealthDamageAppliedCount
        bPotionEscalationPending = true
        RitualPotionEscalationCooldownTicks = RitualPotionEscalationCooldownMaxTicks
        if RitualPotionEscalationCooldownTicks < 1
            RitualPotionEscalationCooldownTicks = 1
        endif
    else
        bPotionEscalationPending = false
        RitualPotionEscalationCooldownTicks = 0
    endif
EndFunction

Function ROA_ConfigurePotionHealthDamageSpell()
    if ROA_PotionHealthDamage == None
        return
    endif
    float maxHealth = MaxAVHealth
    if maxHealth <= 0.0 && !(PlayerRef == None)
        ROA_RefreshPlayerStats(true, false, false, false, false)
        maxHealth = MaxAVHealth
    endif
    if maxHealth < 10.0
        maxHealth = 10.0
    endif
    RitualPotionHealthDamageBaseMagnitude = maxHealth * ROA_PotionHealthDamageHealthFraction
    if RitualPotionHealthDamageBaseMagnitude < ROA_PotionHealthDamageMinMagnitude
        RitualPotionHealthDamageBaseMagnitude = ROA_PotionHealthDamageMinMagnitude
    elseif RitualPotionHealthDamageBaseMagnitude > ROA_PotionHealthDamageMaxMagnitude
        RitualPotionHealthDamageBaseMagnitude = ROA_PotionHealthDamageMaxMagnitude
    endif
    int potionHealthDamageDur = ROA_GetPotionHealthDamageDuration(1)
    ROA_PotionHealthDamage.SetNthEffectMagnitude(0, RitualPotionHealthDamageBaseMagnitude)
    ROA_PotionHealthDamage.SetNthEffectDuration(0, potionHealthDamageDur)
    if bDBG_Warden
        ROA_Log("ROA_[warden] Potion Health Damage configured | BaseMag=" + RitualPotionHealthDamageBaseMagnitude + " BaseDur=" + potionHealthDamageDur + " maxHealth=" + maxHealth, ROA_DBG_Warden, false)
    endif
EndFunction

int Function ROA_GetPotionHealthDamageDuration(int aiPotionBatchCount)
    if aiPotionBatchCount < 1
        aiPotionBatchCount = 1
    endif
    int potionHealthDamageDur = ROA_PotionHealthDamageBaseDuration + (aiPotionBatchCount - 1) * ROA_PotionHealthDamageDurationPerExtraPotion
    if potionHealthDamageDur < ROA_PotionHealthDamageMinDuration
        potionHealthDamageDur = ROA_PotionHealthDamageMinDuration
    endif
    return potionHealthDamageDur
EndFunction

Function ROA_CastPendingPotionHealthDamageBatch()
    if PlayerRef == None || ROA_PotionHealthDamage == None
        RitualPotionHealthDamageAppliedCount = RitualMagickaPotionCount
        return
    endif
    int pendingPotionCount = RitualMagickaPotionCount - RitualPotionHealthDamageAppliedCount
    if pendingPotionCount <= 0
        return
    endif
    int maxBatch = ROA_PotionHealthDamageMaxBatchCasts
    if maxBatch < 1
        maxBatch = 1
    endif
    int potionBatchCount = pendingPotionCount
    if potionBatchCount > maxBatch
        potionBatchCount = maxBatch
    endif
    float castMagnitude = RitualPotionHealthDamageBaseMagnitude
    if castMagnitude <= 0.0
        ROA_ConfigurePotionHealthDamageSpell()
        castMagnitude = RitualPotionHealthDamageBaseMagnitude
    endif
    castMagnitude = castMagnitude * potionBatchCount
    int castDuration = ROA_GetPotionHealthDamageDuration(potionBatchCount)
    ROA_PotionHealthDamage.SetNthEffectMagnitude(0, castMagnitude)
    ROA_PotionHealthDamage.SetNthEffectDuration(0, castDuration)
    ROA_PotionHealthDamage.Cast(PlayerRef, PlayerRef)
    RitualPotionHealthDamageAppliedCount = RitualPotionHealthDamageAppliedCount + potionBatchCount
    if bDBG_Warden
        ROA_Log("ROA_[warden] Potion Health Damage amplified cast | BatchCount=" + potionBatchCount + " Mag=" + castMagnitude + " Dur=" + castDuration + " AppliedCount=" + RitualPotionHealthDamageAppliedCount + " TotalPotionCount=" + RitualMagickaPotionCount, ROA_DBG_Warden, true)
    endif
EndFunction

Function ROA_DebugNotifyActiveRitualSpellEnd()
    if RitualActiveSpellSide == 0
    elseif RitualActiveSpellSide == 1
    endif
    RitualActiveSpellSide = -1
EndFunction

float Function calculate_ritual_time(spell akSpell)
    bool dbg = !(ROA_DBG_Warden == None) && ROA_DBG_Warden.GetValueInt() == 1
    float maxMag = MaxAVMagicka
    if maxMag <= 0.0 && !(PlayerRef == None)
        ROA_RefreshPlayerStats(false, true, false, false, false)
        maxMag = MaxAVMagicka
    endif
    if maxMag < 10.0
        maxMag = 10.0
    endif
    float range = RitualMaxTime - RitualMinTime
    if range <= 0.1
        return RitualMinTime
    endif
    float intensity = ROA_ComputeIntensity01(akSpell, maxMag)
    RitualBaseIntensityCached = intensity
    RitualCurrentIntensityCached = intensity
    float calmFrac = 1.0 - intensity
    float INTENSITY_CURVE = 2.6
    float eased = calmFrac
    if INTENSITY_CURVE > 0.01 && !(INTENSITY_CURVE == 1.0)
        eased = math.Pow(calmFrac, INTENSITY_CURVE)
    endif
    float dur = RitualMinTime + range * eased
    if dur < RitualMinTime
        dur = RitualMinTime
    elseif dur > RitualMaxTime
        dur = RitualMaxTime
    endif
    float ASSIST_PIVOT_TIME = 15.0
    float ASSIST_SCALE_AT_MIN = 2.0
    float ASSIST_SCALE_AT_MAX = 0.5
    float CURVE_TIME = 2.6
    float _minT = RitualMinTime
    float _maxT = RitualMaxTime
    if _minT < 1.0
        _minT = 1.0
    endif
    if _maxT < _minT
        _maxT = _minT
    endif
    float _pivot = ASSIST_PIVOT_TIME
    if _pivot < _minT
        _pivot = _minT
    elseif _pivot > _maxT
        _pivot = _maxT
    endif
    float _calm = 1.0 - intensity
    if _calm < 0.0
        _calm = 0.0
    elseif _calm > 1.0
        _calm = 1.0
    endif
    float _eased = _calm
    if CURVE_TIME > 0.01 && !(CURVE_TIME == 1.0)
        _eased = math.Pow(_calm, CURVE_TIME)
    endif
    float _ritT = _minT + (_maxT - _minT) * _eased
    if _ritT < _minT
        _ritT = _minT
    elseif _ritT > _maxT
        _ritT = _maxT
    endif
    float _scale = 1.0
    if _ritT <= _pivot
        float _denA = _pivot - _minT
        if _denA <= 0.001
            _scale = ASSIST_SCALE_AT_MIN
        else
            float _fracA = (_ritT - _minT) / _denA
            if _fracA < 0.0
                _fracA = 0.0
            elseif _fracA > 1.0
                _fracA = 1.0
            endif
            _scale = ASSIST_SCALE_AT_MIN - _fracA * (ASSIST_SCALE_AT_MIN - 1.0)
        endif
    else
        float _denB = _maxT - _pivot
        if _denB <= 0.001
            _scale = 1.0
        else
            float _fracB = (_ritT - _pivot) / _denB
            if _fracB < 0.0
                _fracB = 0.0
            elseif _fracB > 1.0
                _fracB = 1.0
            endif
            _scale = 1.0 - _fracB * (1.0 - ASSIST_SCALE_AT_MAX)
        endif
    endif
    if _scale < ASSIST_SCALE_AT_MAX
        _scale = ASSIST_SCALE_AT_MAX
    elseif _scale > ASSIST_SCALE_AT_MIN
        _scale = ASSIST_SCALE_AT_MIN
    endif
    AssistCadenceMult = _scale
    SyncAssistDurationConfig()
    float _aMin = AssistDurMinCached
    float _aMax = AssistDurMaxCached
    float _aRange = _aMax - _aMin
    if _aRange <= 0.001
        AssistSpellDurationSec = _aMin
    else
        AssistSpellDurationSec = _aMin + _aRange * _eased
        if AssistSpellDurationSec < _aMin
            AssistSpellDurationSec = _aMin
        elseif AssistSpellDurationSec > _aMax
            AssistSpellDurationSec = _aMax
        endif
    endif
    if dbg && bDBG_Warden
        if bDBG_Sigil
            ROA_Log("calculate_ritual_time | Intensity=" + intensity + " => " + dur, ROA_DBG_Sigil, false)
        endif
    endif
    return dur
EndFunction

float Function ROA_TierIntensityProfile01(int T)
    if T <= 1
        return 1.0
    elseif T == 2
        return 0.7
    elseif T == 3
        return 0.15
    elseif T == 4
        return 0.25
    elseif T == 5
        return 0.7
    endif
    return 1.0
EndFunction

float Function ROA_ComputeIntensity01(spell akSpell, float maxMag)
    bool dbg = !(ROA_DBG_Warden == None) && ROA_DBG_Warden.GetValueInt() == 1
    if maxMag < 10.0
        maxMag = 10.0
    endif
    if !bSkillCacheValid
        ROA_RefreshPlayerStats(false, false, false, true, false)
    endif
    magiceffect eff = GetPrimaryMagicEffectSafe(akSpell)
    string school = ""
    int req = 0
    if !(eff == None)
        school = eff.GetAssociatedSkill()
        req = eff.GetSkillLevel()
    endif
    if req < 0
        req = 0
    elseif req > 100
        req = 100
    endif
    int reqTier = 0
    if req >= 88
        reqTier = 100
    elseif req >= 63
        reqTier = 75
    elseif req >= 38
        reqTier = 50
    elseif req >= 13
        reqTier = 25
    else
        reqTier = 0
    endif
    float schoolSkill = 0.0
    if school == "Alteration"
        schoolSkill = AlterationSkillLevel
    elseif school == "Conjuration"
        schoolSkill = ConjurationSkillLevel
    elseif school == "Destruction"
        schoolSkill = DestructionSkillLevel
    elseif school == "Illusion"
        schoolSkill = IllusionSkillLevel
    elseif school == "Restoration"
        schoolSkill = RestorationSkillLevel
    elseif school == "Enchanting"
        schoolSkill = EnchantingSkillLevel
    else
        schoolSkill = 0.0
    endif
    float W_TIER = 0.6
    float W_SCHOOL = 0.25
    float W_OVERALL = 0.15
    float INT_CURVE = 1.6
    float costToUse = LearntSpellCost
    if costToUse <= 0.0
        costToUse = LearntSpellCostBASE
    endif
    if costToUse <= 0.0
        if !(akSpell == None) && !(PlayerRef == None)
            costToUse = akSpell.GetEffectiveMagickaCost(PlayerRef)
        endif
    endif
    int T = 1
    if !(akSpell == None)
        T = ROA_ResolveTierFromClassAndCost(akSpell, costToUse, maxMag)
    endif
    if T < 1
        T = 1
    elseif T > 6
        T = 6
    endif
    float tierFrac = ROA_TierIntensityProfile01(T)
    float schoolFrac = schoolSkill / 100.0
    if schoolFrac < 0.0
        schoolFrac = 0.0
    elseif schoolFrac > 1.0
        schoolFrac = 1.0
    endif
    float schoolWeak = 1.0 - schoolFrac
    float sum6 = AlterationSkillLevel + ConjurationSkillLevel + DestructionSkillLevel + IllusionSkillLevel + RestorationSkillLevel + EnchantingSkillLevel
    float otherSum = sum6 - schoolSkill
    float otherAvg = otherSum / 5.0
    float overallFrac = otherAvg / 100.0
    if overallFrac < 0.0
        overallFrac = 0.0
    elseif overallFrac > 1.0
        overallFrac = 1.0
    endif
    float overallWeak = 1.0 - overallFrac
    float sumW = W_TIER + W_SCHOOL + W_OVERALL
    if sumW <= 0.001
        sumW = 1.0
    endif
    float wT = W_TIER / sumW
    float wS = W_SCHOOL / sumW
    float wO = W_OVERALL / sumW
    float intensity = wT * tierFrac + wS * schoolWeak + wO * overallWeak
    if intensity < 0.0
        intensity = 0.0
    elseif intensity > 1.0
        intensity = 1.0
    endif
    if INT_CURVE > 0.01 && !(INT_CURVE == 1.0)
        intensity = math.Pow(intensity, INT_CURVE)
    endif
    if intensity < 0.0
        intensity = 0.0
    elseif intensity > 1.0
        intensity = 1.0
    endif
    int classInt = ROA_ClassIntFromReq(reqTier)
    float classAlpha = 0.0
    if classInt <= 1
        classAlpha = 0.0
    elseif classInt == 2
        classAlpha = 0.25
    elseif classInt == 3
        classAlpha = 0.5
    elseif classInt == 4
        classAlpha = 0.75
    else
        classAlpha = 1.0
    endif
    float stabilized = intensity + (0.5 - intensity) * classAlpha
    float blended = 0.7 * intensity + 0.3 * stabilized
    if blended < 0.0
        blended = 0.0
    elseif blended > 1.0
        blended = 1.0
    endif
    intensity = blended
    if dbg && bDBG_Warden
        if bDBG_Sigil
            ROA_Log("ROA_ComputeIntensity01 | tier=" + T + " tierFrac=" + tierFrac + " school=" + school + " skill=" + schoolSkill + " schoolWeak=" + schoolWeak + " overallFrac=" + overallFrac + " => Intensity=" + intensity, ROA_DBG_Sigil, false)
        endif
    endif
    return intensity
EndFunction

Function ROA_NotifyRitualDrainSnapshot(string tag)
    if !bDBG_Any
        return
    endif
    int dur = RitualRunTimeInt
    if dur <= 0
        int d2 = (RitualRunTime as int)
        if RitualRunTime - d2 >= 0.5
            d2 = d2 + 1
        endif
        if d2 < 1
            d2 = 1
        endif
        dur = d2
    endif
    float magps = Magnitude
    float total = magps * dur
    int magI = (magps as int)
    if magps - magI >= 0.5
        magI = magI + 1
    endif
    int totalI = (total as int)
    if total - totalI >= 0.5
        totalI = totalI + 1
    endif
    string line = "ROA_[conduit] DrainSnap: Tot=" + totalI + " Mag=" + magI + " Dur=" + dur
    if bDBG_Conduit
        ROA_Log(line, ROA_DBG_Conduit, true)
    endif
EndFunction

float Function CalcConcentrationMult(spell akSpell)
    bool dbg = !(ROA_DBG_Sigil == None) && ROA_DBG_Sigil.GetValueInt() == 1
    if akSpell == None
        if dbg
            if bDBG_Sigil
                ROA_Log("CalcConcentrationMult | akSpell=None -> 4.0", ROA_DBG_Sigil, false)
            endif
        endif
        return 4.0
    endif
    int req = 0
    magiceffect eff = GetPrimaryMagicEffectSafe(akSpell)
    if !(eff == None)
        req = eff.GetSkillLevel()
    endif
    if req < 0
        req = 0
    elseif req > 100
        req = 100
    endif
    int reqTier = 0
    if req >= 88
        reqTier = 100
    elseif req >= 63
        reqTier = 75
    elseif req >= 38
        reqTier = 50
    elseif req >= 13
        reqTier = 25
    else
        reqTier = 0
    endif
    float mult = 4.0
    if reqTier == 0
        mult = 4.0
    elseif reqTier == 25
        mult = 4.5
    elseif reqTier == 50
        mult = 5.0
    elseif reqTier == 75
        mult = 5.5
    else
        mult = 6.0
    endif
    if dbg
        if bDBG_Sigil
            ROA_Log("CalcConcentrationMult | req=" + req + " Tier=" + reqTier + " -> mult=" + mult + " | spell=" + akSpell, ROA_DBG_Sigil, false)
        endif
    endif
    return mult
EndFunction

Function ROA_RefreshTierBand(spell akSpell, float costToUse, float maxMag)
    if maxMag < 10.0
        maxMag = 10.0
    endif
    ROA_RefreshPlayerStats(false, true, false, false, false)
    float maxMagForTier = MaxAVMagicka
    if maxMagForTier < 10.0
        maxMagForTier = maxMag
    endif
    float magForRatio = SoftCapMagickaForRatio(maxMagForTier)
    if magForRatio < 1.0
        magForRatio = 1.0
    endif
    float ratio = 0.0
    if costToUse > 0.0
        ratio = costToUse / magForRatio
    endif
    int classTier = ROA_ClassTierFromSpell(akSpell)
    int T = ROA_ResolveTierFromClassAndCost(akSpell, costToUse, maxMagForTier)
    if costToUse > maxMagForTier
        T = 6
    endif
    ROA_TierCached = T
    float bandAbsMin = 0.0
    float bandAbsMax = 0.0
    if T == 1
        bandAbsMin = 0.5
        bandAbsMax = 1.5
        ROA_BandLowCached = 0.9
        ROA_BandHighCached = 1.25
    elseif T == 2
        bandAbsMin = 0.9
        bandAbsMax = 1.9
        ROA_BandLowCached = 1.1
        ROA_BandHighCached = 1.35
    elseif T == 3
        bandAbsMin = 1.15
        bandAbsMax = 2.1
        ROA_BandLowCached = 1.25
        ROA_BandHighCached = 1.65
    elseif T == 4
        bandAbsMin = 1.25
        bandAbsMax = 2.35
        ROA_BandLowCached = 1.4
        ROA_BandHighCached = 1.85
    elseif T == 5
        bandAbsMin = 1.4
        bandAbsMax = 2.65
        ROA_BandLowCached = 1.6
        ROA_BandHighCached = 2.15
    else
        bandAbsMin = 1.7
        bandAbsMax = 3.0
        ROA_BandLowCached = 2.0
        ROA_BandHighCached = 2.4
    endif
    float PEN_LOW_PER_STACK = 0.2
    float PEN_HIGH_PER_STACK = 0.05
    float PEN_LOW_FLOOR = 0.1
    int p = GetPenaltyStacks()
    if p > 0
        ROA_BandLowCached = ROA_BandLowCached - PEN_LOW_PER_STACK * p
        ROA_BandHighCached = ROA_BandHighCached + PEN_HIGH_PER_STACK * p
        if ROA_BandLowCached < PEN_LOW_FLOOR
            ROA_BandLowCached = PEN_LOW_FLOOR
        endif
    endif
    if ROA_BandLowCached < bandAbsMin
        ROA_BandLowCached = bandAbsMin
    endif
    if ROA_BandHighCached > bandAbsMax
        ROA_BandHighCached = bandAbsMax
    endif
    if ROA_BandHighCached < ROA_BandLowCached
        ROA_BandHighCached = ROA_BandLowCached
    endif
    if bDBG_Sigil || bDBG_Warden || bDBG_Conduit
        ROA_Log("ROA_TIER | classTier=" + classTier + " ratio=" + ratio + " => tier=" + T + " band=[" + ROA_BandLowCached + "," + ROA_BandHighCached + "] costToUse=" + costToUse + " maxMag=" + maxMag + " maxMag=" + maxMagForTier, ROA_DBG_Sigil, false)
    endif
EndFunction

int Function ROA_TierFromPoints(float ptsTotal)
    if ptsTotal < ROA_TIER2_POINTS_MIN
        return 1
    elseif ptsTotal < ROA_TIER3_POINTS_MIN
        return 2
    elseif ptsTotal < ROA_TIER4_POINTS_MIN
        return 3
    elseif ptsTotal < ROA_TIER5_POINTS_MIN
        return 4
    elseif ptsTotal < ROA_TIER6_POINTS_MIN
        return 5
    endif
    return 6
EndFunction

float Function ROA_CostPointsFromRatio(float costRatio)
    float x = (costRatio - 0.1) / 1.5
    if x < 0.0
        x = 0.0
    elseif x > 1.3
        x = 1.3
    endif
    float pts = 15.0 * math.Pow(x, 1.75)
    if pts > 16.0
        pts = 16.0
    endif
    return pts
EndFunction

int Function ROA_ResolveTierFromClassAndCost(spell akSpell, float costToUse, float maxMag)
    if maxMag < 10.0
        maxMag = 10.0
    endif
    float magForRatio = SoftCapMagickaForRatio(maxMag)
    if magForRatio < 1.0
        magForRatio = 1.0
    endif
    float ratio = 0.0
    if costToUse > 0.0
        ratio = costToUse / magForRatio
    endif
    int classTier = ROA_ClassTierFromSpell(akSpell)
    float classPts = 0.0
    int reqTier = 0
    int nextReq = 25
    float schoolSkill = 0.0
    string school = ""
    magiceffect primaryEff = GetPrimaryMagicEffectSafe(akSpell)
    if !(primaryEff == None)
        reqTier = primaryEff.GetSkillLevel()
    endif
    if PlayerRef == None
        PlayerRef = game.GetPlayer()
    endif
    float schoolFrac = 0.0
    if !(akSpell == None)
        schoolFrac = GetPlayerSchoolSkillBonus(akSpell)
        school = StoredSpellSchool
        schoolSkill = schoolFrac * 100.0
    endif
    float W_CLASS = 0.6
    float W_OVERALL = 0.25
    float W_MAG = 0.15
    float MAG_SOFTCAP = 600.0
    float CLASS_AID_SCALE = 0.35
    float UNDER_AID_SCALE = 0.65
    if !bSkillCacheValid
        ROA_RefreshPlayerStats(false, false, false, true, false)
    endif
    float overallMageFrac = 0.0
    float otherSum = TotalMagicSkillSumINT - schoolSkill
    if otherSum < 0.0
        otherSum = 0.0
    endif
    overallMageFrac = otherSum / 500.0
    if overallMageFrac < 0.0
        overallMageFrac = 0.0
    elseif overallMageFrac > 1.0
        overallMageFrac = 1.0
    endif
    ROA_RefreshPlayerStats(false, true, false, false, false)
    float magFracAid = 0.0
    float baseMag = BaseAVMagicka
    if baseMag < 1.0
        baseMag = 1.0
    endif
    float buffRatio = (maxMag - baseMag) / baseMag
    if buffRatio < 0.0
        buffRatio = 0.0
    endif
    float buffUnlock = buffRatio
    if buffUnlock < 0.0
        buffUnlock = 0.0
    elseif buffUnlock > 1.0
        buffUnlock = 1.0
    endif
    float BASEMAG_KNEE = 120.0
    float BASEMAG_CAP = 220.0
    if BASEMAG_CAP <= BASEMAG_KNEE
        BASEMAG_CAP = BASEMAG_KNEE + 1.0
    endif
    float baseUnlock = 0.0
    if baseMag >= BASEMAG_CAP
        baseUnlock = 1.0
    elseif baseMag > BASEMAG_KNEE
        baseUnlock = (baseMag - BASEMAG_KNEE) / (BASEMAG_CAP - BASEMAG_KNEE)
    endif
    if baseUnlock < 0.0
        baseUnlock = 0.0
    elseif baseUnlock > 1.0
        baseUnlock = 1.0
    endif
    float magUnlock = buffUnlock + baseUnlock
    if magUnlock < 0.0
        magUnlock = 0.0
    elseif magUnlock > 1.0
        magUnlock = 1.0
    endif
    magFracAid = magUnlock
    float denom = W_OVERALL + W_MAG
    if denom < 0.001
        denom = 0.001
    endif
    float aidNorm = (W_OVERALL * overallMageFrac + W_MAG * magFracAid) / denom
    if aidNorm < 0.0
        aidNorm = 0.0
    elseif aidNorm > 1.0
        aidNorm = 1.0
    endif
    nextReq = reqTier + 25
    if nextReq > 100
        nextReq = 100
    endif
    float DEFICIT_WINDOW = 25.0
    float DEFICIT_EXP = 0.45
    float deficit = nextReq - schoolSkill
    if deficit < 0.0
        deficit = 0.0
    endif
    float deficitFrac = deficit / DEFICIT_WINDOW
    if deficitFrac < 0.0
        deficitFrac = 0.0
    elseif deficitFrac > 1.0
        deficitFrac = 1.0
    endif
    float deficitNorm = 0.0
    if deficitFrac > 0.0
        deficitNorm = math.Pow(deficitFrac, DEFICIT_EXP)
    endif
    float CLASSPTS_BASE = 16.5
    float CLASSPTS_STEP = 1.0
    float CLASSPTS_CLAMP_MIN = 8.0
    float CLASSPTS_CLAMP_MAX = 24.0
    float maxClassPts = CLASSPTS_BASE + (classTier - 1) * CLASSPTS_STEP
    if maxClassPts < CLASSPTS_CLAMP_MIN
        maxClassPts = CLASSPTS_CLAMP_MIN
    elseif maxClassPts > CLASSPTS_CLAMP_MAX
        maxClassPts = CLASSPTS_CLAMP_MAX
    endif
    classPts = maxClassPts * deficitNorm
    classPts = classPts * (1.0 - aidNorm * CLASS_AID_SCALE)
    float costPts = ROA_CostPointsFromRatio(ratio)
    float ptsTotal = classPts + costPts
    int T = ROA_TierFromPoints(ptsTotal)
    if classTier == 5 && schoolSkill >= 90.0 && T < 2
        T = 2
    endif
    if costToUse > maxMag
        T = 6
    endif
    if bDBG_Sigil || bDBG_Warden || bDBG_Conduit
        ROA_Log("ROA_RESOLVE_TIER | reqTier=" + reqTier + " nextReq=" + nextReq + " schoolSkill=" + schoolSkill + " deficitNorm=" + deficitNorm + " maxClassPts=" + maxClassPts + " classTier=" + classTier + " classPts=" + classPts + " ratio=" + ratio + " costPts=" + costPts + " ptsTotal=" + ptsTotal + " => tier=" + T + " costToUse=" + costToUse + " maxMag=" + maxMag, ROA_DBG_Sigil, false)
    endif
    return T
EndFunction

float Function ROA_ClassPointsFromTier(int classTier)
    if classTier <= 1
        return 0.0
    elseif classTier == 2
        return 4.0
    elseif classTier == 3
        return 8.0
    elseif classTier == 4
        return 12.0
    endif
    return 16.0
EndFunction

int Function ROA_ClassTierFromSpell(spell akSpell)
    if akSpell == None
        return 1
    endif
    int req = 0
    magiceffect eff = GetPrimaryMagicEffectSafe(akSpell)
    if !(eff == None)
        req = eff.GetSkillLevel()
    endif
    if req >= ROA_REQ_MASTER_MIN
        return 5
    elseif req >= ROA_REQ_EXPERT_MIN
        return 4
    elseif req >= ROA_REQ_ADEPT_MIN
        return 3
    elseif req >= ROA_REQ_APPRENTICE_MIN
        return 2
    endif
    return 1
EndFunction

string Function ROA_ClassNameFromReq(int reqTier)
    if reqTier >= ROA_REQ_MASTER_MIN
        return "Master"
    elseif reqTier >= ROA_REQ_EXPERT_MIN
        return "Expert"
    elseif reqTier >= ROA_REQ_ADEPT_MIN
        return "Adept"
    elseif reqTier >= ROA_REQ_APPRENTICE_MIN
        return "Apprentice"
    endif
    return "Novice"
EndFunction

int Function ROA_ClassIntFromReq(int reqTier)
    if reqTier >= ROA_REQ_MASTER_MIN
        return 5
    elseif reqTier >= ROA_REQ_EXPERT_MIN
        return 4
    elseif reqTier >= ROA_REQ_ADEPT_MIN
        return 3
    elseif reqTier >= ROA_REQ_APPRENTICE_MIN
        return 2
    endif
    return 1
EndFunction

float Function SoftCapMagickaForRatio(float mag)
    float MAGICKA_RATIO_KNEE_SOFTCAP = 600.0
    if mag <= 0.0
        return 1.0
    endif
    if mag <= MagickaRatioSoftCap
        return mag
    endif
    float magFrac = mag / MAGICKA_RATIO_KNEE_SOFTCAP
    if magFrac < 0.0
        magFrac = 0.0
    elseif magFrac > 1.0
        magFrac = 1.0
    endif
    float knee = MagickaRatioSoftKnee + (1.0 - MagickaRatioSoftKnee) * magFrac
    return MagickaRatioSoftCap + (mag - MagickaRatioSoftCap) * knee
EndFunction

float Function ROA_EstimateMagickaRegenPS(float maxMag)
    if maxMag < 1.0
        maxMag = 1.0
    endif
    if PlayerRef == None
        return maxMag * 0.03
    endif
    ROA_RefreshPlayerStats(false, true, false, false, false)
    float ratePct = MagickaRateAV
    float multPct = MagickaRateMultAV
    if ratePct <= 0.0
        ratePct = 3.0
    endif
    if multPct <= 0.0
        multPct = 100.0
    endif
    return maxMag * (ratePct / 100.0) * (multPct / 100.0)
EndFunction

float Function ROA_ExperienceCalm()
    float school = StoredSchoolSkillFrac
    if school < 0.0
        school = 0.0
    elseif school > 1.0
        school = 1.0
    endif
    float totalMagicFrac = TotalMagicSkillSumINT / 600.0
    if totalMagicFrac < 0.0
        totalMagicFrac = 0.0
    elseif totalMagicFrac > 1.0
        totalMagicFrac = 1.0
    endif
    float levelFrac = PlayerLevel / 100.0
    if levelFrac < 0.0
        levelFrac = 0.0
    elseif levelFrac > 1.0
        levelFrac = 1.0
    endif
    float calm = school * 0.6 + totalMagicFrac * 0.25 + levelFrac * 0.15
    if calm < 0.0
        calm = 0.0
    elseif calm > 1.0
        calm = 1.0
    endif
    return calm
EndFunction

float Function ComputeSpellClassPolicy(spell akSpell, float playerSchoolSkill, float rawCost)
    LastClassReq = 0
    LastClassReqTier = 0
    LastClassDiscountFrac = 0.0
    if akSpell == None || PlayerRef == None
        return 1.0
    endif
    int req = 0
    magiceffect eff = GetPrimaryMagicEffectSafe(akSpell)
    if !(eff == None)
        req = eff.GetSkillLevel()
    endif
    if req < 0
        float costEff = rawCost
        if costEff <= 0.0
            costEff = akSpell.GetEffectiveMagickaCost(PlayerRef)
        endif
        if costEff < 5.0
            costEff = 5.0
        endif
        float mag = MaxAVMagicka
        if mag < 1.0
            mag = 1.0
        endif
        float ratio = costEff / mag
        if ratio >= 1.25
            req = 100
        elseif ratio >= 0.85
            req = 75
        elseif ratio >= 0.55
            req = 50
        elseif ratio >= 0.3
            req = 25
        else
            req = 0
        endif
    endif
    if req < 0
        req = 0
    elseif req > 100
        req = 100
    endif
    LastClassReq = req
    int reqTier = 0
    if req < 25
        reqTier = 0
    elseif req < 50
        reqTier = 25
    elseif req < 75
        reqTier = 50
    elseif req < 100
        reqTier = 75
    else
        reqTier = 100
    endif
    LastClassReqTier = reqTier
    string school = StoredSpellSchool
    if school == "" && !(eff == None)
        school = eff.GetAssociatedSkill()
    endif
    float playerSkill = playerSchoolSkill
    if !(school == "") && !(PlayerRef == None)
        playerSkill = PlayerRef.GetAV(school)
    endif
    if playerSkill < 0.0
        playerSkill = 0.0
    elseif playerSkill > 100.0
        playerSkill = 100.0
    endif
    int tierMin = 0
    int tierMax = 0
    float maxDed = 0.0
    if req < 25
        tierMin = 0
        tierMax = 25
        maxDed = 0.3
    elseif req < 50
        tierMin = 25
        tierMax = 49
        maxDed = 0.2
    elseif req < 75
        tierMin = 50
        tierMax = 74
        maxDed = 0.1
    elseif req < 100
        tierMin = 75
        tierMax = 99
        maxDed = 0.05
    else
        LastClassDiscountFrac = 0.0
    endif
    if maxDed > 0.0 && tierMax > tierMin
        float denom = tierMax - tierMin
        float progress = (playerSkill - tierMin) / denom
        if progress < 0.0
            progress = 0.0
        elseif progress > 1.0
            progress = 1.0
        endif
        float ded = maxDed * progress
        if ded < 0.0
            ded = 0.0
        elseif ded > maxDed
            ded = maxDed
        endif
        LastClassDiscountFrac = ded
    endif
    float mult = 1.0
    if reqTier >= ROA_REQ_APPRENTICE_MIN
        float gap = req - playerSkill
        if gap > 0.0
            float g = gap / 100.0
            if g > 1.0
                g = 1.0
            endif
            float gapMult = 1.0
            if reqTier >= ROA_REQ_EXPERT_MIN
                gapMult = 1.0 + g * g * 9.0
            else
                gapMult = 1.0 + g * g * g * 4.0
            endif
            if gapMult > 4.0
                gapMult = 4.0
            endif
            mult = mult * gapMult
        endif
    endif
    if reqTier >= ROA_REQ_APPRENTICE_MIN
        float costSig = rawCost
        if costSig <= 0.0
            costSig = akSpell.GetEffectiveMagickaCost(PlayerRef)
        endif
        if costSig < 5.0
            costSig = 5.0
        endif
        float expectedCost = reqTier * 4.0
        if expectedCost > 0.0
            float underFloorFrac = 0.85
            float underFloor = expectedCost * underFloorFrac
            if costSig < underFloor
                float d = (expectedCost - costSig) / expectedCost
                if d < 0.0
                    d = 0.0
                elseif d > 1.0
                    d = 1.0
                endif
                float underStrength = 4.0 + reqTier / 100.0 * 4.0
                float underMult = 1.0 + d * d * underStrength
                if underMult > 4.0
                    underMult = 4.0
                endif
                mult = mult * underMult
            endif
        endif
    endif
    return mult
EndFunction

float Function GetTierDiscountFraction(spell akSpell)
    if akSpell == None || PlayerRef == None
        return 0.0
    endif
    ComputeSpellClassPolicy(akSpell, 0.0, 0.0)
    return LastClassDiscountFrac
EndFunction

float Function ApplyTierDiscountToBaseCost(float baseCost, spell akSpell)
    if baseCost <= 0.0
        return baseCost
    endif
    float ded = GetTierDiscountFraction(akSpell)
    if ded > 0.95
        ded = 0.95
    elseif ded < 0.0
        ded = 0.0
    endif
    return baseCost * (1.0 - ded)
EndFunction

float Function calculate_ritual_magnitude(spell akSpell, float ritualTime, bool bForHint)
    bool dbg = !(ROA_DBG_Conduit == None) && ROA_DBG_Conduit.GetValueInt() == 1
    float T = ritualTime
    if T <= 0.1
        T = 0.1
    endif
    float maxMag = MaxAVMagicka
    if maxMag <= 0.0 && !(PlayerRef == None)
        ROA_RefreshPlayerStats(false, true, false, false, false)
        maxMag = MaxAVMagicka
    endif
    if maxMag < 10.0
        maxMag = 10.0
    endif
    float maxMagForBudget = MaxAVMagicka
    if maxMagForBudget < 10.0
        maxMagForBudget = maxMag
    endif
    if ImpossibleSpell
        float expectedAssistMag = Assist_MagRestorePerSecond * T
        float totalAvailable = maxMag + expectedAssistMag
        float forcedTotal = totalAvailable * 3.0
        float impossibleCostMult = CostMultCached
        if impossibleCostMult <= 0.0
            impossibleCostMult = 1.0
        endif
        forcedTotal = forcedTotal * impossibleCostMult
        float forcedMPS = forcedTotal / T
        if !bForHint
            LearnFinalMag = forcedMPS
        endif
        PreviewMagnitude = forcedMPS
        return forcedMPS
    endif
    float costToUse = LearntSpellCost
    if costToUse <= 0.0
        costToUse = LearntSpellCostBASE
    endif
    if costToUse <= 0.0 && !(akSpell == None) && !(PlayerRef == None)
        costToUse = akSpell.GetEffectiveMagickaCost(PlayerRef)
    endif
    ROA_RefreshTierBand(akSpell, costToUse, maxMag)
    float calm = ROA_ExperienceCalm()
    float inv = 1.0 - calm
    if inv < 0.0
        inv = 0.0
    elseif inv > 1.0
        inv = 1.0
    endif
    float bias = 0.3 + inv * 0.75
    float PEN_BIAS_CENTER_SHIFT_PER_STACK = 0.04
    float BAND_JITTER_MAX = 0.1
    float BAND_JITTER_FROM_INEXPERIENCE = 0.1
    float BAND_JITTER_PER_PENALTY = 0.02
    float BAND_SKEW = 0.0
    int pPick = GetPenaltyStacks()
    if pPick > 0
        bias = bias - PEN_BIAS_CENTER_SHIFT_PER_STACK * pPick
        if bias < 0.0
            bias = 0.0
        elseif bias > 1.0
            bias = 1.0
        endif
    endif
    float inexperience = 1.0 - calm
    if inexperience < 0.0
        inexperience = 0.0
    elseif inexperience > 1.0
        inexperience = 1.0
    endif
    float jitter = BAND_JITTER_FROM_INEXPERIENCE * inexperience + BAND_JITTER_PER_PENALTY * pPick
    if jitter > BAND_JITTER_MAX
        jitter = BAND_JITTER_MAX
    elseif jitter < 0.0
        jitter = 0.0
    endif
    float OVERALL_HONE_STRENGTH = 1.0
    if !bSkillCacheValid
        ROA_RefreshPlayerStats(false, false, false, true, false)
    endif
    string _school = StoredSpellSchool
    if _school == "" && !(akSpell == None)
        magiceffect _eff = GetPrimaryMagicEffectSafe(akSpell)
        if !(_eff == None)
            _school = _eff.GetAssociatedSkill()
        endif
    endif
    float thisSchoolSkill = 0.0
    if !(_school == "") && !(PlayerRef == None)
        thisSchoolSkill = PlayerRef.GetAV(_school)
    endif
    if thisSchoolSkill < 0.0
        thisSchoolSkill = 0.0
    elseif thisSchoolSkill > 100.0
        thisSchoolSkill = 100.0
    endif
    float sumAll = AlterationSkillLevel + ConjurationSkillLevel + DestructionSkillLevel + EnchantingSkillLevel + IllusionSkillLevel + RestorationSkillLevel
    float sumOther = sumAll - thisSchoolSkill
    if sumOther < 0.0
        sumOther = 0.0
    endif
    float overallMageFrac = sumOther / 500.0
    if overallMageFrac < 0.0
        overallMageFrac = 0.0
    elseif overallMageFrac > 1.0
        overallMageFrac = 1.0
    endif
    float hone = overallMageFrac * OVERALL_HONE_STRENGTH
    if hone < 0.0
        hone = 0.0
    elseif hone > 1.0
        hone = 1.0
    endif
    float widePos = utility.RandomFloat(0.0, 1.0)
    float u = utility.RandomFloat(0.0, 1.0)
    if BAND_SKEW > 0.0
        float S = BAND_SKEW
        if S > 1.0
            S = 1.0
        endif
        u = u * (1.0 - S) + u * u * S
    elseif BAND_SKEW < 0.0
        float s2 = -BAND_SKEW
        if s2 > 1.0
            s2 = 1.0
        endif
        float invu = 1.0 - u
        u = u * (1.0 - s2) + (1.0 - invu * invu) * s2
    endif
    float offset = (u * 2.0 - 1.0) * jitter
    float centerPos = bias + offset
    if centerPos < 0.0
        centerPos = 0.0
    elseif centerPos > 1.0
        centerPos = 1.0
    endif
    float pickPos = widePos * (1.0 - hone) + centerPos * hone
    float frac = ROA_BandLowCached + (ROA_BandHighCached - ROA_BandLowCached) * pickPos
    ROA_BandFracCached = frac
    float NetBudget = maxMagForBudget * frac
    float GLOBAL_BUDGET_SOFTEN = 0.97
    NetBudget = NetBudget * GLOBAL_BUDGET_SOFTEN
    float finalCostMult = CostMultCached
    if finalCostMult <= 0.0
        finalCostMult = 1.0
    endif
    NetBudget = NetBudget * finalCostMult
    if NetBudget < 1.0
        NetBudget = 1.0
    endif
    float TargetTotal = NetBudget
    if TargetTotal < 1.0
        TargetTotal = 1.0
    endif
    if UnexplainedMagickaSurplusEMA > 0.0
        TargetTotal = TargetTotal + UnexplainedMagickaSurplusEMA
    endif
    ROA_TargetTotalCached = TargetTotal
    float mps = TargetTotal / T
    mps = ROA_ApplyAssistFloorTiered(mps, T, inv, ROA_TierCached)
    TargetTotal = mps * T
    ROA_TargetTotalCached = TargetTotal
    if !bForHint
        LearnFinalMag = mps
    endif
    PreviewMagnitude = mps
    if dbg && bDBG_Conduit
        if bDBG_Sigil
            float finalPct = 0.0
            if MaxAVMagicka > 0.0
                finalPct = TargetTotal / MaxAVMagicka * 100.0
            endif
            ROA_Log("calculate_ritual_magnitude | FINAL/ENFORCED tier=" + ROA_TierCached + " Target=" + TargetTotal + " (" + finalPct + "% of MaxMag=" + MaxAVMagicka + ") T=" + T + " => MPS=" + mps, ROA_DBG_Sigil, false)
        endif
    endif
    return mps
EndFunction

float Function ROA_ApplyAssistFloorTiered(float baseMps, float durSec, float inv, int tier)
    float Margin_T1 = 1.18
    float Blend_T1 = 0.7
    float UpliftCap_T1 = 0.14
    float InvBoost_T1 = 0.12
    float Margin_T2 = 1.14
    float Blend_T2 = 0.62
    float UpliftCap_T2 = 0.12
    float InvBoost_T2 = 0.11
    float Margin_T3 = 1.11
    float Blend_T3 = 0.54
    float UpliftCap_T3 = 0.1
    float InvBoost_T3 = 0.1
    float Margin_T4 = 1.08
    float Blend_T4 = 0.46
    float UpliftCap_T4 = 0.08
    float InvBoost_T4 = 0.09
    float Margin_T5 = 1.06
    float Blend_T5 = 0.4
    float UpliftCap_T5 = 0.06
    float InvBoost_T5 = 0.08
    int T = tier
    if T < 1
        T = 1
    elseif T > 5
        T = 5
    endif
    float margin = Margin_T1
    float blend = Blend_T1
    float cap = UpliftCap_T1
    float invB = InvBoost_T1
    if T == 2
        margin = Margin_T2
        blend = Blend_T2
        cap = UpliftCap_T2
        invB = InvBoost_T2
    elseif T == 3
        margin = Margin_T3
        blend = Blend_T3
        cap = UpliftCap_T3
        invB = InvBoost_T3
    elseif T == 4
        margin = Margin_T4
        blend = Blend_T4
        cap = UpliftCap_T4
        invB = InvBoost_T4
    elseif T == 5
        margin = Margin_T5
        blend = Blend_T5
        cap = UpliftCap_T5
        invB = InvBoost_T5
    endif
    float peakAssistMps = ComputePeakAssistRestorePerSecond()
    if peakAssistMps <= 0.0
        return baseMps
    endif
    float required = peakAssistMps * margin
    required = required * (1.0 + inv * invB)
    if baseMps >= required
        return baseMps
    endif
    float newMps = baseMps + (required - baseMps) * blend
    float maxMps = baseMps * (1.0 + cap)
    if newMps > maxMps
        newMps = maxMps
    endif
    return newMps
EndFunction

Function ArcaneConfluenceDurationCalc(spell akSpell)
    if akSpell == None || ROA_LearningEquipSpell == None
        return
    endif
    if AssistDurMinCached <= 0.0 || AssistDurMaxCached <= 0.0
        SyncAssistDurationConfig()
    endif
    float minD = AssistDurMinCached
    float maxD = AssistDurMaxCached
    if maxD <= minD
        return
    endif
    float maxMag = MaxAVMagicka
    if maxMag <= 0.0 && !(PlayerRef == None)
        ROA_RefreshPlayerStats(false, true, false, false, false)
        maxMag = MaxAVMagicka
    endif
    if maxMag < 10.0
        maxMag = 10.0
    endif
    float costToUse = LearntSpellCost
    if costToUse <= 0.0
        costToUse = LearntSpellCostBASE
    endif
    if costToUse <= 0.0 && !(PlayerRef == None)
        costToUse = akSpell.GetEffectiveMagickaCost(PlayerRef)
    endif
    ROA_RefreshTierBand(akSpell, costToUse, maxMag)
    float calm = ROA_ExperienceCalm()
    float hard = (ROA_TierCached - 1) / 4.0
    if hard < 0.0
        hard = 0.0
    elseif hard > 1.0
        hard = 1.0
    endif
    float range = maxD - minD
    float target = minD + range * (0.2 + 0.75 * calm)
    target = target * (1.0 - hard * 0.55)
    if target < minD
        target = minD
    elseif target > maxD
        target = maxD
    endif
    AssistSpellDurationSec = target
    int durInt = (target as int)
    if target - durInt >= 0.5
        durInt = durInt + 1
    endif
    if durInt < 1
        durInt = 1
    elseif durInt > 30
        durInt = 30
    endif
    ROA_LearningEquipSpell.SetNthEffectDuration(0, durInt)
    ROA_LearningEquipSpell.SetNthEffectDuration(1, durInt)
    if bDBG_Conduit
        if bDBG_Sigil
            ROA_Log("ROA - [AssistDur Tier/Exp] tier=" + ROA_TierCached + " hard=" + hard + " calm=" + calm + "=> " + target + " (int " + durInt + ")", ROA_DBG_Sigil, false)
        endif
    endif
EndFunction

int Function ShowDifficultyHint(spell akSpell, bool bAuthoritative)
    bool dbg = !(ROA_DBG_Sigil == None) && ROA_DBG_Sigil.GetValueInt() == 1
    if dbg
        if bDBG_Sigil
            ROA_Log("ShowDifficultyHint fired | akSpell=" + akSpell + " bAuthoritative=" + bAuthoritative, ROA_DBG_Sigil, false)
        endif
    endif
    float magForHint = PreviewMagnitude
    if bAuthoritative
        magForHint = LearnFinalMag
    endif
    float totalDrain = magForHint * RitualRunTime
    if ImpossibleSpell
        totalDrain = totalDrain * 1.25
    endif
    float maxMag = MaxAVMagicka
    if maxMag <= 0.0 && !(PlayerRef == None)
        ROA_RefreshPlayerStats(false, true, false, false, false)
        maxMag = MaxAVMagicka
    endif
    if maxMag < 10.0
        maxMag = 10.0
    endif
    float AssistEfficiency = 0.9
    float expectedAssistMag = ComputeExpectedAssistMagTotal(RitualRunTime) * AssistEfficiency
    if expectedAssistMag > maxMag * 1.5
        expectedAssistMag = maxMag * 1.5
    endif
    float effectiveMagTotal = maxMag + expectedAssistMag
    float minNetDrain = Assist_MagRestorePerSecond * RitualRunTime * 0.9
    if totalDrain < minNetDrain
        totalDrain = minNetDrain
    endif
    float drainDifficulty = totalDrain / effectiveMagTotal
    float costToUse = LearntSpellCost
    if costToUse <= 0.0
        costToUse = LearntSpellCostBASE
    endif
    if costToUse <= 0.0 && !(akSpell == None) && !(PlayerRef == None)
        costToUse = akSpell.GetEffectiveMagickaCost(PlayerRef)
    endif
    float costDifficulty = 0.0
    if costToUse > 0.0
        float safeBase = maxMag
        if safeBase <= 0.0
            safeBase = 1.0
        endif
        costDifficulty = costToUse / safeBase
    endif
    float difficulty = drainDifficulty
    if costDifficulty > difficulty
        difficulty = costDifficulty
    endif
    if dbg
        if bDBG_Sigil
            ROA_Trace("HINT_CALC | totalDrain=" + totalDrain + " maxMag=" + maxMag + " expAssist=" + expectedAssistMag + " effMagTotal=" + effectiveMagTotal + " drainDiff=" + drainDifficulty + " cost=" + costToUse + " costDiff=" + costDifficulty + " finalDiff=" + difficulty + " T=" + RitualRunTime + " MagPS=" + magForHint)
        endif
    endif
    int baseTier = ROA_ResolveTierFromClassAndCost(akSpell, costToUse, maxMag)
    if bAuthoritative
        return baseTier
    endif
    int tier = baseTier
    float skillLevel = StoredSchoolSkillFrac * 100.0
    float ignorance = (50.0 - skillLevel) / 50.0
    if ignorance < 0.0
        ignorance = 0.0
    elseif ignorance > 1.0
        ignorance = 1.0
    endif
    ignorance = ignorance * ignorance
    float takeoverChance = ignorance * 0.7
    if takeoverChance > 0.7
        takeoverChance = 0.7
    endif
    int ignCount = 0
    if !(ROA_Ignorance_Messages_FLST == None)
        ignCount = ROA_Ignorance_Messages_FLST.GetSize()
    endif
    if ignCount > 0
        int takeoverPick = ROA_Tribunal_RollIgnoranceTakeoverPick(takeoverChance, ignCount)
        if takeoverPick > 0
            return 100 + takeoverPick
        endif
    endif
    return tier
EndFunction

int Function ROA_Tribunal_RollIgnoranceTakeoverPick(float takeoverChance, int ignCount)
    if ignCount <= 0
        return 0
    endif
    if takeoverChance <= 0.0
        return 0
    elseif takeoverChance >= 1.0
        return utility.RandomInt(1, ignCount)
    endif
    float roll = utility.RandomFloat(0.0, 1.0)
    if roll < takeoverChance
        return utility.RandomInt(1, ignCount)
    endif
    return 0
EndFunction

Event OnUpdate()
    if bDBG_Tribunal
        if bDBG_Warden
            ROA_Log("OnUpdate fired", ROA_DBG_Warden, false)
        endif
    endif
    if ROA_ArcanaMainQuest.GetStageDone(200)
        if bDBG_Tribunal
            if bDBG_Warden
                ROA_Log("OnUpdate -> stage200 detected, calling ROA_InternalHardReset()", ROA_DBG_Warden, false)
            endif
        endif
        ROA_InternalHardReset()
        return
    endif
    RegisterForSingleUpdate(15.0)
EndEvent

Function ROA_SetRitualMenuWatcher(bool abEnable)
    if abEnable
        RegisterForMenu("Sleep/Wait Menu")
        RegisterForMenu("Training Menu")
        RegisterForMenu("MapMenu")
        RegisterForMenu("Lockpicking Menu")
        RegisterForMenu("LevelUp Menu")
        RegisterForMenu("Loading Menu")
        RegisterForMenu("Crafting Menu")
    else
        UnregisterForMenu("Sleep/Wait Menu")
        UnregisterForMenu("Training Menu")
        UnregisterForMenu("MapMenu")
        UnregisterForMenu("Lockpicking Menu")
        UnregisterForMenu("LevelUp Menu")
        UnregisterForMenu("Loading Menu")
        UnregisterForMenu("Crafting Menu")
    endif
EndFunction

bool Function ROA_IsRitualBreakingMenu(string menuName)
    if menuName == "Sleep/Wait Menu"
        return true
    endif
    if menuName == "Training Menu"
        return true
    endif
    if menuName == "MapMenu"
        return true
    endif
    if menuName == "Lockpicking Menu"
        return true
    endif
    if menuName == "LevelUp Menu"
        return true
    endif
    if menuName == "Loading Menu"
        return true
    endif
    if menuName == "Crafting Menu"
        return true
    endif
    return false
EndFunction

Event OnMenuOpen(string menuName)
    if !ROA_IsRitualBreakingMenu(menuName)
        return
    endif
    if !bIsRitualRunning
        return
    endif
    if !(ROA_RitualOutcome == None) && ROA_RitualOutcome.GetValueInt() == 0
        ROA_RitualOutcome.SetValueInt(2)
        PlayerCancelledRitual()
        if bDBG_Warden
            ROA_Log("OnMenuOpen: OUTCOME 2 - ritual-breaking menu opened during active ritual | menu=" + menuName, ROA_DBG_Warden, false)
        endif
    endif
EndEvent

bool Function ROA_MarkRitualAnchorLossIfBothHandsEmpty(string source)
    if !bIsRitualRunning
        return false
    endif
    if PlayerRef == None || ROA_LearningEquipSpell == None
        return false
    endif
    spell leftSpell = PlayerRef.GetEquippedSpell(0)
    spell rightSpell = PlayerRef.GetEquippedSpell(1)
    if !(leftSpell == ROA_LearningEquipSpell) && !(rightSpell == ROA_LearningEquipSpell)
        if !(ROA_RitualOutcome == None) && ROA_RitualOutcome.GetValueInt() == 0
            ROA_RitualOutcome.SetValueInt(2)
        endif
        if bDBG_Warden
            ROA_Log("ROA_MarkRitualAnchorLossIfBothHandsEmpty: OUTCOME 2 - anchor spell removed from both hands | source=" + source, ROA_DBG_Warden, false)
        endif
        return true
    endif
    return false
EndFunction

Function ROA_HandleObjectUnequipped(Form akBaseObject, objectreference akReference)
    if bDBG_Tribunal
        if bDBG_Warden
            ROA_Log("ROA_HandleObjectUnequipped fired | akBaseObject=" + akBaseObject + " akReference=" + akReference, ROA_DBG_Warden, false)
        endif
    endif
    if ROA_ArcanaMainQuest.GetStageDone(200)
        if bDBG_Tribunal
            if bDBG_Warden
                ROA_Log("ROA_HandleObjectUnequipped -> stage200 detected, calling ROA_InternalHardReset()", ROA_DBG_Warden, false)
            endif
        endif
        ROA_InternalHardReset()
        return
    endif
    if bIsRitualRunning
        utility.Wait(0.05)
        if ROA_ArcanaMainQuest.GetStageDone(200)
            if bDBG_Tribunal
                if bDBG_Warden
                    ROA_Log("ROA_HandleObjectUnequipped: stage200 detected during active ritual anchor check; calling ROA_InternalHardReset()", ROA_DBG_Warden, false)
                endif
            endif
            ROA_InternalHardReset()
            return
        endif
        ROA_MarkRitualAnchorLossIfBothHandsEmpty("Unequipped")
        return
    endif
    spell leftSpell = PlayerRef.GetEquippedSpell(0)
    spell rightSpell = PlayerRef.GetEquippedSpell(1)
    if !(leftSpell == ROA_LearningEquipSpell) && !(rightSpell == ROA_LearningEquipSpell)
        return
    endif
    if bRearmCheckInProgress
        return
    endif
    bRearmCheckInProgress = true
    utility.Wait(0.05)
    if ROA_ArcanaMainQuest.GetStageDone(200)
        bRearmCheckInProgress = false
        if bDBG_Tribunal
            if bDBG_Warden
                ROA_Log("ROA_HandleObjectUnequipped: stage200 detected post-wait; releasing rearm guard + hard reset", ROA_DBG_Warden, false)
            endif
        endif
        ROA_InternalHardReset()
        return
    endif
    EnsureLearningSpellEquippedIfHandEmpty()
    leftSpell = PlayerRef.GetEquippedSpell(0)
    rightSpell = PlayerRef.GetEquippedSpell(1)
    if !(leftSpell == ROA_LearningEquipSpell) && !(rightSpell == ROA_LearningEquipSpell)
        bRearmCheckInProgress = false
        SpellRemove()
        return
    endif
    bRearmCheckInProgress = false
EndFunction

Function ROA_HandleObjectEquipped(Form akBaseObject, objectreference akReference)
    if bDBG_Tribunal
        if bDBG_Warden
            ROA_Log("ROA_HandleObjectEquipped fired | akBaseObject=" + akBaseObject + " akReference=" + akReference, ROA_DBG_Warden, false)
        endif
    endif
    if ROA_ArcanaMainQuest.GetStageDone(200)
        if bDBG_Tribunal
            if bDBG_Warden
                ROA_Log("ROA_HandleObjectEquipped -> stage200 detected, calling ROA_InternalHardReset()", ROA_DBG_Warden, false)
            endif
        endif
        ROA_InternalHardReset()
        return
    endif
    if bIsRitualRunning
        utility.Wait(0.05)
        if ROA_ArcanaMainQuest.GetStageDone(200)
            if bDBG_Tribunal
                if bDBG_Warden
                    ROA_Log("ROA_HandleObjectEquipped: stage200 detected during active ritual anchor check; calling ROA_InternalHardReset()", ROA_DBG_Warden, false)
                endif
            endif
            ROA_InternalHardReset()
            return
        endif
        ROA_MarkRitualAnchorLossIfBothHandsEmpty("Equipped")
        return
    endif
    spell leftSpell = PlayerRef.GetEquippedSpell(0)
    spell rightSpell = PlayerRef.GetEquippedSpell(1)
    if !(leftSpell == ROA_LearningEquipSpell) && !(rightSpell == ROA_LearningEquipSpell)
        return
    endif
    if bRearmCheckInProgress
        return
    endif
    bRearmCheckInProgress = true
    utility.Wait(0.05)
    if ROA_ArcanaMainQuest.GetStageDone(200)
        bRearmCheckInProgress = false
        if bDBG_Tribunal
            if bDBG_Warden
                ROA_Log("ROA_HandleObjectEquipped: stage200 detected post-wait; releasing rearm guard + hard reset", ROA_DBG_Warden, false)
            endif
        endif
        ROA_InternalHardReset()
        return
    endif
    EnsureLearningSpellEquippedIfHandEmpty()
    bRearmCheckInProgress = false
EndFunction

Function EnsureLearningSpellEquippedIfHandEmpty()
    if PlayerRef == None || ROA_LearningEquipSpell == None
        return
    endif
    spell ls = PlayerRef.GetEquippedSpell(0)
    Form lo = PlayerRef.GetEquippedObject(0)
    if ls == None && lo == None
        PlayerRef.EquipSpell(ROA_LearningEquipSpell, 0)
        if bDBG_Tribunal
            if bDBG_Warden
                ROA_Log("EnsureLearningSpellEquippedIfHandEmpty: Re-equipped LEFT (was empty)", ROA_DBG_Warden, false)
            endif
        endif
    endif
    spell rs = PlayerRef.GetEquippedSpell(1)
    Form ro = PlayerRef.GetEquippedObject(1)
    if rs == None && ro == None
        PlayerRef.EquipSpell(ROA_LearningEquipSpell, 1)
        if bDBG_Tribunal
            if bDBG_Warden
                ROA_Log("EnsureLearningSpellEquippedIfHandEmpty: Re-equipped RIGHT (was empty)", ROA_DBG_Warden, false)
            endif
        endif
    endif
EndFunction

Function ROA_CloseTomeReadMenus()
    ui.InvokeString("HUD Menu", "_global.skse.CloseMenu", "InventoryMenu")
    ui.InvokeString("HUD Menu", "_global.skse.CloseMenu", "FavoritesMenu")
    ui.InvokeString("HUD Menu", "_global.skse.CloseMenu", "TweenMenu")
EndFunction

Function ROA_ShowRitualIntroTutorials()
    if DisableFailTutorial
        DisableFailTutorial = false
        return
    endif
    bool showedIntro1 = ShowTutorialOnce(Self.FLAG_TUT_RITUAL_INTRO_1, "Attempting to learn a spell is a dangerous ritual.\n\nYour Magicka will be steadily drained, at a rate determined by your skills and the strength of the spell.\n\nIf your Magicka is exhausted, the consequences are unpredictable and potentially lethal.\n\nYou may sacrifice your Health to restore Magicka by casting the bound spell in your hands. Casting that same spell begins the ritual.")
    if showedIntro1
        int guard = 0
        while ui.IsMenuOpen("MessageBoxMenu") && guard < 240
            utility.Wait(0.5)
            guard = guard + 1
        endwhile
    endif
    ShowTutorialOnce(Self.FLAG_TUT_RITUAL_INTRO_2, "A ritual can be abandoned at any time.\n\nOnce the ritual is underway, lowering your hands will break your focus and end the attempt, resulting in failure and potential penalties.\n\nBefore the ritual begins, you may withdraw by unequipping the bound spell from both hands or by re-reading a spell tome.")
EndFunction

Function wait_for_ritual()
    bool bLogWarden = bDBG_Tribunal && bDBG_Warden
    if bLogWarden
        ROA_Log("wait_for_ritual ENTER | bIsRitualRunning=" + bIsRitualRunning + " SpellL=" + ROA_SpellToLearn + " AssistDur=" + AssistSpellDurationSec, ROA_DBG_Warden, false)
    endif
    ROA_RefreshPlayerStats(true, true, false, false, false)
    float Magicka = CurrentAVMagicka
    float Health = CurrentAVHealth
    int iOutcome = 0
    ROA_SetLearningFlag(true)
    Final_Outcome_Pass = false
    if ROA_RitualOutcome == None
        PlayerCancelledRitual()
        if bDBG_Warden
            ROA_Log("wait_for_ritual: ROA_RitualOutcome property missing; failing safe as player interruption/no-XP", ROA_DBG_Warden, false)
        endif
    elseif ROA_Learning_damage_magicka == None
        ROA_RitualOutcome.SetValueInt(2)
        iOutcome = 2
        PlayerCancelledRitual()
        if bDBG_Warden
            ROA_Log("wait_for_ritual: ROA_Learning_damage_magicka property missing; failing safe as player interruption/no-XP", ROA_DBG_Warden, false)
        endif
    else
        iOutcome = ROA_RitualOutcome.GetValueInt()
        if iOutcome == 0 && !PlayerRef.HasMagicEffect(ROA_Learning_damage_magicka)
            if bLogWarden
                ROA_Log("wait_for_ritual: drain effect not present yet, waiting 0.1", ROA_DBG_Warden, false)
            endif
            utility.Wait(0.1)
            iOutcome = ROA_RitualOutcome.GetValueInt()
        endif
        while (PlayerRef.HasMagicEffect(ROA_Learning_damage_magicka) || bPotionEscalationPending || RitualPotionEscalationRecastGraceTicks > 0) && iOutcome == 0
            ROA_ProcessPendingPotionEscalation()
            utility.Wait(0.1)
            if RitualPotionEscalationCooldownTicks > 0
                RitualPotionEscalationCooldownTicks = RitualPotionEscalationCooldownTicks - 1
            endif
            if RitualPotionEscalationRecastGraceTicks > 0
                RitualPotionEscalationRecastGraceTicks = RitualPotionEscalationRecastGraceTicks - 1
            endif
            iOutcome = ROA_RitualOutcome.GetValueInt()
        endwhile
        ROA_DebugNotifyActiveRitualSpellEnd()
        if iOutcome == 1
            Final_Outcome_Pass = false
            if bDBG_Warden
                ROA_Log("wait_for_ritual: OUTCOME 1 - magicka failure / XP allowed", ROA_DBG_Warden, false)
            endif
        elseif iOutcome == 2
            Final_Outcome_Pass = false
            PlayerCancelledRitual()
            if bDBG_Warden
                ROA_Log("wait_for_ritual: OUTCOME 2 - player interruption / XP suppressed", ROA_DBG_Warden, false)
            endif
        elseif iOutcome == 3
            Final_Outcome_Pass = true
            if bDBG_Warden
                ROA_Log("wait_for_ritual: OUTCOME 3 already latched - pass", ROA_DBG_Warden, false)
            endif
        elseif iOutcome == 0
            int graceTicks = 0
            while iOutcome == 0 && graceTicks < 5
                utility.Wait(0.1)
                iOutcome = ROA_RitualOutcome.GetValueInt()
                graceTicks = graceTicks + 1
            endwhile
            if iOutcome == 1
                Final_Outcome_Pass = false
                if bDBG_Warden
                    ROA_Log("wait_for_ritual: OUTCOME 1 after grace - magicka failure / XP allowed", ROA_DBG_Warden, false)
                endif
            elseif iOutcome == 2
                Final_Outcome_Pass = false
                PlayerCancelledRitual()
                if bDBG_Warden
                    ROA_Log("wait_for_ritual: OUTCOME 2 after grace - player interruption / XP suppressed", ROA_DBG_Warden, false)
                endif
            elseif iOutcome == 3
                Final_Outcome_Pass = true
                if bDBG_Warden
                    ROA_Log("wait_for_ritual: OUTCOME 3 after grace - explicit success marker pass", ROA_DBG_Warden, false)
                endif
            else
                ROA_RitualOutcome.SetValueInt(2)
                Final_Outcome_Pass = false
                PlayerCancelledRitual()
                if bDBG_Warden
                    ROA_Log("wait_for_ritual: drain ended with outcome still 0 after grace; failing safe as player interruption/no-XP | Pending=" + bPotionEscalationPending + " RecastGrace=" + RitualPotionEscalationRecastGraceTicks + " PotionCount=" + RitualMagickaPotionCount + " Recasts=" + RitualPotionEscalationRecastCount, ROA_DBG_Warden, false)
                endif
            endif
        else
            ROA_RitualOutcome.SetValueInt(2)
            Final_Outcome_Pass = false
            PlayerCancelledRitual()
            if bDBG_Warden
                ROA_Log("wait_for_ritual: unknown ROA_RitualOutcome=" + iOutcome + "; failing safe as player interruption/no-XP", ROA_DBG_Warden, false)
            endif
        endif
    endif
    RitualEndMagickaPreOutcome = PlayerRef.GetAV("Magicka")
    if RitualEndMagickaPreOutcome < 0.0
        RitualEndMagickaPreOutcome = 0.0
    endif
    RitualEndMagickaPctPreOutcome = PlayerRef.GetAVPercentage("Magicka")
    if RitualEndMagickaPctPreOutcome < 0.0
        RitualEndMagickaPctPreOutcome = 0.0
    elseif RitualEndMagickaPctPreOutcome > 1.0
        RitualEndMagickaPctPreOutcome = 1.0
    endif
    RitualEndHealthPctPreOutcome = PlayerRef.GetAVPercentage("Health")
    if RitualEndHealthPctPreOutcome < 0.0
        RitualEndHealthPctPreOutcome = 0.0
    elseif RitualEndHealthPctPreOutcome > 1.0
        RitualEndHealthPctPreOutcome = 1.0
    endif
    Magicka = PlayerRef.GetAV("Magicka")
    Health = PlayerRef.GetAV("Health")
    if bLogWarden
        ROA_Log("wait_for_ritual EXIT | mag=" + Magicka + " HasDrain=" + PlayerRef.HasMagicEffect(ROA_Learning_damage_magicka) + " Outcome=" + iOutcome + " Cancelled=" + bPlayerCancelledRitual + " peak=" + AssistStacks_Peak, ROA_DBG_Warden, false)
    endif
    if bDBG_Warden
        ROA_Log("wait_for_ritual: calling RecordAssistPeak_EMA(" + AssistStacks_Peak + ")", ROA_DBG_Warden, false)
    endif
    int peakSafe = AssistStacks_Peak
    if !(ROA_AssistStacks_Current == None)
        int casts = ROA_AssistStacks_Current.GetValueInt()
        if casts < 0
            casts = 0
        endif
        if peakSafe > casts
            peakSafe = casts
        endif
    endif
    RecordAssistPeak_EMA(peakSafe)
    if !(ROA_AssistPeak_Last == None)
        ROA_AssistPeak_Last.SetValueInt(AssistStacks_Peak)
    endif
    if !(ROA_AssistPeak_Epoch == None)
        ROA_AssistPeak_Epoch.SetValueInt(ROA_AssistPeak_Epoch.GetValueInt() + 1)
    endif
    int avg = GetAssistPeakAverage_EMA()
    if bDBG_Conduit
        ROA_Log("ROA_[conduit] wait_for_ritual: AssistPk=" + AssistStacks_Peak + " Avg=" + avg, ROA_DBG_Conduit, true)
    endif
    if bDBG_Conduit
        if bDBG_Warden
            ROA_Log("wait_for_ritual END | avg=" + avg, ROA_DBG_Warden, false)
        endif
    endif
EndFunction

bool Function PlayerCancelledRitual()
    if bDBG_Conduit
        if bDBG_Warden
            ROA_Log("PlayerCancelledRitual fired", ROA_DBG_Warden, false)
        endif
    endif
    bPlayerCancelledRitual = true
    if bDBG_Warden
        ROA_Log("ROA_[warden] PlayerCancelledRitual: Cancel", ROA_DBG_Warden, true)
    endif
    return true
EndFunction

Function forget_spell(spell akSpell)
    if bDBG_Conduit
        if bDBG_Warden
            ROA_Log("forget_spell fired | akSpell=" + akSpell, ROA_DBG_Warden, false)
        endif
    endif
    int c = ROA_forget_message.Show(0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)
    if c == 1
        PlayerRef.RemoveSpell(akSpell)
    endif
EndFunction

Function ConfigureHandheldSpell()
    if bDBG_Conduit
        ROA_Log("ConfigureHandheldSpell fired | PlayerLevel=" + PlayerLevel + " MaxAVHealth=" + MaxAVHealth + " MaxAVMagicka=" + MaxAVMagicka + " AssistDur=" + AssistSpellDurationSec + " Tier=" + ROA_TierCached, ROA_DBG_Conduit, false)
    endif
    if PlayerLevel > 100
        PlayerLevel = 100
    endif
    float DangerScaling = 0.02 + PlayerLevel / 100.0 * 0.03
    float BaseHealthCost = MaxAVHealth * DangerScaling
    if BaseHealthCost < 1.0
        BaseHealthCost = 1.0
    elseif BaseHealthCost > 50.0
        BaseHealthCost = 50.0
    endif
    float ratio = 1.0
    if MaxAVHealth > 0.0
        ratio = MaxAVMagicka / MaxAVHealth
    endif
    float HealthMult = 1.0
    if ratio > 1.0
        HealthMult = math.Pow(ratio, 0.25)
    endif
    float HealthCost = BaseHealthCost * HealthMult
    if HealthCost > 40.0
        HealthCost = 40.0
    endif
    float SkillFraction = TotalMagicSkillSumINT / 600.0
    if SkillFraction < 0.0
        SkillFraction = 0.0
    elseif SkillFraction > 1.0
        SkillFraction = 1.0
    endif
    float ExcessRatio = 0.0
    if ratio > 1.0
        ExcessRatio = ratio - 1.0
        if ExcessRatio > 1.0
            ExcessRatio = 1.0
        endif
    endif
    float Efficiency = 0.35
    Efficiency = Efficiency + SkillFraction * 0.9
    Efficiency = Efficiency + ExcessRatio * 0.15
    if Efficiency > 1.15
        Efficiency = 1.15
    endif
    float MagRestore = HealthCost * Efficiency
    float _assistMult = AssistCadenceMult
    if _assistMult <= 0.0
        _assistMult = 1.0
    endif
    MagRestore = MagRestore * _assistMult
    float _poolMult = 1.0
    float _poolNorm = MaxAVMagicka / 100.0
    if _poolNorm > 1.0
        _poolMult = math.Pow(_poolNorm, 0.25)
    endif
    if _poolMult > 1.6
        _poolMult = 1.6
    endif
    MagRestore = MagRestore * _poolMult
    if MagRestore < 0.4
        MagRestore = 0.4
    elseif MagRestore > 60.0
        MagRestore = 60.0
    endif
    ROA_LearningEquipSpell.SetNthEffectMagnitude(0, HealthCost)
    ROA_LearningEquipSpell.SetNthEffectMagnitude(1, MagRestore)
    Assist_HealthCostPerSecond = HealthCost
    Assist_MagRestorePerSecond = MagRestore
    float dur = AssistSpellDurationSec
    if dur <= 0.0
        dur = 6.0
    endif
    int durInt = (dur as int)
    if dur - durInt >= 0.5
        durInt = durInt + 1
    endif
    if durInt < 1
        durInt = 1
    elseif durInt > 30
        durInt = 30
    endif
    ROA_LearningEquipSpell.SetNthEffectDuration(0, durInt)
    ROA_LearningEquipSpell.SetNthEffectDuration(1, durInt)
    ROA_ConfigurePotionHealthDamageSpell()
    ROA_NotifyAssistSnapshot("CONFIG", durInt)
EndFunction

Function ROA_NotifyAssistSnapshot(string tag, int durInt)
    if !bDBG_Any
        return
    endif
    int dur = durInt
    if dur <= 0
        dur = (AssistSpellDurationSec as int)
        if AssistSpellDurationSec - dur >= 0.5
            dur = dur + 1
        endif
        if dur < 1
            dur = 1
        endif
    endif
    float magps = Assist_MagRestorePerSecond
    float hpps = Assist_HealthCostPerSecond
    float total = magps * dur
    int hpI = (hpps as int)
    int magI = (magps as int)
    int totI = (total as int)
    string line = "ROA_[conduit] AssistSnap: Tot=" + totI + " Hp=" + hpI + " Mag=" + magI + " Dur=" + dur
    if bDBG_Conduit
        ROA_Log(line, ROA_DBG_Conduit, true)
    endif
    if bDBG_Conduit || bDBG_Warden || bDBG_Sigil
        ROA_Log(line, ROA_DBG_Conduit, false)
    endif
EndFunction

Function SyncAssistDurationConfig()
    if bDBG_Conduit
        ROA_Log("SyncAssistDurationConfig fired", ROA_DBG_Conduit, false)
    endif
    AssistDurMinCached = 3.0
    AssistDurMaxCached = 6.0
    if !(ROA_AssistSpellDur_Min == None)
        float vMin = ROA_AssistSpellDur_Min.GetValue()
        if vMin > 0.0
            AssistDurMinCached = vMin
        endif
    endif
    if !(ROA_AssistSpellDur_Max == None)
        float vMax = ROA_AssistSpellDur_Max.GetValue()
        if vMax > 0.0
            AssistDurMaxCached = vMax
        endif
    endif
    if AssistDurMaxCached < AssistDurMinCached
        float tmp = AssistDurMinCached
        AssistDurMinCached = AssistDurMaxCached
        AssistDurMaxCached = tmp
    endif
    if AssistDurMaxCached <= 0.0
        AssistDurMaxCached = 6.0
    endif
    if AssistDurMinCached <= 0.0
        AssistDurMinCached = 3.0
    endif
    if AssistDurMinCached < 1.0
        AssistDurMinCached = 1.0
    endif
    if AssistDurMaxCached > 30.0
        AssistDurMaxCached = 30.0
    endif
EndFunction

float Function RollAssistDuration()
    if AssistSpellDurationSec > 0.0
        return AssistSpellDurationSec
    endif
    if AssistDurMinCached <= 0.0 || AssistDurMaxCached <= 0.0
        SyncAssistDurationConfig()
    endif
    return AssistDurMaxCached
EndFunction

Function EnsureAssistStackDeltaEventRegistered()
    if bAssistStackDeltaRegistered
        return
    endif
    RegisterForModEvent("ROA_AssistStackDelta", "OnROA_AssistStackDelta")
    bAssistStackDeltaRegistered = true
    if bDBG_Conduit
        ROA_Log("EnsureAssistStackDeltaEventRegistered: Registered for ROA_AssistStackDelta", ROA_DBG_Conduit, false)
    endif
EndFunction

Event OnROA_AssistStackDelta(string eventName, string strArg, float numArg, Form sender)
    int evEpoch = (strArg as int)
    int delta = (numArg as int)
    if !(evEpoch == AssistStacks_ActiveEpoch)
        return
    endif
    AssistStacks_Live = AssistStacks_Live + delta
    if AssistStacks_Live < 0
        AssistStacks_Live = 0
    endif
    if AssistStacks_Live > AssistStacks_Peak
        AssistStacks_Peak = AssistStacks_Live
        if bDBG_Warden
            if bDBG_Conduit
                ROA_Log("OnROA_AssistStackDelta: NEW PEAK -> " + AssistStacks_Peak + " (epoch=" + AssistStacks_ActiveEpoch + ")", ROA_DBG_Conduit, false)
            endif
        endif
    elseif bDBG_Warden
        if bDBG_Conduit
            ROA_Log("OnROA_AssistStackDelta: live=" + AssistStacks_Live + " peak=" + AssistStacks_Peak + " delta=" + delta + " (epoch=" + AssistStacks_ActiveEpoch + ")", ROA_DBG_Conduit, false)
        endif
    endif
EndEvent

Function ResetAssistStackCounter()
    if bDBG_Conduit
        ROA_Log("ResetAssistStackCounter fired", ROA_DBG_Conduit, false)
    endif
    if bDBG_Conduit
        ROA_Log("ROA [ResetAssistStackCounter] BEGIN", ROA_DBG_Conduit, false)
    endif
    EnsureAssistStackDeltaEventRegistered()
    AssistStacks_Live = 0
    AssistStacks_Peak = 0
    if !(ROA_AssistStacks_Epoch == None)
        int eOld = ROA_AssistStacks_Epoch.GetValueInt()
        int eNew = eOld + 1
        ROA_AssistStacks_Epoch.SetValueInt(eNew)
        AssistStacks_ActiveEpoch = eNew
        if bDBG_Conduit
            ROA_Log("ROA [ResetAssistStackCounter] Epoch " + eOld + " -> " + eNew, ROA_DBG_Conduit, false)
        endif
    else
        AssistStacks_ActiveEpoch = 0
        if bDBG_Conduit
            ROA_Log("ROA [ResetAssistStackCounter] EpochGlobal=None (PROPERTY NOT FILLED)", ROA_DBG_Conduit, false)
        endif
        if bDBG_Conduit
            ROA_Log("ResetAssistStackCounter: ROA_AssistStacks_Epoch == None", ROA_DBG_Conduit, false)
        endif
    endif
    if !(ROA_AssistStacks_Current == None)
        int cOld = ROA_AssistStacks_Current.GetValueInt()
        ROA_AssistStacks_Current.SetValueInt(0)
        if bDBG_Conduit
            ROA_Log("ROA [ResetAssistStackCounter] CurrentStacks " + cOld + " -> 0", ROA_DBG_Conduit, false)
        endif
    else
        if bDBG_Conduit
            ROA_Log("ROA [ResetAssistStackCounter] CurrentGlobal=None (PROPERTY NOT FILLED)", ROA_DBG_Conduit, false)
        endif
        if bDBG_Conduit
            ROA_Log("ResetAssistStackCounter: ROA_AssistStacks_Current == None", ROA_DBG_Conduit, false)
        endif
    endif
EndFunction

Function EnsureAssistPeakEMA()
    if !AssistPeakEMA_Init
        return
    endif
    if AssistPeakEMA < 0.0
        AssistPeakEMA = 0.0
    elseif AssistPeakEMA > 15.0
        AssistPeakEMA = 15.0
    endif
EndFunction

Function RecordAssistPeak_EMA(int peakStacks)
    if bDBG_Conduit
        ROA_Log("RecordAssistPeak_EMA fired | peakStacks(in)=" + peakStacks + " init=" + AssistPeakEMA_Init + " ema=" + AssistPeakEMA, ROA_DBG_Conduit, false)
    endif
    if peakStacks < 0
        peakStacks = 0
    else
        int peakCap = 15
        if LastClassReqTier <= 0
            peakCap = 6
        elseif LastClassReqTier == 25
            peakCap = 8
        elseif LastClassReqTier == 50
            peakCap = 10
        elseif LastClassReqTier == 75
            peakCap = 12
        else
            peakCap = 15
        endif
        if peakStacks > peakCap
            peakStacks = peakCap
        endif
    endif
    float x = peakStacks
    float alpha = 0.285714
    if !AssistPeakEMA_Init
        AssistPeakEMA = x
        AssistPeakEMA_Init = true
    else
        AssistPeakEMA = AssistPeakEMA + alpha * (x - AssistPeakEMA)
    endif
    EnsureAssistPeakEMA()
    AssistPeakEMA_Samples = AssistPeakEMA_Samples + 1
    int avgNow = GetAssistPeakAverage_EMA()
    if bDBG_Conduit
        ROA_Log("ROA AssistPeak_EMA Record peak=" + peakStacks + " ema=" + AssistPeakEMA + " AvgNow=" + avgNow, ROA_DBG_Conduit, false)
    endif
    if bDBG_Conduit
        ROA_Log("RecordAssistPeak_EMA done | ema=" + AssistPeakEMA, ROA_DBG_Conduit, false)
    endif
EndFunction

int Function GetAssistPeakAverage_EMA()
    EnsureAssistPeakEMA()
    if !AssistPeakEMA_Init
        if bDBG_Conduit
            ROA_Log("GetAssistPeakAverage_EMA -> init=false, return 0", ROA_DBG_Conduit, false)
        endif
        return 0
    endif
    if AssistPeakEMA_Samples < 3
        if bDBG_Conduit
            ROA_Log("GetAssistPeakAverage_EMA -> samples=" + AssistPeakEMA_Samples + ", return baseline 2", ROA_DBG_Conduit, false)
        endif
        return 2
    endif
    float avg = AssistPeakEMA
    int out = (avg as int)
    if avg - out >= 0.5
        out = out + 1
    endif
    if out < 0
        out = 0
    elseif out > 15
        out = 15
    endif
    if bDBG_Conduit
        ROA_Log("GetAssistPeakAverage_EMA return=" + out + " | ema=" + AssistPeakEMA, ROA_DBG_Conduit, false)
    endif
    return out
EndFunction

float Function ComputePeakAssistRestorePerSecond()
    if bDBG_Conduit
        ROA_Log("ComputePeakAssistRestorePerSecond fired | AssistMagPerSec=" + Assist_MagRestorePerSecond, ROA_DBG_Conduit, false)
    endif
    int learnedPeak = GetAssistPeakAverage_EMA()
    if learnedPeak < 4
        learnedPeak = 4
    elseif learnedPeak > 20
        learnedPeak = 20
    endif
    int tierCap = 20
    if ROA_TierCached <= 1
        tierCap = 8
    elseif ROA_TierCached == 2
        tierCap = 10
    elseif ROA_TierCached == 3
        tierCap = 12
    elseif ROA_TierCached == 4
        tierCap = 14
    elseif ROA_TierCached == 5
        tierCap = 16
    else
        tierCap = 20
    endif
    if learnedPeak > tierCap
        learnedPeak = tierCap
    endif
    if bDBG_Conduit
        ROA_Log("ROA - [ComputePeakAssistRestorePerSecond] learnedPeak=" + learnedPeak + " AssistMagPerSec=" + Assist_MagRestorePerSecond, ROA_DBG_Conduit, false)
    endif
    if bDBG_Conduit
        ROA_Log("ComputePeakAssistRestorePerSecond return | learnedPeak=" + learnedPeak, ROA_DBG_Conduit, false)
    endif
    return Assist_MagRestorePerSecond * learnedPeak
EndFunction

float Function ComputeExpectedAssistMagTotal(float ritualTime)
    if bDBG_Conduit
        ROA_Log("ComputeExpectedAssistMagTotal fired | ritualTime=" + ritualTime, ROA_DBG_Conduit, false)
    endif
    float T = ritualTime
    if T < 0.0
        T = 0.0
    endif
    float assistWindow = T
    if AssistSpellDurationSec > 0.0 && AssistSpellDurationSec < assistWindow
        assistWindow = AssistSpellDurationSec
    endif
    if assistWindow <= 0.0
        return 0.0
    endif
    if Assist_MagRestorePerSecond <= 0.0
        return 0.0
    endif
    if Assist_HealthCostPerSecond <= 0.0
        return 0.0
    endif
    float reserveFrac = 0.2
    float healthBudget = MaxAVHealth * (1.0 - reserveFrac)
    if healthBudget < 0.0
        healthBudget = 0.0
    endif
    float maxStacksCap = 15.0
    float maxHealthSpend = maxStacksCap * Assist_HealthCostPerSecond * assistWindow
    if maxHealthSpend < 0.0
        maxHealthSpend = 0.0
    endif
    float healthSpend = healthBudget
    if maxHealthSpend < healthSpend
        healthSpend = maxHealthSpend
    endif
    float perfectTotal = 0.0
    if Assist_HealthCostPerSecond > 0.0
        perfectTotal = Assist_MagRestorePerSecond / Assist_HealthCostPerSecond * healthSpend
    endif
    if perfectTotal < 0.0
        perfectTotal = 0.0
    endif
    float capAvgStacks = 0.0
    if Assist_HealthCostPerSecond > 0.0 && assistWindow > 0.0
        capAvgStacks = healthSpend / (Assist_HealthCostPerSecond * assistWindow)
    endif
    if capAvgStacks < 0.0
        capAvgStacks = 0.0
    elseif capAvgStacks > maxStacksCap
        capAvgStacks = maxStacksCap
    endif
    int learnedPeak = GetAssistPeakAverage_EMA()
    if learnedPeak < 1
        learnedPeak = 1
    elseif learnedPeak > 15
        learnedPeak = 15
    endif
    float usageFactor = 1.0
    if capAvgStacks > 0.0
        usageFactor = learnedPeak / capAvgStacks
    endif
    if usageFactor > 1.0
        usageFactor = 1.0
    elseif usageFactor < 0.0
        usageFactor = 0.0
    endif
    float usageFloor = 0.35
    if usageFactor < usageFloor
        usageFactor = usageFloor
    endif
    float expectedTotal = perfectTotal * usageFactor
    if expectedTotal < 0.0
        expectedTotal = 0.0
    endif
    if bDBG_Conduit
        ROA_Log("ComputeExpectedAssistMagTotal HYBRID | window=" + assistWindow + " MaxAVHealth=" + MaxAVHealth + " budget=" + healthBudget + " spend=" + healthSpend + " capAvgStacks=" + capAvgStacks + " learnedPeak=" + learnedPeak + " usageFactor=" + usageFactor + " perfectTotal=" + perfectTotal + " expectedTotal=" + expectedTotal, ROA_DBG_Conduit, false)
    endif
    return expectedTotal
EndFunction

int Function ROA_RoundPositiveFloatToInt(float afValue)
    if afValue <= 0.0
        return 0
    endif
    int iValue = (afValue as int)
    if afValue - iValue >= 0.5
        iValue = iValue + 1
    endif
    return iValue
EndFunction

float Function ROA_GetPenaltyMercyScale(float afPct, float afMercyPct, float afFullPct)
    if afPct <= afMercyPct
        return 0.5
    endif
    if afPct >= afFullPct
        return 1.0
    endif
    float span = afFullPct - afMercyPct
    if span <= 0.0
        return 1.0
    endif
    float T = (afPct - afMercyPct) / span
    if T < 0.0
        T = 0.0
    elseif T > 1.0
        T = 1.0
    endif
    return 0.5 + T * 0.5
EndFunction

int Function ROA_GetPenaltySpellEffectIndex()
    if ROA_PenaltySpellEffectIndexCached >= 0
        return ROA_PenaltySpellEffectIndexCached
    endif
    int idx = 0
    int n = ROA_PenaltySpell.GetNumEffects()
    int i = 0
    while i < n
        if ROA_PenaltySpell.GetNthEffectMagicEffect(i) == ROA_PenaltySpell_MagickaRate
            idx = i
            i = n
        endif
        i = i + 1
    endwhile
    ROA_PenaltySpellEffectIndexCached = idx
    return idx
EndFunction

Function ROA_CachePenaltySpellMaximums()
    if ROA_PenaltySpellMaxMagnitudeCached >= 0.0 && ROA_PenaltySpellMaxDurationCached >= 0
        return
    endif
    int idx = ROA_GetPenaltySpellEffectIndex()
    ROA_PenaltySpellMaxMagnitudeCached = ROA_PenaltySpell.GetNthEffectMagnitude(idx)
    ROA_PenaltySpellMaxDurationCached = ROA_PenaltySpell.GetNthEffectDuration(idx)
    if ROA_PenaltySpellMaxMagnitudeCached < 0.0
        ROA_PenaltySpellMaxMagnitudeCached = 0.0
    endif
    if ROA_PenaltySpellMaxDurationCached < 0
        ROA_PenaltySpellMaxDurationCached = 0
    endif
EndFunction

Function ROA_ConfigurePenaltySpellForOutcome(int aiOutcome)
    ROA_CachePenaltySpellMaximums()
    int idx = ROA_GetPenaltySpellEffectIndex()
    float magScale = 1.0
    float durScale = 1.0
    if aiOutcome == 1
        magScale = ROA_GetPenaltyMercyScale(RitualEndMagickaPctPreOutcome, 0.1, 0.6)
        durScale = ROA_GetPenaltyMercyScale(RitualEndHealthPctPreOutcome, 0.2, 0.7)
    endif
    int appliedMagInt = ROA_RoundPositiveFloatToInt(ROA_PenaltySpellMaxMagnitudeCached * magScale)
    int appliedDur = ROA_RoundPositiveFloatToInt(ROA_PenaltySpellMaxDurationCached * durScale)
    if ROA_PenaltySpellMaxMagnitudeCached > 0.0 && appliedMagInt < 1
        appliedMagInt = 1
    endif
    if ROA_PenaltySpellMaxDurationCached > 0 && appliedDur < 1
        appliedDur = 1
    endif
    ROA_PenaltySpell.SetNthEffectMagnitude(idx, appliedMagInt)
    ROA_PenaltySpell.SetNthEffectDuration(idx, appliedDur)
    if bDBG_Tribunal
        ROA_Log("ROA_[tribunal] Penalty configured | Outcome=" + aiOutcome + " MagPct=" + RitualEndMagickaPctPreOutcome + " HealthPct=" + RitualEndHealthPctPreOutcome + " MagScale=" + magScale + " DurScale=" + durScale + " Mag=" + appliedMagInt + " Dur=" + appliedDur, ROA_DBG_Tribunal, false)
    endif
EndFunction

Function execute_ritual_outcome()
    if bDBG_Conduit
        if bDBG_Tribunal
            ROA_Log("execute_ritual_outcome ENTER | Pass=" + Final_Outcome_Pass + " Cancelled=" + bPlayerCancelledRitual + " school=" + StoredSpellSchool + " Spell=" + ROA_SpellToLearn, ROA_DBG_Tribunal, false)
        endif
    endif
    bool penaltiesEnabled = false
    if !(ROA_PenaltySpell_toggle == None) && ROA_PenaltySpell_toggle.GetValueInt() == 1
        penaltiesEnabled = true
    endif
    if bDBG_Conduit
        if bDBG_Tribunal
            ROA_Log("execute_ritual_outcome | penaltiesEnabled=" + penaltiesEnabled, ROA_DBG_Tribunal, false)
        endif
    endif
    if Final_Outcome_Pass
        if bDBG_Conduit
            if bDBG_Tribunal
                ROA_Log("execute_ritual_outcome PASS | granting spell + XP", ROA_DBG_Tribunal, false)
            endif
        endif
        if bDBG_Tribunal
            ROA_Log("ROA_[tribunal] execute_ritual_outcome: PASS", ROA_DBG_Tribunal, true)
        endif
        PlayerRef.AddSpell(ROA_SpellToLearn, true)
        ROA_success_spell.Cast(PlayerRef, PlayerRef)
        GrantSpellLearningXP(true)
        ROA_UpdateUnexplainedMagickaSurplusEMA()
        ShowTutorialOnce(Self.FLAG_TUT_RITUAL_OUTCOME_PASS, "You stand at the edge and do not fall.\n\nThe spell is learned, etched by strain and discipline.\n\nExperience is gained... not freely, but earned.")
        SpellRemove()
        if bDBG_Tribunal
            ROA_Log("execute_ritual_outcome PASS END | Cleanup done", ROA_DBG_Tribunal, false)
        endif
    else
        if bDBG_Tribunal
            ROA_Log("execute_ritual_outcome FAIL | penaltiesEnabled=" + penaltiesEnabled, ROA_DBG_Tribunal, false)
        endif
        int pen = 0
        if penaltiesEnabled
            pen = 1
        endif
        if bDBG_Tribunal
            ROA_Log("ROA_[tribunal] execute_ritual_outcome: FAIL Pen=" + pen, ROA_DBG_Tribunal, true)
        endif
        if penaltiesEnabled
            spell failureSpell = PickFailureSpell()
            if !(failureSpell == None)
                if bDBG_Tribunal
                    ROA_Log("execute_ritual_outcome FAIL | failureSpell=" + failureSpell + " name=" + failureSpell.GetName(), ROA_DBG_Tribunal, false)
                endif
                failureSpell.Cast(PlayerRef, PlayerRef)
            endif
            ROA_RepairPenaltyStackCounter()
            int penaltyOutcome = 0
            if !(ROA_RitualOutcome == None)
                penaltyOutcome = ROA_RitualOutcome.GetValueInt()
            endif
            ROA_ConfigurePenaltySpellForOutcome(penaltyOutcome)
            ROA_PenaltySpell.Cast(PlayerRef, PlayerRef)
            bool bRerollOnFail = true
            if bRerollOnFail
                if ROA_SpellToLearn == RollSpell1
                    RollSpell1 = None
                    RollTime1 = 0.0
                    RollMag1 = 0.0
                    RollFrac1 = 0.0
                    RollIntensity1 = -1.0
                    RollHint1 = 0
                elseif ROA_SpellToLearn == RollSpell2
                    RollSpell2 = None
                    RollTime2 = 0.0
                    RollMag2 = 0.0
                    RollFrac2 = 0.0
                    RollIntensity2 = -1.0
                    RollHint2 = 0
                elseif ROA_SpellToLearn == RollSpell3
                    RollSpell3 = None
                    RollTime3 = 0.0
                    RollMag3 = 0.0
                    RollFrac3 = 0.0
                    RollIntensity3 = -1.0
                    RollHint3 = 0
                endif
            endif
        endif
        GrantSpellLearningXP(false)
        ROA_DecayUnexplainedMagickaSurplusEMA_OnFailure()
        ShowTutorialOnce(Self.FLAG_TUT_RITUAL_OUTCOME_FAIL, "The strain overwhelms you.\n\nThe spell slips away as your control falters.\n\nYou gain some experience... but at a cost.")
        SpellRemove()
        if bDBG_Tribunal
            ROA_Log("execute_ritual_outcome FAIL END | Cleanup done", ROA_DBG_Tribunal, false)
        endif
    endif
EndFunction

Function ROA_DecayUnexplainedMagickaSurplusEMA_OnFailure()
    if !UnexplainedSurplusEMA_Init
        return
    endif
    float alphaDown = 0.5
    UnexplainedMagickaSurplusEMA = UnexplainedMagickaSurplusEMA + alphaDown * (0.0 - UnexplainedMagickaSurplusEMA)
    if UnexplainedMagickaSurplusEMA < 0.0
        UnexplainedMagickaSurplusEMA = 0.0
    endif
    if bDBG_Conduit
        if bDBG_Tribunal
            ROA_Log("ROA_DecayUnexplainedMagickaSurplusEMA_OnFailure | alpha=" + alphaDown + " ema=" + UnexplainedMagickaSurplusEMA, ROA_DBG_Tribunal, false)
        endif
    endif
EndFunction

Function ROA_UpdateUnexplainedMagickaSurplusEMA()
    float endMag = RitualEndMagickaPreOutcome
    if endMag < 0.0
        endMag = 0.0
    endif
    float totalDrain = LearnFinalMag * RitualRunTime
    if totalDrain < 0.0
        totalDrain = 0.0
    endif
    float assistCredit = ComputeAssistMagCreditFromCastCount()
    if assistCredit < 0.0
        assistCredit = 0.0
    endif
    float expectedEnd = RitualStartMagicka + assistCredit - totalDrain
    if expectedEnd < 0.0
        expectedEnd = 0.0
    endif
    float unexplained = endMag - expectedEnd
    if unexplained < 0.0
        unexplained = 0.0
    endif
    float alphaUp = 0.8
    float alphaDown = 0.5
    float alpha = alphaDown
    if unexplained > UnexplainedMagickaSurplusEMA
        alpha = alphaUp
    endif
    if !UnexplainedSurplusEMA_Init
        UnexplainedMagickaSurplusEMA = unexplained
        UnexplainedSurplusEMA_Init = true
    else
        UnexplainedMagickaSurplusEMA = UnexplainedMagickaSurplusEMA + alpha * (unexplained - UnexplainedMagickaSurplusEMA)
    endif
    if UnexplainedMagickaSurplusEMA < 0.0
        UnexplainedMagickaSurplusEMA = 0.0
    endif
    if bDBG_Conduit
        if bDBG_Tribunal
            ROA_Log("ROA_UpdateUnexplainedMagickaSurplusEMA | startMag=" + RitualStartMagicka + " endMag=" + endMag + " drain=" + totalDrain + " assistCredit=" + assistCredit + " expectedEnd=" + expectedEnd + " unexplained=" + unexplained + " alpha=" + alpha + " ema=" + UnexplainedMagickaSurplusEMA, ROA_DBG_Tribunal, false)
        endif
    endif
EndFunction

float Function ComputeAssistMagCreditFromCastCount()
    int casts = 0
    if ROA_AssistStacks_Current
        casts = ROA_AssistStacks_Current.GetValueInt()
    endif
    if casts < 0
        casts = 0
    elseif casts > 200
        casts = 200
    endif
    float magps = Assist_MagRestorePerSecond
    if magps < 0.0
        magps = 0.0
    endif
    float durF = AssistSpellDurationSec
    if durF <= 0.0
        durF = 0.0
    endif
    int durInt = (durF as int)
    if durF - durInt >= 0.5
        durInt = durInt + 1
    endif
    if durInt < 0
        durInt = 0
    elseif durInt > 30
        durInt = 30
    endif
    float totalPerCast = magps * durInt
    float credit = totalPerCast * casts
    if bDBG_Conduit
        if bDBG_Tribunal
            ROA_Log("ComputeAssistMagCreditFromCastCount | casts=" + casts + " MagPS=" + magps + " Dur=" + durInt + " totalPerCast=" + totalPerCast + " credit=" + credit, ROA_DBG_Tribunal, false)
        endif
    endif
    return credit
EndFunction

spell Function PickFailureSpell()
    if bDBG_Tribunal
        ROA_Log("PickFailureSpell ENTER | Spell=" + ROA_SpellToLearn + " school=" + StoredSpellSchool, ROA_DBG_Tribunal, false)
    endif
    if ROA_SpellToLearn == None
        if bDBG_Tribunal
            ROA_Log("PickFailureSpell -> ROA_SpellToLearn == None (return None)", ROA_DBG_Tribunal, false)
        endif
        return None
    endif
    int tier = ShowDifficultyHint(ROA_SpellToLearn, true)
    if tier < 1
        tier = 1
    elseif tier > 6
        tier = 6
    endif
    formlist L = GetFailureSpellList(StoredSpellSchool)
    if L == None
        if bDBG_Tribunal
            ROA_Log("PickFailureSpell -> List=None (return None) | school=" + StoredSpellSchool, ROA_DBG_Tribunal, false)
        endif
        return None
    endif
    int n = L.GetSize()
    if n <= 0
        if bDBG_Tribunal
            ROA_Log("PickFailureSpell -> List size <=0 (return None)", ROA_DBG_Tribunal, false)
        endif
        return None
    endif
    if n == 1
        Form fOnly = L.GetAt(0)
        spell sOnly = (fOnly as spell)
        if sOnly == None
            if bDBG_Tribunal
                ROA_Log("PickFailureSpell -> n==1 but entry not a Spell (return None) | form=" + fOnly, ROA_DBG_Tribunal, false)
            endif
            return None
        endif
        if bDBG_Tribunal
            ROA_Log("PickFailureSpell RETURN | n==1 spell=" + sOnly + " name=" + sOnly.GetName(), ROA_DBG_Tribunal, false)
        endif
        return sOnly
    endif
    ROA_RefreshPlayerStats(true, false, false, false, false)
    float healthPct = HealthPctAV
    if healthPct < 0.0
        healthPct = 0.0
    elseif healthPct > 1.0
        healthPct = 1.0
    endif
    float diffNorm = (tier - 1) / 5.0
    float hpPressure = 1.0 - healthPct
    float hpTerm = hpPressure * hpPressure * hpPressure
    float wHP = 0.9
    float wDiff = 0.1
    float score = hpTerm * wHP + diffNorm * wDiff
    if score < 0.0
        score = 0.0
    elseif score > 1.0
        score = 1.0
    endif
    float rawIdx = score * (n - 1)
    int idx = (rawIdx as int)
    if rawIdx - idx >= 0.5
        idx = idx + 1
    endif
    if idx < 0
        idx = 0
    elseif idx > n - 1
        idx = n - 1
    endif
    if bDBG_Tribunal
        ROA_Log("PickFailureSpell DET | healthPct=" + healthPct + " diffNorm=" + diffNorm + " score=" + score + " idx=" + idx + " n=" + n, ROA_DBG_Tribunal, false)
    endif
    Form f = L.GetAt(idx)
    spell S = (f as spell)
    if S == None
        if bDBG_Tribunal
            ROA_Log("PickFailureSpell DET -> chosen form not a Spell (return None) | idx=" + idx + " form=" + f, ROA_DBG_Tribunal, false)
        endif
        return None
    endif
    if bDBG_Tribunal
        ROA_Log("PickFailureSpell RETURN DET | spell=" + S + " name=" + S.GetName(), ROA_DBG_Tribunal, false)
    endif
    return S
EndFunction

formlist Function GetFailureSpellList(string school)
    if bDBG_Tribunal
        ROA_Log("GetFailureSpellList ENTER | school=" + school, ROA_DBG_Tribunal, false)
    endif
    if bDBG_Tribunal
        ROA_Log("GetFailureSpellList DEBUG FORK -> forcing ROA_FailureSpells_Generic_FLST", ROA_DBG_Tribunal, false)
    endif
    return ROA_FailureSpells_Generic_FLST
    formlist chosen = None
    if school == "Alteration"
        chosen = ROA_FailureSpells_Alteration_FLST
    elseif school == "Conjuration"
        chosen = ROA_FailureSpells_Conjuration_FLST
    elseif school == "Destruction"
        chosen = ROA_FailureSpells_Destruction_FLST
    elseif school == "Illusion"
        chosen = ROA_FailureSpells_Illusion_FLST
    elseif school == "Restoration"
        chosen = ROA_FailureSpells_Restoration_FLST
    endif
    if chosen == None
        chosen = ROA_FailureSpells_Generic_FLST
    endif
    if bDBG_Tribunal
        ROA_Log("GetFailureSpellList RETURN | chosen=" + chosen, ROA_DBG_Tribunal, false)
    endif
    return chosen
EndFunction

float Function ROA_Clamp01(float value)
    if value < 0.0
        return 0.0
    elseif value > 1.0
        return 1.0
    endif
    return value
EndFunction

bool Function ROA_IsValidLearningSchool(string school)
    return school == "Alteration" || school == "Conjuration" || school == "Destruction" || school == "Illusion" || school == "Restoration"
EndFunction

float Function ROA_GetStartMagickaPctForXP(float currentMagicka, float maxMagicka)
    if maxMagicka <= 0.0
        return 1.0
    endif
    return ROA_Clamp01(currentMagicka / maxMagicka)
EndFunction

float Function ROA_GetStartHealthPctForXP(float currentHealth, float maxHealth)
    if maxHealth <= 0.0
        return 1.0
    endif
    return ROA_Clamp01(currentHealth / maxHealth)
EndFunction

float Function ROA_GetMagickaReadinessXPMult(float startMagickaPct)
    float pct = ROA_Clamp01(startMagickaPct)
    if pct <= 0.5
        return pct * 0.1
    endif
    float highHalf = (pct - 0.5) / 0.5
    return 0.05 + highHalf * 0.95
EndFunction

float Function ROA_GetHealthReadinessXPMult(float startHealthPct)
    float pct = ROA_Clamp01(startHealthPct)
    if pct <= 0.5
        return pct * 0.1
    endif
    float highHalf = (pct - 0.5) / 0.5
    return 0.05 + highHalf * 0.95
EndFunction

float Function ROA_GetLearningSchoolLevel(string school)
    if !ROA_IsValidLearningSchool(school)
        return 0.0
    endif
    float skillLevel = PlayerRef.GetBaseActorValue(school)
    if skillLevel < 0.0
        return 0.0
    elseif skillLevel > 100.0
        return 100.0
    endif
    return skillLevel
EndFunction

float Function ROA_GetInternalOneLevelSkillXPFloor(float skillLevel)
    float level = skillLevel
    if level < 0.0
        level = 0.0
    elseif level > 100.0
        level = 100.0
    endif
    if level < 15.0
        return 260.0 + level * 4.0
    elseif level < 25.0
        return 320.0 + (level - 15.0) * 3.0
    elseif level < 50.0
        return 360.0 + (level - 25.0) * 5.0
    elseif level < 75.0
        return 500.0 + (level - 50.0) * 7.0
    elseif level < 90.0
        return 700.0 + (level - 75.0) * 11.0
    endif
    return 900.0 + (level - 90.0) * 16.0
EndFunction

float Function ROA_GetOneLevelSkillXP(string school, float skillLevel)
    if !ROA_IsValidLearningSchool(school)
        return 0.0
    endif
    int levelInt = (skillLevel as int)
    if levelInt < 0
        levelInt = 0
    elseif levelInt > 100
        levelInt = 100
    endif
    actorvalueinfo skillInfo = actorvalueinfo.GetActorValueInfoByName(school)
    float engineXP = 0.0
    if !(skillInfo == None)
        engineXP = skillInfo.GetExperienceForLevel(levelInt)
    endif
    float internalXP = ROA_GetInternalOneLevelSkillXPFloor(skillLevel)
    float chosenXP = engineXP
    if chosenXP < internalXP
        chosenXP = internalXP
    endif
    if chosenXP <= 0.0
        chosenXP = 260.0
    endif
    if bDBG_Tribunal
        ROA_Log("ROA_GetOneLevelSkillXP | school=" + school + " level=" + skillLevel + " engineXP=" + engineXP + " internalFloor=" + internalXP + " chosenXP=" + chosenXP, ROA_DBG_Tribunal, false)
    endif
    return chosenXP
EndFunction

float Function ROA_GetOutcomeXPFraction(bool success, float skillLevel)
    if success
        if skillLevel < 15.0
            return utility.RandomFloat(0.1, 0.16)
        elseif skillLevel < 25.0
            return utility.RandomFloat(0.07, 0.12)
        elseif skillLevel < 50.0
            return utility.RandomFloat(0.045, 0.085)
        elseif skillLevel < 75.0
            return utility.RandomFloat(0.03, 0.06)
        elseif skillLevel < 90.0
            return utility.RandomFloat(0.02, 0.04)
        endif
        return utility.RandomFloat(0.012, 0.028)
    endif
    if skillLevel < 5.0
        return utility.RandomFloat(0.42, 0.52)
    elseif skillLevel < 15.0
        return utility.RandomFloat(0.36, 0.46)
    elseif skillLevel < 25.0
        return utility.RandomFloat(0.26, 0.34)
    elseif skillLevel < 50.0
        return utility.RandomFloat(0.2, 0.28)
    elseif skillLevel < 75.0
        return utility.RandomFloat(0.14, 0.2)
    elseif skillLevel < 90.0
        return utility.RandomFloat(0.1, 0.16)
    endif
    return utility.RandomFloat(0.06, 0.12)
EndFunction

float Function ROA_GetMaxOutcomeXPFraction(bool success, float skillLevel)
    if success
        if skillLevel < 15.0
            return 0.18
        elseif skillLevel < 25.0
            return 0.14
        elseif skillLevel < 50.0
            return 0.1
        elseif skillLevel < 75.0
            return 0.075
        elseif skillLevel < 90.0
            return 0.055
        endif
        return 0.035
    endif
    if skillLevel < 5.0
        return 0.55
    elseif skillLevel < 15.0
        return 0.5
    elseif skillLevel < 25.0
        return 0.38
    elseif skillLevel < 50.0
        return 0.32
    elseif skillLevel < 75.0
        return 0.24
    elseif skillLevel < 90.0
        return 0.2
    endif
    return 0.16
EndFunction

float Function ROA_GetTierXPMult()
    if ROA_TierCached <= 1
        return 0.85
    elseif ROA_TierCached == 2
        return 0.95
    elseif ROA_TierCached == 3
        return 1.0
    elseif ROA_TierCached == 4
        return 1.1
    elseif ROA_TierCached == 5
        return 1.2
    endif
    return 1.3
EndFunction

float Function ROA_GetDangerXPMult(float startHealthPct, float endHealthPct)
    float startHP = ROA_Clamp01(startHealthPct)
    float endHP = ROA_Clamp01(endHealthPct)
    float lostHP = startHP - endHP
    if lostHP <= 0.0
        return 1.0
    endif
    return 1.0 + ROA_Clamp01(lostHP) * 0.25
EndFunction

float Function ROA_GetPenaltyStackXPMult(int penaltyStacks)
    if penaltyStacks < 0
        penaltyStacks = 0
    elseif penaltyStacks > 5
        penaltyStacks = 5
    endif
    return 1.0 + penaltyStacks * 0.05
EndFunction

float Function ROA_GetCostXPMult()
    float mult = CostMultCached
    if mult <= 0.0
        mult = 1.0
    endif
    if mult < 0.75
        return 0.75
    elseif mult > 1.25
        return 1.25
    endif
    return mult
EndFunction

Function GrantSpellLearningXP(bool success)
    if bDBG_Tribunal
        ROA_Log("GrantSpellLearningXP ENTER | success=" + success + " RawCost=" + LearntSpellRawCost + " EffCost=" + LearntSpellCostBASE + " FinalCost=" + LearntSpellCost + " school=" + StoredSpellSchool + " Cancelled=" + bPlayerCancelledRitual, ROA_DBG_Tribunal, false)
    endif
    float xp = 0.0
    if !ROA_IsValidLearningSchool(StoredSpellSchool)
        if bDBG_Tribunal
            ROA_Log("GrantSpellLearningXP | School invalid/empty -> no AdvanceSkill (School=" + StoredSpellSchool + ")", ROA_DBG_Tribunal, false)
        endif
        return
    endif
    ROA_RefreshPlayerStats(true, false, false, false, false)
    float schoolLevel = ROA_GetLearningSchoolLevel(StoredSpellSchool)
    float oneLevelXP = ROA_GetOneLevelSkillXP(StoredSpellSchool, schoolLevel)
    float baseFraction = ROA_GetOutcomeXPFraction(success, schoolLevel)
    float maxFraction = ROA_GetMaxOutcomeXPFraction(success, schoolLevel)
    float healthPct = HealthPctAV
    float tierMult = ROA_GetTierXPMult()
    float dangerMult = ROA_GetDangerXPMult(RitualStartHealthPctForXP, healthPct)
    int penaltyStacks = GetPenaltyStacks()
    float penaltyMult = ROA_GetPenaltyStackXPMult(penaltyStacks)
    float costMult = ROA_GetCostXPMult()
    float fractionBeforeCap = baseFraction * tierMult * dangerMult * penaltyMult * costMult
    float fractionAfterCap = fractionBeforeCap
    if fractionAfterCap > maxFraction
        fractionAfterCap = maxFraction
    endif
    if fractionAfterCap < 0.0
        fractionAfterCap = 0.0
    endif
    float magickaReadinessMult = ROA_GetMagickaReadinessXPMult(RitualStartMagickaPctForXP)
    float healthReadinessMult = ROA_GetHealthReadinessXPMult(RitualStartHealthPctForXP)
    float readinessMult = magickaReadinessMult
    if healthReadinessMult < readinessMult
        readinessMult = healthReadinessMult
    endif
    float xpGlobalMult = ROA_GrantedXP_Mult.GetValue()
    if xpGlobalMult < 0.0
        xpGlobalMult = 0.0
    endif
    xp = oneLevelXP * fractionAfterCap * readinessMult * xpGlobalMult
    if bPlayerCancelledRitual
        if bDBG_Tribunal
            ROA_Log("GrantSpellLearningXP | Cancelled => xp forced to 0 (was=" + xp + ")", ROA_DBG_Tribunal, false)
        endif
        xp = 0.0
    endif
    if bDBG_Tribunal
        ROA_Log("GrantSpellLearningXP | schoolLevel=" + schoolLevel + " oneLevelXP=" + oneLevelXP + " baseFrac=" + baseFraction + " tierMult=" + tierMult + " startHealthPct=" + RitualStartHealthPctForXP + " endHealthPct=" + healthPct + " dangerMult=" + dangerMult + " penaltyStacks=" + penaltyStacks + " penaltyMult=" + penaltyMult + " costMult=" + costMult + " fracBeforeCap=" + fractionBeforeCap + " fracAfterCap=" + fractionAfterCap + " startMagPct=" + RitualStartMagickaPctForXP + " magReadinessMult=" + magickaReadinessMult + " healthReadinessMult=" + healthReadinessMult + " readinessMult=" + readinessMult + " xpGlobalMult=" + xpGlobalMult + " xp=" + xp, ROA_DBG_Tribunal, false)
    endif
    if xp > 0.0
        if bDBG_Tribunal
            ROA_Log("GrantSpellLearningXP | Advancing skill " + StoredSpellSchool + " by xp=" + xp, ROA_DBG_Tribunal, false)
        endif
        game.AdvanceSkill(StoredSpellSchool, xp)
    elseif bDBG_Tribunal
        ROA_Log("GrantSpellLearningXP | xp <= 0 -> no AdvanceSkill", ROA_DBG_Tribunal, false)
    endif
EndFunction

bool Function ROA_CanPlayFailureAnimation()
    if PlayerRef == None
        return false
    endif
    if PlayerRef.IsDead() || PlayerRef.IsBleedingOut()
        if bDBG_Tribunal
            ROA_Log("ROA_CanPlayFailureAnimation: FALSE dead/bleedout", ROA_DBG_Tribunal, false)
        endif
        return false
    endif
    if PlayerRef.IsOnMount()
        if bDBG_Tribunal
            ROA_Log("ROA_CanPlayFailureAnimation: FALSE mounted", ROA_DBG_Tribunal, false)
        endif
        return false
    endif
    int sitState = PlayerRef.GetSitState()
    if !(sitState == 0)
        if bDBG_Tribunal
            ROA_Log("ROA_CanPlayFailureAnimation: FALSE sitting/furniture | sitState=" + sitState, ROA_DBG_Tribunal, false)
        endif
        return false
    endif
    if PlayerRef.IsSwimming()
        if bDBG_Tribunal
            ROA_Log("ROA_CanPlayFailureAnimation: FALSE swimming", ROA_DBG_Tribunal, false)
        endif
        return false
    endif
    if PlayerRef.IsInKillMove()
        if bDBG_Tribunal
            ROA_Log("ROA_CanPlayFailureAnimation: FALSE killmove", ROA_DBG_Tribunal, false)
        endif
        return false
    endif
    return true
EndFunction

Function play_failure_animation()
    if bDBG_Tribunal
        ROA_Log("play_failure_animation ENTER", ROA_DBG_Tribunal, false)
    endif
    if !ROA_CanPlayFailureAnimation()
        if bDBG_Tribunal
            ROA_Log("play_failure_animation ABORT: unsafe player animation state", ROA_DBG_Tribunal, false)
        endif
        return
    endif
    game.DisablePlayerControls(true, true, false, false, false, true, true, false, 0)
    int anim = 0
    if bDBG_Warden
        if bDBG_Tribunal
            ROA_Log("play_failure_animation | anim=" + anim, ROA_DBG_Tribunal, false)
        endif
    endif
    utility.Wait(0.5)
    if !ROA_CanPlayFailureAnimation()
        if bDBG_Tribunal
            ROA_Log("play_failure_animation ABORT after wait: unsafe player animation state", ROA_DBG_Tribunal, false)
        endif
        game.EnablePlayerControls(true, true, true, true, true, true, true, true, 0)
        return
    endif
    if anim == 0
        debug.SendAnimationEvent(PlayerRef, "IdleInjured")
    elseif anim == 1
        debug.SendAnimationEvent(PlayerRef, "IdleCowering")
    else
        debug.SendAnimationEvent(PlayerRef, "BleedOutStart")
    endif
    utility.Wait(5.0)
    if anim == 2
        debug.SendAnimationEvent(PlayerRef, "BleedOutStop")
    else
        debug.SendAnimationEvent(PlayerRef, "IdleStop")
    endif
    game.EnablePlayerControls(true, true, true, true, true, true, true, true, 0)
    utility.Wait(3.0)
    if bDBG_Warden
        if bDBG_Tribunal
            ROA_Log("play_failure_animation END", ROA_DBG_Tribunal, false)
        endif
    endif
EndFunction

Function ConfigureRitualCarryWeightPenalty(int ritualDurInt)
    if bDBG_Warden
        if bDBG_Reliquary
            ROA_Log("ConfigureRitualCarryWeightPenalty fired | ritualDurInt=" + ritualDurInt, ROA_DBG_Reliquary, false)
        endif
    endif
    if ROA_learning_spell == None
        return
    endif
    if PlayerRef == None
        return
    endif
    ROA_RefreshPlayerStats(false, false, false, false, true)
    float carryMax = CurrentAVCarryWeight
    if carryMax <= 0.0
        carryMax = 1.0
    endif
    float carryPlus10 = carryMax * 1.1
    if carryPlus10 < 1.0
        carryPlus10 = 1.0
    elseif carryPlus10 > 1000.0
        carryPlus10 = 1000.0
    endif
    if ritualDurInt < 1
        ritualDurInt = 1
    endif
    ROA_learning_spell.SetNthEffectMagnitude(2, carryPlus10)
    ROA_learning_spell.SetNthEffectDuration(2, ritualDurInt)
    if !(ROA_learning_spell_Duplicate == None)
        ROA_learning_spell_Duplicate.SetNthEffectMagnitude(1, carryPlus10)
        ROA_learning_spell_Duplicate.SetNthEffectDuration(1, ritualDurInt)
    endif
EndFunction

magiceffect Function GetPrimaryMagicEffectSafe(spell akSpell)
    int bestReq
    magiceffect eff
    bool dbg = !(ROA_DBG_Sigil == None) && ROA_DBG_Sigil.GetValueInt() == 1
    if dbg
        if bDBG_Sigil
            if bDBG_Reliquary
                ROA_Log("GetPrimaryMagicEffectSafe ENTER | akSpell=" + akSpell, ROA_DBG_Reliquary, false)
            endif
            if akSpell == ROA_CachedPrimarySpell && !(ROA_CachedPrimaryEffect == None)
                if bDBG_Sigil || bDBG_Warden || bDBG_Conduit
                    if bDBG_Reliquary
                        ROA_Log("GetPrimaryMagicEffectSafe CACHED | eff=" + ROA_CachedPrimaryEffect + " bestReq=" + ROA_CachedPrimaryBestReq, ROA_DBG_Reliquary, false)
                    endif
                endif
                return ROA_CachedPrimaryEffect
            endif
        endif
    endif
    if akSpell == None
        if dbg
            if bDBG_Sigil
                if bDBG_Reliquary
                    ROA_Log("GetPrimaryMagicEffectSafe -> akSpell None (return None)", ROA_DBG_Reliquary, false)
                endif
            endif
        endif
        return None
    endif
    int n = akSpell.GetNumEffects()
    if n <= 0
        if dbg
            if bDBG_Sigil
                if bDBG_Reliquary
                    ROA_Log("GetPrimaryMagicEffectSafe -> numEffects <= 0 (return None)", ROA_DBG_Reliquary, false)
                endif
            endif
        endif
        return None
    endif
    int limit = 3
    if n < limit
        limit = n
    endif
    magiceffect best = None
    bestReq = -1
    int i = 0
    while i < limit
        eff = akSpell.GetNthEffectMagicEffect(i)
        if !(eff == None)
            int req = eff.GetSkillLevel()
            string sk = eff.GetAssociatedSkill()
            bool isSchool = sk == "Alteration" || sk == "Conjuration" || sk == "Destruction" || sk == "Illusion" || sk == "Restoration"
            if isSchool && req >= 0
                if req > bestReq
                    bestReq = req
                    best = eff
                    if bestReq >= 100
                        i = limit
                    endif
                endif
            endif
        endif
        i = i + 1
    endwhile
    if best == None
        best = akSpell.GetNthEffectMagicEffect(0)
    endif
    if dbg
        if bDBG_Sigil
            if bDBG_Reliquary
                ROA_Log("GetPrimaryMagicEffectSafe RETURN | eff=" + best + " bestReq=" + bestReq, ROA_DBG_Reliquary, false)
            endif
        endif
    endif
    return best
EndFunction

float Function GetPlayerSchoolSkillBonus(spell akSpell)
    bool dbg = !(ROA_DBG_Sigil == None) && ROA_DBG_Sigil.GetValueInt() == 1
    if dbg
        if bDBG_Sigil
            if bDBG_Reliquary
                ROA_Log("GetPlayerSchoolSkillBonus ENTER | akSpell=" + akSpell, ROA_DBG_Reliquary, false)
            endif
        endif
    endif
    magiceffect eff = GetPrimaryMagicEffectSafe(akSpell)
    if eff == None
        StoredSpellSchool = ""
        if dbg
            if bDBG_Sigil
                if bDBG_Reliquary
                    ROA_Log("GetPlayerSchoolSkillBonus | eff None -> StoredSpellSchool='' and fallback avg calc", ROA_DBG_Reliquary, false)
                endif
            endif
        endif
        if !bSkillCacheValid
            ROA_RefreshPlayerStats(false, false, false, true, false)
        endif
        float avgSkill = (AlterationSkillLevel + ConjurationSkillLevel + DestructionSkillLevel + IllusionSkillLevel + RestorationSkillLevel) / 5.0
        float mangled_fraction_1 = avgSkill / 100.0
        float mangled_clamped_2 = mangled_fraction_1
        if mangled_clamped_2 < 0.0
            mangled_clamped_2 = 0.0
        elseif mangled_clamped_2 > 1.0
            mangled_clamped_2 = 1.0
        endif
        if dbg
            if bDBG_Sigil
                if bDBG_Reliquary
                    ROA_Log("GetPlayerSchoolSkillBonus RETURN | school='' avgSkill=" + avgSkill + " frac=" + mangled_clamped_2, ROA_DBG_Reliquary, false)
                endif
            endif
        endif
        return mangled_clamped_2
    endif
    StoredSpellSchool = eff.GetAssociatedSkill()
    if dbg
        if bDBG_Sigil
            if bDBG_Reliquary
                ROA_Log("GetPlayerSchoolSkillBonus | StoredSpellSchool=" + StoredSpellSchool, ROA_DBG_Reliquary, false)
            endif
        endif
    endif
    float skill = 0.0
    if !(StoredSpellSchool == "")
        skill = PlayerRef.GetAV(StoredSpellSchool)
    endif
    if skill <= 0.0
        if dbg
            if bDBG_Sigil
                if bDBG_Reliquary
                    ROA_Log("GetPlayerSchoolSkillBonus | school skill <=0, fallback avg calc", ROA_DBG_Reliquary, false)
                endif
            endif
        endif
        if !bSkillCacheValid
            ROA_RefreshPlayerStats(false, false, false, true, false)
        endif
        float mangled_avgskill_3 = (AlterationSkillLevel + ConjurationSkillLevel + DestructionSkillLevel + IllusionSkillLevel + RestorationSkillLevel) / 5.0
        skill = mangled_avgskill_3
    endif
    float fraction = skill / 100.0
    float clamped = fraction
    if clamped < 0.0
        clamped = 0.0
    elseif clamped > 1.0
        clamped = 1.0
    endif
    if dbg
        if bDBG_Sigil
            if bDBG_Reliquary
                ROA_Log("GetPlayerSchoolSkillBonus RETURN | school=" + StoredSpellSchool + " skill=" + skill + " frac=" + clamped, ROA_DBG_Reliquary, false)
            endif
        endif
    endif
    return clamped
EndFunction

Function PlayerSkillCheck()
    bool dbg = !(ROA_DBG_Sigil == None) && ROA_DBG_Sigil.GetValueInt() == 1
    if dbg
        if bDBG_Sigil
            if bDBG_Reliquary
                ROA_Log("PlayerSkillCheck ENTER | PlayerRef=" + PlayerRef, ROA_DBG_Reliquary, false)
            endif
        endif
    endif
    if PlayerRef == None
        TotalMagicSkillSumINT = 0
        if dbg
            if bDBG_Sigil
                if bDBG_Reliquary
                    ROA_Log("PlayerSkillCheck -> PlayerRef None, TotalMagicSkillSumINT=0", ROA_DBG_Reliquary, false)
                endif
            endif
        endif
        return
    endif
    AlterationSkillLevel = PlayerRef.GetAV("Alteration")
    ConjurationSkillLevel = PlayerRef.GetAV("Conjuration")
    DestructionSkillLevel = PlayerRef.GetAV("Destruction")
    EnchantingSkillLevel = PlayerRef.GetAV("Enchanting")
    IllusionSkillLevel = PlayerRef.GetAV("Illusion")
    RestorationSkillLevel = PlayerRef.GetAV("Restoration")
    float total = AlterationSkillLevel + ConjurationSkillLevel + DestructionSkillLevel + EnchantingSkillLevel + IllusionSkillLevel + RestorationSkillLevel
    TotalMagicSkillSumINT = (total as int)
    bSkillCacheValid = true
    if TotalMagicSkillSumINT < 0
        TotalMagicSkillSumINT = 0
    endif
    if dbg
        if bDBG_Sigil
            if bDBG_Reliquary
                ROA_Log("PlayerSkillCheck END | Alt=" + AlterationSkillLevel + " Conj=" + ConjurationSkillLevel + " Dest=" + DestructionSkillLevel + " Ench=" + EnchantingSkillLevel + " Ill=" + IllusionSkillLevel + " Rest=" + RestorationSkillLevel + " TotalINT=" + TotalMagicSkillSumINT, ROA_DBG_Reliquary, false)
            endif
        endif
    endif
EndFunction

Function ROA_RepairPenaltyStackCounter()
    int c = ROA_PenaltySpell_Count.GetValueInt()
    bool hasPenaltyEffect = PlayerRef.HasMagicEffect(ROA_PenaltySpell_MagickaRate)
    if !hasPenaltyEffect
        if !(c == 0)
            ROA_PenaltySpell_Count.SetValueInt(0)
        endif
        return
    endif
    if c < 1
        ROA_PenaltySpell_Count.SetValueInt(1)
    elseif c > 10
        ROA_PenaltySpell_Count.SetValueInt(10)
    endif
EndFunction

int Function GetPenaltyStacks()
    bool dbg = !(ROA_DBG_Warden == None) && ROA_DBG_Warden.GetValueInt() == 1
    if dbg
        if bDBG_Warden
            if bDBG_Reliquary
                ROA_Log("GetPenaltyStacks ENTER", ROA_DBG_Reliquary, false)
            endif
        endif
    endif
    ROA_RepairPenaltyStackCounter()
    int c = ROA_PenaltySpell_Count.GetValueInt()
    if c < 0
        c = 0
    elseif c > 10
        c = 10
    endif
    if dbg
        if bDBG_Warden
            if bDBG_Reliquary
                ROA_Log("GetPenaltyStacks RETURN | c=" + c, ROA_DBG_Reliquary, false)
            endif
        endif
    endif
    return c
EndFunction

Function ROA_SetLearningFlag(bool abLearning)
    if ROA_IsLearning == None
        return
    endif
    if abLearning
        ROA_IsLearning.SetValueInt(1)
    else
        ROA_IsLearning.SetValueInt(0)
    endif
EndFunction

Function ROA_SetCurrentDifficultyTier()
    if ROA_CurrentDifficultyTier_GV == None
        return
    endif
    int tier = ShowDifficultyHint(ROA_SpellToLearn, true)
    if tier < 1
        tier = 1
    elseif tier > 6
        tier = 6
    endif
    ROA_CurrentDifficultyTier_GV.SetValue(tier)
    if bDBG_Tribunal
        ROA_Log("ROA_[tribunal] ROA_SetCurrentDifficultyTier: Tier=" + tier, ROA_DBG_Tribunal, true)
    endif
EndFunction

Function ROA_ClearCurrentDifficultyTier()
    if !(ROA_CurrentDifficultyTier_GV == None)
        ROA_CurrentDifficultyTier_GV.SetValue(0.0)
    endif
EndFunction

bool Function IsFlagSet_IntArithmetic(int value, int flag)
    if flag <= 0
        return false
    endif
    if value < 0
        value = 0
    endif
    int div = value / flag
    int bit = div % 2
    return bit == 1
EndFunction

Function SetFlag_IntArithmetic(int flag)
    if ROA_TutorialFlags == None
        return
    endif
    if flag <= 0
        return
    endif
    int v = ROA_TutorialFlags.GetValueInt()
    if v < 0
        v = 0
    endif
    if IsFlagSet_IntArithmetic(v, flag)
        return
    endif
    v = v + flag
    ROA_TutorialFlags.SetValueInt(v)
EndFunction

bool Function ShowTutorialOnce(int flag, string msg)
    if ROA_TutorialFlags == None
        return false
    endif
    int v = ROA_TutorialFlags.GetValueInt()
    if v < 0
        v = 0
    endif
    if IsFlagSet_IntArithmetic(v, flag)
        return false
    endif
    debug.Messagebox(msg)
    SetFlag_IntArithmetic(flag)
    return true
EndFunction

Function SpellRemove()
    if bDBG_Tribunal
        if bDBG_Reliquary
            ROA_Log("SpellRemove ENTER | bIsRitualRunning=" + bIsRitualRunning + " Pass=" + Final_Outcome_Pass + " Cancelled=" + bPlayerCancelledRitual + " Spell=" + ROA_SpellToLearn, ROA_DBG_Reliquary, false)
        endif
    endif
    ROA_SetAliasMagicEffectWatcher(false)
    ResetAssistStackCounter()
    ROA_ClearCurrentDifficultyTier()
    if bDBG_Tribunal
        if bDBG_Reliquary
            ROA_Log("ROA - [SpellRemove] Cleanup", ROA_DBG_Reliquary, false)
        endif
    endif
    LearntSpellCost = 0.0
    LearntSpellCostBASE = 0.0
    LearntSpellRawCost = 0.0
    StoredCostRatio = 0.0
    StoredSchoolSkillFrac = 0.0
    EffectiveMagCached = 0.0
    PreviewMagnitude = 0.0
    LearnFinalMag = 0.0
    Magnitude = 0.0
    RitualRunTime = 0.0
    RitualEndMagickaPreOutcome = 0.0
    RitualEndMagickaPctPreOutcome = 0.0
    RitualEndHealthPctPreOutcome = 0.0
    RitualStartMagicka = 0.0
    RitualStartMagickaPctForXP = 1.0
    RitualStartHealthPctForXP = 1.0
    ROA_ClearRitualCadenceCache()
    Assist_MagRestorePerSecond = 0.0
    Assist_HealthCostPerSecond = 0.0
    AssistSpellDurationSec = 0.0
    AssistDurMinCached = 0.0
    AssistDurMaxCached = 0.0
    StoredSpellSchool = ""
    spell leftSpell = PlayerRef.GetEquippedSpell(0)
    spell rightSpell = PlayerRef.GetEquippedSpell(1)
    if leftSpell == ROA_LearningEquipSpell
        PlayerRef.UnequipSpell(ROA_LearningEquipSpell, 0)
    endif
    if rightSpell == ROA_LearningEquipSpell
        PlayerRef.UnequipSpell(ROA_LearningEquipSpell, 1)
    endif
    if PlayerRef.HasSpell(ROA_LearningEquipSpell)
        PlayerRef.RemoveSpell(ROA_LearningEquipSpell)
    endif
    PlayerRef.DispelSpell(ROA_learning_spell)
    PlayerRef.RemoveSpell(ROA_learning_spell)
    PlayerRef.DispelSpell(ROA_learning_spell_Duplicate)
    PlayerRef.RemoveSpell(ROA_learning_spell_Duplicate)
    PlayerRef.DispelSpell(ROA_LearningPersistentVFXSpell)
    PlayerRef.RemoveSpell(ROA_LearningPersistentVFXSpell)
    PlayerRef.DispelSpell(ROA_PotionHealthDamage)
    PlayerRef.RemoveSpell(ROA_PotionHealthDamage)
    ImpossibleSpell = false
    bPlayerCancelledRitual = false
    bRearmCheckInProgress = false
    bIsRitualRunning = false
    ROA_SetLearningFlag(false)
    ROA_SetRitualMenuWatcher(false)
    ROA_ResetPotionEscalationState()
    if bDBG_Tribunal
        if bDBG_Reliquary
            ROA_Log("SpellRemove END | flags reset + spells removed", ROA_DBG_Reliquary, false)
        endif
    endif
    return
EndFunction

Function ROA_InternalHardReset()
    if bDBG_Tribunal
        if bDBG_Reliquary
            ROA_Log("ROA_InternalHardReset ENTER", ROA_DBG_Reliquary, false)
        endif
    endif
    ROA_SetAliasMagicEffectWatcher(false)
    ResetAssistStackCounter()
    ROA_ClearCurrentDifficultyTier()
    AssistPeakEMA = 0.0
    AssistPeakEMA_Init = false
    if bDBG_Reliquary
        ROA_Log("ROA_[reliquary] ROA_InternalHardReset: Reset", ROA_DBG_Reliquary, true)
    endif
    UnregisterForAllKeys()
    UnregisterForAllControls()
    UnregisterForUpdate()
    UnregisterForSleep()
    if !(ReturnAnchorRef == None) && !(ReturnAnchorHome == None)
        ReturnAnchorRef.MoveTo(ReturnAnchorHome, 0.0, 0.0, 0.0, true)
    endif
    PlayerRef.RemoveSpell(ROA_LearningEquipSpell)
    PlayerRef.DispelSpell(ROA_LearningEquipSpell)
    PlayerRef.RemoveSpell(ROA_learning_spell)
    PlayerRef.DispelSpell(ROA_learning_spell)
    PlayerRef.RemoveSpell(ROA_PenaltySpell)
    PlayerRef.DispelSpell(ROA_PenaltySpell)
    PlayerRef.RemoveSpell(ROA_success_spell)
    PlayerRef.DispelSpell(ROA_success_spell)
    PlayerRef.RemoveSpell(ROA_PotionHealthDamage)
    PlayerRef.DispelSpell(ROA_PotionHealthDamage)
    PlayerRef.RemoveSpell(ROA_LearningPersistentVFXSpell)
    PlayerRef.DispelSpell(ROA_LearningPersistentVFXSpell)
    spell leftSpell = PlayerRef.GetEquippedSpell(0)
    spell rightSpell = PlayerRef.GetEquippedSpell(1)
    RollSpell1 = None
    RollSpell2 = None
    RollSpell3 = None
    RollMag1 = 0.0
    RollMag2 = 0.0
    RollMag3 = 0.0
    RollFrac1 = 0.0
    RollFrac2 = 0.0
    RollFrac3 = 0.0
    RollIntensity1 = -1.0
    RollIntensity2 = -1.0
    RollIntensity3 = -1.0
    RollTime1 = 0.0
    RollTime2 = 0.0
    RollTime3 = 0.0
    RollAssistDur1 = 0.0
    RollAssistDur2 = 0.0
    RollAssistDur3 = 0.0
    RollTimestamp = 0.0
    RollHint1 = 0
    RollHint2 = 0
    RollHint3 = 0
    LearntSpellCost = 0.0
    LearntSpellCostBASE = 0.0
    LearntSpellRawCost = 0.0
    StoredCostRatio = 0.0
    StoredSchoolSkillFrac = 0.0
    EffectiveMagCached = 0.0
    PreviewMagnitude = 0.0
    LearnFinalMag = 0.0
    Magnitude = 0.0
    RitualRunTime = 0.0
    RitualStartMagicka = 0.0
    RitualStartMagickaPctForXP = 1.0
    RitualStartHealthPctForXP = 1.0
    ROA_ClearRitualCadenceCache()
    Assist_MagRestorePerSecond = 0.0
    Assist_HealthCostPerSecond = 0.0
    AssistSpellDurationSec = 0.0
    AssistDurMinCached = 0.0
    AssistDurMaxCached = 0.0
    StoredSpellSchool = ""
    bPlayerCancelledRitual = false
    DisableFailTutorial = false
    ImpossibleSpell = false
    Final_Outcome_Pass = false
    bIsRitualRunning = false
    ROA_SetLearningFlag(false)
    ROA_SetRitualMenuWatcher(false)
    ROA_ResetPotionEscalationState()
    debug.Messagebox("Rites of Arcana has been removed. Please now SAVE and QUIT the game and completely uninstall the mod from your load order. \n\n With the mod uninstalled, reload that same save, then save and quit again to now have a completely ROA Clean save.")
    if bDBG_Tribunal
        if bDBG_Reliquary
            ROA_Log("ROA_InternalHardReset END", ROA_DBG_Reliquary, false)
        endif
    endif
    return
EndFunction

