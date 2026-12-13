ScriptName NSR_PlayerAliasScript extends ReferenceAlias
{On the PlayerAlias of NSR_MasterQuest. Runs every player-centred reaction:
  - polls world state on three clocks (fast = MCM poll interval, medium = 2s, slow = 5s) and keeps the
    NSR_Global_* state flags the dialogue conditions read up to date
  - handles the DLL's mod events (flashy casts, lockpicking, follower deaths, stray hits, traps,
    dialogue/barter open/close)
  - hands bystanders reaction packages through NSR_ReactQuest slots (flee, back away, keep an eye on,
    hold, take shelter, force-greet)
 No script properties (rule 21): forms are looked up once in Init() and cached.
 Requires SKSE, PapyrusUtil (MiscUtil/StorageUtil) and NSR.dll.}

float _horseZ = 0.0
Idle _idleNervous
Topic _tpDiary
Quest _qRoad
Keyword _kwBanditCamp
Actor[] _pendActor
float _undeadRoseAt = -100.0
Topic _tpTorch
int[] _dreamKindOf
Faction _facWLID
Actor _grabOwner
float _sneakReadyAt = 0.0
Location _dogInn
bool _coinGiven = false
bool _p3Slept = false
Keyword _kwCity
bool _wasInCombat = false
float _lwAnyNext = 0.0
ObjectReference _sweepSpot
Topic _tpSleepWake
FormList _flFires
float _maskUntil = 0.0
bool _reunionMet = false
float _critterTalkAt = 0.0
GlobalVariable _gGameDay
Topic _tpLWFight
Form[] _critterBases
float[] _pendAt
float _bonesAt = 0.0
bool _horseSeen = false
Topic _tpTrap
Topic _tpMaskCaught
Keyword _kwFood
Topic _tpStare
float _horseX = 0.0
float _legendTellAt = 0.0
float _hatCheckAt = 0.0
Topic _tpHaggle
float _grabFromX = 0.0
float _argueEndAt = 0.0
int _followTicks = 0
Keyword _kwSiteHagraven
Faction _facWLMourner
ActorBase _baseFrost
Faction _facMerchant
Form _gold
Actor _legendKid
Keyword _kwFire
float _statueNextAt = 0.0
float _lwNext5 = 0.0
Topic _tpUndeadRise
float _lwWalked = 0.0
Actor _parleyLead
float[] _beatUntil
Actor[] _recentActor
Keyword _kwSiteGiants
Topic _tpFollowerHurt
Actor _driller1
Location _locHjaalmarch
Idle _idleFlinch
float _passReadyAt
float _lwNext1 = 0.0
Topic _tpPickpocket
float _lwX = 0.0
bool _wasOnFire = false
int _statueStep = 0
Faction _facJarl
int _runTicks
bool _tickTown = false
int _lwNightDone = -1
float _livestockAt = 0.0
Topic _tpMagicLight
float _mismatchReadyAt = 0.0
Keyword _kwTemple
float _fallHP = -1.0
float _drillNextAt = 0.0
float _nextLightning = 0.0
Topic _tpClosing
bool _lwFight = false
Topic _tpSleepTalk
Faction[] _facTrades
Faction _facBard
float _lastX = 0.0
Actor _mark
float _gossipHearAt = 0.0
float _ownerReadyAt = 0.0
Faction _facVendor
int _skyWatchNight = -1000
Actor _thief
Topic _tpBloody
float _lastPX = 0.0
Keyword _kwFoodRaw
Topic _tpDrill
float _snowOutdoorAt = -100.0
Faction _facWizard
float _lastSleep = -1.0
float _myHatUntil = -1.0
float _thiefFlagUntil = 0.0
int _fightQuiet = 0
Topic _tpGossipTell
Topic _tpEavesdrop
ObjectReference _bucketHeld
Topic _tpGossipHear
bool _witnessLinked = false
Actor _amPostedGuard
int _animCount = 0
bool _dragonOn = false
Topic _tpBodyFound
float _dragonGuardAt = 0.0
FormList _flJunkClutter
float _lwY = 0.0
Topic _tpMindMagic
float _lwNext2 = 0.0
Actor[] _beatActor
Actor _bucketVictim
Topic _tpWaitAllNight
float _closingReplyAt = 0.0
Actor _bonesDragon
Faction _facWLWantedOutfit
Faction _facMyHat
int _moonKidsNight = -1000
bool _lwViewSet = false
float _nextSlow = 0.0
float _fallReadyAt
Topic _tpCamp
int _eatCount = 0
FormList _flJunkFood
Topic _tpMarket
float _harvestReadyAt = 0.0
Actor _ritesPriest
float _yawnCheckAt = 0.0
Actor _followTarget
Actor _reunionB
Faction _facAnim
float _underReadyAt
float _bucketStoleAt = 0.0
Topic _tpDrawnIndoors
Topic _tpKidDragon
Keyword _kwPlayerHouse
float[] _gazeEnd
float _hoardCheckAt = 0.0
float[] _recentAt
bool[] _raceIsDragon
float _parleyResolveAt = 0.0
Idle _idleCower
Topic _tpParleyOffer
Idle _idleLaugh
bool _showStop = false
float _skyWatchUntil = 0.0
Keyword _kwSiteBarrow
float _frenzyReadyAt = 0.0
FormList _flLivestock
float _shoutReadyAt = 0.0
Actor _showActor
Topic _tpCrop
FormList _flPrey
Faction _facInnkeeper
int _climbTicks = 0
float _amFightEnd = 0.0
float _legendReactAt = 0.0
Idle _idleSweep
float _swimReadyAt = 0.0
Topic _tpSeat
float _inTownReadyAt = 0.0
Keyword _kwVampire
float _coinUntil = 0.0
Faction _facThief
Actor[] _skyWatchers
Topic _tpLockpick
Topic _tpLWWeather
Actor[] _gazers
bool _curfewOn = false
float _seatReadyAt
FormList _flFog
Faction _facWLTrait
Race _raceWerewolf
Idle _idleLookFar
float[] _songFirst
Topic _tpLWJourney
int _maskLines = 0
bool _wasStormy = false
FormList _flPrivateBooks
bool _tickLive = false
float _lwNext4 = 0.0
float _crowdInterval = 10.0
bool _disabledReset = false
Topic _tpLWSightings
Cell _p3Cell
float _bunnyReadyAt = 0.0
Topic _tpFall
Location _undeadRoseLoc
bool _showRunning = false
Actor _haggleVendor
Keyword _kwClearable
int _stareStep = 0
int[] _songCount
Topic _tpKidBlurt
float[] _jumps
Topic _tpPutDown
float _crowdNextAt = 0.0
Topic _tpSneak
Idle _idleSearchBody
Actor _stareTarget
float _marketHaggleAt = 0.0
Keyword _kwHouse
int[] _animKind
int _lastLevel = 0
float _eatWindowStart = 0.0
Idle _idleApplaud
Faction _facVisit
Race[] _raceSeen
Topic _tpRummage
Idle _crowdIdle
Idle _idleSurrender
Topic _tpLWPlaces
float _reunionTalkAt = 0.0
Topic _tpLegendReact
Topic _crowdTopic
int _dreamDay = -1
Keyword _kwDungeon
FormList _flGraves
Keyword[] _kwDreams
Faction[] _facMerchants
Faction _facPlanted
int _closingStep = 0
float _lwFightEnd = 0.0
Actor _reunionA
Idle _idleBedExit
float _crowdUntil = 0.0
int _recentNext = 0
FormList _flHeadBuckets
Faction[] _facMages
Faction _facImperial
bool _lwWaitDone = false
float _shakenUntil = -1.0
bool _sweeping = false
Topic _tpHealed
float _lwViewX = 0.0
float _bloodyReadyAt
Faction _facSteward
bool _undeadOn = false
bool _wasInterior = false
int[] _recentKind
int _songNow = -1
bool _lwWasFog = false
Topic _tpLWViews
float _lwNext3 = 0.0
int _sunsetDay = -1
float[] _beatAt
FormList _flMaterials
int _amWatchedId = 0
Topic _tpMyHat
int _stareTicks = 0
float _bucketOnSince = 0.0
Actor[] _animActors
FormList _flAurora
Actor[] _cowering
Topic _tpLitter
Location _tickLoc
float _bloodAt = -100.0
Faction _facPriestP4
float _critterUntil = 0.0
Actor _eavesA
float _askedTick = 0.0
float _followFromX = 0.0
float _dropWindowStart = 0.0
float _glowReadyAt = 0.0
float _levelHeardAt = -100.0
float _bucketCheckUntil = 0.0
Faction _facWLHeroOutfit
Idle _idlePoint
float _lwStillSince = 0.0
float _lwHomeNext = 0.0
Topic _tpShout
FormList _flSmoke
Keyword _kwSiteWarlock
Keyword _kwArguing
NSR_ReactQuestScript _react
int _closingNight = -1000
Faction _facTalkSpam
Topic _tpWildlife
Idle _idlePointClose
float _spotReadyAt = 0.0
float _lastHealth = 1.0
Topic _tpSwim
Keyword _kwSiteDwemer
Idle _idleBowHead
Topic _tpStray
int _jumpNext = 0
float _p3Y = 0.0
ObjectReference[] _gazeMarks
ObjectReference _bucketRef
Topic _tpBucket
Keyword _kwDwelling
ObjectReference _grabRef
int _parleyOutcome = 2
Topic _tpUnderdressed
float _drawnReadyAt
Faction _facPriestV2
float _eatReadyAt = 0.0
float _kidGameAt = 0.0
Actor _player
int[] _tickBits
float _repCheckAt = 0.0
int _followStep = 0
float _marketCallAt = 0.0
Idle _idleKneelIn
float _nextMedium = 0.0
Topic _tpThrone
int _dropCount = 0
Idle _idlePray
FormList _flDummies
bool _wasCarryingCorpse = false
float _haggleUntil = 0.0
ActorBase _baseShadowmere
Actor _driller2
Topic _tpDragonGuard
float _lwNightWalked = 0.0
float _wetUntil = 0.0
float _amKidNext = 0.0
float _plantCheckAt = 0.0
Topic _tpAimed
Topic _tpFollow
float _sweepAt = 0.0
int _amStolen = -1
float _horseY = 0.0
int _amPostedId = 0
Faction _facShaken
Faction _facWLHeardCrime
Faction _facDream
bool _amFightOn = false
float _lwSiteAt = 0.0
int _lwLastClass = -1
Actor _lastThief
int _lwSiteKind = 0
float _lwMinFollower = 1.0
float _horseParkedSince = 0.0
Faction _facWLRenown
float _lookClearAt = 0.0
float _torchReadyAt
Topic _tpBlood
float _dreamCheckAt = 0.0
Idle _idleCheer
bool _ready = false
Faction _facMindGossip
float _fallAt
float _drillAt = 0.0
Idle _idleSaluteV2
float _lwMinPlayer = 1.0
Message _msgParley
Idle _idleWipeBrow
Faction _facLevelUp
Topic _tpBump
Faction _facWLCrime
Keyword _kwNPC
FormList _flAlcohol
Quest _dialogueQuest
float _followFromY = 0.0
float _campCheckAt = 0.0
float _aimReadyAt = 0.0
Location _locEastmarch
float _fogNextAt = 0.0
Faction _facSleepWatch
bool _fightDragon = false
float _curfewNextAt = 0.0
Faction _facHousecarl
Keyword _kwDragon
int _sundasDay = -1000
Topic _tpLegendTell
Topic _tpSongAgain
float _followerDeathAt = -100.0
float _litterUntil = 0.0
Actor _litterBeggar
Topic _tpRival
Idle _idleWarmArms
Location _locWinterhold
ObjectReference _litterRef
ObjectReference _showMarkB
Topic _tpHunterSpotted
Quest _qBrawl
Actor _ritesBody
Actor _coinBeggar
int _crowdCount = 0
Idle _idleWave
int _eavesTicks = 0
float _legendReadyAt = 0.0
float _throneNextAt = 0.0
float _horseShooAt = 0.0
float _drillUntil = 0.0
Topic _tpRites
Keyword _kwTown
int _amUnlockedId = 0
Topic _tpHarvest
float _sleepWatchUntil = -1.0
int[] _pendKind
Topic _tpFrenzy
float _skyIdleAt = 0.0
float _lwSwimNext = 0.0
Keyword _kwStore
Topic _tpInTown
float _sleptRoughUntil = -1.0
float _innCheerAt = 0.0
Topic _tpBones
Keyword _kwSiteFalmer
float _trapReadyAt = 0.0
float _lastY = 0.0
float _cowerUntil = 0.0
Actor _haggler
float _statueAngle = 0.0
Topic _tpKidGames
Actor _drillWatcher
Faction _facFarmer
Topic _tpBunny
int _beatCount = 0
int _throneStep = -1
bool _wasRaining = true
int _auroraNight = -1000
float _seatSince
float _reunionUntil = 0.0
float _scentAt = -100.0
float _grabFromY = 0.0
Form _xMarker
Idle _idleCough
bool _fightOn = false
float _thiefUntil = 0.0
float _parleyAskAt = 0.0
FormList _flDogs
ObjectReference _showMarkA
bool _bartering = false
float _sweepUntil = 0.0
float _p3X = 0.0
Idle _idleStopLoose
ObjectReference _crowdCenter
Actor _carried
float _mindGossipUntil = -1.0
float _statueX = 0.0
Faction _facRansacked
float _statueY = 0.0
Topic _tpToast
FormList _flSongScenes
Actor _talkingTo
float _dragonShelterAt = 0.0
Topic _tpNoDogs
FormList _flBodyRaces
int _grabStep = 0
Actor[] _tickNear
float _lwNext0 = 0.0
Actor _sweeper
Topic _tpDovahkiin
bool _critterShooed = false
int[] _beatKind
int _drillBeat = 0
Actor _legendElder
float[] _pendUntil
int _pendCount = 0
Quest _qName
Topic _tpParalysis
Faction _facWLState
bool _tickTownLive = false
bool _tickInside = false
Faction _facDrunk
ObjectReference _amFightMarker
float _tickDays = 0.0
GlobalVariable _gGameMonth
Actor _throneSpeaker
int _raceSeenNext = 0
Topic _tpFastTravel
Topic _tpMaskAlone
Topic _tpReunion
Location _locPale
Faction _facBucket
Idle _idleGive
Actor _gossipListener
Actor _maskActor
Idle _idleDogBark
FormList _flThrones
int _fightPeak = 0
bool _lwWasAurora = false
float _p3Days = -1.0
float _coldNextAt = 0.0
float _p3TalkedAt = -100.0
float _maskTalkAt = 0.0
float _lastPY = 0.0
Faction _facBeggar
float _wildNextAt = 0.0
Actor _coinGiver
Topic _tpPassing
float _pickpocketAt = 0.0
float _coinCheckAt = 0.0
FormList _flCrops
int _amLockedId = 0
float _sweepTalkAt = 0.0
Quest _qMarriage
float _bodyCheckAt = 0.0
Keyword _kwInn
Topic _tpParleyReply
Topic _tpStatue
Faction _facSons
Topic _tpSnow
float _gossipReadyAt = 0.0
Keyword _kwSettlement
float _litterReadyAt = 0.0
float _lwViewY = 0.0
float _lastSouls = 0.0
bool _pickpocketing = false
float _cropReadyAt = 0.0
int _sleeperTicks = 0
float[] _animUntil
Sound _sndDogBark
float _ritesUntil = 0.0
bool _scentOn = false
Topic _tpClosingReply
int _drawnTicks
int _showMode = 0
Topic _tpRunIndoors
Spell _spArguing
Actor _sleeper
int _critterLines = 0
float _statueSince = 0.0
ObjectReference _seatFurn
Idle _idleRecoil
Actor _critter
float _smellAt = -100.0
float _runReadyAt
Topic _tpCleanup
Topic _tpEat
Actor[] _crowd
Actor _barterSpeaker
Idle _idleKneelOut
NSR_NIEAliasScript _nie

int Property ANIM_HEADTILT = 62 AutoReadOnly

int Property ANIM_SHADEEYES = 6 AutoReadOnly

int Property ANIM_SHIVER = 4 AutoReadOnly

int Property ANIM_FACETOUCH = 42 AutoReadOnly

int Property LW_DWEMER = 11 AutoReadOnly

int Property ANIM_SHOO = 26 AutoReadOnly

int Property ANIM_FOREARMACROSS = 59 AutoReadOnly

int Property ANIM_NECKTOUCH_L = 47 AutoReadOnly

int Property ANIM_WAVE = 35 AutoReadOnly

int Property ANIM_NOD = 2 AutoReadOnly

int Property FACE_SURPRISE = 5 AutoReadOnly

int Property ANIM_WEIGHTSHIFT = 33 AutoReadOnly

int Property ANIM_CHIN = 25 AutoReadOnly

int Property FACE_HAPPY = 1 AutoReadOnly

int Property AM_DEATH = 3 AutoReadOnly

int Property ANIM_SHRUG = 5 AutoReadOnly

int Property ANIM_LEANIN = 63 AutoReadOnly

int Property ANIM_HEART = 19 AutoReadOnly

int Property LW_AURORA = 4 AutoReadOnly

int Property FACE_FEAR = 4 AutoReadOnly

int Property ANIM_GLANCE = 16 AutoReadOnly

int Property ANIM_COINS = 67 AutoReadOnly

int Property ANIM_LIPTOUCH = 50 AutoReadOnly

int Property LW_BARROW = 12 AutoReadOnly

int Property ANIM_BACKHEAD = 54 AutoReadOnly

int Property ANIM_ARMSCROSSED = 10 AutoReadOnly

int Property ANIM_POINTLAUGH = 9 AutoReadOnly

int Property AM_ROUND = 8 AutoReadOnly

int Property CROWD_CURIOUS = 9 AutoReadOnly

int Property ANIM_ARMRUB = 41 AutoReadOnly

int Property LW_RAIN = 1 AutoReadOnly

int Property FACE_PUZZLED = 8 AutoReadOnly

int Property ANIM_SHAKESLIP = 46 AutoReadOnly

int Property ANIM_HANDSUP = 12 AutoReadOnly

int Property AM_BLOODY = 5 AutoReadOnly

int Property CROWD_SCANDAL = 1 AutoReadOnly

int Property ANIM_FOREHEADRUB = 51 AutoReadOnly

int Property CROWD_ARGUMENT = 11 AutoReadOnly

int Property ANIM_COUNT = 31 AutoReadOnly

int Property CROWD_NUISANCE = 5 AutoReadOnly

int Property ANIM_GOAWAY = 65 AutoReadOnly

int Property FACE_SHAME = 10 AutoReadOnly

int Property AM_FIGHT = 1 AutoReadOnly

int Property ANIM_STEEPLE = 55 AutoReadOnly

int Property ANIM_BOW = 29 AutoReadOnly

int Property LW_FIGHTYOU = 41 AutoReadOnly

int Property CROWD_CHEER = 10 AutoReadOnly

int Property ANIM_RUBHANDS = 34 AutoReadOnly

int Property ANIM_COLLARTUG = 52 AutoReadOnly

int Property ANIM_TURNAWAY = 60 AutoReadOnly

int Property ANIM_YAWN = 1 AutoReadOnly

int Property LW_FIGHTME = 42 AutoReadOnly

int Property ANIM_CHOP = 32 AutoReadOnly

int Property ANIM_DISMISS = 13 AutoReadOnly

int Property ANIM_SHRUGSLIP = 45 AutoReadOnly

int Property LW_NIGHT = 32 AutoReadOnly

int Property LW_LONG = 31 AutoReadOnly

int Property FACE_SADNESS = 2 AutoReadOnly

int Property ANIM_SKY = 23 AutoReadOnly

int Property ANIM_LISTENNOD = 61 AutoReadOnly

int Property LW_GIANTS = 14 AutoReadOnly

int Property ANIM_WRINGHANDS = 53 AutoReadOnly

int Property ANIM_FIDGET = 44 AutoReadOnly

int Property LW_FOG = 3 AutoReadOnly

int Property FACE_ANGER = 3 AutoReadOnly

int Property LW_SNOW = 2 AutoReadOnly

int Property AM_UNDERDRESSED = 6 AutoReadOnly

int Property CROWD_SOMBER = 8 AutoReadOnly

int Property ANIM_STRETCH = 18 AutoReadOnly

int Property CROWD_MARVEL = 7 AutoReadOnly

int Property CROWD_SUSPECT = 6 AutoReadOnly

int Property CROWD_MISHAP = 4 AutoReadOnly

int Property CROWD_GRISLY = 3 AutoReadOnly

int Property CROWD_ALARM = 2 AutoReadOnly

int Property FACE_PAIN = 9 AutoReadOnly

int Property ANIM_FINGERWAG = 11 AutoReadOnly

int Property ANIM_GASP = 21 AutoReadOnly

int Property FACE_INTEREST = 11 AutoReadOnly

int Property ANIM_SIGH = 24 AutoReadOnly

int Property ANIM_WHISPER = 15 AutoReadOnly

int Property ANIM_HILT = 20 AutoReadOnly

int Property AM_ROBBERY = 2 AutoReadOnly

int Property FACE_CONTEMPT = 7 AutoReadOnly

int Property ANIM_WIPE = 37 AutoReadOnly

int Property ANIM_MONEY = 68 AutoReadOnly

int Property FACE_DISGUST = 6 AutoReadOnly

int Property ANIM_COMEHERE = 64 AutoReadOnly

int Property ANIM_FIST = 27 AutoReadOnly

int Property LW_FALMER = 13 AutoReadOnly

int Property ANIM_SCRATCH = 17 AutoReadOnly

int Property ANIM_OPENPALMS = 30 AutoReadOnly

int Property ANIM_HIPS = 14 AutoReadOnly

int Property ANIM_THUMBSBELT = 56 AutoReadOnly

int Property ANIM_FACETOUCH_L = 49 AutoReadOnly

int Property ANIM_SOSO = 66 AutoReadOnly

int Property ANIM_STARTLE = 7 AutoReadOnly

int Property LW_WITCH = 15 AutoReadOnly

int Property ANIM_POINT = 28 AutoReadOnly

int Property ANIM_PRAY = 39 AutoReadOnly

int Property ANIM_LOOKPOINT = 36 AutoReadOnly

int Property AM_DRAGON = 7 AutoReadOnly

int Property LW_SWIM = 33 AutoReadOnly

int Property ANIM_SMOOTH = 43 AutoReadOnly

int Property ANIM_ARMRUB_L = 48 AutoReadOnly

int Property ANIM_BECKON = 22 AutoReadOnly

int Property ANIM_HEADSHAKE = 3 AutoReadOnly

int Property ANIM_NECKTOUCH = 40 AutoReadOnly

int Property ANIM_PALMSOUT = 58 AutoReadOnly

int Property ANIM_CHINUP = 57 AutoReadOnly

int Property ANIM_FACEPALM = 8 AutoReadOnly

Event OnInit()
    _ready = false
    RegisterForSingleUpdate(2.0)
EndEvent

Event OnPlayerLoadGame()
    Init()
EndEvent

Function Init()
    _ready = false
    TickDone()
    _player = game.GetPlayer()
    _react = nsr_util.React()
    if !_player || !_react
        RegisterForSingleUpdate(2.0)
        return
    endif
    _react.Setup()
    _react.SyncSlots()
    _dialogueQuest = (nsr_util.F(nsr_ids.DialogueQuest()) as Quest)
    _kwNPC = (nsr_util.V(nsr_ids.V_ActorTypeNPC()) as Keyword)
    _kwFire = (nsr_util.V(nsr_ids.V_MagicDamageFire()) as Keyword)
    _kwVampire = (nsr_util.V(nsr_ids.V_Vampire()) as Keyword)
    _kwDragon = (nsr_util.V(nsr_ids.V_ActorTypeDragon()) as Keyword)
    _kwFood = (nsr_util.V(nsr_ids.V_VendorItemFood()) as Keyword)
    _kwInn = (nsr_util.V(nsr_ids.V_LocTypeInn()) as Keyword)
    _kwBanditCamp = (nsr_util.V(nsr_ids.V_LocTypeBanditCamp()) as Keyword)
    _kwCity = (nsr_util.V(nsr_ids.V_LocTypeCity()) as Keyword)
    _kwTown = (nsr_util.V(nsr_ids.V_LocTypeTown()) as Keyword)
    _kwSettlement = (nsr_util.V(nsr_ids.V_LocTypeSettlement()) as Keyword)
    _kwArguing = (nsr_util.F(nsr_ids.KW_Arguing()) as Keyword)
    _facVisit = (nsr_util.F(nsr_ids.VisitFaction()) as Faction)
    _facLevelUp = (nsr_util.F(nsr_ids.HeardLevelUpFaction()) as Faction)
    _facRansacked = (nsr_util.F(nsr_ids.RansackedFaction()) as Faction)
    _facInnkeeper = (nsr_util.V(nsr_ids.V_JobInnkeeperFaction()) as Faction)
    _facFarmer = (nsr_util.V(nsr_ids.V_JobFarmerFaction()) as Faction)
    _facSons = (nsr_util.V(nsr_ids.V_CWSonsFaction()) as Faction)
    _facImperial = (nsr_util.V(nsr_ids.V_CWImperialFaction()) as Faction)
    _flAlcohol = (nsr_util.F(nsr_ids.FL_Alcohol()) as FormList)
    _flCrops = (nsr_util.F(nsr_ids.FL_Crops()) as FormList)
    _flSmoke = (nsr_util.F(nsr_ids.FL_SmokeSources()) as FormList)
    _flGraves = (nsr_util.F(nsr_ids.FL_GraveMarkers()) as FormList)
    _flPrey = (nsr_util.F(nsr_ids.FL_PreyRaces()) as FormList)
    _flLivestock = (nsr_util.F(nsr_ids.FL_LivestockRaces()) as FormList)
    _flDogs = (nsr_util.F(nsr_ids.FL_DogRaces()) as FormList)
    _tpFollowerHurt = (nsr_util.F(nsr_ids.FollowerHurtTopic()) as Topic)
    _tpCamp = (nsr_util.F(nsr_ids.CampBodiesTopic()) as Topic)
    _tpTrap = (nsr_util.F(nsr_ids.TrapTopic()) as Topic)
    _tpFrenzy = (nsr_util.F(nsr_ids.FrenzyAlarmTopic()) as Topic)
    _tpSnow = (nsr_util.F(nsr_ids.SnowStareTopic()) as Topic)
    _tpCrop = (nsr_util.F(nsr_ids.CropAngryTopic()) as Topic)
    _tpLockpick = (nsr_util.F(nsr_ids.LockpickNervousTopic()) as Topic)
    _tpStray = (nsr_util.F(nsr_ids.StrayHitTopic()) as Topic)
    _idleRecoil = (nsr_util.V(nsr_ids.V_Recoil()) as Idle)
    _idleFlinch = (nsr_util.V(nsr_ids.V_Flinch()) as Idle)
    _idleCough = (nsr_util.V(nsr_ids.V_IdleUncontrollableCough()) as Idle)
    _idleNervous = (nsr_util.V(nsr_ids.V_IdleNervous()) as Idle)
    _idleDogBark = (nsr_util.V(nsr_ids.V_DogBarkStanding()) as Idle)
    _sndDogBark = (nsr_util.V(nsr_ids.V_NPCDogBarkSD()) as Sound)
    _spArguing = (nsr_util.F(nsr_ids.ArguingAbility()) as Spell)
    _raceWerewolf = (nsr_util.V(nsr_ids.V_WerewolfBeastRace()) as Race)
    _locHjaalmarch = (nsr_util.V(nsr_ids.V_HjaalmarchHoldLocation()) as Location)
    _baseShadowmere = (nsr_util.V(nsr_ids.V_Shadowmere()) as ActorBase)
    _baseFrost = (nsr_util.V(nsr_ids.V_MS03Horse()) as ActorBase)
    _qMarriage = (nsr_util.V(nsr_ids.V_RelationshipMarriageFIN()) as Quest)
    _qBrawl = (nsr_util.V(nsr_ids.V_DGIntimidateQuest()) as Quest)
    RegisterForModEvent("NSR_FlashyCast", "OnFlashyCast")
    RegisterForModEvent("NSR_LockpickStart", "OnLockpickStart")
    RegisterForModEvent("NSR_LockpickStop", "OnLockpickStop")
    RegisterForModEvent("NSR_FollowerDied", "OnFollowerDied")
    RegisterForModEvent("NSR_StrayHit", "OnStrayHit")
    RegisterForModEvent("NSR_PlayerTrapHit", "OnPlayerTrapHit")
    RegisterForModEvent("NSR_DialogueOpen", "OnDialogueOpen")
    RegisterForModEvent("NSR_DialogueClose", "OnDialogueClose")
    RegisterForModEvent("NSR_BarterOpen", "OnBarterOpen")
    RegisterForModEvent("NSR_BarterClose", "OnBarterClose")
    RegisterForModEvent("NSR_PlayerKilled", "OnPlayerKilled")
    RegisterForModEvent("Witness_PackParley", "OnPackParley")
    RegisterForModEvent("Witness_ParleyEnded", "OnParleyEnded")
    RegisterForModEvent("Witness_UndeadRise", "OnUndeadRise")
    RegisterForModEvent("Witness_TriggerPanic", "OnWitnessTakesActor")
    RegisterForModEvent("Witness_TriggerConfront", "OnWitnessTakesActor")
    RegisterForModEvent("Witness_TriggerBlackmail", "OnWitnessTakesActor")
    _witnessLinked = nsr_native.NSR_IsWitnessLinked()
    _facWLCrime = (nsr_util.F(nsr_ids.WL_CrimeFaction()) as Faction)
    _facWLState = (nsr_util.F(nsr_ids.WL_CrimeStateFaction()) as Faction)
    _facWLID = (nsr_util.F(nsr_ids.WL_IDFaction()) as Faction)
    _facWLTrait = (nsr_util.F(nsr_ids.WL_TraitFaction()) as Faction)
    _facWLHeardCrime = (nsr_util.F(nsr_ids.WL_HeardCrimeFaction()) as Faction)
    _tpHunterSpotted = (nsr_util.F(nsr_ids.WL_HunterSpottedTopic()) as Topic)
    _tpBlood = (nsr_util.F(nsr_ids.WL_BloodSuspicionTopic()) as Topic)
    _tpKidBlurt = (nsr_util.F(nsr_ids.WL_KidBlurtTopic()) as Topic)
    _tpInTown = (nsr_util.F(nsr_ids.WL_HuntersInTownTopic()) as Topic)
    _facMerchants = NewArr_Faction8()
    _facMerchants[0] = (nsr_util.V(nsr_ids.V_JobMerchantFaction()) as Faction)
    _facMerchants[1] = (nsr_util.V(nsr_ids.V_JobInnkeeperFaction()) as Faction)
    _facMerchants[2] = (nsr_util.V(nsr_ids.V_JobBlacksmithFaction()) as Faction)
    _facMerchants[3] = (nsr_util.V(nsr_ids.V_JobApothecaryFaction()) as Faction)
    _facMerchants[4] = (nsr_util.V(nsr_ids.V_JobSpellFaction()) as Faction)
    _facMerchants[5] = (nsr_util.V(nsr_ids.V_JobTailorFaction()) as Faction)
    _facMerchants[6] = (nsr_util.V(nsr_ids.V_JobJewelerFaction()) as Faction)
    _facMerchants[7] = (nsr_util.V(nsr_ids.V_JobStreetVendorFaction()) as Faction)
    _inTownReadyAt = 0.0
    _tpBodyFound = (nsr_util.F(nsr_ids.WL_BodyFoundTopic()) as Topic)
    _tpGossipTell = (nsr_util.F(nsr_ids.WL_GossipTellTopic()) as Topic)
    _tpGossipHear = (nsr_util.F(nsr_ids.WL_GossipHearTopic()) as Topic)
    _facWLRenown = (nsr_util.F(nsr_ids.WL_RenownFaction()) as Faction)
    _facWLWantedOutfit = (nsr_util.F(nsr_ids.WL_WantedOutfitFaction()) as Faction)
    _facWLHeroOutfit = (nsr_util.F(nsr_ids.WL_HeroOutfitFaction()) as Faction)
    _facWLMourner = (nsr_util.F(nsr_ids.WL_MournerFaction()) as Faction)
    _tpLegendTell = (nsr_util.F(nsr_ids.WL_LegendTellTopic()) as Topic)
    _tpLegendReact = (nsr_util.F(nsr_ids.WL_LegendReactTopic()) as Topic)
    _tpParleyOffer = (nsr_util.F(nsr_ids.WL_ParleyOfferTopic()) as Topic)
    _tpParleyReply = (nsr_util.F(nsr_ids.WL_ParleyReplyTopic()) as Topic)
    _tpUndeadRise = (nsr_util.F(nsr_ids.WL_UndeadRiseTopic()) as Topic)
    _tpDragonGuard = (nsr_util.F(nsr_ids.WL_DragonGuardTopic()) as Topic)
    _msgParley = (nsr_util.F(nsr_ids.WL_ParleyMessage()) as Message)
    _gold = nsr_util.V(nsr_ids.V_Gold001())
    _nie = (GetOwningQuest().GetAlias(0) as NSR_NIEAliasScript)
    Round2Setup()
    _gossipListener = None
    _gossipHearAt = 0.0
    _gossipReadyAt = 0.0
    _curfewOn = false
    _curfewNextAt = 0.0
    _spotReadyAt = 0.0
    RegisterForSleep()
    if _lastSleep < 0.0
        _lastSleep = utility.GetCurrentGameTime()
    endif
    if _lastLevel == 0
        _lastLevel = _player.GetLevel()
    endif
    _bartering = false
    _nextMedium = 0.0
    _nextSlow = 0.0
    _nextLightning = 0.0
    _snowOutdoorAt = -100.0
    _cropReadyAt = 0.0
    _trapReadyAt = 0.0
    _frenzyReadyAt = 0.0
    _lookClearAt = 0.0
    _argueEndAt = 0.0
    _ready = true
    RegisterForSingleUpdate(1.0)
EndFunction

float Function Tick()
    float t = nsr_native.NSR_GlobalValue(nsr_ids.G_CorpseCarryPollInterval())
    if t < 0.25
        t = 0.25
    endif
    return t
EndFunction

float Function Now()
    return utility.GetCurrentRealTime()
EndFunction

float Function Days()
    if _tickTownLive
        return _tickDays
    endif
    return utility.GetCurrentGameTime()
EndFunction

bool Function PlayerInside()
    if _tickTownLive
        return _tickInside
    endif
    return _player.IsInInterior()
EndFunction

Location Function PlayerLoc()
    if _tickTownLive
        return _tickLoc
    endif
    return _player.GetCurrentLocation()
EndFunction

bool Function QF()
    return nsr_util.Enabled(nsr_ids.G_QuickFixesEnabled())
EndFunction

bool Function MED()
    return nsr_util.Enabled(nsr_ids.G_MediumEnabled())
EndFunction

bool Function AMB()
    return nsr_util.Enabled(nsr_ids.G_AmbientEnabled())
EndFunction

Actor[] Function Scan(ObjectReference akCenter, float afRadius)
    if nsr_native.NSR_ScanReady()
        return nsr_native.NSR_NearbyActors(akCenter, afRadius, true)
    endif
    return miscutil.ScanCellNPCs(akCenter, afRadius, None, true)
EndFunction

Actor[] Function ScanAll(ObjectReference akCenter, float afRadius)
    if nsr_native.NSR_ScanReady()
        return nsr_native.NSR_NearbyActors(akCenter, afRadius, false)
    endif
    return miscutil.ScanCellNPCs(akCenter, afRadius, None, false)
EndFunction

Function ScheduleTick()
    _askedTick = Tick()
    RegisterForSingleUpdate(_askedTick)
EndFunction

Event OnUpdate()
    float Now
    if !_ready
        Init()
        return
    endif
    if _askedTick > 0.0
        nsr_native.NSR_DirectorHeartbeat(_askedTick)
    endif
    if !nsr_util.IsOn(nsr_ids.G_MasterEnabled())
        if !_disabledReset
            ResetAll()
            _disabledReset = true
        endif
        ScheduleTick()
        return
    endif
    _disabledReset = false
    if MED()
        CheckCorpseCarry()
        CheckOnFire()
    elseif _wasCarryingCorpse || _wasOnFire
        StopCorpseCarry()
        StopOnFire()
    endif
    if AMB()
        ObjectReference blast = nsr_native.NSR_FindNewExplosion(_player, nsr_native.NSR_GlobalValue(nsr_ids.G_ExplosionScanRadius()))
        if blast
            nsr_util.StartleCritters(blast, 1500.0)
            nsr_native.NSR_DirectorNoise(blast, 2500.0)
            nsr_native.NSR_FaceNear(blast, 2500.0, Self.FACE_FEAR, Self.FACE_SURPRISE, 0.8)
        endif
    endif
    Now = Now()
    if _gossipListener && Now >= _gossipHearAt
        GossipReply()
    endif
    if _legendElder || _legendKid
        LegendLines(Now)
    endif
    if _parleyLead
        ParleyTick(Now)
    endif
    if Now >= _nextMedium
        _nextMedium = Now + 2.0
        MediumTick(Now)
    endif
    if Now >= _nextSlow
        _nextSlow = Now + 5.0
        SlowTick(Now)
    endif
    if Now >= _nextLightning
        _nextLightning = Now + utility.RandomFloat(5.0, 15.0)
        if QF()
            LightningTick()
        endif
    endif
    if _pendCount > 0
        PendTick(Now)
    endif
    if _animCount > 0
        AnimTick(Now)
    endif
    if _beatCount > 0
        BeatTick(Now)
    endif
    ScheduleTick()
EndEvent

Function ResetAll()
    _react.ReleaseAll()
    StopCorpseCarry()
    StopOnFire()
    nsr_util.SetFlag(nsr_ids.G_LockpickActive(), false)
    nsr_util.SetFlag(nsr_ids.G_StormActive(), false)
    _wasStormy = false
    if nsr_native.NSR_Debug()
        nsr_util.Log("Master toggle off - all reactions released")
    endif
EndFunction

Function CheckCorpseCarry()
    bool carrying = nsr_native.NSR_IsPlayerGrabbingCorpse()
    if carrying == _wasCarryingCorpse
        return
    endif
    _wasCarryingCorpse = carrying
    nsr_util.SetFlag(nsr_ids.G_CorpseCarryActive(), carrying)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Corpse-carry state changed: " + carrying)
    endif
    if carrying
        RequestAround(_player, 1500.0, _react.MODE_FLEE, 0.0, _react.TAG_CORPSE, false)
        _carried = nsr_native.NSR_GetGrabbedCorpse()
        if _nie && _nie.IsLinked()
            _nie.OnCarryStart(_carried)
        endif
    else
        _react.ReleaseTag(_react.TAG_CORPSE)
        if _witnessLinked
            _scentAt = Days()
            if _carried
                int warned = nsr_native.NSR_LeaveWarning(_carried)
                if warned >= 0
                    if nsr_native.NSR_Debug()
                        nsr_util.Log("Left " + _carried + " as a warning to its kind (" + warned + ")")
                    endif
                endif
            endif
        endif
        _carried = None
    endif
EndFunction

Function StopCorpseCarry()
    _wasCarryingCorpse = false
    nsr_util.SetFlag(nsr_ids.G_CorpseCarryActive(), false)
    _react.ReleaseTag(_react.TAG_CORPSE)
EndFunction

Function CheckOnFire()
    bool burning = _player.HasMagicEffectWithKeyword(_kwFire)
    if burning == _wasOnFire
        return
    endif
    _wasOnFire = burning
    nsr_util.SetFlag(nsr_ids.G_PlayerOnFire(), burning)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Player on fire: " + burning)
    endif
    if burning
        RequestAround(_player, 500.0, _react.MODE_BACKAWAY, 0.0, _react.TAG_FIRE, false)
    else
        _react.ReleaseTag(_react.TAG_FIRE)
    endif
EndFunction

Function StopOnFire()
    _wasOnFire = false
    nsr_util.SetFlag(nsr_ids.G_PlayerOnFire(), false)
    _react.ReleaseTag(_react.TAG_FIRE)
EndFunction

Function RequestAround(ObjectReference akThreat, float afRadius, int aiMode, float afSeconds, int aiTag, bool abNeedLOS)
    Actor[] near = Scan(akThreat, afRadius)
    int i = 0
    while near && i < near.Length && _react.FreeSlots() > 0
        Actor a = near[i]
        if Civ(a) && !_react.HasSlot(a) && (!abNeedLOS || a.HasLOS(_player))
            _react.Request(a, akThreat, aiMode, afSeconds, aiTag)
        endif
        i = i + 1
    endwhile
EndFunction

Function MediumTick(float Now)
    bool inCombat = _player.IsInCombat()
    if MED()
        TrackBloodied(inCombat)
        CheckSnowEntry(Now)
        CheckCropTrampling(Now)
        CheckCampBodies(Now)
    endif
    if inCombat && (QF() || MED())
        CheckFollowers(Now)
    endif
    EverydayFast(Now)
    BeyondTick(Now)
    AftermathTick(Now)
    if QF()
        float carry = _player.GetActorValue("CarryWeight")
        nsr_util.SetFlag(nsr_ids.G_PlayerOverburdened(), carry > 0.0 && _player.GetActorValue("InventoryWeight") >= 0.9 * carry)
        CheckLevelUp()
    endif
    if _lookClearAt > 0.0 && Now >= _lookClearAt
        ClearLookers()
    endif
    if _witnessLinked
        nsr_native.NSR_StampWitnessNearby(1500.0)
    endif
    _wasInCombat = inCombat
    _wasInterior = PlayerInside()
EndFunction

Function TrackBloodied(bool abInCombat)
    float hp = _player.GetActorValuePercentage("Health")
    if _lastHealth - hp >= 0.3 || _wasInCombat && !abInCombat && hp < 0.5
        _bloodAt = Days()
    endif
    _lastHealth = hp
    if _bloodAt > 0.0 && nsr_native.NSR_GetSubmergeLevel(_player) >= 0.5
        _bloodAt = -100.0
        if nsr_native.NSR_Debug()
            nsr_util.Log("The water washed the blood off")
        endif
    endif
    nsr_util.SetFlag(nsr_ids.G_PlayerBloodied(), Days() - _bloodAt < 1.0 / 24.0)
EndFunction

Function CheckSnowEntry(float Now)
    bool interior = PlayerInside()
    if !interior
        weather w = weather.GetCurrentWeather()
        if w && w.GetClassification() == 3
            _snowOutdoorAt = Now
        endif
    elseif !_wasInterior && Now - _snowOutdoorAt < 20.0
        _snowOutdoorAt = -100.0
        Actor[] near = Scan(_player, 1500.0)
        bool spoke = false
        int i = 0
        while near && i < near.Length
            Actor a = near[i]
            if Civ(a) && a.HasLOS(_player)
                a.SetLookAt(_player, false)
                Face(a, Self.FACE_SURPRISE, Self.FACE_HAPPY, 0.5)
                storageutil.FormListAdd(None, "NSR_Lookers", a, false)
                if !spoke && utility.RandomFloat(0.0, 1.0) < 0.3
                    a.Say(_tpSnow, None, false)
                    Crowd(a, _tpSnow, Self.CROWD_CURIOUS, 1500.0, None, false)
                    MaybeNSRAnim2(a, Self.ANIM_SHIVER, Self.ANIM_SKY)
                    spoke = true
                endif
            endif
            i = i + 1
        endwhile
        if !spoke
            Crowd(None, _tpSnow, Self.CROWD_CURIOUS, 1500.0, None, false)
        endif
        _lookClearAt = Now + 4.0
        if nsr_native.NSR_Debug()
            nsr_util.Log("Snow-covered entry: stares")
        endif
    endif
EndFunction

Function ClearLookers()
    int n = storageutil.FormListCount(None, "NSR_Lookers")
    int i = 0
    while i < n
        Actor a = (storageutil.FormListGet(None, "NSR_Lookers", i) as Actor)
        if a
            a.ClearLookAt()
        endif
        i = i + 1
    endwhile
    storageutil.FormListClear(None, "NSR_Lookers")
    _lookClearAt = 0.0
EndFunction

Function CheckCropTrampling(float Now)
    float x = _player.GetPositionX()
    float y = _player.GetPositionY()
    float moved = math.sqrt((x - _lastX) * (x - _lastX) + (y - _lastY) * (y - _lastY))
    _lastX = x
    _lastY = y
    if Now < _cropReadyAt || PlayerInside() || _player.IsSneaking() || moved < 40.0 || _player.IsOnMount()
        return
    endif
    ObjectReference crop = game.FindClosestReferenceOfAnyTypeInListFromRef(_flCrops, _player, 120.0)
    if !crop
        return
    endif
    nsr_native.NSR_NormSee(1, crop)
    ActorBase Owner = crop.GetActorOwner()
    Actor[] near = Scan(_player, 2500.0)
    Actor farmer = None
    float best = 99999.0
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if Civ(a) && (a.IsInFaction(_facFarmer) || Owner && a.GetActorBase() == Owner)
            float d = a.GetDistance(_player)
            if d < best
                best = d
                farmer = a
            endif
        endif
        i = i + 1
    endwhile
    if farmer
        _cropReadyAt = Now + 60.0
        Crowd(farmer, _tpCrop, Self.CROWD_NUISANCE, 1500.0, None, true)
        if !_react.Request(farmer, _player, _react.MODE_FORCEGREET, 30.0, _react.TAG_CROP)
            farmer.Say(_tpCrop, None, false)
            MaybeNSRAnim3(farmer, Self.ANIM_SHOO, Self.ANIM_FIST, Self.ANIM_HIPS)
        endif
        if nsr_native.NSR_Debug()
            nsr_util.Log("Crop trampling: " + farmer + " is coming over")
        endif
    endif
EndFunction

Function CheckCampBodies(float Now)
    if _campCheckAt <= 0.0 || Now < _campCheckAt
        return
    endif
    _campCheckAt = 0.0
    Location loc = PlayerLoc()
    if !loc || !loc.HasKeyword(_kwBanditCamp) || _player.IsInCombat()
        return
    endif
    Actor[] all = ScanAll(_player, 3000.0)
    int dead = 0
    Actor follower = None
    int i = 0
    while all && i < all.Length
        Actor a = all[i]
        if a && a.IsDead()
            dead = dead + 1
        elseif a && a.IsPlayerTeammate() && !follower && Hum(a)
            follower = a
        endif
        i = i + 1
    endwhile
    if dead >= 3 && follower
        follower.Say(_tpCamp, None, false)
        MaybeNSRAnim3(follower, Self.ANIM_HEADSHAKE, Self.ANIM_GLANCE, Self.ANIM_SIGH)
        if nsr_native.NSR_Debug()
            nsr_util.Log("Cleared camp: " + dead + " bodies, " + follower + " comments")
        endif
    endif
EndFunction

Function CheckFollowers(float Now)
    Actor[] near = Scan(_player, 2000.0)
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if a && a.IsPlayerTeammate() && !a.IsDead() && Hum(a)
            if QF() && a.GetActorValuePercentage("Health") < 0.25 && nsr_util.Cooldown(a, "NSR_HurtCD", 30.0)
                a.Say(_tpFollowerHurt, None, false)
            endif
            if MED() && Now >= _frenzyReadyAt && (a.IsHostileToActor(_player) || a.GetCombatTarget() == _player)
                Actor witness = NearestCivilian(near, a)
                if witness
                    witness.Say(_tpFrenzy, None, false)
                    MaybeNSRAnim3(witness, Self.ANIM_HANDSUP, Self.ANIM_STARTLE, Self.ANIM_GASP)
                    _frenzyReadyAt = Now + 60.0
                    if nsr_native.NSR_Debug()
                        nsr_util.Log("Frenzied follower " + a + ", alarm from " + witness)
                    endif
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Actor Function NearestCivilian(Actor[] akList, ObjectReference akFrom)
    Actor best = None
    float bestD = 99999.0
    int i = 0
    while akList && i < akList.Length
        Actor a = akList[i]
        if Civ(a) && !(a == akFrom)
            float d = a.GetDistance(akFrom)
            if d < bestD
                bestD = d
                best = a
            endif
        endif
        i = i + 1
    endwhile
    return best
EndFunction

Function CheckLevelUp()
    int lvl = _player.GetLevel()
    if lvl <= _lastLevel
        _lastLevel = lvl
        return
    endif
    _lastLevel = lvl
    Actor[] near = Scan(_player, 1500.0)
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if Civ(a)
            a.AddToFaction(_facLevelUp)
            Face(a, Self.FACE_SURPRISE, Self.FACE_HAPPY, 0.5)
            storageutil.FormListAdd(None, "NSR_LevelHeard", a, false)
        endif
        i = i + 1
    endwhile
    _levelHeardAt = Days()
    if nsr_native.NSR_Debug()
        nsr_util.Log("Level up to " + lvl + " heard nearby")
    endif
EndFunction

Function SlowTick(float Now)
    float Days
    Days = Days()
    Actor[] near = Scan(_player, 3000.0)
    TickSnapshot(near)
    if QF()
        nsr_util.SetFlag(nsr_ids.G_PlayerTired(), Days - _lastSleep > 3.0)
        nsr_util.SetFlag(nsr_ids.G_FollowerDiedRecently(), Days - _followerDeathAt < 3.0)
        nsr_util.SetFlag(nsr_ids.G_PlayerGearEnchanted(), nsr_native.NSR_IsPlayerGearEnchanted())
        TrackSmell(Days)
        RefreshVisits(near, Days)
        ExpireLevelUp(Days)
        UpdateDialogueAliases()
        SmokeCough(near)
    endif
    if MED()
        nsr_util.SetFlag(nsr_ids.G_PlayerCarriesStolen(), nsr_native.NSR_GetPlayerStolenItemCount() > 0)
        bool graves = false
        if !PlayerInside()
            graves = !(game.FindClosestReferenceOfAnyTypeInListFromRef(_flGraves, _player, 1500.0) == None)
        endif
        nsr_util.SetFlag(nsr_ids.G_NearGraves(), graves)
        CheckStorm(near)
        CheckArguments(near, Now)
        CheckPatrolTension(near)
        TagRansacked(near, Days)
    endif
    if AMB()
        DogsBark(near)
        if Now >= _livestockAt
            _livestockAt = Now + 20.0
            LivestockFearDragons()
        endif
    endif
    if _witnessLinked
        WitnessesAvoid(near)
        WantedOutfitWatch(near)
        CheckCurfew(near, Now)
        BloodSeenByGuards(near)
        MerchantsWatch(near)
        ArmedBackAway(near)
        KidsBlurt(near)
        DiscoverBodies()
        Gossip(near, Now)
        TrackScent()
        if _scentOn
            DogsSmellDeath(near)
        endif
        HeroKids(near)
        Mourners(near)
        TellLegend(near, Now)
        DragonOverTown(near, Now)
        TrackUndeadRose()
        Actor[] hunters = nsr_native.NSR_GetNearbyHunters(5000.0)
        if hunters && hunters.Length > 0
            if AMB()
                AnimalsWarn(hunters)
            endif
            FollowerSpotsHunters(hunters, Now)
            HuntersInTown(hunters, near, Now)
        endif
    endif
    Round2Tick(near, Now)
    if _nie && _nie.IsLinked()
        _nie.Tick(near, Now)
    endif
    TickDone()
EndFunction

Function TrackSmell(float Days)
    float sub = nsr_native.NSR_GetSubmergeLevel(_player)
    bool marsh = !PlayerInside() && _player.IsInLocation(_locHjaalmarch)
    if marsh && sub > 0.05
        _smellAt = Days
    elseif !marsh && sub > 0.6
        _smellAt = -100.0
    endif
    nsr_util.SetFlag(nsr_ids.G_PlayerSmells(), Days - _smellAt < 2.0 / 24.0)
EndFunction

Function RefreshVisits(Actor[] akNear, float Days)
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if a && storageutil.HasFloatValue(a, "NSR_LastVisit")
            float gap = Days - storageutil.GetFloatValue(a, "NSR_LastVisit", Days)
            int rank = -1
            if gap >= 30.0
                rank = 2
            elseif gap >= 0.5 && gap <= 7.0
                rank = 0
                if storageutil.GetIntValue(a, "NSR_VisitCount", 0) >= 5
                    rank = 1
                endif
            endif
            if rank < 0
                a.RemoveFromFaction(_facVisit)
            else
                a.SetFactionRank(_facVisit, rank)
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function ExpireLevelUp(float Days)
    if Days - _levelHeardAt < 1.0 / 24.0
        return
    endif
    int n = storageutil.FormListCount(None, "NSR_LevelHeard")
    if n == 0
        return
    endif
    int i = 0
    while i < n
        Actor a = (storageutil.FormListGet(None, "NSR_LevelHeard", i) as Actor)
        if a
            a.RemoveFromFaction(_facLevelUp)
        endif
        i = i + 1
    endwhile
    storageutil.FormListClear(None, "NSR_LevelHeard")
EndFunction

Function UpdateDialogueAliases()
    ReferenceAlias spouseAlias = (_dialogueQuest.GetAlias(0) as ReferenceAlias)
    ReferenceAlias horseAlias = (_dialogueQuest.GetAlias(1) as ReferenceAlias)
    Actor spouse = None
    if _qMarriage && _qMarriage.IsRunning()
        ReferenceAlias love = (_qMarriage.GetAlias(0) as ReferenceAlias)
        if love
            spouse = love.GetActorRef()
        endif
    endif
    if spouse && !spouse.IsDead()
        if !(spouseAlias.GetActorRef() == spouse)
            spouseAlias.ForceRefTo(spouse)
        endif
    elseif spouseAlias.GetReference()
        spouseAlias.Clear()
    endif
    Actor horse = game.GetPlayersLastRiddenHorse()
    if horse && !horse.IsDead() && (horse.GetActorBase() == _baseShadowmere || horse.GetActorBase() == _baseFrost)
        if !(horseAlias.GetActorRef() == horse)
            horseAlias.ForceRefTo(horse)
        endif
    elseif horseAlias.GetReference()
        horseAlias.Clear()
    endif
EndFunction

Function SmokeCough(Actor[] akNear)
    int checked = 0
    int i = 0
    while akNear && i < akNear.Length && checked < 10
        Actor a = akNear[i]
        if Civ(a) && !a.IsInDialogueWithPlayer()
            checked = checked + 1
            if utility.RandomFloat(0.0, 1.0) < 0.15 && game.FindClosestReferenceOfAnyTypeInListFromRef(_flSmoke, a, 300.0)
                if nsr_util.Cooldown(a, "NSR_CoughCD", 60.0)
                    a.PlayIdle(_idleCough)
                    Face(a, Self.FACE_DISGUST, Self.FACE_SADNESS, 1.0)
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function CheckStorm(Actor[] akNear)
    if PlayerInside()
        return
    endif
    weather w = weather.GetCurrentWeather()
    bool stormy = false
    if w
        int c = w.GetClassification()
        stormy = c == 2 || c == 3
    endif
    if stormy == _wasStormy
        return
    endif
    _wasStormy = stormy
    nsr_util.SetFlag(nsr_ids.G_StormActive(), stormy)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Weather turned stormy: " + stormy)
    endif
    if !stormy
        _react.ReleaseTag(_react.TAG_SHELTER)
        return
    endif
    SendToShelter(akNear, 5, 180.0, _react.TAG_SHELTER)
EndFunction

Function SendToShelter(Actor[] akNear, int aiMax, float afSeconds, int aiTag)
    Actor[] candidates = NewArr_Actor5()
    if aiMax > 5
        aiMax = 5
    endif
    int count = 0
    int i = 0
    while akNear && i < akNear.Length && count < aiMax
        Actor a = akNear[i]
        if Civ(a) && !a.IsInInterior() && !_react.HasSlot(a) && InSettlement(a)
            nsr_native.NSR_FindShelterDoor(a, 3000.0)
            candidates[count] = a
            count = count + 1
        endif
        i = i + 1
    endwhile
    if count == 0
        return
    endif
    utility.Wait(0.3)
    int k = 0
    while k < count && _react.FreeSlots() > 2
        Actor cand = candidates[k]
        ObjectReference shelterDoor = nsr_native.NSR_FindShelterDoor(cand, 3000.0)
        if shelterDoor
            if _react.Request(cand, shelterDoor, _react.MODE_SHELTER, afSeconds, aiTag) && !(aiTag == _react.TAG_SHELTER)
                PostureHint(cand, 6, afSeconds)
            endif
        endif
        k = k + 1
    endwhile
EndFunction

bool Function InSettlement(Actor akActor)
    if akActor == _player && _tickTownLive
        return _tickTown
    endif
    return InSettlementCheck(akActor)
EndFunction

bool Function InSettlementCheck(Actor akActor)
    Location loc = akActor.GetCurrentLocation()
    return loc && (loc.HasKeyword(_kwCity) || loc.HasKeyword(_kwTown) || loc.HasKeyword(_kwSettlement))
EndFunction

Function CheckArguments(Actor[] akNear, float Now)
    if _argueEndAt > 0.0 && Now >= _argueEndAt
        EndArguments(akNear)
    endif
    Actor a1 = None
    Actor a2 = None
    if _qBrawl && _qBrawl.IsRunning()
        ReferenceAlias opp = (_qBrawl.GetAlias(0) as ReferenceAlias)
        if opp && opp.GetActorRef()
            a1 = opp.GetActorRef()
            a2 = _player
        endif
    endif
    int i = 0
    while !a1 && akNear && i < akNear.Length
        Actor a = akNear[i]
        if IsSquaringOff(a)
            int j = i + 1
            while !a1 && j < akNear.Length
                Actor b = akNear[j]
                if IsSquaringOff(b) && a.GetDistance(b) < 400.0
                    a1 = a
                    a2 = b
                endif
                j = j + 1
            endwhile
        endif
        i = i + 1
    endwhile
    if !a1 || a1.HasMagicEffectWithKeyword(_kwArguing)
        return
    endif
    a1.AddSpell(_spArguing, false)
    Face(a1, Self.FACE_ANGER, Self.FACE_CONTEMPT, 1.0)
    if !(a2 == _player)
        a2.AddSpell(_spArguing, false)
        Face(a2, Self.FACE_ANGER, Self.FACE_CONTEMPT, 1.0)
    endif
    storageutil.FormListAdd(None, "NSR_Arguers", a1, false)
    storageutil.FormListAdd(None, "NSR_Arguers", a2, false)
    _argueEndAt = Now + 30.0
    int k = 0
    while akNear && k < akNear.Length && _react.FreeSlots() > 1
        Actor p = akNear[k]
        if !(p == a1) && !(p == a2) && Civ(p) && p.GetDistance(a1) < 1000.0 && !_react.HasSlot(p)
            _react.Request(p, a1, _react.MODE_BACKAWAY, 15.0, _react.TAG_ARGUE)
        endif
        k = k + 1
    endwhile
    if nsr_native.NSR_Debug()
        nsr_util.Log("Argument: " + a1 + " vs " + a2)
    endif
EndFunction

bool Function IsSquaringOff(Actor a)
    return a && !a.IsDead() && a.IsWeaponDrawn() && !a.IsInCombat() && !a.IsGuard() && !a.IsPlayerTeammate() && Hum(a)
EndFunction

Function EndArguments(Actor[] akNear)
    int n = storageutil.FormListCount(None, "NSR_Arguers")
    int i = 0
    while i < n
        Actor a = (storageutil.FormListGet(None, "NSR_Arguers", i) as Actor)
        if a && !(a == _player)
            a.RemoveSpell(_spArguing)
        endif
        i = i + 1
    endwhile
    storageutil.FormListClear(None, "NSR_Arguers")
    _argueEndAt = 0.0
EndFunction

Function CheckPatrolTension(Actor[] akNear)
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if a && !a.IsDead() && !a.IsInCombat() && a.IsInFaction(_facImperial) && !_react.HasSlot(a)
            int j = 0
            while j < akNear.Length
                Actor b = akNear[j]
                if b && !b.IsDead() && !b.IsInCombat() && b.IsInFaction(_facSons) && !_react.HasSlot(b) && a.GetDistance(b) < 800.0 && !a.IsHostileToActor(b)
                    if nsr_util.Cooldown(a, "NSR_PatrolCD", 120.0) && nsr_util.Cooldown(b, "NSR_PatrolCD", 120.0)
                        _react.Request(a, b, _react.MODE_HOLD, 8.0, _react.TAG_PATROL)
                        _react.Request(b, a, _react.MODE_HOLD, 8.0, _react.TAG_PATROL)
                        a.SetLookAt(b, false)
                        b.SetLookAt(a, false)
                        storageutil.FormListAdd(None, "NSR_Lookers", a, false)
                        storageutil.FormListAdd(None, "NSR_Lookers", b, false)
                        _lookClearAt = Now() + 8.0
                        if nsr_native.NSR_Debug()
                            nsr_util.Log("Patrol tension: " + a + " / " + b)
                        endif
                        return
                    endif
                endif
                j = j + 1
            endwhile
        endif
        i = i + 1
    endwhile
EndFunction

Function TagRansacked(Actor[] akNear, float Days)
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if a && !a.IsDead()
            ActorBase base = a.GetActorBase()
            if storageutil.FormListHas(None, "NSR_RansackedOwners", base)
                if Days - storageutil.GetFloatValue(base, "NSR_RansackedAt", 0.0) < 3.0
                    if !a.IsInFaction(_facRansacked)
                        a.AddToFaction(_facRansacked)
                        Face(a, Self.FACE_ANGER, Self.FACE_SADNESS, 0.8)
                    endif
                else
                    a.RemoveFromFaction(_facRansacked)
                    storageutil.FormListRemove(None, "NSR_RansackedOwners", base, true)
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function DogsBark(Actor[] akNear)
    int i = 0
    while akNear && i < akNear.Length
        Actor dog = akNear[i]
        if dog && !dog.IsDead() && !dog.IsInCombat() && _flDogs.HasForm(dog.GetRace())
            Actor monster = None
            int j = 0
            while !monster && j < akNear.Length
                Actor m = akNear[j]
                if m && !(m == dog) && !m.IsDead() && dog.GetDistance(m) < 1000.0 && (m.GetRace() == _raceWerewolf || nsr_util.IsVampire(m, _kwVampire))
                    monster = m
                endif
                j = j + 1
            endwhile
            if !monster && dog.GetDistance(_player) < 1000.0 && (_player.GetRace() == _raceWerewolf || nsr_util.IsVampire(_player, _kwVampire))
                monster = _player
            endif
            if monster && nsr_util.Cooldown(dog, "NSR_BarkCD", 20.0)
                dog.SetLookAt(monster, false)
                dog.PlayIdle(_idleDogBark)
                if !(monster == _player)
                    Face(monster, Self.FACE_CONTEMPT, Self.FACE_FEAR, 0.7)
                endif
                _sndDogBark.Play(dog)
                if nsr_native.NSR_Debug()
                    nsr_util.Log("Dog " + dog + " barks at " + monster)
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function LivestockFearDragons()
    Actor[] wide = Scan(_player, 6000.0)
    int i = 0
    while wide && i < wide.Length
        Actor d = wide[i]
        if d && IsDragonRace(d.GetRace()) && !d.IsDead()
            int j = 0
            while j < wide.Length && _react.FreeSlots() > 1
                Actor a = wide[j]
                if a && !(a == d) && _flLivestock.HasForm(a.GetRace()) && !a.IsDead() && !a.IsBeingRidden() && a.GetDistance(d) < 4000.0 && !_react.HasSlot(a)
                    _react.Request(a, d, _react.MODE_FLEE, 20.0, _react.TAG_DRAGON)
                endif
                j = j + 1
            endwhile
        endif
        i = i + 1
    endwhile
EndFunction

bool Function IsDragonRace(Race akRace)
    if !akRace
        return false
    endif
    if !_raceSeen
        _raceSeen = NewArr_Race64()
        _raceIsDragon = NewArr_bool64()
    endif
    int k = _raceSeen.Find(akRace)
    if k >= 0
        return _raceIsDragon[k]
    endif
    bool dragon = akRace.HasKeyword(_kwDragon)
    _raceSeen[_raceSeenNext] = akRace
    _raceIsDragon[_raceSeenNext] = dragon
    _raceSeenNext = (_raceSeenNext + 1) % 64
    return dragon
EndFunction

Function LightningTick()
    if PlayerInside() || !nsr_native.NSR_IsThunderstorm()
        return
    endif
    float chance = nsr_native.NSR_GlobalValue(nsr_ids.G_LightningFlinchChance())
    Actor[] near = Scan(_player, 2000.0)
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if Civ(a) && !a.IsInInterior() && utility.RandomFloat(0.0, 1.0) < chance
            if !MaybeNSRAnim2(a, Self.ANIM_STARTLE, Self.ANIM_SKY)
                a.PlayIdle(_idleFlinch)
                Face(a, Self.FACE_FEAR, Self.FACE_SURPRISE, 1.0)
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Event OnSleepStop(bool abInterrupted)
    if !_ready
        return
    endif
    _lastSleep = Days()
    nsr_util.SetFlag(nsr_ids.G_PlayerTired(), false)
    SleptRough()
    SeatAfterSleep()
EndEvent

Event OnLocationChange(Location akOldLoc, Location akNewLoc)
    if !_ready
        return
    endif
    if !akNewLoc || !akNewLoc.HasKeyword(_kwInn)
        nsr_util.SetValue(nsr_ids.G_InnOrders(), 0.0)
        nsr_util.SetValue(nsr_ids.G_InnDrinks(), 0.0)
    endif
    _campCheckAt = Now() + 3.0
    RoadCleared(akOldLoc)
    NoteDungeon(akOldLoc)
    LWSite(akNewLoc)
    _tickTownLive = false
EndEvent

Event OnSleepStart(float afSleepStartTime, float afDesiredSleepEndTime)
    _p3Slept = true
EndEvent

Event OnObjectEquipped(Form akBaseObject, ObjectReference akReference)
    GlobalVariable g
    if !_ready
        return
    endif
    if akBaseObject && _flAlcohol.HasForm(akBaseObject)
        nsr_native.NSR_NormSee(4, None)
    endif
    if akBaseObject && _flAlcohol.HasForm(akBaseObject) && QF()
        Location loc = PlayerLoc()
        if loc && loc.HasKeyword(_kwInn)
            g = nsr_util.g(nsr_ids.G_InnDrinks())
            g.SetValue(g.GetValue() + 1.0)
        endif
    endif
    potion food = (akBaseObject as potion)
    if food && food.IsFood()
        AteFood(food)
    endif
EndEvent

Event OnItemRemoved(Form akBaseItem, int aiItemCount, ObjectReference akItemReference, ObjectReference akDestContainer)
    if !_ready
        return
    endif
    Actor mark = (akDestContainer as Actor)
    if mark && _pickpocketing && !mark.IsDead()
        Planted(akBaseItem, mark)
        return
    endif
    Actor giftee = mark
    if !giftee && _talkingTo && ui.IsMenuOpen("Dialogue Menu")
        giftee = _talkingTo
    endif
    if giftee && akBaseItem == _gold && _facBeggar && giftee.IsInFaction(_facBeggar)
        Face(giftee, Self.FACE_HAPPY, Self.FACE_SURPRISE, 1.0)
        nsr_native.NSR_NormSee(3, giftee)
        storageutil.SetIntValue(None, "NSR_V2_BeggarGifts", storageutil.GetIntValue(None, "NSR_V2_BeggarGifts", 0) + aiItemCount)
        _repCheckAt = 0.0
        return
    endif
    if akDestContainer || !akItemReference
        return
    endif
    Dropped(akItemReference)
EndEvent

Event OnItemAdded(Form akBaseItem, int aiItemCount, ObjectReference akItemReference, ObjectReference akSourceContainer)
    GlobalVariable g
    if !_ready
        return
    endif
    if _bucketVictim && _bucketStoleAt <= 0.0 && !(akSourceContainer as Actor) && _player.GetParentCell() == _bucketVictim.GetParentCell()
        if akSourceContainer && OwnedByOther(akSourceContainer) || akItemReference && OwnedByOther(akItemReference)
            _bucketStoleAt = Now()
            if nsr_native.NSR_Debug()
                nsr_util.Log("The bucket thing: you took " + akBaseItem + " from under " + _bucketVictim + "'s nose")
            endif
        endif
    endif
    if !akSourceContainer && !akItemReference
        Harvested()
        if (akBaseItem as ingredient) || _flCrops && game.FindClosestReferenceOfAnyTypeInListFromRef(_flCrops, _player, 250.0)
            nsr_native.NSR_NormSee(2, _player)
        endif
    endif
    if (akBaseItem as armor)
        NoteProvenance(akBaseItem, akItemReference, akSourceContainer)
    endif
    if !akSourceContainer || (akSourceContainer as Actor)
        return
    endif
    if _bartering
        if _barterSpeaker && _barterSpeaker.IsInFaction(_facInnkeeper) && QF()
            if akBaseItem.HasKeyword(_kwFood) || _flAlcohol.HasForm(akBaseItem)
                g = nsr_util.g(nsr_ids.G_InnOrders())
                g.SetValue(g.GetValue() + aiItemCount)
            endif
        endif
        return
    endif
    if !MED()
        return
    endif
    ActorBase Owner = akSourceContainer.GetActorOwner()
    if !Owner
        Cell c = akSourceContainer.GetParentCell()
        if c
            Owner = c.GetActorOwner()
        endif
    endif
    if Owner && !(Owner == _player.GetActorBase())
        storageutil.FormListAdd(None, "NSR_RansackedOwners", Owner, false)
        storageutil.SetFloatValue(Owner, "NSR_RansackedAt", Days())
    endif
EndEvent

Event OnFlashyCast(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor caster = (akSender as Actor)
    if !caster
        return
    endif
    float radius = nsr_native.NSR_GlobalValue(nsr_ids.G_FlashyCastRadius())
    if QF()
        if nsr_native.NSR_Debug()
            nsr_util.Log("Flashy cast (" + asStrArg + ") from " + caster)
        endif
        Actor[] near = Scan(caster, radius)
        int i = 0
        while near && i < near.Length
            Actor t = near[i]
            if t && !(t == caster) && !t.IsInCombat() && !t.IsDead() && Hum(t)
                t.PlayIdle(_idleRecoil)
                Face(t, Self.FACE_FEAR, Self.FACE_SURPRISE, 0.8)
            endif
            i = i + 1
        endwhile
    endif
    if asStrArg == "fire" && AMB()
        Actor[] wild = Scan(caster, radius * 1.5)
        int k = 0
        while wild && k < wild.Length && _react.FreeSlots() > 1
            Actor w = wild[k]
            if w && !w.IsDead() && !w.IsInCombat() && _flPrey.HasForm(w.GetRace()) && !_react.HasSlot(w)
                _react.Request(w, caster, _react.MODE_FLEE, 10.0, _react.TAG_WILDLIFE)
            endif
            k = k + 1
        endwhile
    endif
EndEvent

Event OnLockpickStart(string asEventName, string asStrArg, float afNumArg, Form akSender)
    if !MED()
        return
    endif
    nsr_util.SetFlag(nsr_ids.G_LockpickActive(), true)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Lockpicking started")
    endif
    Actor[] near = Scan(_player, 1500.0)
    bool spoke = false
    int i = 0
    while near && i < near.Length && _react.FreeSlots() > 0
        Actor a = near[i]
        if Civ(a) && a.HasLOS(_player) && !_react.HasSlot(a)
            _react.Request(a, _player, _react.MODE_KEEPEYE, 0.0, _react.TAG_LOCKPICK)
            if !MaybeNSRAnim3(a, Self.ANIM_GLANCE, Self.ANIM_FINGERWAG, Self.ANIM_HIPS)
                a.PlayIdle(_idleNervous)
            endif
            if !spoke && utility.RandomFloat(0.0, 1.0) < 0.5
                a.Say(_tpLockpick, None, false)
                Crowd(a, _tpLockpick, Self.CROWD_SUSPECT, 1500.0, None, false)
                spoke = true
            endif
        endif
        i = i + 1
    endwhile
EndEvent

Event OnLockpickStop(string asEventName, string asStrArg, float afNumArg, Form akSender)
    nsr_util.SetFlag(nsr_ids.G_LockpickActive(), false)
    _react.ReleaseTag(_react.TAG_LOCKPICK)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Lockpicking stopped")
    endif
EndEvent

Event OnFollowerDied(string asEventName, string asStrArg, float afNumArg, Form akSender)
    _followerDeathAt = Days()
    nsr_native.NSR_FaceNear(_player, 2000.0, Self.FACE_SADNESS, Self.FACE_ANGER, 0.7)
    if QF()
        nsr_util.SetFlag(nsr_ids.G_FollowerDiedRecently(), true)
    endif
    if nsr_native.NSR_Debug()
        nsr_util.Log("Follower died: " + akSender)
    endif
EndEvent

Event OnStrayHit(string asEventName, string asStrArg, float afNumArg, Form akSender)
    float Now
    Actor victim = (akSender as Actor)
    if !victim || !MED() || victim.IsDead() || victim.IsInCombat()
        return
    endif
    Actor aggressor = nsr_native.NSR_GetLastStrayHitAggressor(victim)
    if !aggressor
        return
    endif
    Now = Now()
    float last = storageutil.GetFloatValue(victim, "NSR_StrayHitAt", -100.0)
    storageutil.SetFloatValue(victim, "NSR_StrayHitAt", Now)
    if Now - last < 30.0 && Now - last >= 0.0
        victim.Say(_tpStray, None, false)
        Crowd(victim, _tpStray, Self.CROWD_MISHAP, 1200.0, victim, true)
        MaybeNSRAnim3(victim, Self.ANIM_FIST, Self.ANIM_FINGERWAG, Self.ANIM_HIPS)
        if !(aggressor == _player)
            Face(aggressor, Self.FACE_SURPRISE, Self.FACE_FEAR, 1.0)
            _react.ReleaseActor(victim)
            victim.StartCombat(aggressor)
        endif
        if nsr_native.NSR_Debug()
            nsr_util.Log("Repeated stray hit: " + victim + " turns on " + aggressor)
        endif
    else
        _react.Request(victim, aggressor, _react.MODE_FLEE, 12.0, _react.TAG_STRAY)
        if nsr_native.NSR_Debug()
            nsr_util.Log("Stray hit: " + victim + " flees " + aggressor)
        endif
    endif
EndEvent

Event OnPlayerTrapHit(string asEventName, string asStrArg, float afNumArg, Form akSender)
    float Now
    Now = Now()
    if !MED() || Now < _trapReadyAt
        return
    endif
    Actor[] near = Scan(_player, 1500.0)
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if a && a.IsPlayerTeammate() && !a.IsDead() && Hum(a) && a.HasLOS(_player)
            a.Say(_tpTrap, None, false)
            Crowd(a, _tpTrap, Self.CROWD_MISHAP, 1500.0, None, true)
            MaybeNSRAnim2(a, Self.ANIM_POINTLAUGH, Self.ANIM_FACEPALM)
            _trapReadyAt = Now + 60.0
            return
        endif
        i = i + 1
    endwhile
EndEvent

Event OnDialogueOpen(string asEventName, string asStrArg, float afNumArg, Form akSender)
    TalkSpam((akSender as Actor))
    _talkingTo = (akSender as Actor)
    _p3TalkedAt = Days()
EndEvent

Event OnWitnessTakesActor(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor a = (akSender as Actor)
    if a
        if asEventName == "Witness_TriggerPanic"
            Face(a, Self.FACE_FEAR, Self.FACE_SURPRISE, 1.0)
            PostureHint(a, 7, 60.0)
        elseif asEventName == "Witness_TriggerConfront"
            Face(a, Self.FACE_ANGER, Self.FACE_CONTEMPT, 1.0)
            PostureHint(a, 8, 45.0)
            Beat(a, Self.ANIM_CHINUP, 0.4)
        else
            Face(a, Self.FACE_CONTEMPT, Self.FACE_HAPPY, 1.0)
            PostureHint(a, 8, 60.0)
            Beat(a, Self.ANIM_MONEY, 0.4)
        endif
    endif
    if a && _react && _react.HasSlot(a)
        _react.ReleaseActor(a)
        if nsr_native.NSR_Debug()
            nsr_util.Log("Witness took over " + a + " (" + asEventName + ") - NSR reaction released")
        endif
    endif
EndEvent

Event OnDialogueClose(string asEventName, string asStrArg, float afNumArg, Form akSender)
    float Days
    Actor speaker = (akSender as Actor)
    if !speaker || speaker == _player
        return
    endif
    Days = Days()
    float last = storageutil.GetFloatValue(speaker, "NSR_LastVisit", -100.0)
    if Days - last > 0.5
        int count = storageutil.GetIntValue(speaker, "NSR_VisitCount", 0)
        if Days - last > 30.0
            count = 0
        endif
        storageutil.SetIntValue(speaker, "NSR_VisitCount", count + 1)
    endif
    storageutil.SetFloatValue(speaker, "NSR_LastVisit", Days)
    speaker.RemoveFromFaction(_facVisit)
EndEvent

Event OnBarterOpen(string asEventName, string asStrArg, float afNumArg, Form akSender)
    _bartering = true
    _barterSpeaker = (akSender as Actor)
    RivalMerchant(_barterSpeaker)
EndEvent

Event OnBarterClose(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Face(_barterSpeaker, Self.FACE_HAPPY, Self.FACE_CONTEMPT, 0.6)
    _bartering = false
    _barterSpeaker = None
EndEvent

Function WitnessesAvoid(Actor[] akNear)
    int acted = 0
    int i = 0
    while akNear && i < akNear.Length && acted < 2
        Actor a = akNear[i]
        if a && Civ(a) && !_react.HasSlot(a) && a.GetDistance(_player) < 700.0
            int crime = a.GetFactionRank(_facWLCrime)
            int idTier = a.GetFactionRank(_facWLID)
            if crime >= 0 && idTier == 0 && !nsr_native.NSR_IsWitnessBusy(a) && nsr_util.Cooldown(a, "NSR_AvoidCD", 90.0)
                int crimeState = a.GetFactionRank(_facWLState)
                int mode = -1
                float secs = 6.0
                if crimeState == 0 && crime <= 1
                    mode = _react.MODE_BACKAWAY
                    if a.GetFactionRank(_facWLTrait) == 3
                        mode = _react.MODE_FLEE
                    endif
                elseif crimeState == 0
                    mode = _react.MODE_KEEPEYE
                    secs = 10.0
                elseif crimeState == 1
                    mode = _react.MODE_BACKAWAY
                    secs = 4.0
                else
                    mode = _react.MODE_KEEPEYE
                    secs = 8.0
                endif
                if _react.Request(a, _player, mode, secs, _react.TAG_WITNESS)
                    acted = acted + 1
                    if nsr_native.NSR_Debug()
                        nsr_util.Log("Witness " + a + " avoids the player (crime " + crime + ", state " + crimeState + ", mode " + mode + ")")
                    endif
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function WantedOutfitWatch(Actor[] akNear)
    int worn = (nsr_native.NSR_GlobalValue(nsr_ids.G_WL_PlayerOutfit()) as int)
    if worn < 0
        return
    endif
    int acted = 0
    int i = 0
    while akNear && i < akNear.Length && acted < 2
        Actor a = akNear[i]
        if a && Civ(a) && !_react.HasSlot(a) && a.GetDistance(_player) < 1200.0 && a.HasLOS(_player)
            if a.GetFactionRank(_facWLWantedOutfit) == worn && !nsr_native.NSR_IsWitnessBusy(a) && nsr_util.Cooldown(a, "NSR_OutfitCD", 120.0)
                if _react.Request(a, _player, _react.MODE_KEEPEYE, 12.0, _react.TAG_WITNESS)
                    acted = acted + 1
                    if nsr_native.NSR_Debug()
                        nsr_util.Log(a + " knows that outfit (" + worn + ") from a crime - watching the player")
                    endif
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function CheckCurfew(Actor[] akNear, float Now)
    bool dark
    bool want = false
    if !PlayerInside() && InSettlement(_player)
        float hour = utility.GetCurrentGameTime()
        hour = (hour - math.Floor(hour)) * 24.0
        dark = hour >= 20.0 || hour < 5.0
        want = dark && nsr_native.NSR_GlobalValue(nsr_ids.G_WL_HoldCategory()) == 0.0 && nsr_native.NSR_GlobalValue(nsr_ids.G_WL_HoldNotoriety()) >= 40.0
    endif
    if !want
        if _curfewOn
            _curfewOn = false
            _react.ReleaseTag(_react.TAG_CURFEW)
            if nsr_native.NSR_Debug()
                nsr_util.Log("Curfew over")
            endif
        endif
        return
    endif
    if !_curfewOn
        _curfewOn = true
        _curfewNextAt = 0.0
        if nsr_native.NSR_Debug()
            nsr_util.Log("Curfew: the town is afraid of the dark")
        endif
    endif
    if Now >= _curfewNextAt
        _curfewNextAt = Now + 30.0
        SendToShelter(akNear, 3, 300.0, _react.TAG_CURFEW)
    endif
EndFunction

Function AnimalsWarn(Actor[] akHunters)
    int h = 0
    while h < akHunters.Length && h < 3
        Actor hunter = akHunters[h]
        if hunter && !hunter.IsDead()
            Actor[] near = Scan(hunter, 2000.0)
            int i = 0
            while near && i < near.Length
                Actor a = near[i]
                if a && !(a == hunter) && !a.IsDead() && !a.IsInCombat() && nsr_native.NSR_GetHunterKind(a) < 0
                    Race r = a.GetRace()
                    if _flDogs.HasForm(r)
                        if nsr_util.Cooldown(a, "NSR_BarkCD", 20.0)
                            a.SetLookAt(hunter, false)
                            a.PlayIdle(_idleDogBark)
                            _sndDogBark.Play(a)
                            if nsr_native.NSR_Debug()
                                nsr_util.Log("Dog " + a + " barks at hunter " + hunter)
                            endif
                        endif
                    elseif (_flPrey.HasForm(r) || _flLivestock.HasForm(r)) && !_react.HasSlot(a)
                        if nsr_util.Cooldown(a, "NSR_HunterFleeCD", 30.0)
                            _react.Request(a, hunter, _react.MODE_FLEE, 10.0, _react.TAG_WILDLIFE)
                        endif
                    endif
                endif
                i = i + 1
            endwhile
        endif
        h = h + 1
    endwhile
EndFunction

Function FollowerSpotsHunters(Actor[] akHunters, float Now)
    if Now < _spotReadyAt || _player.IsInCombat()
        return
    endif
    int h = 0
    while h < akHunters.Length
        Actor hunter = akHunters[h]
        if hunter && !hunter.IsDead() && !hunter.IsInCombat()
            float d = hunter.GetDistance(_player)
            if d > 1200.0 && hunter.HasLOS(_player) && !_player.HasLOS(hunter)
                Actor follower = NearestFollower(1500.0)
                if follower
                    nsr_util.SetValue(nsr_ids.G_WL_SpottedKind(), nsr_native.NSR_GetHunterKind(hunter))
                    follower.Say(_tpHunterSpotted, None, false)
                    MaybeNSRAnim2(follower, Self.ANIM_POINT, Self.ANIM_SHADEEYES)
                    _spotReadyAt = Now + 90.0
                    if nsr_native.NSR_Debug()
                        nsr_util.Log("Follower " + follower + " spotted hunter " + hunter)
                    endif
                    return
                endif
            endif
        endif
        h = h + 1
    endwhile
EndFunction

Actor Function NearestFollower(float afRadius)
    Actor[] near = Scan(_player, afRadius)
    Actor best = None
    float bestD = afRadius + 1.0
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if a && a.IsPlayerTeammate() && !a.IsDead() && !a.IsInCombat() && Hum(a)
            float d = a.GetDistance(_player)
            if d < bestD
                bestD = d
                best = a
            endif
        endif
        i = i + 1
    endwhile
    return best
EndFunction

Function BloodSeenByGuards(Actor[] akNear)
    if !nsr_util.IsOn(nsr_ids.G_PlayerBloodied())
        return
    endif
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if a && a.IsGuard() && !a.IsDead() && !a.IsInCombat() && a.GetDistance(_player) < 1500.0 && a.HasLOS(_player)
            if nsr_util.Cooldown(a, "NSR_BloodSeenCD", 300.0) && nsr_native.NSR_ReportBloodSeen(a)
                a.Say(_tpBlood, None, false)
                Crowd(a, _tpBlood, Self.CROWD_GRISLY, 1500.0, None, true)
                MaybeNSRAnim3(a, Self.ANIM_ARMSCROSSED, Self.ANIM_HIPS, Self.ANIM_HILT)
                if nsr_native.NSR_Debug()
                    nsr_util.Log("Guard " + a + " saw the player bloodied - circumstantial evidence")
                endif
                return
            endif
        endif
        i = i + 1
    endwhile
EndFunction

bool Function IsMerchant(Actor akActor)
    int i = 0
    while i < _facMerchants.Length
        if _facMerchants[i] && akActor.IsInFaction(_facMerchants[i])
            return true
        endif
        i = i + 1
    endwhile
    return false
EndFunction

Function MerchantsWatch(Actor[] akNear)
    if !PlayerInside()
        return
    endif
    if !(nsr_native.NSR_GlobalValue(nsr_ids.G_WL_HoldCategory()) == 1.0) || nsr_native.NSR_GlobalValue(nsr_ids.G_WL_HoldNotoriety()) < 30.0
        return
    endif
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if a && !a.IsDead() && !a.IsInCombat() && !_react.HasSlot(a) && a.GetDistance(_player) < 1000.0 && IsMerchant(a)
            if nsr_util.Cooldown(a, "NSR_ShopWatchCD", 120.0)
                _react.Request(a, _player, _react.MODE_KEEPEYE, 20.0, _react.TAG_SHOP)
                if nsr_native.NSR_Debug()
                    nsr_util.Log("Merchant " + a + " watches a known thief")
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function ArmedBackAway(Actor[] akNear)
    if !_player.IsWeaponDrawn()
        return
    endif
    if !(nsr_native.NSR_GlobalValue(nsr_ids.G_WL_HoldCategory()) == 0.0) || nsr_native.NSR_GlobalValue(nsr_ids.G_WL_HoldNotoriety()) < 30.0
        return
    endif
    int acted = 0
    int i = 0
    while akNear && i < akNear.Length && acted < 2
        Actor a = akNear[i]
        if Civ(a) && !_react.HasSlot(a) && a.GetDistance(_player) < 500.0
            if nsr_util.Cooldown(a, "NSR_ArmedCD", 60.0) && _react.Request(a, _player, _react.MODE_BACKAWAY, 5.0, _react.TAG_ARMED)
                acted = acted + 1
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function KidsBlurt(Actor[] akNear)
    int i = 0
    while akNear && i < akNear.Length
        Actor kid = akNear[i]
        if kid && kid(kid) && !kid.IsDead() && !kid.IsInCombat() && kid.GetDistance(_player) < 900.0
            if kid.GetFactionRank(_facWLCrime) >= 0 && kid.GetFactionRank(_facWLID) == 0 && kid.GetFactionRank(_facWLState) == 0
                if nsr_util.Cooldown(kid, "NSR_BlurtCD", 1800.0)
                    kid.Say(_tpKidBlurt, None, false)
                    Crowd(kid, _tpKidBlurt, Self.CROWD_SUSPECT, 900.0, None, true)
                    MaybeNSRAnim2(kid, Self.ANIM_POINT, Self.ANIM_STARTLE)
                    NearbyAnim(kid, 900.0, Self.ANIM_LOOKPOINT, Self.ANIM_GASP, Self.ANIM_CHIN, 2)
                    bool rumor = nsr_native.NSR_ChildBlurted(kid)
                    if nsr_native.NSR_Debug()
                        nsr_util.Log("Child " + kid + " blurted it out (new rumor: " + rumor + ")")
                    endif
                    int looked = 0
                    int j = 0
                    while j < akNear.Length && looked < 3
                        Actor a = akNear[j]
                        if a && !(a == kid) && !kid(a) && Civ(a) && !_react.HasSlot(a) && a.GetDistance(kid) < 800.0
                            if _react.Request(a, _player, _react.MODE_KEEPEYE, 5.0, _react.TAG_WITNESS)
                                looked = looked + 1
                            endif
                        endif
                        j = j + 1
                    endwhile
                    return
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function HuntersInTown(Actor[] akHunters, Actor[] akNear, float Now)
    Actor hunter
    if Now < _inTownReadyAt || !InSettlement(_player)
        return
    endif
    Actor intruder = None
    int h = 0
    while h < akHunters.Length && !intruder
        hunter = akHunters[h]
        if hunter && !hunter.IsDead() && hunter.GetDistance(_player) < 4000.0 && InSettlement(hunter)
            intruder = hunter
        endif
        h = h + 1
    endwhile
    if !intruder
        return
    endif
    _inTownReadyAt = Now + 60.0
    nsr_util.SetValue(nsr_ids.G_WL_SpottedKind(), nsr_native.NSR_GetHunterKind(intruder))
    Actor shouter = NearestCivilian(akNear, intruder)
    if shouter
        shouter.Say(_tpInTown, None, false)
        Crowd(shouter, _tpInTown, Self.CROWD_ALARM, 2500.0, intruder, false)
        MaybeNSRAnim3(shouter, Self.ANIM_POINT, Self.ANIM_STARTLE, Self.ANIM_HANDSUP)
    endif
    int guards = 0
    int i = 0
    while akNear && i < akNear.Length && guards < 3
        Actor g = akNear[i]
        if g && g.IsGuard() && !g.IsDead() && !g.IsInCombat() && g.GetDistance(intruder) < 3000.0
            g.StartCombat(intruder)
            guards = guards + 1
        endif
        i = i + 1
    endwhile
    SendToShelter(akNear, 5, 120.0, _react.TAG_HUNTERS)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Hunter " + intruder + " came into town: " + guards + " guards respond, townsfolk take cover")
    endif
EndFunction

Function DiscoverBodies()
    Actor[] bodies = nsr_native.NSR_GetUndiscoveredBodies(6000.0)
    int b = 0
    while bodies && b < bodies.Length
        Actor body = bodies[b]
        Actor[] near = Scan(body, 1500.0)
        int i = 0
        while near && i < near.Length
            Actor a = near[i]
            if a && !(a == _player) && !a.IsDead() && !a.IsInCombat() && !a.IsPlayerTeammate() && Hum(a) && a.HasLOS(body) && !nsr_native.NSR_IsWitnessBusy(a)
                if nsr_native.NSR_BodyDiscovered(body, a)
                    a.Say(_tpBodyFound, None, false)
                    Crowd(a, _tpBodyFound, Self.CROWD_GRISLY, 1500.0, body, false)
                    MaybeNSRAnim3(a, Self.ANIM_STARTLE, Self.ANIM_GASP, Self.ANIM_HEART)
                    Beat(a, Self.ANIM_FACETOUCH, 0.4)
                    NearbyAnim(a, 1200.0, Self.ANIM_LOOKPOINT, Self.ANIM_GASP, Self.ANIM_HEADSHAKE, 2)
                    if a.IsGuard()
                        _react.Request(a, body, _react.MODE_KEEPEYE, 15.0, _react.TAG_BODY)
                    else
                        _react.Request(a, body, _react.MODE_FLEE, 8.0, _react.TAG_BODY)
                    endif
                    int looked = 0
                    int j = 0
                    while j < near.Length && looked < 3
                        Actor o = near[j]
                        if o && !(o == a) && Civ(o) && !_react.HasSlot(o) && o.GetDistance(body) < 1200.0
                            if _react.Request(o, body, _react.MODE_KEEPEYE, 8.0, _react.TAG_BODY)
                                looked = looked + 1
                                Beat2(o, Self.ANIM_FACETOUCH, Self.ANIM_ARMRUB, 0.2)
                            endif
                        endif
                        j = j + 1
                    endwhile
                    if nsr_native.NSR_Debug()
                        nsr_util.Log("Body " + body + " found by " + a)
                    endif
                    return
                endif
            endif
            i = i + 1
        endwhile
        b = b + 1
    endwhile
EndFunction

Function Gossip(Actor[] akNear, float Now)
    if Now < _gossipReadyAt || _gossipListener
        return
    endif
    int i = 0
    while akNear && i < akNear.Length
        Actor teller = akNear[i]
        if Civ(teller) && !_react.HasSlot(teller) && teller.GetDistance(_player) < 1500.0
            if teller.GetFactionRank(_facWLCrime) >= 0 || teller.GetFactionRank(_facWLHeardCrime) >= 0
                Actor listener = GossipPartner(akNear, teller)
                if listener && nsr_native.NSR_GossipNearby(teller, listener) >= 0
                    _gossipReadyAt = Now + 90.0
                    _react.Request(teller, listener, _react.MODE_HOLD, 8.0, _react.TAG_GOSSIP)
                    _react.Request(listener, teller, _react.MODE_HOLD, 8.0, _react.TAG_GOSSIP)
                    teller.SetLookAt(listener, false)
                    listener.SetLookAt(teller, false)
                    teller.Say(_tpGossipTell, None, false)
                    MaybeNSRAnim2(teller, Self.ANIM_WHISPER, Self.ANIM_BECKON)
                    Beat2(teller, Self.ANIM_LIPTOUCH, Self.ANIM_COMEHERE, 0.3)
                    _gossipListener = listener
                    _gossipHearAt = Now + 3.5
                    if nsr_native.NSR_Debug()
                        nsr_util.Log("Gossip: " + teller + " tells " + listener)
                    endif
                    return
                endif
            endif
        endif
        i = i + 1
    endwhile
    _gossipReadyAt = Now + 20.0
EndFunction

Actor Function GossipPartner(Actor[] akNear, Actor akTeller)
    int i = 0
    while i < akNear.Length
        Actor a = akNear[i]
        if a && !(a == akTeller) && !kid(a) && Civ(a) && !_react.HasSlot(a) && a.GetDistance(akTeller) < 500.0
            return a
        endif
        i = i + 1
    endwhile
    return None
EndFunction

Function GossipReply()
    Actor listener = _gossipListener
    _gossipListener = None
    if listener && !listener.IsDead() && !listener.IsInCombat()
        listener.Say(_tpGossipHear, None, false)
        MaybeNSRAnim4(listener, Self.ANIM_WHISPER, Self.ANIM_GASP, Self.ANIM_HEADSHAKE, Self.ANIM_CHIN)
        Beat2(listener, Self.ANIM_FACETOUCH, Self.ANIM_LEANIN, 0.35)
    endif
EndFunction

Event OnPlayerKilled(string asEventName, string asStrArg, float afNumArg, Form akSender)
    _scentAt = Days()
EndEvent

Function TrackScent()
    float Days
    Days = Days()
    if Days - _scentAt < 0.25 && nsr_native.NSR_GetSubmergeLevel(_player) > 0.5
        _scentAt = -100.0
        if nsr_native.NSR_Debug()
            nsr_util.Log("The water washed the smell of death off")
        endif
    endif
    bool on = Days - _scentAt < 0.25
    if !(on == _scentOn)
        _scentOn = on
        nsr_util.SetValue(nsr_ids.G_WL_ScentActive(), (on as float))
    endif
EndFunction

Function DogsSmellDeath(Actor[] akNear)
    int i = 0
    while akNear && i < akNear.Length
        Actor dog = akNear[i]
        if dog && !dog.IsDead() && !dog.IsInCombat() && !dog.IsPlayerTeammate() && _flDogs.HasForm(dog.GetRace()) && dog.GetDistance(_player) < 1200.0
            if nsr_util.Cooldown(dog, "NSR_ScentCD", 60.0)
                dog.SetLookAt(_player, false)
                dog.PlayIdle(_idleDogBark)
                _sndDogBark.Play(dog)
                _react.Request(dog, _player, _react.MODE_KEEPEYE, 10.0, _react.TAG_SCENT)
                int guards = 0
                int j = 0
                while j < akNear.Length && guards < 2
                    Actor g = akNear[j]
                    if g && g.IsGuard() && !g.IsDead() && !g.IsInCombat() && !_react.HasSlot(g) && g.GetDistance(dog) < 1500.0
                        if _react.Request(g, _player, _react.MODE_KEEPEYE, 12.0, _react.TAG_SCENT)
                            guards = guards + 1
                        endif
                    endif
                    j = j + 1
                endwhile
                if nsr_native.NSR_Debug()
                    nsr_util.Log("Dog " + dog + " smells death on the player (" + guards + " guards look over)")
                endif
                return
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function HeroKids(Actor[] akNear)
    int worn = (nsr_native.NSR_GlobalValue(nsr_ids.G_WL_PlayerOutfit()) as int)
    if worn < 0
        return
    endif
    int came = 0
    int i = 0
    while akNear && i < akNear.Length && came < 3
        Actor kid = akNear[i]
        if kid && kid(kid) && !kid.IsDead() && !kid.IsInCombat() && !_react.HasSlot(kid) && kid.GetDistance(_player) < 1500.0
            if kid.GetFactionRank(_facWLHeroOutfit) == worn && nsr_util.Cooldown(kid, "NSR_HeroCD", 600.0)
                if _react.Request(kid, _player, _react.MODE_SHELTER, 20.0, _react.TAG_HERO)
                    came = came + 1
                    if nsr_native.NSR_Debug()
                        nsr_util.Log("Child " + kid + " recognises the hero's outfit (" + worn + ")")
                    endif
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function Mourners(Actor[] akNear)
    float hour = utility.GetCurrentGameTime()
    hour = (hour - math.Floor(hour)) * 24.0
    if hour < 8.0 || hour >= 20.0
        return
    endif
    int went = 0
    int i = 0
    while akNear && i < akNear.Length && went < 2
        Actor a = akNear[i]
        if a && a.GetFactionRank(_facWLMourner) >= 0 && Civ(a) && !_react.HasSlot(a)
            if nsr_util.Cooldown(a, "NSR_MournCD", 1800.0)
                Actor body = nsr_native.NSR_GetMournedBody(a)
                if body && a.GetDistance(body) < 4000.0 && _react.Request(a, body, _react.MODE_SHELTER, 90.0, _react.TAG_MOURN)
                    went = went + 1
                    if nsr_native.NSR_Debug()
                        nsr_util.Log(a + " goes to mourn over " + body)
                    endif
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function TellLegend(Actor[] akNear, float Now)
    if Now < _legendReadyAt || _legendElder || _legendKid
        return
    endif
    _legendReadyAt = Now + 60.0
    int i = 0
    while akNear && i < akNear.Length
        Actor elder = akNear[i]
        if elder && elder.GetFactionRank(_facWLRenown) >= 0 && Civ(elder) && !_react.HasSlot(elder) && elder.GetDistance(_player) < 2000.0 && nsr_native.NSR_IsElder(elder)
            Actor[] kids = NewArr_Actor3()
            int n = 0
            Actor kid = None
            int j = 0
            while j < akNear.Length && n < 3
                Actor a = akNear[j]
                if a && !(a == elder) && Civ(a) && !_react.HasSlot(a) && a.GetDistance(elder) < 1500.0 && !nsr_native.NSR_IsElder(a)
                    kids[n] = a
                    n = n + 1
                    if !kid && kid(a)
                        kid = a
                    endif
                endif
                j = j + 1
            endwhile
            if n > 0 && nsr_native.NSR_TellLegend(elder, kids) >= 0
                _legendReadyAt = Now + 600.0
                _react.Request(elder, kids[0], _react.MODE_HOLD, 25.0, _react.TAG_LEGEND)
                int k = 0
                while k < n
                    _react.Request(kids[k], elder, _react.MODE_SHELTER, 25.0, _react.TAG_LEGEND)
                    k = k + 1
                endwhile
                MaybeNSRAnim3(elder, Self.ANIM_BECKON, Self.ANIM_WAVE, Self.ANIM_OPENPALMS)
                Beat(elder, Self.ANIM_COMEHERE, 0.3)
                _legendElder = elder
                _legendKid = kid
                _legendTellAt = Now + 6.0
                _legendReactAt = Now + 11.0
                if nsr_native.NSR_Debug()
                    nsr_util.Log("Elder " + elder + " tells " + n + " listeners about the player")
                endif
                return
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function LegendLines(float Now)
    if _legendElder && Now >= _legendTellAt
        Actor elder = _legendElder
        _legendElder = None
        if !elder.IsDead() && !elder.IsInCombat()
            elder.Say(_tpLegendTell, None, false)
            PostureHint(elder, 8, 30.0)
            MaybeNSRAnim3(elder, Self.ANIM_WHISPER, Self.ANIM_HEART, Self.ANIM_OPENPALMS)
            nsr_native.NSR_FaceNear(elder, 700.0, Self.FACE_SURPRISE, Self.FACE_HAPPY, 0.6)
        endif
    endif
    if _legendKid && !_legendElder && Now >= _legendReactAt
        Actor kid = _legendKid
        _legendKid = None
        if !kid.IsDead() && !kid.IsInCombat()
            Beat2(kid, Self.ANIM_LEANIN, Self.ANIM_HEADTILT, 0.35)
            kid.Say(_tpLegendReact, None, false)
            MaybeNSRAnim3(kid, Self.ANIM_STARTLE, Self.ANIM_SCRATCH, Self.ANIM_CHIN)
        endif
    endif
EndFunction

Event OnPackParley(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor lead = (akSender as Actor)
    if !_witnessLinked || !lead || lead.IsDead()
        return
    endif
    _parleyLead = lead
    _parleyAskAt = Now() + 2.5
    _parleyResolveAt = 0.0
    lead.SetLookAt(_player, false)
    lead.Say(_tpParleyOffer, None, false)
    MaybeNSRAnim3(lead, Self.ANIM_HIPS, Self.ANIM_ARMSCROSSED, Self.ANIM_HILT)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Parley: " + lead + " offers terms")
    endif
EndEvent

Event OnParleyEnded(string asEventName, string asStrArg, float afNumArg, Form akSender)
    _parleyLead = None
    _parleyResolveAt = 0.0
EndEvent

Function ParleyTick(float Now)
    Actor lead = _parleyLead
    if _parleyResolveAt > 0.0
        if Now >= _parleyResolveAt
            _parleyResolveAt = 0.0
            _parleyLead = None
            GetOwningQuest().SendModEvent("NSR_ParleyResolved", "Bandit", _parleyOutcome)
        endif
        return
    endif
    if Now < _parleyAskAt
        return
    endif
    _parleyAskAt = Now + 100000.0
    if lead.IsDead() || _player.IsDead()
        return
    endif
    int choice = _msgParley.Show(0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)
    int result = 3
    _parleyOutcome = 2
    if choice == 0
        if _player.GetItemCount(_gold) >= 500
            _player.RemoveItem(_gold, 500, false, lead)
            result = 0
            _parleyOutcome = 0
        else
            result = 4
        endif
    elseif choice == 1
        if nsr_native.NSR_ParleyIntimidate(lead)
            result = 1
            _parleyOutcome = 1
        else
            result = 2
        endif
    endif
    nsr_util.SetValue(nsr_ids.G_WL_ParleyResult(), result)
    if !lead.IsDead()
        lead.Say(_tpParleyReply, None, false)
        if result == 0
            MaybeNSRAnim2(lead, Self.ANIM_NOD, Self.ANIM_DISMISS)
        elseif result == 1
            MaybeNSRAnim3(lead, Self.ANIM_HANDSUP, Self.ANIM_SIGH, Self.ANIM_GLANCE)
        endif
    endif
    _parleyResolveAt = Now() + 3.0
    if nsr_native.NSR_Debug()
        nsr_util.Log("Parley: choice " + choice + " -> result " + result)
    endif
EndFunction

Event OnUndeadRise(string asEventName, string asStrArg, float afNumArg, Form akSender)
    ObjectReference grave = (akSender as ObjectReference)
    if !_witnessLinked || !grave
        return
    endif
    RequestAround(grave, 2500.0, _react.MODE_FLEE, 30.0, _react.TAG_UNDEAD, false)
    Actor screamer = NearestCivilian(Scan(grave, 2500.0), grave)
    if screamer
        screamer.Say(_tpUndeadRise, None, false)
        Crowd(screamer, _tpUndeadRise, Self.CROWD_ALARM, 2500.0, grave, false)
        MaybeNSRAnim3(screamer, Self.ANIM_STARTLE, Self.ANIM_GASP, Self.ANIM_POINT)
    endif
    _undeadRoseAt = Days()
    _undeadRoseLoc = grave.GetCurrentLocation()
    if nsr_native.NSR_Debug()
        nsr_util.Log("The dead rise near " + grave)
    endif
EndEvent

Function TrackUndeadRose()
    bool on = Days() - _undeadRoseAt < 1.0 && _undeadRoseLoc && _player.IsInLocation(_undeadRoseLoc)
    if !(on == _undeadOn)
        _undeadOn = on
        nsr_util.SetValue(nsr_ids.G_WL_UndeadRose(), (on as float))
    endif
EndFunction

Function DragonOverTown(Actor[] akNear, float Now)
    Actor dragon = None
    if !PlayerInside() && InSettlement(_player)
        Actor[] hunters = nsr_native.NSR_GetNearbyHunters(8000.0)
        int h = 0
        while hunters && h < hunters.Length && !dragon
            Actor a = hunters[h]
            if a && !a.IsDead() && nsr_native.NSR_GetHunterKind(a) == 0
                dragon = a
            endif
            h = h + 1
        endwhile
    endif
    bool on = !(dragon == None)
    if !(on == _dragonOn)
        _dragonOn = on
        nsr_util.SetValue(nsr_ids.G_WL_DragonOverTown(), (on as float))
        if nsr_native.NSR_Debug()
            nsr_util.Log("Dragon over the town: " + on)
        endif
    endif
    if !on
        return
    endif
    if Now >= _dragonShelterAt
        _dragonShelterAt = Now + 45.0
        SendToShelter(akNear, 8, 120.0, _react.TAG_HUNTERS)
    endif
    if Now >= _dragonGuardAt
        _dragonGuardAt = Now + utility.RandomFloat(15.0, 30.0)
        Actor caller = None
        float best = 3000.0
        int i = 0
        while akNear && i < akNear.Length
            Actor g = akNear[i]
            if g && g.IsGuard() && !g.IsDead() && g.GetDistance(_player) < best
                caller = g
                best = g.GetDistance(_player)
            endif
            i = i + 1
        endwhile
        if caller
            float dh = Days()
            dh = (dh - math.Floor(dh)) * 24.0
            if dh >= 7.0 && dh < 19.0
                MaybeNSRAnim3(caller, Self.ANIM_SHADEEYES, Self.ANIM_SKY, Self.ANIM_POINT)
            else
                MaybeNSRAnim3(caller, Self.ANIM_POINT, Self.ANIM_BECKON, Self.ANIM_HILT)
            endif
            caller.Say(_tpDragonGuard, None, false)
            Crowd(caller, _tpDragonGuard, Self.CROWD_ALARM, 3000.0, dragon, true)
        endif
    endif
EndFunction

Function Round2Setup()
    _tpShout = (nsr_util.F(nsr_ids.V2_ShoutTopic()) as Topic)
    _tpSwim = (nsr_util.F(nsr_ids.V2_SwimTopic()) as Topic)
    _tpThrone = (nsr_util.F(nsr_ids.V2_ThroneTopic()) as Topic)
    _tpBones = (nsr_util.F(nsr_ids.V2_DragonBonesTopic()) as Topic)
    _tpDovahkiin = (nsr_util.F(nsr_ids.V2_DovahkiinTopic()) as Topic)
    _flThrones = (nsr_util.F(nsr_ids.FL_Thrones()) as FormList)
    _facHousecarl = (nsr_util.V(nsr_ids.V_JobHousecarlFaction()) as Faction)
    _facJarl = (nsr_util.V(nsr_ids.V_JobJarlFaction()) as Faction)
    _facSteward = (nsr_util.V(nsr_ids.V_JobStewardFaction()) as Faction)
    _facWizard = (nsr_util.V(nsr_ids.V_JobCourtWizardFaction()) as Faction)
    _idleCheer = (nsr_util.V(nsr_ids.V_IdleCivilWarCheer()) as Idle)
    _idleSaluteV2 = (nsr_util.V(nsr_ids.V_IdleSalute()) as Idle)
    _idlePoint = (nsr_util.V(nsr_ids.V_IdlePointFar_01()) as Idle)
    if !_crowd
        _crowd = NewArr_Actor5()
    endif
    _lastSouls = _player.GetActorValue("DragonSouls")
    _flMaterials = (nsr_util.F(nsr_ids.FL_ArmorMaterials()) as FormList)
    _locPale = (nsr_util.V(nsr_ids.V_PaleHoldLocation()) as Location)
    _locWinterhold = (nsr_util.V(nsr_ids.V_WinterholdHoldLocation()) as Location)
    _locEastmarch = (nsr_util.V(nsr_ids.V_EastmarchHoldLocation()) as Location)
    _facMages = NewArr_Faction3()
    _facMages[0] = (nsr_util.V(nsr_ids.V_CollegeofWinterholdFaction()) as Faction)
    _facMages[1] = (nsr_util.V(nsr_ids.V_JobCourtWizardFaction()) as Faction)
    _facMages[2] = (nsr_util.V(nsr_ids.V_JobSpellFaction()) as Faction)
    _wetUntil = 0.0
    _mismatchReadyAt = 0.0
    _glowReadyAt = 0.0
    _shoutReadyAt = 0.0
    _swimReadyAt = 0.0
    _throneStep = -1
    _throneSpeaker = None
    _crowdCenter = None
    _crowdCount = 0
    _bonesDragon = None
    _tpSneak = (nsr_util.F(nsr_ids.V2_SneakTopic()) as Topic)
    _tpEat = (nsr_util.F(nsr_ids.V2_EatTopic()) as Topic)
    _tpLitter = (nsr_util.F(nsr_ids.V2_LitterTopic()) as Topic)
    _flJunkFood = (nsr_util.F(nsr_ids.FL_JunkFood()) as FormList)
    _flJunkClutter = (nsr_util.F(nsr_ids.FL_JunkClutter()) as FormList)
    _kwFoodRaw = (nsr_util.V(nsr_ids.V_VendorItemFoodRaw()) as Keyword)
    _facBeggar = (nsr_util.V(nsr_ids.V_FavorJobsBeggarsFaction()) as Faction)
    _sneakReadyAt = 0.0
    _eatCount = 0
    _eatReadyAt = 0.0
    _hoardCheckAt = 0.0
    _dropCount = 0
    _litterReadyAt = 0.0
    _litterRef = None
    _litterBeggar = None
    _flAurora = (nsr_util.F(nsr_ids.FL_AuroraWeathers()) as FormList)
    _flFog = (nsr_util.F(nsr_ids.FL_FogWeathers()) as FormList)
    _flFires = (nsr_util.F(nsr_ids.FL_OutdoorFires()) as FormList)
    _idleWarmArms = (nsr_util.V(nsr_ids.V_IdleWarmArms()) as Idle)
    _idleLookFar = (nsr_util.V(nsr_ids.V_IdleLookFar()) as Idle)
    _idleApplaud = (nsr_util.V(nsr_ids.V_IdleApplaud2()) as Idle)
    _gGameDay = (nsr_util.V(nsr_ids.V_GameDay()) as GlobalVariable)
    _gGameMonth = (nsr_util.V(nsr_ids.V_GameMonth()) as GlobalVariable)
    if !_skyWatchers
        _skyWatchers = NewArr_Actor4()
    endif
    _skyWatchUntil = 0.0
    _fogNextAt = 0.0
    _coldNextAt = 0.0
    _innCheerAt = 0.0
    _tpMarket = (nsr_util.F(nsr_ids.V2_MarketCallTopic()) as Topic)
    _tpHaggle = (nsr_util.F(nsr_ids.V2_HaggleTopic()) as Topic)
    _tpClosing = (nsr_util.F(nsr_ids.V2_ClosingTopic()) as Topic)
    _tpClosingReply = (nsr_util.F(nsr_ids.V2_ClosingReplyTopic()) as Topic)
    _tpPickpocket = (nsr_util.F(nsr_ids.V2_PickpocketTopic()) as Topic)
    _tpKidGames = (nsr_util.F(nsr_ids.V2_KidGamesTopic()) as Topic)
    _tpDrill = (nsr_util.F(nsr_ids.V2_DrillTopic()) as Topic)
    _flDummies = (nsr_util.F(nsr_ids.FL_TrainingDummies()) as FormList)
    _facVendor = (nsr_util.V(nsr_ids.V_JobStreetVendorFaction()) as Faction)
    _facMerchant = (nsr_util.V(nsr_ids.V_JobMerchantFaction()) as Faction)
    _facDrunk = (nsr_util.V(nsr_ids.V_FavorJobsDrunksFaction()) as Faction)
    _facThief = (nsr_util.F(nsr_ids.V2_PickpocketFaction()) as Faction)
    _haggler = None
    _thief = None
    _driller1 = None
    _driller2 = None
    _drillUntil = 0.0
    _horseParkedSince = 0.0
    _tpCleanup = (nsr_util.F(nsr_ids.V2_CleanupTopic()) as Topic)
    _tpRites = (nsr_util.F(nsr_ids.V2_BodyRitesTopic()) as Topic)
    _facShaken = (nsr_util.F(nsr_ids.V2_ShakenFaction()) as Faction)
    _facPriestV2 = (nsr_util.V(nsr_ids.V_JobPriestFaction()) as Faction)
    _idleSweep = (nsr_util.V(nsr_ids.V_IdleLooseSweepingStart()) as Idle)
    _idleStopLoose = (nsr_util.V(nsr_ids.V_IdleStop_Loose()) as Idle)
    _idleCower = (nsr_util.V(nsr_ids.V_IdleCowerEnter()) as Idle)
    _idleWipeBrow = (nsr_util.V(nsr_ids.V_IdleWipeBrow()) as Idle)
    _idlePray = (nsr_util.V(nsr_ids.V_IdlePray()) as Idle)
    _flBodyRaces = (nsr_util.F(nsr_ids.FL_BodyRaces()) as FormList)
    _tpStare = (nsr_util.F(nsr_ids.V2_StareTopic()) as Topic)
    _tpFollow = (nsr_util.F(nsr_ids.V2_FollowTopic()) as Topic)
    _tpSleepWake = (nsr_util.F(nsr_ids.V2_SleepWakeTopic()) as Topic)
    _tpAimed = (nsr_util.F(nsr_ids.V2_AimedAtTopic()) as Topic)
    _tpBump = (nsr_util.F(nsr_ids.V2_BumpTopic()) as Topic)
    _facSleepWatch = (nsr_util.F(nsr_ids.V2_SleepWatchFaction()) as Faction)
    _idleSurrender = (nsr_util.V(nsr_ids.V_IdleSurrender()) as Idle)
    _idleBedExit = (nsr_util.V(nsr_ids.V_BedQuickExit()) as Idle)
    _stareTarget = None
    _followTarget = None
    _sleeper = None
    RegisterForModEvent("NSR_PlayerBumped", "OnPlayerBumped")
    _tpEavesdrop = (nsr_util.F(nsr_ids.V2_EavesdropTopic()) as Topic)
    _tpRummage = (nsr_util.F(nsr_ids.V2_RummageTopic()) as Topic)
    _tpDiary = (nsr_util.F(nsr_ids.V2_DiaryTopic()) as Topic)
    _tpHarvest = (nsr_util.F(nsr_ids.V2_HarvestTopic()) as Topic)
    _tpPutDown = (nsr_util.F(nsr_ids.V2_PutDownTopic()) as Topic)
    _tpMyHat = (nsr_util.F(nsr_ids.V2_MyHatTopic()) as Topic)
    _facMyHat = (nsr_util.F(nsr_ids.V2_MyHatFaction()) as Faction)
    _flPrivateBooks = (nsr_util.F(nsr_ids.FL_PrivateBooks()) as FormList)
    _eavesA = None
    _grabRef = None
    _grabOwner = None
    RegisterForModEvent("NSR_NPCChatter", "OnNPCChatter")
    RegisterForMenu("ContainerMenu")
    RegisterForMenu("Book Menu")
    _tpMindMagic = (nsr_util.F(nsr_ids.V2_MindMagicTopic()) as Topic)
    _tpParalysis = (nsr_util.F(nsr_ids.V2_ParalysisTopic()) as Topic)
    _tpStatue = (nsr_util.F(nsr_ids.V2_StatueTopic()) as Topic)
    _tpBunny = (nsr_util.F(nsr_ids.V2_BunnyTopic()) as Topic)
    _facMindGossip = (nsr_util.F(nsr_ids.V2_MindGossipFaction()) as Faction)
    _facPlanted = (nsr_util.F(nsr_ids.V2_PlantedFaction()) as Faction)
    _facTalkSpam = (nsr_util.F(nsr_ids.V2_TalkSpamFaction()) as Faction)
    if !_jumps
        _jumps = NewArr_float5()
    endif
    _statueSince = Now()
    _statueStep = 0
    RegisterForModEvent("NSR_MindMagic", "OnMindMagic")
    RegisterForModEvent("NSR_Paralyzed", "OnParalyzed")
    RegisterForAnimationEvent(_player, "JumpUp")
    _tpToast = (nsr_util.F(nsr_ids.V2_ToastTopic()) as Topic)
    _tpSongAgain = (nsr_util.F(nsr_ids.V2_SongAgainTopic()) as Topic)
    _facBard = (nsr_util.V(nsr_ids.V_JobBardFaction()) as Faction)
    _flSongScenes = (nsr_util.F(nsr_ids.FL_BardSongScenes()) as FormList)
    _qRoad = (nsr_util.F(nsr_ids.V2_RoadQuest()) as Quest)
    _kwDungeon = (nsr_util.V(nsr_ids.V_LocTypeDungeon()) as Keyword)
    _kwClearable = (nsr_util.V(nsr_ids.V_LocTypeClearable()) as Keyword)
    if !_songFirst
        _songFirst = NewArr_float4()
        _songCount = NewArr_int4()
    endif
    _songNow = -1
    RegisterForModEvent("NSR_BuyRound", "OnBuyRound")
    _tpNoDogs = (nsr_util.F(nsr_ids.V2_NoDogsTopic()) as Topic)
    _tpWildlife = (nsr_util.F(nsr_ids.V2_WildlifeTopic()) as Topic)
    _tpRival = (nsr_util.F(nsr_ids.V2_RivalTopic()) as Topic)
    _facTrades = NewArr_Faction7()
    _facTrades[0] = (nsr_util.V(nsr_ids.V_JobBlacksmithFaction()) as Faction)
    _facTrades[1] = (nsr_util.V(nsr_ids.V_JobApothecaryFaction()) as Faction)
    _facTrades[2] = (nsr_util.V(nsr_ids.V_JobSpellFaction()) as Faction)
    _facTrades[3] = (nsr_util.V(nsr_ids.V_JobMerchantFaction()) as Faction)
    _facTrades[4] = (nsr_util.V(nsr_ids.V_JobStreetVendorFaction()) as Faction)
    _facTrades[5] = (nsr_util.V(nsr_ids.V_JobTailorFaction()) as Faction)
    _facTrades[6] = (nsr_util.V(nsr_ids.V_JobJewelerFaction()) as Faction)
    _critterBases = NewArr_Form5()
    _critterBases[0] = nsr_util.V(nsr_ids.V_EncDeer())
    _critterBases[1] = nsr_util.V(nsr_ids.V_EncFox())
    _critterBases[2] = nsr_util.V(nsr_ids.V_EncHare())
    _critterBases[3] = nsr_util.V(nsr_ids.V_EncMudcrabMedium())
    _critterBases[4] = nsr_util.V(nsr_ids.V_EncGoatWild())
    _wildNextAt = Now() + 300.0
    _facAnim = (nsr_util.F(nsr_ids.AnimFaction()) as Faction)
    if !_animActors || !(_animActors.Length == 16)
        AnimClearAll()
        _animActors = NewArr_Actor16()
        _animUntil = NewArr_float16()
        _animKind = NewArr_int16()
    endif
    AnimClearAll()
    PendReset()
    BeatReset()
    if nsr_native.NSR_AnimAddonInstalled() && storageutil.GetIntValue(None, "NSR_AnimsDefaulted", 0) == 0
        storageutil.SetIntValue(None, "NSR_AnimsDefaulted", 1)
        nsr_util.SetValue(nsr_ids.G_CustomAnims(), 1.0)
    endif
    _tpBucket = (nsr_util.F(nsr_ids.V2_BucketTopic()) as Topic)
    _tpWaitAllNight = (nsr_util.F(nsr_ids.V2_WaitAllNightTopic()) as Topic)
    _tpFastTravel = (nsr_util.F(nsr_ids.V2_FastTravelTopic()) as Topic)
    _tpMaskAlone = (nsr_util.F(nsr_ids.V2_MaskAloneTopic()) as Topic)
    _tpMaskCaught = (nsr_util.F(nsr_ids.V2_MaskCaughtTopic()) as Topic)
    _tpSleepTalk = (nsr_util.F(nsr_ids.V2_SleepTalkTopic()) as Topic)
    _tpReunion = (nsr_util.F(nsr_ids.V2_ReunionTopic()) as Topic)
    Round4Setup()
    Round5Setup()
    Round6Setup()
    Round7Setup()
    _qName = (nsr_util.F(nsr_ids.V2_NameQuest()) as Quest)
    if _qName && !_qName.IsRunning()
        _qName.Start()
    endif
    _flHeadBuckets = (nsr_util.F(nsr_ids.FL_HeadBuckets()) as FormList)
    _facBucket = (nsr_util.F(nsr_ids.V2_BucketFaction()) as Faction)
    _facDream = (nsr_util.F(nsr_ids.V2_DreamFaction()) as Faction)
    _kwHouse = (nsr_util.V(nsr_ids.V_LocTypeHouse()) as Keyword)
    _kwDwelling = (nsr_util.V(nsr_ids.V_LocTypeDwelling()) as Keyword)
    _idleGive = (nsr_util.V(nsr_ids.V_IdleGive()) as Idle)
    _idleBowHead = (nsr_util.V(nsr_ids.V_IdleBowHeadAtGrave_02()) as Idle)
    _idleLaugh = (nsr_util.V(nsr_ids.V_IdleLaugh()) as Idle)
    _idleWave = (nsr_util.V(nsr_ids.V_IdleWave()) as Idle)
    _xMarker = nsr_util.V(nsr_ids.V_XMarker())
    _kwDreams = NewArr_Keyword15()
    _dreamKindOf = NewArr_int15()
    DreamKeyword(0, nsr_ids.V_LocTypeDragonLair(), 2)
    DreamKeyword(1, nsr_ids.V_LocTypeDragonPriestLair(), 1)
    DreamKeyword(2, nsr_ids.V_LocTypeVampireLair(), 7)
    DreamKeyword(3, nsr_ids.V_LocTypeHagravenNest(), 9)
    DreamKeyword(4, nsr_ids.V_LocTypeWarlockLair(), 9)
    DreamKeyword(5, nsr_ids.V_LocTypeDwarvenAutomatons(), 3)
    DreamKeyword(6, nsr_ids.V_LocTypeFalmerHive(), 6)
    DreamKeyword(7, nsr_ids.V_LocTypeDraugrCrypt(), 1)
    DreamKeyword(8, nsr_ids.V_LocTypeForswornCamp(), 5)
    DreamKeyword(9, nsr_ids.V_LocTypeBanditCamp(), 5)
    DreamKeyword(10, nsr_ids.V_LocTypeGiantCamp(), 5)
    DreamKeyword(11, nsr_ids.V_LocTypeMilitaryFort(), 5)
    DreamKeyword(12, nsr_ids.V_LocTypeMine(), 8)
    DreamKeyword(13, nsr_ids.V_LocTypeAnimalDen(), 4)
    DreamKeyword(14, nsr_ids.V_LocTypeSprigganGrove(), 4)
    if !_gazers
        _gazers = NewArr_Actor4()
        _gazeMarks = NewArr_ObjectReference4()
        _gazeEnd = NewArr_float4()
    endif
    _bucketHeld = None
    _p3Days = -1.0
    _livestockAt = 0.0
    _coinCheckAt = 0.0
    _dreamCheckAt = 0.0
    _bucketRef = None
    _bucketVictim = None
    _maskActor = None
    _reunionA = None
    _reunionB = None
    _coinGiver = None
    _coinBeggar = None
    int gz = 0
    while gz < 4
        _gazeEnd[gz] = 0.0
        gz = gz + 1
    endwhile
    if !_cowering
        _cowering = NewArr_Actor3()
    endif
    _fightOn = false
    _sweeper = None
    _sweepAt = 0.0
    _ritesPriest = None
    RegisterForModEvent("NSR_PlayerShout", "OnPlayerShout")
    RegisterForModEvent("NSR_DragonDied", "OnDragonDied")
EndFunction

bool Function V2On(int aiFeature, int aiCategory)
    return nsr_util.Enabled(aiCategory) && nsr_util.IsOn(aiFeature)
EndFunction

bool Function Bystander(Actor akActor)
    int b = TickBits(akActor)
    if b >= 0
        return b / 2 % 2 == 1
    endif
    return akActor && !(akActor == _player) && !akActor.IsDead() && !akActor.IsInCombat() && !akActor.IsPlayerTeammate() && !akActor.IsHostileToActor(_player) && nsr_util.IsHumanoid(akActor, _kwNPC)
EndFunction

Function TickSnapshot(Actor[] akNear)
    _tickLive = false
    _tickNear = akNear
    if akNear && akNear.Length > 0
        int[] bits = nsr_native.NSR_ClassifyActors(akNear, _player)
        if bits.Length == akNear.Length
            _tickBits = bits
            _tickLive = true
        endif
    endif
    _tickTown = InSettlementCheck(_player)
    _tickInside = _player.IsInInterior()
    _tickLoc = _player.GetCurrentLocation()
    _tickDays = utility.GetCurrentGameTime()
    _tickTownLive = true
EndFunction

Function TickDone()
    _tickLive = false
    _tickTownLive = false
EndFunction

int Function TickBits(Actor akActor)
    if !_tickLive || !akActor
        return -1
    endif
    int k = _tickNear.Find(akActor)
    if k < 0
        return -1
    endif
    return _tickBits[k]
EndFunction

bool Function Civ(Actor akActor)
    int b = TickBits(akActor)
    if b >= 0
        return b % 2 == 1
    endif
    return nsr_util.IsCivilian(akActor, _player, _kwNPC)
EndFunction

bool Function Hum(Actor akActor)
    int b = TickBits(akActor)
    if b >= 0
        return b / 4 % 2 == 1
    endif
    return nsr_util.IsHumanoid(akActor, _kwNPC)
EndFunction

bool Function kid(Actor akActor)
    int b = TickBits(akActor)
    if b >= 0
        return b / 8 % 2 == 1
    endif
    return akActor.IsChild()
EndFunction

Function Round2Tick(Actor[] akNear, float afNow)
    DragonSouls(afNow)
    Location hold = nsr_native.NSR_GetHoldLocation(_player)
    nsr_util.SetFlag(nsr_ids.G_V2_SoulHere(), hold && Days() - storageutil.GetFloatValue(hold, "NSR_V2_SoulDay", -100.0) < 1.0)
    SwimInTown(akNear, afNow)
    ThroneCheck(akNear, afNow)
    DragonBones(afNow)
    CrowdTick(afNow)
    HowYouLook(akNear, afNow)
    WhatYouDo(akNear, afNow)
    SkyAndCalendar(akNear, afNow)
    TownLife(akNear, afNow)
    AfterTheFight(akNear, afNow)
    PersonalSpace(akNear, afNow)
    TheirStuff(akNear, afNow)
    OddThings(akNear, afNow)
    InnAndRenown(akNear, afNow)
    AnimalsAndRivals(akNear, afNow)
    PartThree(akNear, afNow)
    PartFour(akNear, afNow)
EndFunction

Event OnPlayerShout(string asEventName, string asStrArg, float afNumArg, Form akSender)
    float Now
    if !V2On(nsr_ids.G_V2_Shout(), nsr_ids.G_MediumEnabled()) || _player.IsInCombat() || !InSettlement(_player)
        return
    endif
    int words = (afNumArg as int)
    Actor[] near = Scan(_player, 2500.0)
    Actor nearGuard = None
    Actor Civ = None
    float guardD = 2000.0
    float civD = 1500.0
    int fled = 0
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if Bystander(a)
            if !MaybeNSRAnim2(a, Self.ANIM_STARTLE, Self.ANIM_GASP)
                a.PlayIdle(_idleFlinch)
                Face(a, Self.FACE_FEAR, Self.FACE_SURPRISE, 1.0)
            endif
            float d = a.GetDistance(_player)
            if a.IsGuard()
                if d < guardD && a.HasLOS(_player)
                    nearGuard = a
                    guardD = d
                endif
            elseif (kid(a) || words >= 3) && d < 1500.0 && fled < 4 && !_react.HasSlot(a)
                if _react.Request(a, _player, _react.MODE_FLEE, 8.0, _react.TAG_SHOUT)
                    fled = fled + 1
                endif
            elseif d < civD && a.HasLOS(_player)
                Civ = a
                civD = d
            endif
        endif
        i = i + 1
    endwhile
    Now = Now()
    Actor speaker = nearGuard
    if !speaker
        speaker = Civ
    endif
    if speaker && Now >= _shoutReadyAt
        _shoutReadyAt = Now + 20.0
        nsr_util.SetValue(nsr_ids.G_V2_ShoutWords(), words)
        speaker.SetLookAt(_player, false)
        MaybeNSRAnim3(speaker, Self.ANIM_FINGERWAG, Self.ANIM_ARMSCROSSED, Self.ANIM_FIST)
        speaker.Say(_tpShout, None, false)
        Crowd(speaker, _tpShout, Self.CROWD_ALARM, 2000.0, None, false)
    endif
    if nsr_native.NSR_Debug()
        nsr_util.Log("Shout in town (" + words + " word(s)): " + fled + " ran, " + speaker + " speaks")
    endif
EndEvent

Function SwimInTown(Actor[] akNear, float afNow)
    if afNow < _swimReadyAt || !V2On(nsr_ids.G_V2_Swim(), nsr_ids.G_QuickFixesEnabled())
        return
    endif
    if !_player.IsSwimming() || PlayerInside() || !InSettlement(_player)
        return
    endif
    _swimReadyAt = afNow + 40.0
    int watching = 0
    Actor speaker = None
    float best = 2000.0
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if Bystander(a) && !_react.HasSlot(a)
            float d = a.GetDistance(_player)
            if d < 2000.0 && a.HasLOS(_player)
                if watching < 3 && _react.Request(a, _player, _react.MODE_KEEPEYE, 8.0, _react.TAG_SWIM)
                    watching = watching + 1
                endif
                if d < best
                    speaker = a
                    best = d
                endif
            endif
        endif
        i = i + 1
    endwhile
    if speaker
        MaybeNSRAnim3(speaker, Self.ANIM_HEADSHAKE, Self.ANIM_POINTLAUGH, Self.ANIM_SCRATCH)
        speaker.Say(_tpSwim, None, false)
        Crowd(speaker, _tpSwim, Self.CROWD_CURIOUS, 1500.0, None, false)
    endif
    if nsr_native.NSR_Debug()
        nsr_util.Log("Swimming in town: " + watching + " watch, " + speaker + " speaks")
    endif
EndFunction

Function ThroneCheck(Actor[] akNear, float afNow)
    if !_flThrones || !V2On(nsr_ids.G_V2_Throne(), nsr_ids.G_QuickFixesEnabled())
        return
    endif
    bool seated = _player.GetSitState() == 3 && !(game.FindClosestReferenceOfAnyTypeInListFromRef(_flThrones, _player, 100.0) == None)
    if !seated || _player.IsInFaction(_facJarl)
        _throneStep = -1
        _throneSpeaker = None
        return
    endif
    if _throneStep == 1 || _throneStep == 0 && afNow < _throneNextAt
        return
    endif
    if !_throneSpeaker || _throneSpeaker.IsDead() || _throneSpeaker.GetDistance(_player) > 3000.0
        _throneSpeaker = CourtSpeaker(akNear)
    endif
    if !_throneSpeaker
        return
    endif
    _throneStep = _throneStep + 1
    _throneNextAt = afNow + 25.0
    nsr_util.SetValue(nsr_ids.G_V2_ThroneStep(), _throneStep)
    _throneSpeaker.SetLookAt(_player, false)
    MaybeNSRAnim4(_throneSpeaker, Self.ANIM_GASP, Self.ANIM_HEADSHAKE, Self.ANIM_FINGERWAG, Self.ANIM_HIPS)
    _throneSpeaker.Say(_tpThrone, None, false)
    Crowd(_throneSpeaker, _tpThrone, Self.CROWD_SCANDAL, 2000.0, None, false)
    int watching = 0
    int i = 0
    while akNear && i < akNear.Length && watching < 3
        Actor a = akNear[i]
        if !(a == _throneSpeaker) && Bystander(a) && !_react.HasSlot(a) && a.GetDistance(_player) < 2000.0 && a.HasLOS(_player)
            if _react.Request(a, _player, _react.MODE_KEEPEYE, 25.0, _react.TAG_THRONE)
                watching = watching + 1
            endif
        endif
        i = i + 1
    endwhile
    if nsr_native.NSR_Debug()
        nsr_util.Log("On the Jarl's throne (step " + _throneStep + "): " + _throneSpeaker + " speaks, " + watching + " watch")
    endif
EndFunction

Actor Function CourtSpeaker(Actor[] akNear)
    Actor best = None
    int bestRank = 0
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if Bystander(a) && a.GetDistance(_player) < 3000.0 && a.HasLOS(_player)
            int rank = 1
            if a.IsInFaction(_facHousecarl)
                rank = 6
            elseif a.IsInFaction(_facJarl)
                rank = 5
            elseif a.IsInFaction(_facSteward)
                rank = 4
            elseif a.IsInFaction(_facWizard)
                rank = 3
            elseif a.IsGuard()
                rank = 2
            endif
            if rank > bestRank
                best = a
                bestRank = rank
            endif
        endif
        i = i + 1
    endwhile
    return best
EndFunction

Event OnDragonDied(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor dragon = (akSender as Actor)
    if !dragon || !V2On(nsr_ids.G_V2_DragonBones(), nsr_ids.G_TownLifeEnabled())
        return
    endif
    _bonesDragon = dragon
    _bonesAt = Now() + 90.0
    if nsr_native.NSR_Debug()
        nsr_util.Log("A dragon fell: " + dragon)
    endif
EndEvent

Function DragonBones(float afNow)
    if !_bonesDragon || afNow < _bonesAt || _crowdCenter
        return
    endif
    Actor dragon = _bonesDragon
    if afNow > _bonesAt + 600.0
        _bonesDragon = None
        return
    endif
    if !dragon.Is3DLoaded() || dragon.GetDistance(_player) > 8000.0
        return
    endif
    Actor[] around = Scan(dragon, 5000.0)
    int townsfolk = 0
    int i = 0
    while around && i < around.Length
        if Civ(around[i])
            townsfolk = townsfolk + 1
        endif
        i = i + 1
    endwhile
    if townsfolk < 2
        return
    endif
    _bonesDragon = None
    int n = Gather(dragon, around, 5, 180.0, _react.TAG_DRAGONBONES, _tpBones, 12.0, _idlePoint)
    i = 0
    bool watched = false
    while around && i < around.Length && !watched
        Actor g = around[i]
        if g && g.IsGuard() && Bystander(g) && !_react.HasSlot(g)
            watched = _react.Request(g, dragon, _react.MODE_KEEPEYE, 180.0, _react.TAG_DRAGONBONES)
        endif
        i = i + 1
    endwhile
    if nsr_native.NSR_Debug()
        nsr_util.Log(n + " townsfolk come to gawk at the dragon's bones")
    endif
EndFunction

Function DragonSouls(float afNow)
    float souls = _player.GetActorValue("DragonSouls")
    if souls <= _lastSouls
        _lastSouls = souls
        return
    endif
    _lastSouls = souls
    if !V2On(nsr_ids.G_V2_Dovahkiin(), nsr_ids.G_TownLifeEnabled())
        return
    endif
    Location hold = nsr_native.NSR_GetHoldLocation(_player)
    if hold
        storageutil.SetFloatValue(hold, "NSR_V2_SoulDay", Days())
    endif
    Actor[] around = Scan(_player, 4000.0)
    if _crowdCenter
        EndCrowd()
    endif
    int n = Gather(_player, around, 5, 60.0, _react.TAG_DOVAHKIIN, _tpDovahkiin, 5.0, _idleCheer)
    int saluted = 0
    int i = 0
    while around && i < around.Length && saluted < 2
        Actor g = around[i]
        if g && g.IsGuard() && Bystander(g) && !_react.HasSlot(g) && g.GetDistance(_player) < 2500.0 && g.HasLOS(_player)
            if _react.Request(g, _player, _react.MODE_KEEPEYE, 10.0, _react.TAG_DOVAHKIIN)
                g.PlayIdle(_idleSaluteV2)
                saluted = saluted + 1
            endif
        endif
        i = i + 1
    endwhile
    if _bonesDragon && _bonesAt < afNow + 70.0
        _bonesAt = afNow + 70.0
    endif
    if nsr_native.NSR_Debug()
        nsr_util.Log("Dragon soul taken: " + n + " gather to chant, " + saluted + " guards salute")
    endif
EndFunction

int Function Gather(ObjectReference akCenter, Actor[] akAround, int aiMax, float afSeconds, int aiTag, Topic akTopic, float afInterval, Idle akIdle)
    int n = 0
    int i = 0
    while akAround && i < akAround.Length && n < aiMax && n < 5 && _react.FreeSlots() > 2
        Actor a = akAround[i]
        if !(a == akCenter) && Civ(a) && !a.IsInInterior() && !_react.HasSlot(a)
            if _react.Request(a, akCenter, _react.MODE_SHELTER, afSeconds, aiTag)
                _crowd[n] = a
                n = n + 1
            endif
        endif
        i = i + 1
    endwhile
    if n > 0
        _crowdCount = n
        _crowdCenter = akCenter
        _crowdUntil = Now() + afSeconds
        _crowdNextAt = Now() + 8.0
        _crowdInterval = afInterval
        _crowdTopic = akTopic
        _crowdIdle = akIdle
    endif
    return n
EndFunction

Function CrowdTick(float afNow)
    if !_crowdCenter
        return
    endif
    if afNow >= _crowdUntil
        EndCrowd()
        return
    endif
    if afNow < _crowdNextAt || _crowdCount <= 0
        return
    endif
    _crowdNextAt = afNow + _crowdInterval
    int Start = utility.RandomInt(0, _crowdCount - 1)
    int k = 0
    while k < _crowdCount
        Actor a = _crowd[(Start + k) % _crowdCount]
        if a && !a.IsDead() && !a.IsInCombat() && a.GetDistance(_crowdCenter) < 1200.0
            if _crowdIdle && utility.RandomInt(0, 1) == 0
                a.PlayIdle(_crowdIdle)
            else
                MaybeNSRAnim4(a, Self.ANIM_POINT, Self.ANIM_LOOKPOINT, Self.ANIM_WAVE, Self.ANIM_POINTLAUGH)
            endif
            a.Say(_crowdTopic, None, false)
            return
        endif
        k = k + 1
    endwhile
EndFunction

Function EndCrowd()
    _crowdCenter = None
    _crowdCount = 0
    int i = 0
    while i < 5
        _crowd[i] = None
        i = i + 1
    endwhile
EndFunction

Function HowYouLook(Actor[] akNear, float afNow)
    int cl = nsr_ids.G_ClothingEnabled()
    bool outdoors = !PlayerInside()
    weather sky = weather.GetCurrentWeather()
    int skyKind = -1
    if sky
        skyKind = sky.GetClassification()
    endif
    bool cold = false
    if V2On(nsr_ids.G_V2_Barefoot(), cl) && outdoors && !_player.GetWornForm(128)
        cold = skyKind == 3 || _player.IsInLocation(_locPale) || _player.IsInLocation(_locWinterhold) || _player.IsInLocation(_locEastmarch)
    endif
    nsr_util.SetFlag(nsr_ids.G_V2_IsBarefootCold(), cold)
    if afNow >= _mismatchReadyAt
        _mismatchReadyAt = afNow + 30.0
        nsr_util.SetFlag(nsr_ids.G_V2_IsMismatched(), V2On(nsr_ids.G_V2_Mismatch(), cl) && ArmorMaterials() >= 3)
    endif
    if _player.IsSwimming() || outdoors && skyKind == 2
        _wetUntil = afNow + 180.0
    endif
    nsr_util.SetFlag(nsr_ids.G_V2_IsWet(), V2On(nsr_ids.G_V2_Wet(), cl) && !outdoors && afNow < _wetUntil)
    bool glowing = V2On(nsr_ids.G_V2_Glow(), cl) && _player.IsWeaponDrawn() && WeaponGlows()
    nsr_util.SetFlag(nsr_ids.G_V2_IsGlowing(), glowing)
    if glowing && afNow >= _glowReadyAt && InSettlement(_player)
        _glowReadyAt = afNow + 20.0
        GlowReactions(akNear)
    endif
EndFunction

int Function ArmorMaterials()
    if !_flMaterials
        return 0
    endif
    Form[] pieces = NewArr_Form5()
    pieces[0] = _player.GetWornForm(1)
    pieces[1] = _player.GetWornForm(4)
    pieces[2] = _player.GetWornForm(8)
    pieces[3] = _player.GetWornForm(128)
    pieces[4] = _player.GetWornForm(512)
    int found = 0
    int m = _flMaterials.GetSize() - 1
    while m >= 0
        Keyword material = (_flMaterials.GetAt(m) as Keyword)
        int p = 0
        bool worn = false
        while material && p < 5 && !worn
            worn = pieces[p] && pieces[p].HasKeyword(material)
            p = p + 1
        endwhile
        if worn
            found = found + 1
        endif
        m = m - 1
    endwhile
    return found
EndFunction

bool Function WeaponGlows()
    int hand = 0
    while hand < 2
        weapon w = _player.GetEquippedWeapon(hand == 0)
        if w && (w.GetEnchantment() || wornobject.GetEnchantment(_player, hand, 0))
            return true
        endif
        hand = hand + 1
    endwhile
    return false
EndFunction

Function GlowReactions(Actor[] akNear)
    int kids = 0
    bool mageLooked = false
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if Civ(a) && !_react.HasSlot(a)
            float d = a.GetDistance(_player)
            if kid(a) && kids < 2 && d < 800.0
                if _react.Request(a, _player, _react.MODE_BACKAWAY, 4.0, _react.TAG_GLOW)
                    kids = kids + 1
                endif
            elseif !mageLooked && d < 1500.0 && IsMage(a) && a.HasLOS(_player)
                mageLooked = _react.Request(a, _player, _react.MODE_KEEPEYE, 6.0, _react.TAG_GLOW)
            endif
        endif
        i = i + 1
    endwhile
    if kids > 0 || mageLooked
        if nsr_native.NSR_Debug()
            nsr_util.Log("Glowing weapon: " + kids + " children back away, mage looks: " + mageLooked)
        endif
    endif
EndFunction

bool Function IsMage(Actor akActor)
    int i = 0
    while i < _facMages.Length
        if _facMages[i] && akActor.IsInFaction(_facMages[i])
            return true
        endif
        i = i + 1
    endwhile
    return false
EndFunction

Function WhatYouDo(Actor[] akNear, float afNow)
    SneakInSight(akNear, afNow)
    if afNow >= _hoardCheckAt
        _hoardCheckAt = afNow + 30.0
        int hoard = 0
        if V2On(nsr_ids.G_V2_Hoard(), nsr_ids.G_QuickFixesEnabled())
            if _flJunkFood && _player.GetItemCount(_flJunkFood) >= 30
                hoard = 1
            elseif _flJunkClutter && _player.GetItemCount(_flJunkClutter) >= 30
                hoard = 2
            endif
        endif
        nsr_util.SetValue(nsr_ids.G_V2_IsHoarding(), hoard)
    endif
    nsr_util.SetFlag(nsr_ids.G_V2_IsSleptRough(), _sleptRoughUntil > 0.0 && Days() < _sleptRoughUntil)
    LitterTick()
EndFunction

Function SneakInSight(Actor[] akNear, float afNow)
    if afNow < _sneakReadyAt || !_player.IsSneaking() || PlayerInside() || _player.IsInCombat()
        return
    endif
    if !V2On(nsr_ids.G_V2_Sneak(), nsr_ids.G_MediumEnabled()) || !InSettlement(_player)
        return
    endif
    float hour = Days()
    hour = (hour - math.Floor(hour)) * 24.0
    if hour < 6.0 || hour >= 20.0
        return
    endif
    Actor[] seeing = NewArr_Actor10()
    int n = 0
    Actor nearGuard = None
    Actor Civ = None
    float guardD = 1500.0
    float civD = 1500.0
    int i = 0
    while akNear && i < akNear.Length && n < 10
        Actor a = akNear[i]
        if Bystander(a)
            float d = a.GetDistance(_player)
            if d < 1500.0 && a.HasLOS(_player)
                seeing[n] = a
                n = n + 1
                if a.IsGuard()
                    if d < guardD
                        nearGuard = a
                        guardD = d
                    endif
                elseif d < civD
                    Civ = a
                    civD = d
                endif
            endif
        endif
        i = i + 1
    endwhile
    if n < 3
        return
    endif
    _sneakReadyAt = afNow + 30.0
    int watching = 0
    int k = 0
    while k < n && watching < 3
        if !_react.HasSlot(seeing[k]) && _react.Request(seeing[k], _player, _react.MODE_KEEPEYE, 10.0, _react.TAG_SNEAK)
            watching = watching + 1
        endif
        k = k + 1
    endwhile
    Actor speaker = nearGuard
    if !speaker
        speaker = Civ
    endif
    if speaker && _tpSneak
        speaker.SetLookAt(_player, false)
        MaybeNSRAnim4(speaker, Self.ANIM_HEADSHAKE, Self.ANIM_ARMSCROSSED, Self.ANIM_GLANCE, Self.ANIM_HILT)
        speaker.Say(_tpSneak, None, false)
        Crowd(speaker, _tpSneak, Self.CROWD_SUSPECT, 1500.0, None, false)
    endif
    if nsr_native.NSR_Debug()
        nsr_util.Log("Sneaking in plain sight: " + n + " see you, " + watching + " watch, " + speaker + " speaks")
    endif
EndFunction

Function AteFood(potion akFood)
    float Now
    if !V2On(nsr_ids.G_V2_Eat(), nsr_ids.G_QuickFixesEnabled()) || _player.IsInCombat()
        return
    endif
    Now = Now()
    if Now - _eatWindowStart > 30.0
        _eatWindowStart = Now
        _eatCount = 0
    endif
    _eatCount = _eatCount + 1
    int kind = 0
    if _kwFoodRaw && akFood.HasKeyword(_kwFoodRaw)
        kind = 2
    elseif _eatCount >= 3
        kind = 1
    endif
    if kind == 0 || Now < _eatReadyAt
        return
    endif
    Actor[] near = Scan(_player, 1500.0)
    Actor speaker = None
    Actor beggar = None
    float best = 1500.0
    float beggarD = 1500.0
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if Bystander(a) && a.HasLOS(_player)
            float d = a.GetDistance(_player)
            if _facBeggar && a.IsInFaction(_facBeggar)
                if d < beggarD
                    beggar = a
                    beggarD = d
                endif
            elseif d < best
                speaker = a
                best = d
            endif
        endif
        i = i + 1
    endwhile
    if beggar && kind == 1
        speaker = beggar
    elseif !speaker
        speaker = beggar
    endif
    if !speaker || !_tpEat
        return
    endif
    _eatReadyAt = Now + 30.0
    _eatCount = 0
    nsr_util.SetValue(nsr_ids.G_V2_EatKind(), kind)
    speaker.SetLookAt(_player, false)
    MaybeNSRAnim3(speaker, Self.ANIM_HEADSHAKE, Self.ANIM_ARMSCROSSED, Self.ANIM_HIPS)
    speaker.Say(_tpEat, None, false)
    Crowd(speaker, _tpEat, Self.CROWD_CURIOUS, 1200.0, None, false)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Eating in public (kind " + kind + "): " + speaker + " speaks")
    endif
EndFunction

Function Dropped(ObjectReference akItem)
    float Now
    if !V2On(nsr_ids.G_V2_Litter(), nsr_ids.G_TownLifeEnabled()) || _player.IsInCombat() || PlayerInside() || !InSettlement(_player)
        return
    endif
    Now = Now()
    if Now - _dropWindowStart > 60.0
        _dropWindowStart = Now
        _dropCount = 0
    endif
    _dropCount = _dropCount + 1
    if _dropCount < 3 || Now < _litterReadyAt
        return
    endif
    Actor[] near = Scan(_player, 3000.0)
    Actor speaker = None
    Actor beggar = None
    float best = 1500.0
    float beggarD = 3000.0
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if Bystander(a)
            float d = a.GetDistance(_player)
            if _facBeggar && a.IsInFaction(_facBeggar)
                if d < beggarD && !_react.HasSlot(a)
                    beggar = a
                    beggarD = d
                endif
            elseif d < best && a.HasLOS(_player)
                speaker = a
                best = d
            endif
        endif
        i = i + 1
    endwhile
    if !speaker && !beggar
        return
    endif
    _litterReadyAt = Now + 60.0
    _dropCount = 0
    if speaker && _tpLitter
        speaker.SetLookAt(_player, false)
        MaybeNSRAnim4(speaker, Self.ANIM_HEADSHAKE, Self.ANIM_FINGERWAG, Self.ANIM_DISMISS, Self.ANIM_SIGH)
        speaker.Say(_tpLitter, None, false)
        Crowd(speaker, _tpLitter, Self.CROWD_NUISANCE, 1200.0, None, false)
    endif
    if beggar && !_litterBeggar && _react.Request(beggar, akItem, _react.MODE_SHELTER, 60.0, _react.TAG_LITTER)
        _litterBeggar = beggar
        _litterRef = akItem
        _litterUntil = Now + 60.0
    endif
    if nsr_native.NSR_Debug()
        nsr_util.Log("Littering: " + speaker + " grumbles, beggar " + beggar + " comes for " + akItem)
    endif
EndFunction

Function LitterTick()
    if !_litterBeggar
        return
    endif
    bool gone = !_litterRef || _litterRef.IsDisabled() || _litterRef.GetParentCell() == None
    if gone || _litterBeggar.IsDead() || Now() >= _litterUntil
        _react.ReleaseActor(_litterBeggar)
        _litterBeggar = None
        _litterRef = None
        return
    endif
    if _litterBeggar.GetDistance(_litterRef) < 200.0
        _litterRef.Activate(_litterBeggar, false)
        Face(_litterBeggar, Self.FACE_HAPPY, Self.FACE_SURPRISE, 1.0)
        MaybeNSRAnim3(_litterBeggar, Self.ANIM_NOD, Self.ANIM_RUBHANDS, Self.ANIM_HEART)
        Beat(_litterBeggar, Self.ANIM_COINS, 0.35)
        if nsr_native.NSR_Debug()
            nsr_util.Log("Littering: " + _litterBeggar + " picked up " + _litterRef)
        endif
        _react.ReleaseActor(_litterBeggar)
        _litterBeggar = None
        _litterRef = None
    endif
EndFunction

Function SleptRough()
    if !V2On(nsr_ids.G_V2_SleptRough(), nsr_ids.G_QuickFixesEnabled()) || PlayerInside() || !InSettlement(_player)
        return
    endif
    _sleptRoughUntil = Days() + 1.0 / 24.0
    nsr_util.SetFlag(nsr_ids.G_V2_IsSleptRough(), true)
    Actor[] near = Scan(_player, 1500.0)
    Actor nearest = None
    float best = 1500.0
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if Bystander(a) && !a.IsGuard() && !_react.HasSlot(a)
            float d = a.GetDistance(_player)
            if d < best
                nearest = a
                best = d
            endif
        endif
        i = i + 1
    endwhile
    if nearest
        _react.Request(nearest, _player, _react.MODE_KEEPEYE, 10.0, _react.TAG_SLEPTROUGH)
    endif
    if nsr_native.NSR_Debug()
        nsr_util.Log("Slept rough in town; " + nearest + " keeps an eye on you")
    endif
EndFunction

Function SkyAndCalendar(Actor[] akNear, float afNow)
    int AMB = nsr_ids.G_AmbientEnabled()
    float Now = Days()
    float hour = (Now - math.Floor(Now)) * 24.0
    bool dark = hour >= 20.0 || hour < 5.0
    int nightId = math.Floor(Now - 0.25)
    bool outdoors = !PlayerInside()
    bool town = InSettlement(_player)
    weather sky = weather.GetCurrentWeather()
    bool auroraOn = V2On(nsr_ids.G_V2_Aurora(), AMB)
    if auroraOn && dark && outdoors && sky && _flAurora && _flAurora.HasForm(sky)
        _auroraNight = nightId
    endif
    nsr_util.SetFlag(nsr_ids.G_V2_IsAurora(), auroraOn && dark && _auroraNight == nightId)
    if auroraOn && dark && outdoors && town && _auroraNight == nightId && !(_skyWatchNight == nightId)
        _skyWatchNight = nightId
        SkyWatch(akNear, afNow)
    endif
    SkyWatchTick(afNow)
    bool fullMoon = V2On(nsr_ids.G_V2_Moons(), AMB) && dark && nsr_native.NSR_GetMoonPhase() == 0
    nsr_util.SetFlag(nsr_ids.G_V2_IsFullMoon(), fullMoon)
    if fullMoon && outdoors && town && !(_moonKidsNight == nightId)
        _moonKidsNight = nightId
        KidsIndoors(akNear)
    endif
    bool foggy = V2On(nsr_ids.G_V2_Fog(), AMB) && sky && _flFog && _flFog.HasForm(sky)
    nsr_util.SetFlag(nsr_ids.G_V2_IsFoggy(), foggy)
    if foggy && outdoors && town && afNow >= _fogNextAt
        _fogNextAt = afNow + 60.0
        ToTheFire(akNear, _flFires, None, None, _react.TAG_FOG)
    endif
    bool coldMorning = false
    if V2On(nsr_ids.G_V2_ColdMorning(), AMB) && hour >= 5.0 && hour < 9.0
        bool snowing = sky && sky.GetClassification() == 3
        coldMorning = snowing || _player.IsInLocation(_locPale) || _player.IsInLocation(_locWinterhold) || _player.IsInLocation(_locEastmarch)
    endif
    nsr_util.SetFlag(nsr_ids.G_V2_IsColdMorning(), coldMorning)
    if coldMorning && outdoors && town && afNow >= _coldNextAt
        _coldNextAt = afNow + 60.0
        ToTheFire(akNear, _flSmoke, _flFires, _idleWarmArms, _react.TAG_COLD)
    endif
    CalendarDay(akNear, Now, hour, outdoors, town)
EndFunction

Function SkyWatch(Actor[] akNear, float afNow)
    int n = 0
    int i = 0
    while akNear && i < akNear.Length && n < 4
        Actor a = akNear[i]
        if Civ(a) && !a.IsInInterior() && !_react.HasSlot(a) && a.GetDistance(_player) < 2500.0
            _skyWatchers[n] = a
            if !MaybeNSRAnim3(a, Self.ANIM_SKY, Self.ANIM_GASP, Self.ANIM_POINT)
                a.PlayIdle(_idleLookFar)
            endif
            Face(a, Self.FACE_SURPRISE, Self.FACE_HAPPY, 1.0)
            n = n + 1
        endif
        i = i + 1
    endwhile
    while n < 4
        _skyWatchers[n] = None
        n = n + 1
    endwhile
    _skyWatchUntil = afNow + 60.0
    _skyIdleAt = afNow + 10.0
    if nsr_native.NSR_Debug()
        nsr_util.Log("Northern lights: townsfolk look up")
    endif
EndFunction

Function SkyWatchTick(float afNow)
    if _skyWatchUntil <= 0.0 || afNow < _skyIdleAt
        return
    endif
    if afNow >= _skyWatchUntil
        _skyWatchUntil = 0.0
        return
    endif
    _skyIdleAt = afNow + 10.0
    int i = 0
    while i < 4
        Actor a = _skyWatchers[i]
        if a && !a.IsDead() && !a.IsInCombat() && !a.IsInInterior() && !_react.HasSlot(a)
            if !MaybeNSRAnim3(a, Self.ANIM_SKY, Self.ANIM_HEART, Self.ANIM_GASP)
                a.PlayIdle(_idleLookFar)
                Face(a, Self.FACE_HAPPY, Self.FACE_SURPRISE, 0.6)
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function KidsIndoors(Actor[] akNear)
    Actor[] kids = NewArr_Actor4()
    int n = 0
    int i = 0
    while akNear && i < akNear.Length && n < 4
        Actor a = akNear[i]
        if a && kid(a) && !a.IsDead() && !a.IsInCombat() && !a.IsInInterior() && !_react.HasSlot(a) && !a.IsPlayerTeammate()
            nsr_native.NSR_FindShelterDoor(a, 3000.0)
            kids[n] = a
            n = n + 1
        endif
        i = i + 1
    endwhile
    if n == 0
        return
    endif
    utility.Wait(0.3)
    int sent = 0
    int k = 0
    while k < n
        ObjectReference homeDoor = nsr_native.NSR_FindShelterDoor(kids[k], 3000.0)
        if homeDoor && _react.Request(kids[k], homeDoor, _react.MODE_SHELTER, 120.0, _react.TAG_MOONS)
            sent = sent + 1
        endif
        k = k + 1
    endwhile
    if nsr_native.NSR_Debug()
        nsr_util.Log("Both moons full: " + sent + " child(ren) sent home")
    endif
EndFunction

Function ToTheFire(Actor[] akNear, FormList akFires, FormList akFallback, Idle akIdle, int aiTag)
    ObjectReference fire
    int sent = 0
    int i = 0
    while akNear && i < akNear.Length && sent < 3 && _react.FreeSlots() > 2
        Actor a = akNear[i]
        if Civ(a) && !a.IsInInterior() && !_react.HasSlot(a) && a.GetDistance(_player) < 2500.0
            fire = None
            if akFires
                fire = game.FindClosestReferenceOfAnyTypeInListFromRef(akFires, a, 2500.0)
            endif
            if !fire && akFallback
                fire = game.FindClosestReferenceOfAnyTypeInListFromRef(akFallback, a, 2500.0)
            endif
            if fire && a.GetDistance(fire) > 250.0 && _react.Request(a, fire, _react.MODE_SHELTER, 60.0, aiTag)
                if (aiTag == _react.TAG_COLD || aiTag == _react.TAG_FOG) && MaybeNSRAnim3(a, Self.ANIM_SHIVER, Self.ANIM_RUBHANDS, Self.ANIM_GLANCE)
                elseif akIdle
                    a.PlayIdle(akIdle)
                endif
                sent = sent + 1
            endif
        endif
        i = i + 1
    endwhile
    if sent > 0
        if nsr_native.NSR_Debug()
            nsr_util.Log("To the fire (tag " + aiTag + "): " + sent + " townsfolk")
        endif
    endif
EndFunction

Function CalendarDay(Actor[] akNear, float afDays, float afHour, bool abOutdoors, bool abTown)
    bool calOn = V2On(nsr_ids.G_V2_Calendar(), nsr_ids.G_TownLifeEnabled())
    int dow = nsr_native.NSR_GetDayOfWeek()
    nsr_util.SetFlag(nsr_ids.G_V2_IsSundas(), calOn && dow == 0)
    int holiday = 0
    if calOn && _gGameMonth && _gGameDay
        holiday = HolidayToday(_gGameMonth.GetValueInt(), _gGameDay.GetValueInt())
    endif
    nsr_util.SetValue(nsr_ids.G_V2_Holiday(), holiday)
    int today = math.Floor(afDays)
    if calOn && dow == 0 && afHour >= 8.0 && afHour < 12.0 && abOutdoors && abTown && !(_sundasDay == today)
        _sundasDay = today
        ToTemple(akNear)
    endif
    if holiday > 0 && afHour >= 17.0 && !abOutdoors && Now() >= _innCheerAt
        Location loc = PlayerLoc()
        if loc && loc.HasKeyword(_kwInn)
            _innCheerAt = Now() + 20.0
            InnCheer(akNear)
        endif
    endif
EndFunction

Function ToTemple(Actor[] akNear)
    Actor[] who = NewArr_Actor3()
    int n = 0
    int i = 0
    while akNear && i < akNear.Length && n < 3
        Actor a = akNear[i]
        if Civ(a) && !a.IsInInterior() && !_react.HasSlot(a) && !a.IsGuard()
            nsr_native.NSR_FindTempleDoor(a, 6000.0)
            who[n] = a
            n = n + 1
        endif
        i = i + 1
    endwhile
    if n == 0
        return
    endif
    utility.Wait(0.3)
    int sent = 0
    int k = 0
    while k < n
        ObjectReference templeDoor = nsr_native.NSR_FindTempleDoor(who[k], 6000.0)
        if templeDoor && _react.Request(who[k], templeDoor, _react.MODE_SHELTER, 120.0, _react.TAG_SUNDAS)
            sent = sent + 1
        endif
        k = k + 1
    endwhile
    if nsr_native.NSR_Debug()
        nsr_util.Log("Sundas morning: " + sent + " townsfolk head to the temple")
    endif
EndFunction

Function InnCheer(Actor[] akNear)
    int done = 0
    int Start = 0
    if akNear && akNear.Length > 0
        Start = utility.RandomInt(0, akNear.Length - 1)
    endif
    int k = 0
    while akNear && k < akNear.Length && done < 2
        Actor a = akNear[(Start + k) % akNear.Length]
        if Civ(a) && !_react.HasSlot(a) && a.GetDistance(_player) < 1500.0 && a.GetSitState() == 0
            if MaybeNSRAnim3(a, Self.ANIM_POINTLAUGH, Self.ANIM_BOW, Self.ANIM_WAVE)
            elseif utility.RandomInt(0, 1) == 0
                a.PlayIdle(_idleCheer)
                Face(a, Self.FACE_HAPPY, 0, 1.0)
            else
                a.PlayIdle(_idleApplaud)
                Face(a, Self.FACE_HAPPY, Self.FACE_SURPRISE, 1.0)
            endif
            done = done + 1
        endif
        k = k + 1
    endwhile
EndFunction

int Function HolidayToday(int aiMonth, int aiDay)
    if aiMonth == 0
        if aiDay == 1
            return 1
        elseif aiDay == 2
            return 2
        elseif aiDay == 15
            return 3
        endif
    elseif aiMonth == 1
        if aiDay == 16
            return 4
        endif
    elseif aiMonth == 2
        if aiDay == 7
            return 5
        endif
    elseif aiMonth == 3
        if aiDay == 28
            return 6
        endif
    elseif aiMonth == 4
        if aiDay == 7
            return 7
        endif
    elseif aiMonth == 5
        if aiDay == 16
            return 8
        endif
    elseif aiMonth == 6
        if aiDay == 10
            return 9
        elseif aiDay == 20
            return 10
        endif
    elseif aiMonth == 7
        if aiDay == 27
            return 11
        endif
    elseif aiMonth == 8
        if aiDay == 3
            return 12
        endif
    elseif aiMonth == 9
        if aiDay == 13
            return 13
        endif
    elseif aiMonth == 10
        if aiDay == 20
            return 14
        endif
    elseif aiMonth == 11
        if aiDay == 15
            return 15
        elseif aiDay == 25
            return 16
        elseif aiDay == 31
            return 17
        endif
    endif
    return 0
EndFunction

Function TownLife(Actor[] akNear, float afNow)
    int tl = nsr_ids.G_TownLifeEnabled()
    float Now = Days()
    float hour = (Now - math.Floor(Now)) * 24.0
    bool outdoors = !PlayerInside()
    bool town = InSettlement(_player)
    bool street = outdoors && town
    if V2On(nsr_ids.G_V2_Market(), tl) && street && hour >= 8.0 && hour < 10.0
        MarketRush(akNear, afNow)
    endif
    HaggleTick(afNow)
    if V2On(nsr_ids.G_V2_Closing(), tl) && !outdoors
        ClosingTime(akNear, afNow, Now, hour)
    else
        _closingStep = 0
    endif
    if V2On(nsr_ids.G_V2_Pickpocket(), tl) && street && hour >= 8.0 && hour < 20.0 && afNow >= _pickpocketAt
        _pickpocketAt = afNow + 180.0
        if !_thief && utility.RandomInt(0, 1) == 0
            StartPickpocket(akNear, afNow)
        endif
    endif
    PickpocketTick(afNow)
    if V2On(nsr_ids.G_V2_KidGames(), tl) && street && hour >= 9.0 && hour < 19.0 && afNow >= _kidGameAt
        _kidGameAt = afNow + 45.0
        KidGame(akNear)
    endif
    if V2On(nsr_ids.G_V2_Drills(), tl) && street && hour >= 8.0 && hour < 18.0 && !_driller1 && afNow >= _drillAt
        _drillAt = afNow + 300.0
        StartDrill(akNear, afNow)
    endif
    DrillTick(afNow)
    HorseInCrops(akNear, afNow, V2On(nsr_ids.G_V2_HorseCrops(), tl))
EndFunction

bool Function IsVendor(Actor akActor)
    return akActor && (_facVendor && akActor.IsInFaction(_facVendor) || _facMerchant && akActor.IsInFaction(_facMerchant))
EndFunction

Function MarketRush(Actor[] akNear, float afNow)
    if afNow < _marketCallAt
        return
    endif
    _marketCallAt = afNow + 20.0
    Actor[] vendors = NewArr_Actor6()
    int nv = 0
    int i = 0
    while akNear && i < akNear.Length && nv < 6
        Actor a = akNear[i]
        if IsVendor(a) && !a.IsDead() && !a.IsInCombat() && !a.IsInInterior() && a.GetDistance(_player) < 2500.0
            vendors[nv] = a
            nv = nv + 1
        endif
        i = i + 1
    endwhile
    if nv == 0
        return
    endif
    Actor caller = vendors[utility.RandomInt(0, nv - 1)]
    caller.Say(_tpMarket, None, false)
    if nsr_util.Cooldown(caller, "NSR_StretchCD", 600.0)
        MaybeNSRAnim3(caller, Self.ANIM_STRETCH, Self.ANIM_YAWN, Self.ANIM_WEIGHTSHIFT)
    else
        MaybeNSRAnim3(caller, Self.ANIM_BECKON, Self.ANIM_WAVE, Self.ANIM_OPENPALMS)
        Beat(caller, Self.ANIM_COMEHERE, 0.3)
    endif
    if _haggler || afNow < _marketHaggleAt || _react.FreeSlots() < 3
        return
    endif
    _marketHaggleAt = afNow + 40.0
    Actor stall = vendors[utility.RandomInt(0, nv - 1)]
    int k = 0
    while akNear && k < akNear.Length
        Actor b = akNear[k]
        if !(b == stall) && !IsVendor(b) && Civ(b) && !b.IsInInterior() && !_react.HasSlot(b) && b.GetDistance(stall) < 2000.0
            if _react.Request(b, stall, _react.MODE_SHELTER, 40.0, _react.TAG_MARKET)
                _haggler = b
                _haggleVendor = stall
                _haggleUntil = afNow + 40.0
                if nsr_native.NSR_Debug()
                    nsr_util.Log("Market rush: " + b + " goes to haggle with " + stall)
                endif
                return
            endif
        endif
        k = k + 1
    endwhile
EndFunction

Function HaggleTick(float afNow)
    if !_haggler
        return
    endif
    if _haggler.IsDead() || !_haggleVendor || afNow >= _haggleUntil
        _react.ReleaseActor(_haggler)
        _haggler = None
        return
    endif
    if _haggler.GetDistance(_haggleVendor) < 250.0
        _haggler.SetLookAt(_haggleVendor, false)
        MaybeNSRAnim4(_haggleVendor, Self.ANIM_HEADSHAKE, Self.ANIM_FINGERWAG, Self.ANIM_CHIN, Self.ANIM_COUNT)
        Beat2(_haggleVendor, Self.ANIM_SOSO, Self.ANIM_FOREHEADRUB, 0.3)
        MaybeNSRAnim3(_haggler, Self.ANIM_OPENPALMS, Self.ANIM_COUNT, Self.ANIM_CHIN)
        Beat(_haggler, Self.ANIM_FIDGET, 0.3)
        Face(_haggleVendor, Self.FACE_CONTEMPT, Self.FACE_DISGUST, 0.7)
        _haggler.Say(_tpHaggle, None, false)
        _react.ReleaseActor(_haggler)
        _haggler = None
    endif
EndFunction

Function ClosingTime(Actor[] akNear, float afNow, float afDays, float afHour)
    Location loc = PlayerLoc()
    if !loc || !loc.HasKeyword(_kwInn)
        _closingStep = 0
        return
    endif
    int nightId = math.Floor(afDays - 0.25)
    if _closingStep == 1 && afNow >= _closingReplyAt
        _closingStep = 2
        Actor patron = None
        Actor drunk = None
        int i = 0
        while akNear && i < akNear.Length
            Actor a = akNear[i]
            if Civ(a) && !a.IsInFaction(_facInnkeeper) && !kid(a) && a.GetDistance(_player) < 1500.0
                if _facDrunk && a.IsInFaction(_facDrunk)
                    drunk = a
                elseif !patron
                    patron = a
                endif
            endif
            i = i + 1
        endwhile
        if drunk
            patron = drunk
        endif
        if patron
            MaybeNSRAnim4(patron, Self.ANIM_SHRUG, Self.ANIM_POINTLAUGH, Self.ANIM_STRETCH, Self.ANIM_SIGH)
            patron.Say(_tpClosingReply, None, false)
        endif
        if nsr_native.NSR_Debug()
            nsr_util.Log("Closing time: " + patron + " argues back")
        endif
        return
    endif
    if afHour < 2.0 || afHour >= 3.0 || _closingNight == nightId
        return
    endif
    int k = 0
    while akNear && k < akNear.Length
        Actor keeper = akNear[k]
        if keeper && keeper.IsInFaction(_facInnkeeper) && !keeper.IsDead() && !keeper.IsInCombat() && keeper.GetDistance(_player) < 2500.0
            _closingNight = nightId
            _closingStep = 1
            _closingReplyAt = afNow + 5.0
            MaybeNSRAnim4(keeper, Self.ANIM_YAWN, Self.ANIM_SHOO, Self.ANIM_DISMISS, Self.ANIM_SIGH)
            Beat(keeper, Self.ANIM_GOAWAY, 0.25)
            keeper.Say(_tpClosing, None, false)
            if nsr_native.NSR_Debug()
                nsr_util.Log("Closing time: " + keeper + " calls time")
            endif
            return
        endif
        k = k + 1
    endwhile
EndFunction

Function StartPickpocket(Actor[] akNear, float afNow)
    Actor[] Crowd = NewArr_Actor8()
    int n = 0
    int i = 0
    while akNear && i < akNear.Length && n < 8
        Actor a = akNear[i]
        if Civ(a) && !kid(a) && !IsVendor(a) && !a.IsInInterior() && !_react.HasSlot(a) && a.GetDistance(_player) < 2000.0
            Crowd[n] = a
            n = n + 1
        endif
        i = i + 1
    endwhile
    if n < 4 || _react.FreeSlots() < 3
        return
    endif
    Actor thief = Crowd[utility.RandomInt(0, n - 1)]
    Actor mark = None
    int k = 0
    while k < n && !mark
        Actor b = Crowd[k]
        float d = thief.GetDistance(b)
        if !(b == thief) && d > 200.0 && d < 1500.0
            mark = b
        endif
        k = k + 1
    endwhile
    if !mark || !_react.Request(thief, mark, _react.MODE_SHELTER, 30.0, _react.TAG_PICKPOCKET)
        return
    endif
    _thief = thief
    _mark = mark
    _thiefUntil = afNow + 30.0
    PostureHint(thief, 7, 30.0)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Pickpocket: " + thief + " goes after " + mark)
    endif
EndFunction

Function PickpocketTick(float afNow)
    if _lastThief && afNow >= _thiefFlagUntil
        _lastThief.RemoveFromFaction(_facThief)
        _lastThief = None
    endif
    if !_thief
        return
    endif
    if _thief.IsDead() || !_mark || _mark.IsDead() || afNow >= _thiefUntil
        _react.ReleaseActor(_thief)
        _thief = None
        _mark = None
        return
    endif
    if _thief.GetDistance(_mark) > 150.0
        return
    endif
    if utility.RandomInt(0, 1) == 0
        _mark.SetLookAt(_thief, false)
        MaybeNSRAnim4(_mark, Self.ANIM_FIST, Self.ANIM_GLANCE, Self.ANIM_HEADSHAKE, Self.ANIM_FINGERWAG)
        _mark.Say(_tpPickpocket, None, false)
        Crowd(_mark, _tpPickpocket, Self.CROWD_SUSPECT, 1200.0, _thief, true)
        _react.Request(_thief, _mark, _react.MODE_FLEE, 10.0, _react.TAG_PICKPOCKET)
        if nsr_native.NSR_Debug()
            nsr_util.Log("Pickpocket: " + _mark + " caught " + _thief)
        endif
    else
        _react.ReleaseActor(_thief)
        if _lastThief
            _lastThief.RemoveFromFaction(_facThief)
        endif
        _thief.AddToFaction(_facThief)
        Face(_thief, Self.FACE_HAPPY, Self.FACE_CONTEMPT, 1.0)
        PostureHint(_thief, 8, 20.0)
        _lastThief = _thief
        _thiefFlagUntil = afNow + 300.0
        if nsr_native.NSR_Debug()
            nsr_util.Log("Pickpocket: " + _thief + " got away with it")
        endif
    endif
    _thief = None
    _mark = None
EndFunction

Function KidGame(Actor[] akNear)
    Actor[] kids = NewArr_Actor4()
    int n = 0
    int i = 0
    while akNear && i < akNear.Length && n < 4
        Actor a = akNear[i]
        if a && kid(a) && !a.IsDead() && !a.IsInCombat() && !a.IsInInterior() && !_react.HasSlot(a) && a.GetDistance(_player) < 1500.0
            kids[n] = a
            n = n + 1
        endif
        i = i + 1
    endwhile
    if n < 2 || _react.FreeSlots() < 3
        return
    endif
    Actor kidA = kids[0]
    Actor kidB = kids[1]
    if utility.RandomInt(0, 1) == 0
        if _react.Request(kidA, kidB, _react.MODE_SHELTER, 10.0, _react.TAG_KIDGAME)
            _react.Request(kidB, kidA, _react.MODE_FLEE, 10.0, _react.TAG_KIDGAME)
            nsr_util.SetValue(nsr_ids.G_V2_KidGame(), 1.0)
            Face(kidB, Self.FACE_HAPPY, Self.FACE_SURPRISE, 1.0)
            kidB.Say(_tpKidGames, None, false)
            if nsr_native.NSR_Debug()
                nsr_util.Log("Kids' games: tag, " + kidA + " chases " + kidB)
            endif
        endif
    elseif _react.Request(kidA, _player, _react.MODE_SHELTER, 15.0, _react.TAG_KIDGAME)
        _react.Request(kidB, _player, _react.MODE_SHELTER, 15.0, _react.TAG_KIDGAME)
        nsr_util.SetValue(nsr_ids.G_V2_KidGame(), 2.0)
        Face(kidA, Self.FACE_HAPPY, Self.FACE_FEAR, 1.0)
        kidA.Say(_tpKidGames, None, false)
        if nsr_native.NSR_Debug()
            nsr_util.Log("Kids' games: " + kidA + " hides behind you, " + kidB + " seeks")
        endif
    endif
EndFunction

Function StartDrill(Actor[] akNear, float afNow)
    if !_flDummies || _react.FreeSlots() < 3
        return
    endif
    ObjectReference dummy = game.FindClosestReferenceOfAnyTypeInListFromRef(_flDummies, _player, 4000.0)
    if !dummy
        return
    endif
    Actor g1 = None
    Actor g2 = None
    Actor watcher = None
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if a && a.IsGuard() && !a.IsDead() && !a.IsInCombat() && !_react.HasSlot(a) && a.GetDistance(dummy) < 1500.0
            if !g1
                g1 = a
            elseif !g2
                g2 = a
            elseif !watcher
                watcher = a
            endif
        endif
        i = i + 1
    endwhile
    if !g2
        return
    endif
    if !_react.Request(g1, g2, _react.MODE_HOLD, 45.0, _react.TAG_DRILL)
        return
    endif
    if !_react.Request(g2, g1, _react.MODE_HOLD, 45.0, _react.TAG_DRILL)
        _react.ReleaseActor(g1)
        return
    endif
    g1.DrawWeapon()
    g2.DrawWeapon()
    _driller1 = g1
    _driller2 = g2
    _drillWatcher = watcher
    _drillUntil = afNow + 45.0
    _drillNextAt = afNow + 5.0
    _drillBeat = 0
    if nsr_native.NSR_Debug()
        nsr_util.Log("Guard drill: " + g1 + " vs " + g2 + ", " + watcher + " watching")
    endif
EndFunction

Function DrillTick(float afNow)
    if !_driller1
        return
    endif
    if afNow >= _drillUntil || _driller1.IsDead() || _driller2.IsDead() || _driller1.IsInCombat() || _driller2.IsInCombat()
        EndDrill()
        return
    endif
    if afNow < _drillNextAt
        return
    endif
    _drillNextAt = afNow + 5.0
    _drillBeat = _drillBeat + 1
    Actor raiser = _driller1
    Actor lowerer = _driller2
    if _drillBeat % 2 == 0
        raiser = _driller2
        lowerer = _driller1
    endif
    if !raiser.IsWeaponDrawn()
        raiser.DrawWeapon()
    endif
    debug.SendAnimationEvent(lowerer, "blockStop")
    debug.SendAnimationEvent(raiser, "blockStart")
    Face(raiser, Self.FACE_ANGER, Self.FACE_CONTEMPT, 0.5)
    if _drillBeat % 2 == 1
        Actor caller = _drillWatcher
        if !caller || caller.IsDead() || caller.GetDistance(_driller1) > 2000.0
            caller = _driller2
        endif
        caller.Say(_tpDrill, None, false)
        if caller == _drillWatcher && nsr_util.Cooldown(caller, "NSR_DrillAnimCD", 20.0)
            MaybeNSRAnim3(caller, Self.ANIM_HIPS, Self.ANIM_ARMSCROSSED, Self.ANIM_POINT)
        endif
    endif
EndFunction

Function EndDrill()
    int winner = utility.RandomInt(0, 1)
    Actor[] pair = NewArr_Actor2()
    pair[0] = _driller1
    pair[1] = _driller2
    int i = 0
    while i < 2
        Actor g = pair[i]
        if g && !g.IsDead()
            debug.SendAnimationEvent(g, "blockStop")
            _react.ReleaseActor(g)
            if !g.IsInCombat()
                g.SheatheWeapon()
                MaybeNSRAnim3(g, Self.ANIM_NOD, Self.ANIM_STRETCH, Self.ANIM_WEIGHTSHIFT)
                if i == winner
                    PostureHint(g, 8, 90.0)
                    Beat(g, Self.ANIM_THUMBSBELT, 0.4)
                endif
            endif
        endif
        i = i + 1
    endwhile
    _driller1 = None
    _driller2 = None
    _drillWatcher = None
    _drillUntil = 0.0
    if nsr_native.NSR_Debug()
        nsr_util.Log("Guard drill over")
    endif
EndFunction

Function HorseInCrops(Actor[] akNear, float afNow, bool abOn)
    Actor horse = game.GetPlayersLastRiddenHorse()
    bool parked = abOn && horse && !horse.IsDead() && !_player.IsOnMount() && !horse.IsInInterior() && horse.Is3DLoaded() && InSettlement(horse)
    if parked
        parked = _flCrops && !(game.FindClosestReferenceOfAnyTypeInListFromRef(_flCrops, horse, 1500.0) == None)
    endif
    if !parked
        _horseParkedSince = 0.0
        nsr_util.SetFlag(nsr_ids.G_V2_HorseInCrops(), false)
        return
    endif
    if _horseParkedSince <= 0.0
        _horseParkedSince = afNow
    endif
    bool longEnough = afNow - _horseParkedSince >= 180.0
    nsr_util.SetFlag(nsr_ids.G_V2_HorseInCrops(), longEnough)
    if !longEnough || afNow < _horseShooAt
        return
    endif
    _horseShooAt = afNow + 120.0
    Actor shoo = None
    float best = 3000.0
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if Civ(a) && !kid(a) && !_react.HasSlot(a)
            float d = a.GetDistance(horse)
            if a.IsInFaction(_facFarmer)
                d = d - 2000.0
            endif
            if d < best
                shoo = a
                best = d
            endif
        endif
        i = i + 1
    endwhile
    if shoo && _react.Request(shoo, horse, _react.MODE_SHELTER, 30.0, _react.TAG_HORSE)
        if nsr_native.NSR_Debug()
            nsr_util.Log("Horse in the crops: " + shoo + " goes to shoo it")
        endif
    endif
EndFunction

Function AfterTheFight(Actor[] akNear, float afNow)
    int tl = nsr_ids.G_TownLifeEnabled()
    bool town = InSettlement(_player)
    int hostiles = 0
    bool dragon = false
    int i = 0
    while town && akNear && i < akNear.Length
        Actor a = akNear[i]
        if a && !a.IsDead() && a.IsInCombat() && a.IsHostileToActor(_player)
            hostiles = hostiles + 1
            if a.HasKeyword(_kwDragon)
                dragon = true
            endif
        endif
        i = i + 1
    endwhile
    if town && (hostiles > 0 || _player.IsInCombat())
        _fightOn = true
        _fightQuiet = 0
        if hostiles > _fightPeak
            _fightPeak = hostiles
        endif
        _fightDragon = _fightDragon || dragon
    elseif _fightOn
        _fightQuiet = _fightQuiet + 1
        if _fightQuiet >= 2
            FightOver(akNear, afNow)
        endif
    endif
    SweepTick(afNow)
    if _cowerUntil > 0.0 && afNow >= _cowerUntil
        _cowerUntil = 0.0
        int c = 0
        while c < 3
            if _cowering[c] && !_cowering[c].IsDead()
                _cowering[c].PlayIdle(_idleStopLoose)
                Face(_cowering[c], Self.FACE_SADNESS, Self.FACE_HAPPY, 1.0)
            endif
            _cowering[c] = None
            c = c + 1
        endwhile
    endif
    if _shakenUntil > 0.0 && Days() >= _shakenUntil
        EndShaken()
    endif
    if afNow >= _bodyCheckAt
        _bodyCheckAt = afNow + 30.0
        BodiesInTheStreet(town, V2On(nsr_ids.G_V2_BodyRites(), tl))
    endif
    RitesTick(afNow)
EndFunction

Function FightOver(Actor[] akNear, float afNow)
    int tl = nsr_ids.G_TownLifeEnabled()
    int kind = 1
    if _fightDragon
        kind = 2
    endif
    nsr_util.SetValue(nsr_ids.G_V2_AttackKind(), kind)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Fight in town over: " + _fightPeak + " hostile(s) at most, dragon " + _fightDragon)
    endif
    if V2On(nsr_ids.G_V2_Shaken(), tl) && (_fightPeak >= 3 || _fightDragon)
        Shaken(akNear, afNow)
    endif
    if V2On(nsr_ids.G_V2_Cleanup(), tl) && !_sweeper && (_fightPeak > 0 || _fightDragon)
        _sweepSpot = _player
        Actor[] fallen = ScanAll(_player, 2000.0)
        int i = 0
        while fallen && i < fallen.Length
            Actor b = fallen[i]
            if b && b.IsDead() && b.IsInInterior() == PlayerInside()
                _sweepSpot = b
                i = fallen.Length
            endif
            i = i + 1
        endwhile
        _sweepAt = afNow + 30.0
    endif
    _fightOn = false
    _fightQuiet = 0
    _fightPeak = 0
    _fightDragon = false
EndFunction

Function SweepTick(float afNow)
    if _sweepAt > 0.0 && afNow >= _sweepAt && !_sweeper
        _sweepAt = 0.0
        if _sweepSpot && _react.FreeSlots() > 1
            Actor best = None
            float bestD = 3000.0
            Actor[] near = Scan(_sweepSpot, 3000.0)
            int i = 0
            while near && i < near.Length
                Actor a = near[i]
                if Civ(a) && !kid(a) && !_react.HasSlot(a) && !a.IsInCombat()
                    float d = a.GetDistance(_sweepSpot)
                    if d < bestD
                        best = a
                        bestD = d
                    endif
                endif
                i = i + 1
            endwhile
            if best && _react.Request(best, _sweepSpot, _react.MODE_SHELTER, 75.0, _react.TAG_CLEANUP)
                _sweeper = best
                _sweeping = false
                _sweepUntil = afNow + 75.0
                if nsr_native.NSR_Debug()
                    nsr_util.Log("Cleaning up: " + best + " comes out to sweep near " + _sweepSpot)
                endif
            endif
        endif
        return
    endif
    if !_sweeper
        return
    endif
    if _sweeper.IsDead() || _sweeper.IsInCombat() || afNow >= _sweepUntil || !_sweepSpot
        if !_sweeper.IsDead()
            _sweeper.PlayIdle(_idleStopLoose)
            _react.ReleaseActor(_sweeper)
        endif
        _sweeper = None
        _sweeping = false
        return
    endif
    if !_sweeping && _sweeper.GetDistance(_sweepSpot) < 300.0
        _sweeping = true
        _sweepTalkAt = afNow + 20.0
        _sweeper.PlayIdle(_idleSweep)
        _sweeper.Say(_tpCleanup, None, false)
    elseif _sweeping && afNow >= _sweepTalkAt
        _sweepTalkAt = afNow + 20.0
        if !MaybeNSRAnim3(_sweeper, Self.ANIM_SIGH, Self.ANIM_HEADSHAKE, Self.ANIM_WIPE)
            _sweeper.PlayIdle(_idleSweep)
        endif
        _sweeper.Say(_tpCleanup, None, false)
    endif
EndFunction

Function Shaken(Actor[] akNear, float afNow)
    _shakenUntil = Days() + 1.0 / 24.0
    int cowered = 0
    int n = 0
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if a && !a.IsDead() && !a.IsInCombat() && !a.IsPlayerTeammate() && a.GetDistance(_player) < 3000.0 && Hum(a) && !a.IsHostileToActor(_player)
            if !a.IsInFaction(_facShaken)
                a.AddToFaction(_facShaken)
                storageutil.FormListAdd(None, "NSR_V2_Shaken", a, false)
            endif
            n = n + 1
            if !_react.HasSlot(a) && !a.IsGuard()
                if cowered < 3 && (kid(a) || utility.RandomInt(0, 2) == 0)
                    a.PlayIdle(_idleCower)
                    Face(a, Self.FACE_FEAR, Self.FACE_SADNESS, 1.0)
                    _cowering[cowered] = a
                    cowered = cowered + 1
                elseif !MaybeNSRAnim3(a, Self.ANIM_SIGH, Self.ANIM_HEART, Self.ANIM_GLANCE)
                    a.PlayIdle(_idleWipeBrow)
                endif
                if _cowering.Find(a) < 0
                    Beat(a, Self.ANIM_ARMRUB, 0.4)
                endif
            endif
        endif
        i = i + 1
    endwhile
    if cowered > 0
        _cowerUntil = afNow + 30.0
    endif
    if nsr_native.NSR_Debug()
        nsr_util.Log("Shaken survivors: " + n + " townsfolk, " + cowered + " cowering")
    endif
EndFunction

Function EndShaken()
    _shakenUntil = -1.0
    int n = storageutil.FormListCount(None, "NSR_V2_Shaken")
    int i = 0
    while i < n
        Actor a = (storageutil.FormListGet(None, "NSR_V2_Shaken", i) as Actor)
        if a
            a.RemoveFromFaction(_facShaken)
        endif
        i = i + 1
    endwhile
    storageutil.FormListClear(None, "NSR_V2_Shaken")
EndFunction

Function BodiesInTheStreet(bool abTown, bool abOn)
    if !abOn
        return
    endif
    float today = Days()
    if abTown
        Actor[] seen = ScanAll(_player, 4000.0)
        int i = 0
        while seen && i < seen.Length
            Actor b = seen[i]
            if b && b.IsDead() && Hum(b) && !b.HasKeyword(_kwDragon) && InSettlement(b)
                if storageutil.GetFloatValue(b, "NSR_V2_DeadSince", 0.0) <= 0.0
                    storageutil.SetFloatValue(b, "NSR_V2_DeadSince", today)
                    storageutil.FormListAdd(None, "NSR_V2_Bodies", b, false)
                endif
            endif
            i = i + 1
        endwhile
    endif
    int k = storageutil.FormListCount(None, "NSR_V2_Bodies") - 1
    while k >= 0
        Actor body = (storageutil.FormListGet(None, "NSR_V2_Bodies", k) as Actor)
        if !body || body.IsDisabled() || !body.IsDead()
            storageutil.FormListRemoveAt(None, "NSR_V2_Bodies", k)
        elseif storageutil.GetIntValue(body, "NSR_V2_Rites", 0) == 1
            if !body.GetActorBase().IsUnique()
                float d = body.GetDistance(_player)
                if !(body.GetParentCell() == _player.GetParentCell()) || d > 4000.0 || d > 1500.0 && !_player.HasLOS(body)
                    body.Disable(false)
                    body.Delete()
                    storageutil.FormListRemoveAt(None, "NSR_V2_Bodies", k)
                    if nsr_native.NSR_Debug()
                        nsr_util.Log("Body in the street: " + body + " carried off")
                    endif
                endif
            else
                storageutil.FormListRemoveAt(None, "NSR_V2_Bodies", k)
            endif
        elseif !_ritesPriest && body.Is3DLoaded() && today - storageutil.GetFloatValue(body, "NSR_V2_DeadSince", today) >= 1.0
            SendPriest(body)
        endif
        k = k - 1
    endwhile
EndFunction

Function SendPriest(Actor akBody)
    if !_facPriestV2 || _react.FreeSlots() < 2
        return
    endif
    Actor[] priests = miscutil.ScanCellNPCsByFaction(_facPriestV2, akBody, 6000.0, 0, 127, true)
    int i = 0
    while priests && i < priests.Length
        Actor p = priests[i]
        if p && !p.IsInCombat() && !_react.HasSlot(p) && p.IsInInterior() == akBody.IsInInterior()
            if _react.Request(p, akBody, _react.MODE_SHELTER, 120.0, _react.TAG_RITES)
                _ritesPriest = p
                _ritesBody = akBody
                _ritesUntil = Now() + 120.0
                if nsr_native.NSR_Debug()
                    nsr_util.Log("Body in the street: " + p + " goes to say the rites over " + akBody)
                endif
                return
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function RitesTick(float afNow)
    if !_ritesPriest
        return
    endif
    if _ritesPriest.IsDead() || !_ritesBody || afNow >= _ritesUntil
        _react.ReleaseActor(_ritesPriest)
        _ritesPriest = None
        _ritesBody = None
        return
    endif
    if _ritesPriest.GetDistance(_ritesBody) < 250.0
        _ritesPriest.SetLookAt(_ritesBody, false)
        if !MaybeNSRAnim3(_ritesPriest, Self.ANIM_HEART, Self.ANIM_BOW, Self.ANIM_SIGH)
            _ritesPriest.PlayIdle(_idlePray)
        endif
        int bodyRace = 0
        if _flBodyRaces
            bodyRace = _flBodyRaces.Find(_ritesBody.GetRace()) + 1
        endif
        nsr_util.SetValue(nsr_ids.G_V2_BodyRace(), bodyRace)
        _ritesPriest.Say(_tpRites, None, false)
        storageutil.SetIntValue(_ritesBody, "NSR_V2_Rites", 1)
        if nsr_native.NSR_Debug()
            nsr_util.Log("Body in the street: rites said over " + _ritesBody)
        endif
        _react.ReleaseActor(_ritesPriest)
        _ritesPriest = None
        _ritesBody = None
    endif
EndFunction

Function PersonalSpace(Actor[] akNear, float afNow)
    int MED = nsr_ids.G_MediumEnabled()
    bool busy = _player.IsInCombat() || ui.IsMenuOpen("Dialogue Menu")
    Actor looked = (game.GetCurrentCrosshairRef() as Actor)
    if looked && (!Bystander(looked) || looked.GetDistance(_player) > 2000.0)
        looked = None
    endif
    bool aiming = false
    if !busy && looked && V2On(nsr_ids.G_V2_Aim(), MED)
        aiming = AimCheck(looked, afNow)
    endif
    if !busy && !aiming && V2On(nsr_ids.G_V2_Stare(), MED)
        StareCheck(looked, afNow)
    else
        _stareTarget = None
        _stareTicks = 0
    endif
    float px = _player.GetPositionX()
    float py = _player.GetPositionY()
    float moved = math.sqrt((px - _lastPX) * (px - _lastPX) + (py - _lastPY) * (py - _lastPY))
    _lastPX = px
    _lastPY = py
    if !busy && V2On(nsr_ids.G_V2_Follow(), MED)
        FollowCheck(akNear, moved)
    else
        _followTarget = None
    endif
    if !busy && V2On(nsr_ids.G_V2_SleepWatch(), MED)
        SleepWatchCheck(akNear, afNow)
    endif
    if _sleepWatchUntil > 0.0 && Days() >= _sleepWatchUntil
        EndSleepWatch()
    endif
EndFunction

bool Function AimCheck(Actor akTarget, float afNow)
    if !_player.IsWeaponDrawn() || afNow < _aimReadyAt
        return false
    endif
    int right = _player.GetEquippedItemType(1)
    int left = _player.GetEquippedItemType(0)
    bool ranged = right == 7 || right == 12 || right == 9 || left == 9
    if !ranged || !akTarget.HasLOS(_player) || afNow < storageutil.GetFloatValue(akTarget, "NSR_V2_AimedAt", 0.0)
        return ranged
    endif
    _aimReadyAt = afNow + 8.0
    storageutil.SetFloatValue(akTarget, "NSR_V2_AimedAt", afNow + 20.0)
    akTarget.SetLookAt(_player, false)
    if akTarget.IsGuard()
        _react.Request(akTarget, _player, _react.MODE_KEEPEYE, 15.0, _react.TAG_AIM)
        MaybeNSRAnim3(akTarget, Self.ANIM_FINGERWAG, Self.ANIM_HIPS, Self.ANIM_HILT)
    else
        _react.Request(akTarget, _player, _react.MODE_HOLD, 6.0, _react.TAG_AIM)
        akTarget.PlayIdle(_idleSurrender)
    endif
    akTarget.Say(_tpAimed, None, false)
    Crowd(akTarget, _tpAimed, Self.CROWD_ALARM, 1500.0, None, true)
    Beat(akTarget, Self.ANIM_PALMSOUT, 0.4)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Aimed at: " + akTarget)
    endif
    return true
EndFunction

Function StareCheck(Actor akLooked, float afNow)
    if !akLooked || akLooked.GetDistance(_player) > 800.0 || afNow < storageutil.GetFloatValue(akLooked, "NSR_V2_StaredAt", 0.0)
        _stareTarget = None
        _stareTicks = 0
        _stareStep = 0
        return
    endif
    if !(akLooked == _stareTarget)
        _stareTarget = akLooked
        _stareTicks = 0
        _stareStep = 0
    endif
    _stareTicks = _stareTicks + 1
    if _stareTicks == 2 && _stareStep == 0
        _stareStep = 1
        nsr_util.SetValue(nsr_ids.G_V2_StareStep(), 1.0)
        akLooked.SetLookAt(_player, false)
        _react.Request(akLooked, _player, _react.MODE_KEEPEYE, 12.0, _react.TAG_STARE)
        MaybeNSRAnim2(akLooked, Self.ANIM_ARMSCROSSED, Self.ANIM_HIPS)
        Beat2(akLooked, Self.ANIM_SMOOTH, Self.ANIM_NECKTOUCH, 0.3)
        akLooked.Say(_tpStare, None, false)
        if nsr_native.NSR_Debug()
            nsr_util.Log("Staring: " + akLooked + " is uneasy")
        endif
    elseif _stareTicks == 4 && _stareStep == 1
        bool tough = akLooked.IsGuard() || akLooked.GetActorValue("Confidence") >= 3.0 || akLooked.GetActorValue("Aggression") >= 1.0
        if tough && !kid(akLooked)
            _stareStep = 2
            _react.Request(akLooked, _player, _react.MODE_HOLD, 10.0, _react.TAG_STARE)
        else
            _stareStep = 3
            if MaybeNSRAnim(akLooked, Self.ANIM_HANDSUP)
                _react.Request(akLooked, _player, _react.MODE_HOLD, 4.0, _react.TAG_STARE)
            else
                _react.Request(akLooked, _player, _react.MODE_BACKAWAY, 10.0, _react.TAG_STARE)
            endif
        endif
        nsr_util.SetValue(nsr_ids.G_V2_StareStep(), _stareStep)
        if _stareStep == 2
            MaybeNSRAnim3(akLooked, Self.ANIM_FINGERWAG, Self.ANIM_ARMSCROSSED, Self.ANIM_HILT)
        endif
        Beat2(akLooked, Self.ANIM_SMOOTH, Self.ANIM_NECKTOUCH, 0.3)
        akLooked.Say(_tpStare, None, false)
        storageutil.SetFloatValue(akLooked, "NSR_V2_StaredAt", afNow + 60.0)
        if nsr_native.NSR_Debug()
            nsr_util.Log("Staring: " + akLooked + " step " + _stareStep)
        endif
        _stareTarget = None
        _stareTicks = 0
        _stareStep = 0
    endif
EndFunction

Function FollowCheck(Actor[] akNear, float afMoved)
    float Now
    if _followTarget
        bool keeping = !_followTarget.IsDead() && _followTarget.GetDistance(_player) < 700.0 && afMoved > 60.0
        if !keeping
            _followTarget = None
            return
        endif
        _followTicks = _followTicks + 1
        float dx = _followTarget.GetPositionX() - _followFromX
        float dy = _followTarget.GetPositionY() - _followFromY
        bool travelled = dx * dx + dy * dy > 1500.0 * 1500.0
        if _followTicks >= 12 && _followStep == 0 && travelled
            _followStep = 1
            nsr_util.SetValue(nsr_ids.G_V2_FollowStep(), 1.0)
            _followTarget.SetLookAt(_player, false)
            if utility.RandomFloat(0.0, 1.0) < GestureChance(_followTarget)
                PlayNSRAnim(_followTarget, Self.ANIM_GLANCE, true, false)
            endif
            Face(_followTarget, Self.FACE_FEAR, Self.FACE_CONTEMPT, 1.0)
            Beat(_followTarget, Self.ANIM_NECKTOUCH, 0.3)
            _followTarget.Say(_tpFollow, None, false)
            if nsr_native.NSR_Debug()
                nsr_util.Log("Following: " + _followTarget + " notices")
            endif
        elseif _followTicks >= 16 && _followStep == 1
            nsr_util.SetValue(nsr_ids.G_V2_FollowStep(), 2.0)
            _react.Request(_followTarget, _player, _react.MODE_HOLD, 8.0, _react.TAG_FOLLOW)
            MaybeNSRAnim3(_followTarget, Self.ANIM_ARMSCROSSED, Self.ANIM_FINGERWAG, Self.ANIM_DISMISS)
            Beat(_followTarget, Self.ANIM_NECKTOUCH, 0.3)
            _followTarget.Say(_tpFollow, None, false)
            Crowd(_followTarget, _tpFollow, Self.CROWD_SUSPECT, 1000.0, None, true)
            storageutil.SetFloatValue(_followTarget, "NSR_V2_Followed", Now() + 180.0)
            if nsr_native.NSR_Debug()
                nsr_util.Log("Following: " + _followTarget + " confronts you")
            endif
            FollowGuard(akNear)
            _followTarget = None
        endif
        return
    endif
    if afMoved < 60.0
        return
    endif
    Actor best = None
    float bestD = 700.0
    Now = Now()
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if Bystander(a) && !a.IsGuard() && !_react.HasSlot(a) && Now >= storageutil.GetFloatValue(a, "NSR_V2_Followed", 0.0)
            float d = a.GetDistance(_player)
            if d < bestD
                best = a
                bestD = d
            endif
        endif
        i = i + 1
    endwhile
    if best
        _followTarget = best
        _followTicks = 1
        _followStep = 0
        _followFromX = best.GetPositionX()
        _followFromY = best.GetPositionY()
    endif
EndFunction

Function FollowGuard(Actor[] akNear)
    Actor nearGuard = None
    float best = 2000.0
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if a && a.IsGuard() && !a.IsDead() && !a.IsInCombat() && !_react.HasSlot(a)
            float d = a.GetDistance(_player)
            if d < best
                nearGuard = a
                best = d
            endif
        endif
        i = i + 1
    endwhile
    if nearGuard
        utility.Wait(3.0)
        nsr_util.SetValue(nsr_ids.G_V2_FollowStep(), 3.0)
        _react.Request(nearGuard, _player, _react.MODE_KEEPEYE, 30.0, _react.TAG_FOLLOW)
        MaybeNSRAnim4(nearGuard, Self.ANIM_FINGERWAG, Self.ANIM_HIPS, Self.ANIM_HILT, Self.ANIM_POINT)
        nearGuard.Say(_tpFollow, None, false)
        Crowd(nearGuard, _tpFollow, Self.CROWD_SUSPECT, 1500.0, None, true)
    endif
EndFunction

Function SleepWatchCheck(Actor[] akNear, float afNow)
    if _player.IsSneaking()
        _sleeper = None
        return
    endif
    Actor found = None
    int i = 0
    while akNear && i < akNear.Length && !found
        Actor a = akNear[i]
        if a && !a.IsDead() && a.GetSleepState() == 3 && a.GetDistance(_player) < 150.0 && !a.IsPlayerTeammate() && a.GetRelationshipRank(_player) < 3 && Hum(a)
            found = a
        endif
        i = i + 1
    endwhile
    if !found || !(found == _sleeper)
        _sleeper = found
        _sleeperTicks = 0
        return
    endif
    _sleeperTicks = _sleeperTicks + 1
    if _sleeperTicks < 1 || afNow < storageutil.GetFloatValue(found, "NSR_V2_WokenAt", 0.0)
        return
    endif
    storageutil.SetFloatValue(found, "NSR_V2_WokenAt", afNow + 600.0)
    _sleeper = None
    found.PlayIdle(_idleBedExit)
    _react.Request(found, _player, _react.MODE_FLEE, 8.0, _react.TAG_SLEEPWATCH)
    found.Say(_tpSleepWake, None, false)
    Crowd(found, _tpSleepWake, Self.CROWD_ALARM, 1500.0, None, true)
    SleepWatchMark(found, 0)
    Cell home = found.GetParentCell()
    int k = 0
    while akNear && k < akNear.Length
        Actor b = akNear[k]
        if b && !(b == found) && !b.IsDead() && b.GetParentCell() == home && Hum(b) && !b.IsPlayerTeammate()
            SleepWatchMark(b, 1)
            Face(b, Self.FACE_FEAR, Self.FACE_SURPRISE, 0.8)
        endif
        k = k + 1
    endwhile
    _sleepWatchUntil = Days() + 1.0
    if nsr_native.NSR_Debug()
        nsr_util.Log("Watching them sleep: " + found + " woke up screaming")
    endif
EndFunction

Function SleepWatchMark(Actor akActor, int aiRank)
    if !akActor.IsInFaction(_facSleepWatch)
        akActor.AddToFaction(_facSleepWatch)
        storageutil.FormListAdd(None, "NSR_V2_SleepWatch", akActor, false)
    endif
    akActor.SetFactionRank(_facSleepWatch, aiRank)
EndFunction

Function EndSleepWatch()
    _sleepWatchUntil = -1.0
    int n = storageutil.FormListCount(None, "NSR_V2_SleepWatch")
    int i = 0
    while i < n
        Actor a = (storageutil.FormListGet(None, "NSR_V2_SleepWatch", i) as Actor)
        if a
            a.RemoveFromFaction(_facSleepWatch)
        endif
        i = i + 1
    endwhile
    storageutil.FormListClear(None, "NSR_V2_SleepWatch")
EndFunction

Event OnPlayerBumped(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor a = (akSender as Actor)
    int count = (afNumArg as int)
    if !a || count < 2 || !V2On(nsr_ids.G_V2_Bump(), nsr_ids.G_QuickFixesEnabled()) || a.IsInCombat() || a.IsPlayerTeammate()
        return
    endif
    utility.Wait(1.5)
    int bumpStep = 2
    if count >= 3
        bumpStep = 3
        _react.Request(a, _player, _react.MODE_KEEPEYE, 10.0, _react.TAG_BUMP)
    endif
    nsr_util.SetValue(nsr_ids.G_V2_BumpStep(), bumpStep)
    a.SetLookAt(_player, false)
    MaybeNSRAnim4(a, Self.ANIM_HEADSHAKE, Self.ANIM_STARTLE, Self.ANIM_DISMISS, Self.ANIM_SHOO)
    Beat(a, Self.ANIM_SMOOTH, 0.35)
    a.Say(_tpBump, None, false)
    Crowd(a, _tpBump, Self.CROWD_NUISANCE, 800.0, None, true)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Bumped into " + a + " (" + count + " this minute)")
    endif
EndEvent

bool Function OwnedByOther(ObjectReference akRef)
    if !akRef
        return false
    endif
    ActorBase ab = akRef.GetActorOwner()
    Faction fo = akRef.GetFactionOwner()
    if !ab && !fo
        Cell c = akRef.GetParentCell()
        if c
            ab = c.GetActorOwner()
            fo = c.GetFactionOwner()
        endif
    endif
    if ab
        return !(ab == _player.GetActorBase())
    endif
    return fo && !_player.IsInFaction(fo)
EndFunction

bool Function Owns(Actor akActor, ObjectReference akRef)
    ActorBase ab = akRef.GetActorOwner()
    Faction fo = akRef.GetFactionOwner()
    if !ab && !fo
        Cell c = akRef.GetParentCell()
        if c
            ab = c.GetActorOwner()
            fo = c.GetFactionOwner()
        endif
    endif
    if ab
        return akActor.GetActorBase() == ab || akActor.GetLeveledActorBase() == ab
    endif
    return fo && akActor.IsInFaction(fo)
EndFunction

Actor Function OwnerWatching(ObjectReference akRef, float afRadius)
    Actor[] near = Scan(_player, afRadius)
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if Bystander(a) && Owns(a, akRef) && a.HasLOS(_player)
            return a
        endif
        i = i + 1
    endwhile
    return None
EndFunction

Function TheirStuff(Actor[] akNear, float afNow)
    int MED = nsr_ids.G_MediumEnabled()
    bool busy = _player.IsInCombat() || ui.IsMenuOpen("Dialogue Menu")
    if !busy && V2On(nsr_ids.G_V2_Eavesdrop(), MED)
        EavesdropCheck(akNear, afNow)
    endif
    if V2On(nsr_ids.G_V2_PutDown(), MED)
        GrabCheck(afNow)
    endif
    if afNow >= _hatCheckAt
        _hatCheckAt = afNow + 10.0
        if !busy && V2On(nsr_ids.G_V2_MyHat(), nsr_ids.G_ClothingEnabled())
            MyHatCheck(akNear, afNow)
        endif
    endif
    if _myHatUntil > 0.0 && Days() >= _myHatUntil
        EndMyHat()
    endif
EndFunction

Event OnNPCChatter(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor a = (akSender as Actor)
    if a
        storageutil.SetFloatValue(a, "NSR_V2_ChatAt", Now())
    endif
EndEvent

Function EavesdropCheck(Actor[] akNear, float afNow)
    Actor a1 = None
    Actor a2 = None
    int i = 0
    while akNear && i < akNear.Length && !a2
        Actor a = akNear[i]
        if Bystander(a) && !_react.HasSlot(a) && a.GetDistance(_player) < 300.0 && afNow - storageutil.GetFloatValue(a, "NSR_V2_ChatAt", -100.0) < 15.0 && afNow >= storageutil.GetFloatValue(a, "NSR_V2_EavesReady", 0.0)
            if !a1
                a1 = a
            elseif a.GetDistance(a1) < 350.0
                a2 = a
            endif
        endif
        i = i + 1
    endwhile
    if !a2
        _eavesA = None
        _eavesTicks = 0
        return
    endif
    if !(a1 == _eavesA) && !(a2 == _eavesA)
        _eavesA = a1
        _eavesTicks = 0
    endif
    _eavesTicks = _eavesTicks + 1
    if _eavesTicks < 3
        return
    endif
    _eavesA = None
    _eavesTicks = 0
    storageutil.SetFloatValue(a1, "NSR_V2_EavesReady", afNow + 120.0)
    storageutil.SetFloatValue(a2, "NSR_V2_EavesReady", afNow + 120.0)
    a1.SetLookAt(_player, false)
    MaybeNSRAnim4(a1, Self.ANIM_HEADSHAKE, Self.ANIM_ARMSCROSSED, Self.ANIM_HIPS, Self.ANIM_WHISPER)
    MaybeNSRAnim3(a2, Self.ANIM_GLANCE, Self.ANIM_WHISPER, Self.ANIM_DISMISS)
    a1.Say(_tpEavesdrop, None, false)
    _react.Request(a1, _player, _react.MODE_BACKAWAY, 15.0, _react.TAG_EAVESDROP)
    _react.Request(a2, _player, _react.MODE_BACKAWAY, 15.0, _react.TAG_EAVESDROP)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Eavesdropping: " + a1 + " and " + a2 + " move off")
    endif
EndFunction

Event OnMenuOpen(string asMenuName)
    if !_ready
        return
    endif
    ObjectReference ref = game.GetCurrentCrosshairRef()
    if asMenuName == "ContainerMenu"
        Actor victim = (ref as Actor)
        _pickpocketing = victim && !victim.IsDead() && !victim.IsPlayerTeammate()
    endif
    if Now() < _ownerReadyAt
        return
    endif
    int MED = nsr_ids.G_MediumEnabled()
    if !ref || (ref as Actor)
        return
    endif
    bool chest = asMenuName == "ContainerMenu" && V2On(nsr_ids.G_V2_Rummage(), MED)
    bool diary = asMenuName == "Book Menu" && V2On(nsr_ids.G_V2_Diary(), MED) && _flPrivateBooks && _flPrivateBooks.HasForm(ref.GetBaseObject())
    if !chest && !diary || !OwnedByOther(ref)
        return
    endif
    Actor Owner = OwnerWatching(ref, 1500.0)
    if !Owner
        return
    endif
    _ownerReadyAt = Now() + 30.0
    Owner.SetLookAt(_player, false)
    _react.Request(Owner, _player, _react.MODE_KEEPEYE, 15.0, _react.TAG_OWNER)
    if chest
        MaybeNSRAnim3(Owner, Self.ANIM_HEADSHAKE, Self.ANIM_FINGERWAG, Self.ANIM_DISMISS)
        Beat(Owner, Self.ANIM_NECKTOUCH, 0.3)
        Owner.Say(_tpRummage, None, false)
        Crowd(Owner, _tpRummage, Self.CROWD_SUSPECT, 1500.0, None, true)
        if nsr_native.NSR_Debug()
            nsr_util.Log("Rummaging: " + Owner + " saw you in their things")
        endif
    else
        MaybeNSRAnim3(Owner, Self.ANIM_HEADSHAKE, Self.ANIM_ARMSCROSSED, Self.ANIM_HIPS)
        Beat(Owner, Self.ANIM_FACETOUCH, 0.35)
        Face(Owner, Self.FACE_SHAME, 0, 0.5)
        Owner.Say(_tpDiary, None, false)
        Crowd(Owner, _tpDiary, Self.CROWD_SUSPECT, 1500.0, None, true)
        if nsr_native.NSR_Debug()
            nsr_util.Log("Reading their diary: " + Owner + " caught you")
        endif
    endif
EndEvent

Event OnMenuClose(string asMenuName)
    if asMenuName == "ContainerMenu"
        _pickpocketing = false
    endif
EndEvent

Function Harvested()
    if Now() < _harvestReadyAt || !V2On(nsr_ids.G_V2_Harvest(), nsr_ids.G_MediumEnabled()) || !_flCrops
        return
    endif
    ObjectReference crop = game.FindClosestReferenceOfAnyTypeInListFromRef(_flCrops, _player, 250.0)
    if !crop
        return
    endif
    Actor farmer = None
    if OwnedByOther(crop)
        farmer = OwnerWatching(crop, 2000.0)
    endif
    if !farmer
        Actor[] near = Scan(_player, 2000.0)
        int i = 0
        while near && i < near.Length && !farmer
            Actor a = near[i]
            if Bystander(a) && a.IsInFaction(_facFarmer) && a.HasLOS(_player)
                farmer = a
            endif
            i = i + 1
        endwhile
    endif
    if !farmer
        return
    endif
    _harvestReadyAt = Now() + 20.0
    farmer.SetLookAt(_player, false)
    _react.Request(farmer, _player, _react.MODE_KEEPEYE, 10.0, _react.TAG_OWNER)
    MaybeNSRAnim4(farmer, Self.ANIM_HEADSHAKE, Self.ANIM_FINGERWAG, Self.ANIM_HIPS, Self.ANIM_SHOO)
    Beat(farmer, Self.ANIM_GOAWAY, 0.25)
    farmer.Say(_tpHarvest, None, false)
    Crowd(farmer, _tpHarvest, Self.CROWD_NUISANCE, 1500.0, None, true)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Harvesting their crops: " + farmer + " saw you")
    endif
EndFunction

Function GrabCheck(float afNow)
    ObjectReference held = game.GetPlayerGrabbedRef()
    if !held || (held as Actor)
        if _grabOwner
            _react.ReleaseActor(_grabOwner)
        endif
        _grabRef = None
        _grabOwner = None
        _grabStep = 0
        return
    endif
    if !(held == _grabRef)
        _grabRef = held
        _grabOwner = None
        _grabStep = 0
        _grabFromX = _player.GetPositionX()
        _grabFromY = _player.GetPositionY()
        if !OwnedByOther(held)
            return
        endif
        _grabOwner = OwnerWatching(held, 1500.0)
        if _grabOwner
            _grabStep = 1
            nsr_util.SetValue(nsr_ids.G_V2_GrabStep(), 1.0)
            _grabOwner.SetLookAt(_player, false)
            MaybeNSRAnim3(_grabOwner, Self.ANIM_HEADSHAKE, Self.ANIM_FINGERWAG, Self.ANIM_FIST)
            _grabOwner.Say(_tpPutDown, None, false)
            Crowd(_grabOwner, _tpPutDown, Self.CROWD_SUSPECT, 1200.0, None, true)
            if nsr_native.NSR_Debug()
                nsr_util.Log("Put that down: " + _grabOwner)
            endif
        endif
        return
    endif
    if _grabStep == 1 && _grabOwner && !_grabOwner.IsDead()
        float dx = _player.GetPositionX() - _grabFromX
        float dy = _player.GetPositionY() - _grabFromY
        if dx * dx + dy * dy > 300.0 * 300.0
            _grabStep = 2
            nsr_util.SetValue(nsr_ids.G_V2_GrabStep(), 2.0)
            _react.Request(_grabOwner, _player, _react.MODE_SHELTER, 30.0, _react.TAG_PUTDOWN)
            Face(_grabOwner, Self.FACE_ANGER, Self.FACE_SURPRISE, 1.0)
            _grabOwner.Say(_tpPutDown, None, false)
            if nsr_native.NSR_Debug()
                nsr_util.Log("Put that down: " + _grabOwner + " follows you")
            endif
        endif
    endif
EndFunction

Function NoteProvenance(Form akItem, ObjectReference akRef, ObjectReference akSource)
    if _bartering
        storageutil.UnsetFormValue(akItem, "NSR_V2_TakenFrom")
        return
    endif
    ActorBase Owner = None
    Actor fromActor = (akSource as Actor)
    if fromActor
        if _pickpocketing && !fromActor.IsDead()
            Owner = fromActor.GetActorBase()
        endif
    elseif akSource
        Owner = akSource.GetActorOwner()
        if !Owner && akSource.GetParentCell()
            Owner = akSource.GetParentCell().GetActorOwner()
        endif
    elseif akRef
        Owner = akRef.GetActorOwner()
        if !Owner && akRef.GetParentCell()
            Owner = akRef.GetParentCell().GetActorOwner()
        endif
    endif
    if Owner && !(Owner == _player.GetActorBase())
        storageutil.SetFormValue(akItem, "NSR_V2_TakenFrom", Owner)
    endif
EndFunction

Function MyHatCheck(Actor[] akNear, float afNow)
    int[] slots = NewArr_int7()
    slots[0] = 1
    slots[1] = 4096
    slots[2] = 4
    slots[3] = 8
    slots[4] = 128
    slots[5] = 32
    slots[6] = 64
    int S = 0
    while S < 7
        Form worn = _player.GetWornForm(slots[S])
        ActorBase Owner = None
        if worn
            Owner = (storageutil.GetFormValue(worn, "NSR_V2_TakenFrom") as ActorBase)
        endif
        if Owner
            int i = 0
            while akNear && i < akNear.Length
                Actor a = akNear[i]
                if Bystander(a) && (a.GetActorBase() == Owner || a.GetLeveledActorBase() == Owner) && a.GetDistance(_player) < 1500.0 && a.HasLOS(_player) && afNow >= storageutil.GetFloatValue(a, "NSR_V2_HatSeen", 0.0)
                    int slotKind = 5
                    if S <= 1
                        slotKind = 1
                    elseif S == 2
                        slotKind = 2
                    elseif S == 3
                        slotKind = 3
                    elseif S == 4
                        slotKind = 4
                    endif
                    MyHatSpotted(a, akNear, slotKind, afNow)
                    return
                endif
                i = i + 1
            endwhile
        endif
        S = S + 1
    endwhile
EndFunction

Function MyHatSpotted(Actor akOwner, Actor[] akNear, int aiSlotKind, float afNow)
    storageutil.SetFloatValue(akOwner, "NSR_V2_HatSeen", afNow + 600.0)
    nsr_util.SetValue(nsr_ids.G_V2_HatSlot(), aiSlotKind)
    akOwner.SetLookAt(_player, false)
    _react.Request(akOwner, _player, _react.MODE_KEEPEYE, 15.0, _react.TAG_MYHAT)
    MaybeNSRAnim4(akOwner, Self.ANIM_FINGERWAG, Self.ANIM_ARMSCROSSED, Self.ANIM_HIPS, Self.ANIM_FIST)
    akOwner.Say(_tpMyHat, None, false)
    Crowd(akOwner, _tpMyHat, Self.CROWD_SUSPECT, 1500.0, None, true)
    MyHatMark(akOwner, 0)
    int heard = 0
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if !(a == akOwner) && Bystander(a) && a.GetDistance(akOwner) < 1500.0 && !a.IsInFaction(_facMyHat)
            MyHatMark(a, 1)
            Face(a, Self.FACE_CONTEMPT, Self.FACE_SURPRISE, 0.6)
            heard = heard + 1
        endif
        i = i + 1
    endwhile
    _myHatUntil = Days() + 1.0
    if nsr_native.NSR_Debug()
        nsr_util.Log("That's my hat: " + akOwner + " (slot kind " + aiSlotKind + "), " + heard + " heard")
    endif
EndFunction

Function MyHatMark(Actor akActor, int aiRank)
    if !akActor.IsInFaction(_facMyHat)
        akActor.AddToFaction(_facMyHat)
        storageutil.FormListAdd(None, "NSR_V2_MyHat", akActor, false)
    endif
    akActor.SetFactionRank(_facMyHat, aiRank)
EndFunction

Function EndMyHat()
    _myHatUntil = -1.0
    int n = storageutil.FormListCount(None, "NSR_V2_MyHat")
    int i = 0
    while i < n
        Actor a = (storageutil.FormListGet(None, "NSR_V2_MyHat", i) as Actor)
        if a
            a.RemoveFromFaction(_facMyHat)
        endif
        i = i + 1
    endwhile
    storageutil.FormListClear(None, "NSR_V2_MyHat")
EndFunction

Function OddThings(Actor[] akNear, float afNow)
    if V2On(nsr_ids.G_V2_Statue(), nsr_ids.G_QuickFixesEnabled())
        StatueCheck(akNear, afNow)
    endif
    if afNow >= _plantCheckAt
        _plantCheckAt = afNow + 30.0
        PlantedTick()
        TalkSpamTick(afNow)
    endif
    if _mindGossipUntil > 0.0 && Days() >= _mindGossipUntil
        _mindGossipUntil = -1.0
        ClearFactionList(_facMindGossip, "NSR_V2_MindGossip")
    endif
EndFunction

Function FactionListMark(Actor akActor, Faction akFaction, string asList, int aiRank)
    if !akActor.IsInFaction(akFaction)
        akActor.AddToFaction(akFaction)
        storageutil.FormListAdd(None, asList, akActor, false)
    endif
    akActor.SetFactionRank(akFaction, aiRank)
EndFunction

Function ClearFactionList(Faction akFaction, string asList)
    int n = storageutil.FormListCount(None, asList)
    int i = 0
    while i < n
        Actor a = (storageutil.FormListGet(None, asList, i) as Actor)
        if a
            a.RemoveFromFaction(akFaction)
        endif
        i = i + 1
    endwhile
    storageutil.FormListClear(None, asList)
EndFunction

Event OnMindMagic(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor target = (akSender as Actor)
    int kind = (afNumArg as int)
    if !target || kind < 1 || !V2On(nsr_ids.G_V2_MindMagic(), nsr_ids.G_MediumEnabled())
        return
    endif
    if kind == 2 && kid(target)
        kind = 4
    endif
    if kind == 1
        Face(target, Self.FACE_HAPPY, Self.FACE_SADNESS, 1.0)
    elseif kind == 3
        Face(target, Self.FACE_ANGER, 0, 1.0)
    else
        Face(target, Self.FACE_FEAR, Self.FACE_SURPRISE, 1.0)
    endif
    nsr_native.NSR_FaceNear(target, 1500.0, Self.FACE_SURPRISE, Self.FACE_FEAR, 0.6)
    Actor[] near = Scan(target, 1500.0)
    Actor speaker = None
    float best = 1500.0
    int witnesses = 0
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if !(a == target) && Bystander(a) && (a.HasLOS(_player) || a.HasLOS(target)) && !(kind == 4 && kid(a))
            int Gossip = kind
            if Gossip == 4
                Gossip = 2
            endif
            FactionListMark(a, _facMindGossip, "NSR_V2_MindGossip", Gossip)
            witnesses = witnesses + 1
            float d = a.GetDistance(target)
            if d < best
                speaker = a
                best = d
            endif
            if kind == 3 && !_react.HasSlot(a)
                _react.Request(a, target, _react.MODE_BACKAWAY, 10.0, _react.TAG_MINDMAGIC)
            endif
        endif
        i = i + 1
    endwhile
    if !speaker
        return
    endif
    _mindGossipUntil = Days() + 1.0
    nsr_util.SetValue(nsr_ids.G_V2_MindKind(), kind)
    speaker.SetLookAt(_player, false)
    if kind == 3
        MaybeNSRAnim2(speaker, Self.ANIM_HANDSUP, Self.ANIM_GASP)
    elseif kind == 4
        MaybeNSRAnim2(speaker, Self.ANIM_FIST, Self.ANIM_FINGERWAG)
    else
        MaybeNSRAnim3(speaker, Self.ANIM_STARTLE, Self.ANIM_GLANCE, Self.ANIM_GASP)
    endif
    speaker.Say(_tpMindMagic, None, false)
    Crowd(speaker, _tpMindMagic, Self.CROWD_ALARM, 1500.0, target, false)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Mind magic (kind " + kind + ") on " + target + ": " + witnesses + " witness(es), " + speaker + " speaks")
    endif
EndEvent

Event OnParalyzed(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor target = (akSender as Actor)
    if !target || !V2On(nsr_ids.G_V2_Paralysis(), nsr_ids.G_MediumEnabled()) || !InSettlement(target)
        return
    endif
    nsr_native.NSR_FaceNear(target, 2000.0, Self.FACE_FEAR, Self.FACE_SURPRISE, 0.7)
    Actor[] near = Scan(target, 2000.0)
    Actor speaker = None
    float best = 2000.0
    int rushed = 0
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if !(a == target) && Civ(a) && !a.IsInCombat()
            float d = a.GetDistance(target)
            if rushed < 3 && !_react.HasSlot(a) && _react.FreeSlots() > 1 && _react.Request(a, target, _react.MODE_SHELTER, 20.0, _react.TAG_PARALYSIS)
                rushed = rushed + 1
            endif
            if d < best && a.HasLOS(target)
                speaker = a
                best = d
            endif
        endif
        i = i + 1
    endwhile
    if speaker
        MaybeNSRAnim2(speaker, Self.ANIM_STARTLE, Self.ANIM_GASP)
        speaker.Say(_tpParalysis, None, false)
        Crowd(speaker, _tpParalysis, Self.CROWD_MISHAP, 1500.0, target, false)
    endif
    if nsr_native.NSR_Debug()
        nsr_util.Log("Paralysis: " + target + ", " + rushed + " rush over")
    endif
EndEvent

Function StatueCheck(Actor[] akNear, float afNow)
    float px = _player.GetPositionX()
    float py = _player.GetPositionY()
    float turn = math.abs(_player.GetAngleZ() - _statueAngle)
    bool still = math.abs(px - _statueX) < 20.0 && math.abs(py - _statueY) < 20.0 && turn < 5.0
    if !still || !(_player.GetSitState() == 0) || _player.IsInCombat() || !InSettlement(_player)
        _statueX = px
        _statueY = py
        _statueAngle = _player.GetAngleZ()
        _statueSince = afNow
        if _statueStep > 0
            nsr_native.NSR_FaceNear(_player, 600.0, Self.FACE_SURPRISE, Self.FACE_FEAR, 0.9)
            _react.ReleaseTag(_react.TAG_STATUE)
        endif
        _statueStep = 0
        return
    endif
    float stood = afNow - _statueSince
    if _statueStep == 0 && stood >= 120.0
        _statueStep = 1
        _statueNextAt = afNow + 60.0
        StatuePoke(akNear, 1)
    elseif _statueStep >= 1 && _statueStep < 4 && afNow >= _statueNextAt
        _statueStep = _statueStep + 1
        _statueNextAt = afNow + 60.0
        StatuePoke(akNear, 2)
    endif
EndFunction

Function StatuePoke(Actor[] akNear, int aiStep)
    int kids = 0
    bool adult = false
    Actor speaker = None
    float best = 1500.0
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if Civ(a) && !a.IsInCombat() && a.GetDistance(_player) < 1500.0
            if !_react.HasSlot(a) && _react.FreeSlots() > 2
                if kid(a) && kids < 2
                    if _react.Request(a, _player, _react.MODE_SHELTER, 45.0, _react.TAG_STATUE)
                        kids = kids + 1
                    endif
                elseif !kid(a) && !adult
                    adult = _react.Request(a, _player, _react.MODE_SHELTER, 45.0, _react.TAG_STATUE)
                endif
            endif
            float d = a.GetDistance(_player)
            if d < best && a.HasLOS(_player)
                speaker = a
                best = d
            endif
        endif
        i = i + 1
    endwhile
    if speaker
        nsr_util.SetValue(nsr_ids.G_V2_StatueStep(), aiStep)
        MaybeNSRAnim4(speaker, Self.ANIM_SHRUG, Self.ANIM_POINTLAUGH, Self.ANIM_SCRATCH, Self.ANIM_CHIN)
        Beat(speaker, Self.ANIM_SHAKESLIP, 0.3)
        speaker.Say(_tpStatue, None, false)
        Crowd(speaker, _tpStatue, Self.CROWD_CURIOUS, 1500.0, None, false)
    endif
    if nsr_native.NSR_Debug()
        nsr_util.Log("The statue (step " + aiStep + "): " + kids + " kid(s) come to poke you, " + speaker + " speaks")
    endif
EndFunction

Function Planted(Form akItem, Actor akMark)
    if !V2On(nsr_ids.G_V2_Planted(), nsr_ids.G_QuickFixesEnabled())
        return
    endif
    int kind = 1
    potion food = (akItem as potion)
    if akItem == _gold
        kind = 3
    elseif food && food.IsFood()
        kind = 2
    elseif (akItem as weapon) || (akItem as armor)
        kind = 4
    endif
    storageutil.SetIntValue(akMark, "NSR_V2_PlantKind", kind)
    storageutil.SetFloatValue(akMark, "NSR_V2_PlantDue", Days() + 1.0 / 24.0)
    storageutil.FormListAdd(None, "NSR_V2_PlantedOn", akMark, false)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Planted (kind " + kind + ") on " + akMark)
    endif
EndFunction

Function PlantedTick()
    float today = Days()
    int k = storageutil.FormListCount(None, "NSR_V2_PlantedOn") - 1
    while k >= 0
        Actor a = (storageutil.FormListGet(None, "NSR_V2_PlantedOn", k) as Actor)
        if !a || a.IsDead()
            storageutil.FormListRemoveAt(None, "NSR_V2_PlantedOn", k)
        else
            float due = storageutil.GetFloatValue(a, "NSR_V2_PlantDue", 0.0)
            if today >= due + 1.0
                a.RemoveFromFaction(_facPlanted)
                storageutil.FormListRemoveAt(None, "NSR_V2_PlantedOn", k)
            elseif today >= due && !a.IsInFaction(_facPlanted)
                a.AddToFaction(_facPlanted)
                a.SetFactionRank(_facPlanted, storageutil.GetIntValue(a, "NSR_V2_PlantKind", 1))
                int pk = storageutil.GetIntValue(a, "NSR_V2_PlantKind", 1)
                if pk == 3
                    Face(a, Self.FACE_SURPRISE, Self.FACE_HAPPY, 1.0)
                elseif pk == 4
                    Face(a, Self.FACE_FEAR, Self.FACE_SURPRISE, 1.0)
                else
                    Face(a, Self.FACE_SURPRISE, Self.FACE_DISGUST, 1.0)
                endif
            endif
        endif
        k = k - 1
    endwhile
EndFunction

Event OnAnimationEvent(ObjectReference akSource, string asEventName)
    float Now
    if !(akSource == _player)
        return
    endif
    FallEvent(asEventName)
    if !(asEventName == "JumpUp") || !_jumps
        return
    endif
    Now = Now()
    _jumps[_jumpNext] = Now
    _jumpNext = (_jumpNext + 1) % 5
    float oldest = _jumps[_jumpNext]
    if oldest <= 0.0 || Now - oldest > 20.0 || Now < _bunnyReadyAt
        return
    endif
    if !V2On(nsr_ids.G_V2_Bunny(), nsr_ids.G_QuickFixesEnabled()) || _player.IsInCombat() || !InSettlement(_player)
        return
    endif
    _bunnyReadyAt = Now + 60.0
    Actor[] near = Scan(_player, 1500.0)
    Actor speaker = None
    float best = 1500.0
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if Bystander(a) && a.HasLOS(_player)
            float d = a.GetDistance(_player)
            if d < best
                speaker = a
                best = d
            endif
            if kid(a) && d < 1000.0
                debug.SendAnimationEvent(a, "JumpStandingStart")
                Face(a, Self.FACE_HAPPY, Self.FACE_SURPRISE, 1.0)
            endif
        endif
        i = i + 1
    endwhile
    if speaker
        speaker.SetLookAt(_player, false)
        MaybeNSRAnim4(speaker, Self.ANIM_SHRUG, Self.ANIM_POINTLAUGH, Self.ANIM_SCRATCH, Self.ANIM_CHIN)
        Beat(speaker, Self.ANIM_SHAKESLIP, 0.3)
        speaker.Say(_tpBunny, None, false)
        Crowd(speaker, _tpBunny, Self.CROWD_CURIOUS, 1500.0, None, false)
    endif
    if nsr_native.NSR_Debug()
        nsr_util.Log("Bunny-hopping: " + speaker + " speaks")
    endif
EndEvent

Function TalkSpam(Actor akActor)
    float Now
    if !akActor || !_facTalkSpam || !V2On(nsr_ids.G_V2_TalkSpam(), nsr_ids.G_QuickFixesEnabled())
        return
    endif
    Now = Now()
    int count = 0
    if Now - storageutil.GetFloatValue(akActor, "NSR_V2_TalkAt", -1000.0) <= 60.0
        count = storageutil.GetIntValue(akActor, "NSR_V2_TalkCount", 0)
    endif
    count = count + 1
    storageutil.SetIntValue(akActor, "NSR_V2_TalkCount", count)
    storageutil.SetFloatValue(akActor, "NSR_V2_TalkAt", Now)
    if count >= 4
        FactionListMark(akActor, _facTalkSpam, "NSR_V2_TalkSpam", 1)
        MaybeNSRAnim2(akActor, Self.ANIM_SIGH, Self.ANIM_FACEPALM)
        Beat2(akActor, Self.ANIM_NECKTOUCH, Self.ANIM_FOREHEADRUB, 0.35)
    elseif count >= 2
        FactionListMark(akActor, _facTalkSpam, "NSR_V2_TalkSpam", 0)
    endif
EndFunction

Function TalkSpamTick(float afNow)
    int k = storageutil.FormListCount(None, "NSR_V2_TalkSpam") - 1
    while k >= 0
        Actor a = (storageutil.FormListGet(None, "NSR_V2_TalkSpam", k) as Actor)
        if !a || afNow - storageutil.GetFloatValue(a, "NSR_V2_TalkAt", -1000.0) > 60.0
            if a
                a.RemoveFromFaction(_facTalkSpam)
                storageutil.SetIntValue(a, "NSR_V2_TalkCount", 0)
            endif
            storageutil.FormListRemoveAt(None, "NSR_V2_TalkSpam", k)
        endif
        k = k - 1
    endwhile
EndFunction

Function InnAndRenown(Actor[] akNear, float afNow)
    int tl = nsr_ids.G_TownLifeEnabled()
    Location here = PlayerLoc()
    nsr_util.SetFlag(nsr_ids.G_V2_RoundBoughtHere(), here && Days() - storageutil.GetFloatValue(here, "NSR_V2_RoundDay", -10.0) < 1.0)
    if afNow >= _repCheckAt
        _repCheckAt = afNow + 30.0
        GenerosityRep()
        RoadSafer()
    endif
    if V2On(nsr_ids.G_V2_SongAgain(), tl) && PlayerInside()
        SongWatch(akNear)
    else
        _songNow = -1
    endif
EndFunction

Function GenerosityRep()
    int rep = 0
    if V2On(nsr_ids.G_V2_Generosity(), nsr_ids.G_QuickFixesEnabled())
        int gifts = storageutil.GetIntValue(None, "NSR_V2_BeggarGifts", 0)
        if gifts >= 15
            rep = 3
        elseif gifts >= 5
            rep = 2
        elseif gifts >= 1 && _player.GetItemCount(_gold) >= 2000
            rep = 1
        endif
    endif
    nsr_util.SetValue(nsr_ids.G_V2_GenerosityRep(), rep)
EndFunction

Event OnBuyRound(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Location here = PlayerLoc()
    if here
        storageutil.SetFloatValue(here, "NSR_V2_RoundDay", Days())
    endif
    nsr_util.SetFlag(nsr_ids.G_V2_RoundBoughtHere(), true)
    Actor keeper = (akSender as Actor)
    Face(keeper, Self.FACE_HAPPY, 0, 1.0)
    MaybeNSRAnim3(keeper, Self.ANIM_RUBHANDS, Self.ANIM_COUNT, Self.ANIM_NOD)
    Beat(keeper, Self.ANIM_COINS, 0.3)
    Actor[] near = Scan(_player, 2500.0)
    Actor[] toasters = NewArr_Actor3()
    int n = 0
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if !(a == keeper) && Civ(a) && !a.IsInCombat() && !kid(a)
            if utility.RandomInt(0, 1) == 0
                a.PlayIdle(_idleCheer)
            else
                a.PlayIdle(_idleApplaud)
            endif
            Face(a, Self.FACE_HAPPY, Self.FACE_SURPRISE, 0.8)
            if n < 3
                toasters[n] = a
                n = n + 1
            endif
        endif
        i = i + 1
    endwhile
    int k = 0
    while k < n
        utility.Wait(2.0)
        toasters[k].SetLookAt(_player, false)
        toasters[k].Say(_tpToast, None, false)
        MaybeNSRAnim2(toasters[k], Self.ANIM_BOW, Self.ANIM_NOD)
        k = k + 1
    endwhile
    if n > 0
        Crowd(toasters[n - 1], _tpToast, Self.CROWD_CHEER, 2000.0, None, false)
    endif
    if nsr_native.NSR_Debug()
        nsr_util.Log("Drinks are on you: " + n + " toast(s)")
    endif
EndEvent

Function RoadCleared(Location akOld)
    if !akOld || !akOld.IsCleared() || storageutil.GetIntValue(akOld, "NSR_V2_RoadNoted", 0) == 1
        return
    endif
    if !(_kwDungeon && akOld.HasKeyword(_kwDungeon)) && !(_kwClearable && akOld.HasKeyword(_kwClearable))
        return
    endif
    storageutil.SetIntValue(akOld, "NSR_V2_RoadNoted", 1)
    Location hold = nsr_native.NSR_GetHoldLocation(_player)
    if !hold
        return
    endif
    storageutil.SetFormValue(hold, "NSR_V2_ClearedPlace", akOld)
    storageutil.SetFloatValue(hold, "NSR_V2_ClearedDay", Days())
    _repCheckAt = 0.0
    if nsr_native.NSR_Debug()
        nsr_util.Log("The road's safer: cleared " + akOld + " in " + hold)
    endif
EndFunction

Function RoadSafer()
    bool on = false
    Location place = None
    if _qRoad && V2On(nsr_ids.G_V2_RoadSafer(), nsr_ids.G_TownLifeEnabled()) && InSettlement(_player)
        Location hold = nsr_native.NSR_GetHoldLocation(_player)
        if hold && Days() - storageutil.GetFloatValue(hold, "NSR_V2_ClearedDay", -10.0) < 3.0
            place = (storageutil.GetFormValue(hold, "NSR_V2_ClearedPlace") as Location)
            on = !(place == None)
        endif
    endif
    if on
        if !_qRoad.IsRunning()
            _qRoad.Start()
        endif
        locationalias named = (_qRoad.GetAlias(0) as locationalias)
        if named && !(named.GetLocation() == place)
            named.ForceLocationTo(place)
        endif
    endif
    nsr_util.SetFlag(nsr_ids.G_V2_RoadSaferHere(), on)
EndFunction

Function SongWatch(Actor[] akNear)
    if !_flSongScenes || _flSongScenes.GetSize() < 8
        return
    endif
    int playing = -1
    int S = 0
    while S < 4 && playing < 0
        scene plain = (_flSongScenes.GetAt(S * 2) as scene)
        scene intro = (_flSongScenes.GetAt(S * 2 + 1) as scene)
        if plain && plain.IsPlaying() || intro && intro.IsPlaying()
            playing = S
        endif
        S = S + 1
    endwhile
    if playing == _songNow
        return
    endif
    _songNow = playing
    if playing < 0
        return
    endif
    Actor bard = None
    Actor groaner = None
    float best = 2000.0
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if a && !a.IsDead() && _facBard && a.IsInFaction(_facBard)
            bard = a
        elseif Civ(a) && !kid(a) && !a.IsInCombat()
            float d = a.GetDistance(_player)
            if d < best
                groaner = a
                best = d
            endif
        endif
        i = i + 1
    endwhile
    if !bard
        return
    endif
    float Now = Days()
    if Now - _songFirst[playing] > 1.0 / 24.0
        _songFirst[playing] = Now
        _songCount[playing] = 0
    endif
    _songCount[playing] = _songCount[playing] + 1
    int times = _songCount[playing]
    if times < 2 || !groaner
        return
    endif
    int step = 2
    if times >= 3
        step = 3
    endif
    nsr_util.SetValue(nsr_ids.G_V2_SongRepeat(), step)
    utility.Wait(3.0)
    MaybeNSRAnim3(groaner, Self.ANIM_HEADSHAKE, Self.ANIM_FACEPALM, Self.ANIM_SIGH)
    Beat2(groaner, Self.ANIM_NECKTOUCH, Self.ANIM_FOREHEADRUB, 0.3)
    groaner.Say(_tpSongAgain, None, false)
    if nsr_native.NSR_Debug()
        nsr_util.Log("The song again: song " + playing + " for the " + times + " time(s) this hour, " + groaner + " groans")
    endif
EndFunction

Function AnimalsAndRivals(Actor[] akNear, float afNow)
    int tl = nsr_ids.G_TownLifeEnabled()
    NoDogsCheck(akNear, V2On(nsr_ids.G_V2_NoDogs(), tl))
    if V2On(nsr_ids.G_V2_Wildlife(), tl)
        WildlifeCheck(akNear, afNow)
    endif
EndFunction

Function NoDogsCheck(Actor[] akNear, bool abOn)
    Location here = PlayerLoc()
    bool inn = abOn && PlayerInside() && here && here.HasKeyword(_kwInn)
    Actor dog = None
    int i = 0
    while inn && akNear && i < akNear.Length && !dog
        Actor a = akNear[i]
        if a && !a.IsDead() && a.IsPlayerTeammate() && _flDogs && _flDogs.HasForm(a.GetRace()) && a.GetDistance(_player) < 2000.0
            dog = a
        endif
        i = i + 1
    endwhile
    nsr_util.SetFlag(nsr_ids.G_V2_DogHere(), !(dog == None))
    if !inn
        _dogInn = None
        return
    endif
    if !dog || _dogInn == here
        return
    endif
    _dogInn = here
    Actor keeper = None
    int kids = 0
    int k = 0
    while akNear && k < akNear.Length
        Actor b = akNear[k]
        if b && !b.IsDead() && !b.IsInCombat()
            if b.IsInFaction(_facInnkeeper)
                keeper = b
            elseif kid(b) && kids < 2 && !_react.HasSlot(b) && _react.Request(b, dog, _react.MODE_SHELTER, 20.0, _react.TAG_DOGPET)
                kids = kids + 1
            endif
        endif
        k = k + 1
    endwhile
    if keeper
        keeper.SetLookAt(dog, false)
        MaybeNSRAnim4(keeper, Self.ANIM_SHOO, Self.ANIM_FINGERWAG, Self.ANIM_DISMISS, Self.ANIM_HEADSHAKE)
        Beat(keeper, Self.ANIM_GOAWAY, 0.3)
        keeper.Say(_tpNoDogs, None, false)
        Crowd(keeper, _tpNoDogs, Self.CROWD_NUISANCE, 1500.0, dog, true)
    endif
    if nsr_native.NSR_Debug()
        nsr_util.Log("No dogs in my inn: " + keeper + " objects, " + kids + " kid(s) come to pet " + dog)
    endif
EndFunction

Function WildlifeCheck(Actor[] akNear, float afNow)
    if _critter
        CritterTick(akNear, afNow)
        return
    endif
    if afNow < _wildNextAt || PlayerInside() || _player.IsInCombat() || !InSettlement(_player)
        return
    endif
    _wildNextAt = afNow + 600.0
    float hour = Days()
    hour = (hour - math.Floor(hour)) * 24.0
    if hour < 8.0 || hour >= 18.0 || !(utility.RandomInt(0, 3) == 0)
        return
    endif
    Actor spot = None
    int i = 0
    while akNear && i < akNear.Length && !spot
        Actor a = akNear[i]
        if Civ(a) && !a.IsInInterior()
            float d = a.GetDistance(_player)
            if d > 1500.0 && d < 3000.0 && !_player.HasLOS(a)
                spot = a
            endif
        endif
        i = i + 1
    endwhile
    if !spot
        return
    endif
    int kind = utility.RandomInt(1, 5)
    Form base = _critterBases[kind - 1]
    if !base
        return
    endif
    _critter = (spot.PlaceAtMe(base, 1, false, false) as Actor)
    if !_critter
        return
    endif
    _critterUntil = afNow + 180.0
    _critterTalkAt = afNow + 5.0
    _critterLines = 0
    _critterShooed = false
    nsr_util.SetValue(nsr_ids.G_V2_CritterKind(), kind)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Wildlife in town: " + _critter + " (kind " + kind + ") near " + spot)
    endif
EndFunction

Function CritterTick(Actor[] akNear, float afNow)
    bool gone = _critter.IsDead() || _critter.IsDisabled()
    if !gone && (afNow >= _critterUntil || _critter.GetDistance(_player) > 5000.0)
        if _player.HasLOS(_critter) && _critter.GetDistance(_player) < 5000.0
            _critterUntil = afNow + 30.0
            return
        endif
        _critter.Disable(false)
        _critter.Delete()
        gone = true
    endif
    if gone
        _critter = None
        return
    endif
    if afNow < _critterTalkAt
        return
    endif
    _critterTalkAt = afNow + 20.0
    int chasers = 0
    Actor speaker = None
    Actor nearGuard = None
    float best = 2500.0
    float guardBest = 2500.0
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if Civ(a) || a && a.IsGuard() && !a.IsDead() && !a.IsInCombat()
            float d = a.GetDistance(_critter)
            if a.IsGuard()
                if d < guardBest
                    nearGuard = a
                    guardBest = d
                endif
            elseif kid(a) && chasers < 2 && d < 2000.0 && !_react.HasSlot(a) && _react.Request(a, _critter, _react.MODE_SHELTER, 15.0, _react.TAG_CRITTER)
                chasers = chasers + 1
            endif
            if d < best && a.HasLOS(_critter)
                speaker = a
                best = d
            endif
        endif
        i = i + 1
    endwhile
    if nearGuard && !_critterShooed && !_react.HasSlot(nearGuard)
        _critterShooed = _react.Request(nearGuard, _critter, _react.MODE_SHELTER, 20.0, _react.TAG_CRITTER)
    endif
    if speaker && _critterLines < 3
        _critterLines = _critterLines + 1
        MaybeNSRAnim4(speaker, Self.ANIM_STARTLE, Self.ANIM_SHOO, Self.ANIM_SCRATCH, Self.ANIM_POINTLAUGH)
        speaker.Say(_tpWildlife, None, false)
        Crowd(speaker, _tpWildlife, Self.CROWD_CURIOUS, 2000.0, _critter, false)
    endif
EndFunction

Function RivalMerchant(Actor akMerchant)
    float Now
    if !akMerchant || !_facTrades || !V2On(nsr_ids.G_V2_Rival(), nsr_ids.G_TownLifeEnabled())
        return
    endif
    int kind = TradeKind(akMerchant)
    if kind == 0
        return
    endif
    Now = Now()
    Actor[] near = Scan(_player, 2500.0)
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if a && !(a == akMerchant) && !a.IsDead() && !a.IsInCombat() && TradeKind(a) == kind && Now >= storageutil.GetFloatValue(a, "NSR_V2_RivalAt", 0.0)
            storageutil.SetFloatValue(a, "NSR_V2_RivalAt", Now + 120.0)
            nsr_util.SetValue(nsr_ids.G_V2_RivalKind(), kind)
            a.SetLookAt(_player, false)
            a.Say(_tpRival, None, false)
            MaybeNSRAnim4(akMerchant, Self.ANIM_SHRUG, Self.ANIM_ARMSCROSSED, Self.ANIM_DISMISS, Self.ANIM_CHIN)
            MaybeNSRAnim3(a, Self.ANIM_BECKON, Self.ANIM_OPENPALMS, Self.ANIM_WAVE)
            Face(akMerchant, Self.FACE_CONTEMPT, Self.FACE_ANGER, 1.0)
            if nsr_native.NSR_Debug()
                nsr_util.Log("Rival merchant: " + a + " calls out over " + akMerchant)
            endif
            return
        endif
        i = i + 1
    endwhile
EndFunction

int Function TradeKind(Actor akActor)
    if _facTrades[0] && akActor.IsInFaction(_facTrades[0])
        return 1
    elseif _facTrades[1] && akActor.IsInFaction(_facTrades[1])
        return 2
    elseif _facTrades[2] && akActor.IsInFaction(_facTrades[2])
        return 3
    endif
    int F = 3
    while F < 7
        if _facTrades[F] && akActor.IsInFaction(_facTrades[F])
            return 4
        endif
        F = F + 1
    endwhile
    return 0
EndFunction

Function PartThree(Actor[] akNear, float afNow)
    int QF = nsr_ids.G_QuickFixesEnabled()
    int AMB = nsr_ids.G_AmbientEnabled()
    float d = Days()
    float hour = (d - math.Floor(d)) * 24.0
    GazeTick(afNow)
    TimeJump(akNear, d, QF)
    if V2On(nsr_ids.G_V2_Bucket(), QF)
        BucketTick(akNear, afNow)
    endif
    BucketFlags(d)
    HorseWatch(akNear, d, QF)
    if V2On(nsr_ids.G_V2_Mask(), AMB)
        MaskCheck(akNear, afNow, hour)
    else
        _maskActor = None
    endif
    bool outdoors = !PlayerInside()
    bool town = outdoors && InSettlement(_player)
    if town && V2On(nsr_ids.G_V2_Sunset(), AMB)
        SunsetCheck(akNear, d, hour)
    endif
    RainCheck(akNear, town && V2On(nsr_ids.G_V2_Rain(), AMB))
    if (hour >= 22.0 || hour < 6.0) && V2On(nsr_ids.G_V2_SleepTalk(), AMB)
        SleepTalkCheck(akNear, d)
    endif
    if outdoors && !town && !_player.IsInCombat()
        if V2On(nsr_ids.G_V2_LookBack(), AMB)
            LookBackCheck(akNear, afNow)
        endif
        if !_reunionA && V2On(nsr_ids.G_V2_Reunion(), AMB)
            ReunionCheck(akNear, afNow)
        endif
    endif
    if _reunionA
        ReunionTick(afNow)
    endif
    if _coinGiver
        CoinTick(afNow)
    elseif town && afNow >= _coinCheckAt && hour >= 8.0 && hour < 20.0 && V2On(nsr_ids.G_V2_Coin(), AMB)
        _coinCheckAt = afNow + 60.0
        CoinCheck(akNear, afNow)
    endif
    if afNow >= _yawnCheckAt && (hour >= 23.0 || hour < 5.0) && nsr_native.NSR_IsOn(nsr_ids.G_CustomAnims()) && !DirectorIdlesOn()
        _yawnCheckAt = afNow + 45.0
        NightYawn(akNear)
    endif
    if afNow >= _dreamCheckAt
        _dreamCheckAt = afNow + 60.0
        DreamCheck(akNear, d, hour, V2On(nsr_ids.G_V2_Dreams(), AMB))
    endif
EndFunction

Function GazeAdd(Actor akActor, ObjectReference akAt, ObjectReference akMarker, float afSeconds)
    int i = 0
    while i < 4
        if !_gazers[i]
            _gazers[i] = akActor
            _gazeMarks[i] = akMarker
            _gazeEnd[i] = Now() + afSeconds
            akActor.SetLookAt(akAt, false)
            return
        endif
        i = i + 1
    endwhile
    if akMarker
        akMarker.Delete()
    endif
EndFunction

Function GazeTick(float afNow)
    int i = 0
    while _gazers && i < 4
        if _gazers[i] && afNow >= _gazeEnd[i]
            _gazers[i].ClearLookAt()
            if _gazeMarks[i]
                _gazeMarks[i].Delete()
            endif
            _gazers[i] = None
            _gazeMarks[i] = None
        endif
        i = i + 1
    endwhile
EndFunction

ObjectReference Function SkyMarker(ObjectReference akFrom, float afDist, float afUp)
    if !_xMarker
        return None
    endif
    ObjectReference m = akFrom.PlaceAtMe(_xMarker, 1, false, false)
    if m
        m.SetPosition(akFrom.GetPositionX() - afDist, akFrom.GetPositionY(), akFrom.GetPositionZ() + afUp)
    endif
    return m
EndFunction

Function TimeJump(Actor[] akNear, float afDays, int aiQF)
    float x = _player.GetPositionX()
    float y = _player.GetPositionY()
    Cell c = _player.GetParentCell()
    float lastDays = _p3Days
    float dx = x - _p3X
    float dy = y - _p3Y
    bool sameCell = c == _p3Cell
    bool slept = _p3Slept
    _p3Days = afDays
    _p3X = x
    _p3Y = y
    _p3Cell = c
    _p3Slept = false
    if lastDays < 0.0 || slept || _player.IsInCombat()
        return
    endif
    float hours = (afDays - lastDays) * 24.0
    float moved = dx * dx + dy * dy
    if hours >= 8.0 && sameCell && moved < 150.0 * 150.0 && PlayerInside()
        if V2On(nsr_ids.G_V2_WaitAllNight(), aiQF)
            WaitedAllNight(akNear, c)
        endif
    elseif hours >= 0.25 && (moved > 5000.0 * 5000.0 || !sameCell) && !PlayerInside()
        if V2On(nsr_ids.G_V2_FastTravel(), aiQF) && (lastDays - _p3TalkedAt) * 24.0 > 0.25
            ArrivedFromNowhere(akNear)
        endif
    endif
EndFunction

Function WaitedAllNight(Actor[] akNear, Cell akCell)
    ActorBase Owner = akCell.GetActorOwner()
    Faction ownerFac = akCell.GetFactionOwner()
    Actor speaker = None
    int i = 0
    while akNear && i < akNear.Length && !speaker
        Actor a = akNear[i]
        if a && !a.IsDead() && !a.IsInCombat() && a.GetSleepState() == 0 && a.GetDistance(_player) < 1500.0 && !a.IsPlayerTeammate() && Hum(a)
            bool theirs = Owner && a.GetActorBase() == Owner || ownerFac && a.IsInFaction(ownerFac) || IsVendor(a) || a.IsInFaction(_facInnkeeper)
            if theirs && a.HasLOS(_player)
                speaker = a
            endif
        endif
        i = i + 1
    endwhile
    if speaker
        speaker.SetLookAt(_player, false)
        MaybeNSRAnim4(speaker, Self.ANIM_YAWN, Self.ANIM_FACEPALM, Self.ANIM_HIPS, Self.ANIM_SIGH)
        speaker.Say(_tpWaitAllNight, None, false)
        Crowd(speaker, _tpWaitAllNight, Self.CROWD_CURIOUS, 1500.0, None, true)
        if nsr_native.NSR_Debug()
            nsr_util.Log("Standing in the shop all night: " + speaker)
        endif
    endif
EndFunction

Function ArrivedFromNowhere(Actor[] akNear)
    Actor guard = None
    float best = 2500.0
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if a && a.IsGuard() && Bystander(a) && !a.IsInInterior()
            float dist = a.GetDistance(_player)
            if dist < best && a.HasLOS(_player)
                guard = a
                best = dist
            endif
        endif
        i = i + 1
    endwhile
    if !guard
        return
    endif
    Actor horse = game.GetPlayersLastRiddenHorse()
    nsr_util.SetFlag(nsr_ids.G_V2_FastTravelHorse(), horse && !horse.IsDead() && horse.GetDistance(_player) < 800.0)
    guard.SetLookAt(_player, false)
    MaybeNSRAnim4(guard, Self.ANIM_SHRUG, Self.ANIM_STARTLE, Self.ANIM_SCRATCH, Self.ANIM_SKY)
    guard.Say(_tpFastTravel, None, false)
    Crowd(guard, _tpFastTravel, Self.CROWD_CURIOUS, 2000.0, None, true)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Out of nowhere: " + guard + " saw you arrive")
    endif
EndFunction

Function BucketTick(Actor[] akNear, float afNow)
    ObjectReference held = game.GetPlayerGrabbedRef()
    if held && _flHeadBuckets && _flHeadBuckets.HasForm(held.GetBaseObject())
        _bucketHeld = held
    elseif _bucketHeld
        if !_bucketVictim
            _bucketRef = _bucketHeld
            _bucketCheckUntil = afNow + 30.0
        endif
        _bucketHeld = None
    endif
    if _bucketRef && !_bucketVictim
        if afNow > _bucketCheckUntil
            _bucketRef = None
        else
            Actor V = BucketOnHead(_bucketRef, akNear)
            if V
                _bucketVictim = V
                Face(V, Self.FACE_SURPRISE, Self.FACE_ANGER, 1.0)
                _bucketOnSince = afNow
                _bucketStoleAt = 0.0
                if nsr_native.NSR_Debug()
                    nsr_util.Log("The bucket thing: " + _bucketRef + " is over " + V + "'s head")
                endif
            endif
        endif
    endif
    if _bucketVictim
        BucketVictimTick(afNow)
    endif
EndFunction

Actor Function BucketOnHead(ObjectReference akBucket, Actor[] akNear)
    float bx = akBucket.GetPositionX()
    float by = akBucket.GetPositionY()
    float bz = akBucket.GetPositionZ()
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if Bystander(a) && !kid(a)
            float dx = a.GetPositionX() - bx
            float dy = a.GetPositionY() - by
            float dz = bz - a.GetPositionZ()
            if dx * dx + dy * dy < 45.0 * 45.0 && dz > 80.0 && dz < 160.0
                return a
            endif
        endif
        i = i + 1
    endwhile
    return None
EndFunction

Function BucketVictimTick(float afNow)
    Actor V = _bucketVictim
    bool off = !_bucketRef || _bucketRef.IsDisabled() || V.IsDead() || V.IsInCombat()
    if !off
        float dx = V.GetPositionX() - _bucketRef.GetPositionX()
        float dy = V.GetPositionY() - _bucketRef.GetPositionY()
        float dz = _bucketRef.GetPositionZ() - V.GetPositionZ()
        off = dx * dx + dy * dy > 60.0 * 60.0 || dz < 60.0 || dz > 180.0
    endif
    if _bucketStoleAt <= 0.0
        if off || afNow - _bucketOnSince > 600.0
            if off && _bucketVictim
                Face(_bucketVictim, Self.FACE_SURPRISE, Self.FACE_DISGUST, 1.0)
            endif
            _bucketVictim = None
            _bucketRef = None
        endif
        return
    endif
    if !off && afNow - _bucketStoleAt < 90.0 && (afNow - _bucketStoleAt < 20.0 || V.GetDistance(_player) < 400.0)
        return
    endif
    if !off && !V.IsDead()
        _bucketRef.ApplyHavokImpulse(utility.RandomFloat(-1.0, 1.0), utility.RandomFloat(-1.0, 1.0), 0.6, 12.0)
    endif
    if !V.IsDead()
        MaybeNSRAnim4(V, Self.ANIM_STARTLE, Self.ANIM_FACEPALM, Self.ANIM_SCRATCH, Self.ANIM_SIGH)
        nsr_native.NSR_FaceNear(V, 1200.0, Self.FACE_HAPPY, Self.FACE_CONTEMPT, 0.6)
        V.Say(_tpBucket, None, false)
        Crowd(V, _tpBucket, Self.CROWD_MISHAP, 1200.0, V, true)
        FactionListMark(V, _facBucket, "NSR_V2_BucketVictims", 0)
        storageutil.SetFloatValue(None, "NSR_V2_BucketVictimDay", Days())
        Location hold = nsr_native.NSR_GetHoldLocation(V)
        if hold
            storageutil.SetFloatValue(hold, "NSR_V2_BucketDay", Days())
        endif
        if nsr_native.NSR_Debug()
            nsr_util.Log("The bucket thing: " + V + " finds out")
        endif
    endif
    _bucketVictim = None
    _bucketRef = None
EndFunction

Function BucketFlags(float afDays)
    bool here = false
    if V2On(nsr_ids.G_V2_Bucket(), nsr_ids.G_QuickFixesEnabled()) && InSettlement(_player)
        Location hold = nsr_native.NSR_GetHoldLocation(_player)
        here = hold && afDays - storageutil.GetFloatValue(hold, "NSR_V2_BucketDay", -100.0) < 7.0
    endif
    nsr_util.SetFlag(nsr_ids.G_V2_BucketTownHere(), here)
    float victimDay = storageutil.GetFloatValue(None, "NSR_V2_BucketVictimDay", -1.0)
    if victimDay >= 0.0 && afDays - victimDay > 14.0
        ClearFactionList(_facBucket, "NSR_V2_BucketVictims")
        storageutil.UnsetFloatValue(None, "NSR_V2_BucketVictimDay")
    endif
EndFunction

Function HorseWatch(Actor[] akNear, float afDays, int aiQF)
    Actor horse = game.GetPlayersLastRiddenHorse()
    if horse && horse.IsDead() && storageutil.GetIntValue(horse, "NSR_V2_HorseCounted", 0) == 0
        storageutil.SetIntValue(horse, "NSR_V2_HorseCounted", 1)
        int n = storageutil.GetIntValue(None, "NSR_V2_HorsesLost", 0) + 1
        storageutil.SetIntValue(None, "NSR_V2_HorsesLost", n)
        storageutil.SetFloatValue(None, "NSR_V2_HorseLostDay", afDays)
        if nsr_native.NSR_Debug()
            nsr_util.Log("Your horse died: " + horse + " (" + n + " so far)")
        endif
    endif
    int lost = 0
    if V2On(nsr_ids.G_V2_HorseDead(), aiQF) && afDays - storageutil.GetFloatValue(None, "NSR_V2_HorseLostDay", -100.0) < 7.0
        lost = storageutil.GetIntValue(None, "NSR_V2_HorsesLost", 0)
    endif
    nsr_util.SetValue(nsr_ids.G_V2_HorsesLost(), lost)
    bool on = V2On(nsr_ids.G_V2_GoatHorse(), aiQF)
    bool goat = on && afDays - storageutil.GetFloatValue(None, "NSR_V2_GoatDay", -100.0) < 1.0
    if on && horse && !horse.IsDead() && _player.IsOnMount()
        float hx = horse.GetPositionX()
        float hy = horse.GetPositionY()
        float hz = horse.GetPositionZ()
        float dx = hx - _horseX
        float dy = hy - _horseY
        float dz = hz - _horseZ
        if _horseSeen && dz > 300.0 && dz * dz > (dx * dx + dy * dy) * 0.5
            _climbTicks = _climbTicks + 1
        else
            _climbTicks = 0
        endif
        _horseX = hx
        _horseY = hy
        _horseZ = hz
        _horseSeen = true
        if _climbTicks >= 2 && !goat && SomeoneSees(akNear, horse)
            storageutil.SetFloatValue(None, "NSR_V2_GoatDay", afDays)
            goat = true
            if nsr_native.NSR_Debug()
                nsr_util.Log("The climbing horse: " + horse + " went up a cliff in sight of people")
            endif
        endif
    else
        _horseSeen = false
        _climbTicks = 0
    endif
    nsr_util.SetFlag(nsr_ids.G_V2_GoatHorseHere(), goat)
EndFunction

bool Function SomeoneSees(Actor[] akNear, ObjectReference akRef)
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if Bystander(a) && a.HasLOS(akRef)
            return true
        endif
        i = i + 1
    endwhile
    return false
EndFunction

Function MaskCheck(Actor[] akNear, float afNow, float afHour)
    if _maskActor
        MaskTick(afNow)
        return
    endif
    if afHour < 22.0 && afHour >= 4.0 || !_player.IsSneaking() || !PlayerInside()
        return
    endif
    Location here = PlayerLoc()
    if !here || !(_kwHouse && here.HasKeyword(_kwHouse) || _kwDwelling && here.HasKeyword(_kwDwelling))
        return
    endif
    int night = math.Floor(Days() + 0.25) + 1
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if Civ(a) && !kid(a) && a.GetSleepState() == 0 && a.GetDistance(_player) < 1200.0
            if !(storageutil.GetIntValue(a, "NSR_V2_MaskNight", 0) == night) && _player.HasLOS(a) && !_player.IsDetectedBy(a)
                storageutil.SetIntValue(a, "NSR_V2_MaskNight", night)
                if Alone(a, akNear) && utility.RandomFloat(0.0, 100.0) < 2.0
                    _maskActor = a
                    _maskUntil = afNow + 90.0
                    _maskTalkAt = afNow + 20.0
                    _maskLines = 1
                    if !MaybeNSRAnim2(a, Self.ANIM_SIGH, Self.ANIM_HEART)
                        a.PlayIdle(_idleBowHead)
                    endif
                    Face(a, Self.FACE_SADNESS, 0, 1.0)
                    a.Say(_tpMaskAlone, None, false)
                    if nsr_native.NSR_Debug()
                        nsr_util.Log("The mask goes on: " + a + " is crying, alone")
                    endif
                    return
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

bool Function Alone(Actor akActor, Actor[] akNear)
    int i = 0
    while akNear && i < akNear.Length
        Actor b = akNear[i]
        if b && !(b == akActor) && !(b == _player) && !b.IsDead() && b.GetSleepState() == 0 && Hum(b) && b.GetDistance(akActor) < 800.0
            return false
        endif
        i = i + 1
    endwhile
    return true
EndFunction

Function MaskTick(float afNow)
    Actor a = _maskActor
    if a.IsDead() || a.IsInCombat() || !(a.GetSleepState() == 0) || afNow > _maskUntil
        _maskActor = None
        return
    endif
    if _player.IsDetectedBy(a) && a.GetDistance(_player) < 1500.0
        if !MaybeNSRAnim2(a, Self.ANIM_GLANCE, Self.ANIM_STARTLE)
            a.PlayIdle(_idleWipeBrow)
        endif
        Face(a, Self.FACE_SURPRISE, Self.FACE_SADNESS, 1.0)
        GazeAdd(a, _player, None, 6.0)
        nsr_native.NSR_SizeUp(a, 0.6, 0.0)
        a.Say(_tpMaskCaught, None, false)
        if nsr_native.NSR_Debug()
            nsr_util.Log("The mask goes on: " + a + " saw you")
        endif
        _maskActor = None
        return
    endif
    if afNow >= _maskTalkAt && _maskLines < 3
        _maskLines = _maskLines + 1
        _maskTalkAt = afNow + 20.0
        if !MaybeNSRAnim2(a, Self.ANIM_SIGH, Self.ANIM_FACEPALM)
            a.PlayIdle(_idleBowHead)
        endif
        a.Say(_tpMaskAlone, None, false)
    endif
EndFunction

Function SunsetCheck(Actor[] akNear, float afDays, float afHour)
    int day = math.Floor(afDays)
    if afHour < 18.5 || afHour > 20.0 || day == _sunsetDay
        return
    endif
    _sunsetDay = day
    weather w = weather.GetCurrentWeather()
    if !w || !(w.GetClassification() == 0) || utility.RandomFloat(0.0, 100.0) >= 3.0
        return
    endif
    int n = 0
    int i = 0
    while akNear && i < akNear.Length && n < 3
        Actor a = akNear[i]
        if Civ(a) && !a.IsInInterior() && a.GetSleepState() == 0 && a.GetDistance(_player) < 2500.0 && !_react.HasSlot(a)
            ObjectReference sun = SkyMarker(a, 3000.0, 600.0)
            if sun && _react.Request(a, sun, _react.MODE_HOLD, 15.0, _react.TAG_SKYGAZE)
                GazeAdd(a, sun, sun, 15.0)
                if n > 0 || !PlayNSRAnim(a, Self.ANIM_SHADEEYES, false, false)
                    a.PlayIdle(_idleLookFar)
                endif
                n = n + 1
            elseif sun
                sun.Delete()
            endif
        endif
        i = i + 1
    endwhile
    if nsr_native.NSR_Debug()
        nsr_util.Log("The sunset: " + n + " stop to watch")
    endif
EndFunction

Function RainCheck(Actor[] akNear, bool abOn)
    if PlayerInside()
        _wasRaining = true
        return
    endif
    weather w = weather.GetCurrentWeather()
    bool rain = w && w.GetClassification() == 2
    bool onset = rain && !_wasRaining
    _wasRaining = rain
    if !onset || !abOn || utility.RandomFloat(0.0, 100.0) >= 2.0
        return
    endif
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if Civ(a) && !a.IsInInterior() && a.GetSleepState() == 0 && a.GetDistance(_player) < 2000.0 && !_react.HasSlot(a)
            ObjectReference sky = SkyMarker(a, 0.0, 2000.0)
            if sky && _react.Request(a, sky, _react.MODE_HOLD, 10.0, _react.TAG_SKYGAZE)
                GazeAdd(a, sky, sky, 10.0)
                if !MaybeNSRAnim2(a, Self.ANIM_SKY, Self.ANIM_SIGH)
                    a.PlayIdle(_idleLookFar)
                endif
                if nsr_native.NSR_Debug()
                    nsr_util.Log("Rain on the face: " + a)
                endif
                return
            elseif sky
                sky.Delete()
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function SleepTalkCheck(Actor[] akNear, float afDays)
    int night = math.Floor(afDays + 0.25) + 1
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if a && !a.IsDead() && a.GetSleepState() == 3 && a.GetDistance(_player) < 300.0 && Hum(a)
            if !(storageutil.GetIntValue(a, "NSR_V2_SleepTalkNight", 0) == night)
                storageutil.SetIntValue(a, "NSR_V2_SleepTalkNight", night)
                if utility.RandomFloat(0.0, 100.0) < 1.0 && _qName
                    if !_qName.IsRunning()
                        _qName.Start()
                    endif
                    a.Say(_tpSleepTalk, None, false)
                    if nsr_native.NSR_Debug()
                        nsr_util.Log("Asleep, saying your name: " + a)
                    endif
                    return
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function LookBackCheck(Actor[] akNear, float afNow)
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if Civ(a)
            float dist = a.GetDistance(_player)
            if dist < 400.0
                storageutil.SetFloatValue(a, "NSR_V2_PassedAt", afNow)
            elseif dist < 1000.0 && storageutil.GetIntValue(a, "NSR_V2_LookedBack", 0) == 0
                float at = storageutil.GetFloatValue(a, "NSR_V2_PassedAt", -100.0)
                if afNow - at < 20.0
                    storageutil.SetIntValue(a, "NSR_V2_LookedBack", 1)
                    if utility.RandomFloat(0.0, 100.0) < 3.0 && !_react.HasSlot(a) && _react.Request(a, _player, _react.MODE_HOLD, 4.0, _react.TAG_LOOKBACK)
                        GazeAdd(a, _player, None, 5.0)
                        MaybeNSRAnim3(a, Self.ANIM_NOD, Self.ANIM_WAVE, Self.ANIM_GLANCE)
                        if nsr_native.NSR_Debug()
                            nsr_util.Log("The look back: " + a)
                        endif
                    endif
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function ReunionCheck(Actor[] akNear, float afNow)
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if Civ(a) && !kid(a) && storageutil.GetIntValue(a, "NSR_V2_ReunionRolled", 0) == 0 && !_react.HasSlot(a)
            int j = i + 1
            while j < akNear.Length
                Actor b = akNear[j]
                if Civ(b) && !kid(b) && !_react.HasSlot(b)
                    float dist = a.GetDistance(b)
                    if dist < 1500.0
                        if storageutil.GetFormValue(a, "NSR_V2_ReunionWith") == b && dist < storageutil.GetFloatValue(a, "NSR_V2_ReunionDist", 0.0) - 200.0 && dist < 1200.0
                            storageutil.SetIntValue(a, "NSR_V2_ReunionRolled", 1)
                            storageutil.SetIntValue(b, "NSR_V2_ReunionRolled", 1)
                            if utility.RandomFloat(0.0, 100.0) < 1.0 && _react.Request(a, b, _react.MODE_SHELTER, 40.0, _react.TAG_REUNION)
                                if _react.Request(b, a, _react.MODE_SHELTER, 40.0, _react.TAG_REUNION)
                                    _reunionA = a
                                    _reunionB = b
                                    _reunionUntil = afNow + 40.0
                                    _reunionMet = false
                                    _reunionTalkAt = 0.0
                                    if nsr_native.NSR_Debug()
                                        nsr_util.Log("Two old friends: " + a + " and " + b)
                                    endif
                                    return
                                endif
                                _react.ReleaseActor(a)
                            endif
                        endif
                        storageutil.SetFormValue(a, "NSR_V2_ReunionWith", b)
                        storageutil.SetFloatValue(a, "NSR_V2_ReunionDist", dist)
                        j = akNear.Length
                    endif
                endif
                j = j + 1
            endwhile
        endif
        i = i + 1
    endwhile
EndFunction

Function ReunionTick(float afNow)
    Actor a = _reunionA
    Actor b = _reunionB
    if a.IsDead() || b.IsDead() || a.IsInCombat() || b.IsInCombat() || afNow > _reunionUntil
        EndReunion()
        return
    endif
    if !_reunionMet
        if a.GetDistance(b) < 220.0
            _reunionMet = true
            a.SetLookAt(b, false)
            b.SetLookAt(a, false)
            if !MaybeNSRAnim(a, Self.ANIM_WAVE)
                a.PlayIdle(_idleWave)
            endif
            if !MaybeNSRAnim(b, Self.ANIM_POINTLAUGH)
                b.PlayIdle(_idleLaugh)
            endif
            Face(b, Self.FACE_HAPPY, Self.FACE_SURPRISE, 1.0)
            a.Say(_tpReunion, None, false)
            _reunionTalkAt = afNow + 5.0
            _react.ReleaseActor(a)
            _react.Request(b, a, _react.MODE_SHELTER, 60.0, _react.TAG_REUNION)
            _reunionUntil = afNow + 60.0
        endif
    elseif _reunionTalkAt > 0.0 && afNow >= _reunionTalkAt
        _reunionTalkAt = 0.0
        b.Say(_tpReunion, None, false)
        MaybeNSRAnim2(b, Self.ANIM_HEART, Self.ANIM_POINTLAUGH)
    endif
EndFunction

Function EndReunion()
    if _reunionA
        _reunionA.ClearLookAt()
        _react.ReleaseActor(_reunionA)
    endif
    if _reunionB
        _reunionB.ClearLookAt()
        _react.ReleaseActor(_reunionB)
    endif
    _reunionA = None
    _reunionB = None
EndFunction

Function CoinCheck(Actor[] akNear, float afNow)
    if !_facBeggar || utility.RandomFloat(0.0, 100.0) >= 2.0
        return
    endif
    Actor beggar = None
    int i = 0
    while akNear && i < akNear.Length && !beggar
        Actor a = akNear[i]
        if a && !a.IsDead() && !a.IsInCombat() && !a.IsInInterior() && a.IsInFaction(_facBeggar)
            beggar = a
        endif
        i = i + 1
    endwhile
    if !beggar
        return
    endif
    int k = 0
    while k < akNear.Length
        Actor g = akNear[k]
        if Civ(g) && !kid(g) && !g.IsInFaction(_facBeggar) && g.GetSleepState() == 0 && !_react.HasSlot(g)
            float dist = g.GetDistance(beggar)
            if dist > 200.0 && dist < 1500.0 && _react.Request(g, beggar, _react.MODE_SHELTER, 30.0, _react.TAG_COIN)
                _coinGiver = g
                _coinBeggar = beggar
                _coinUntil = afNow + 30.0
                _coinGiven = false
                if nsr_native.NSR_Debug()
                    nsr_util.Log("The coin nobody saw: " + g + " goes over to " + beggar)
                endif
                return
            endif
        endif
        k = k + 1
    endwhile
EndFunction

Function CoinTick(float afNow)
    Actor g = _coinGiver
    Actor beggar = _coinBeggar
    bool over = afNow > _coinUntil || g.IsDead() || beggar.IsDead() || g.IsInCombat()
    if !over && !_coinGiven && g.GetDistance(beggar) < 160.0
        _coinGiven = true
        _coinUntil = afNow + 4.0
        GazeAdd(g, beggar, None, 4.0)
        g.PlayIdle(_idleGive)
        Face(g, Self.FACE_HAPPY, Self.FACE_SADNESS, 0.7)
        Face(beggar, Self.FACE_HAPPY, Self.FACE_SURPRISE, 1.0)
        beggar.AddItem(_gold, 1, true)
        MaybeNSRAnim3(beggar, Self.ANIM_NOD, Self.ANIM_HEART, Self.ANIM_BOW)
        if nsr_native.NSR_Debug()
            nsr_util.Log("The coin nobody saw: " + g + " gave " + beggar + " a coin")
        endif
        return
    endif
    if over
        _react.ReleaseActor(g)
        _coinGiver = None
        _coinBeggar = None
    endif
EndFunction

Function DreamKeyword(int aiIndex, int aiFormID, int aiKind)
    _kwDreams[aiIndex] = (nsr_util.V(aiFormID) as Keyword)
    _dreamKindOf[aiIndex] = aiKind
EndFunction

Function NoteDungeon(Location akOld)
    if !akOld || !_kwDreams
        return
    endif
    int kind = 0
    int i = 0
    while i < _kwDreams.Length && kind == 0
        if _kwDreams[i] && akOld.HasKeyword(_kwDreams[i])
            kind = _dreamKindOf[i]
        endif
        i = i + 1
    endwhile
    if kind == 0
        if !(_kwDungeon && akOld.HasKeyword(_kwDungeon)) && !(_kwClearable && akOld.HasKeyword(_kwClearable))
            return
        endif
        kind = 10
    endif
    storageutil.SetIntValue(None, "NSR_V2_DungeonKind", kind)
    storageutil.SetFloatValue(None, "NSR_V2_DungeonDay", Days())
EndFunction

Function DreamCheck(Actor[] akNear, float afDays, float afHour, bool abOn)
    int today = math.Floor(afDays)
    if !(today == _dreamDay)
        _dreamDay = today
        ClearFactionList(_facDream, "NSR_V2_Dreamers")
    endif
    if !abOn || afHour < 6.0 || afHour >= 11.0
        return
    endif
    int kind = storageutil.GetIntValue(None, "NSR_V2_DungeonKind", 0)
    if kind <= 0 || afDays - storageutil.GetFloatValue(None, "NSR_V2_DungeonDay", -100.0) > 3.0
        return
    endif
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if Civ(a) && !(storageutil.GetIntValue(a, "NSR_V2_DreamDay", 0) == today + 1)
            storageutil.SetIntValue(a, "NSR_V2_DreamDay", today + 1)
            if utility.RandomFloat(0.0, 100.0) < 0.4
                FactionListMark(a, _facDream, "NSR_V2_Dreamers", kind)
                if nsr_native.NSR_Debug()
                    nsr_util.Log("Dreams: " + a + " dreamt of where you've been (kind " + kind + ")")
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

float Function AnimLength(int aiKind)
    if aiKind == Self.ANIM_YAWN
        return 5.0
    elseif aiKind == Self.ANIM_NOD
        return 1.6
    elseif aiKind == Self.ANIM_HEADSHAKE
        return 2.0
    elseif aiKind == Self.ANIM_SHIVER
        return 3.6
    elseif aiKind == Self.ANIM_SHRUG
        return 2.4
    elseif aiKind == Self.ANIM_SHADEEYES
        return 3.4
    elseif aiKind == Self.ANIM_STARTLE
        return 1.7
    elseif aiKind == Self.ANIM_FACEPALM
        return 2.8
    elseif aiKind == Self.ANIM_POINTLAUGH
        return 2.8
    elseif aiKind == Self.ANIM_ARMSCROSSED
        return 3.0
    elseif aiKind == Self.ANIM_FINGERWAG
        return 2.4
    elseif aiKind == Self.ANIM_HANDSUP
        return 2.2
    elseif aiKind == Self.ANIM_DISMISS
        return 1.6
    elseif aiKind == Self.ANIM_HIPS
        return 3.0
    elseif aiKind == Self.ANIM_WHISPER
        return 2.8
    elseif aiKind == Self.ANIM_GLANCE
        return 2.4
    elseif aiKind == Self.ANIM_SCRATCH
        return 2.6
    elseif aiKind == Self.ANIM_STRETCH
        return 3.2
    elseif aiKind == Self.ANIM_HEART
        return 2.4
    elseif aiKind == Self.ANIM_HILT
        return 2.8
    elseif aiKind == Self.ANIM_GASP
        return 2.0
    elseif aiKind == Self.ANIM_BECKON
        return 2.2
    elseif aiKind == Self.ANIM_SKY
        return 3.0
    elseif aiKind == Self.ANIM_SIGH
        return 2.6
    elseif aiKind == Self.ANIM_CHIN
        return 3.0
    elseif aiKind == Self.ANIM_SHOO
        return 1.8
    elseif aiKind == Self.ANIM_FIST
        return 2.0
    elseif aiKind == Self.ANIM_POINT
        return 2.2
    elseif aiKind == Self.ANIM_BOW
        return 2.8
    elseif aiKind == Self.ANIM_WEIGHTSHIFT
        return 3.6
    elseif aiKind == Self.ANIM_RUBHANDS
        return 3.2
    elseif aiKind == Self.ANIM_OPENPALMS
        return 2.6
    elseif aiKind == Self.ANIM_COUNT
        return 3.0
    elseif aiKind == Self.ANIM_CHOP
        return 2.0
    elseif aiKind == Self.ANIM_WAVE
        return 2.2
    elseif aiKind == Self.ANIM_LOOKPOINT
        return 2.6
    elseif aiKind == Self.ANIM_WIPE
        return 4.0
    elseif aiKind == Self.ANIM_NECKTOUCH || aiKind == Self.ANIM_NECKTOUCH_L
        return 2.6
    elseif aiKind == Self.ANIM_ARMRUB || aiKind == Self.ANIM_ARMRUB_L
        return 3.0
    elseif aiKind == Self.ANIM_FACETOUCH || aiKind == Self.ANIM_FACETOUCH_L
        return 2.0
    elseif aiKind == Self.ANIM_SMOOTH
        return 2.6
    elseif aiKind == Self.ANIM_FIDGET
        return 3.2
    elseif aiKind == Self.ANIM_SHRUGSLIP
        return 1.4
    elseif aiKind == Self.ANIM_SHAKESLIP
        return 1.2
    elseif aiKind >= Self.ANIM_LIPTOUCH && aiKind <= Self.ANIM_MONEY
        return CP29Length(aiKind)
    endif
    return 0.0
EndFunction

float Function CP29Length(int aiKind)
    if aiKind == Self.ANIM_LIPTOUCH || aiKind == Self.ANIM_BACKHEAD || aiKind == Self.ANIM_HEADTILT
        return 2.4
    elseif aiKind == Self.ANIM_FOREHEADRUB || aiKind == Self.ANIM_TURNAWAY
        return 2.8
    elseif aiKind == Self.ANIM_COLLARTUG || aiKind == Self.ANIM_CHINUP || aiKind == Self.ANIM_LISTENNOD || aiKind == Self.ANIM_COMEHERE || aiKind == Self.ANIM_SOSO || aiKind == Self.ANIM_MONEY
        return 1.8
    elseif aiKind == Self.ANIM_WRINGHANDS || aiKind == Self.ANIM_FOREARMACROSS
        return 3.2
    elseif aiKind == Self.ANIM_STEEPLE
        return 3.6
    elseif aiKind == Self.ANIM_THUMBSBELT || aiKind == Self.ANIM_COINS
        return 3.4
    elseif aiKind == Self.ANIM_PALMSOUT
        return 2.2
    elseif aiKind == Self.ANIM_LEANIN
        return 2.6
    elseif aiKind == Self.ANIM_GOAWAY
        return 1.4
    endif
    return 2.0
EndFunction

Function AnimFace(Actor akActor, int aiKind)
    if aiKind == Self.ANIM_YAWN
        FaceSet(akActor, 4, 100)
    elseif aiKind == Self.ANIM_NOD
        FaceSet(akActor, 10, 40)
    elseif aiKind == Self.ANIM_HEADSHAKE
        FaceSet(akActor, 14, 45)
    elseif aiKind == Self.ANIM_SHIVER
        FaceSet(akActor, 9, 60)
    elseif aiKind == Self.ANIM_SHRUG
        FaceSet(akActor, 13, 70)
    elseif aiKind == Self.ANIM_SHADEEYES
        FaceSet(akActor, 14, 35)
    elseif aiKind == Self.ANIM_STARTLE
        FaceSet(akActor, 12, 90)
    elseif aiKind == Self.ANIM_FACEPALM
        FaceSet(akActor, 11, 55)
    elseif aiKind == Self.ANIM_POINTLAUGH
        FaceSet(akActor, 2, 100)
    elseif aiKind == Self.ANIM_ARMSCROSSED
        FaceSet(akActor, 8, 40)
    elseif aiKind == Self.ANIM_FINGERWAG
        FaceSet(akActor, 0, 45)
    elseif aiKind == Self.ANIM_HANDSUP
        FaceSet(akActor, 9, 80)
    elseif aiKind == Self.ANIM_DISMISS
        FaceSet(akActor, 14, 50)
    elseif aiKind == Self.ANIM_HIPS
        FaceSet(akActor, 8, 30)
    elseif aiKind == Self.ANIM_WHISPER
        FaceSet(akActor, 13, 30)
    elseif aiKind == Self.ANIM_GLANCE
        FaceSet(akActor, 9, 30)
    elseif aiKind == Self.ANIM_SCRATCH
        FaceSet(akActor, 13, 75)
    elseif aiKind == Self.ANIM_STRETCH
        FaceSet(akActor, 4, 70)
    elseif aiKind == Self.ANIM_HEART
        FaceSet(akActor, 10, 35)
    elseif aiKind == Self.ANIM_HILT
        FaceSet(akActor, 8, 35)
    elseif aiKind == Self.ANIM_GASP
        FaceSet(akActor, 12, 85)
    elseif aiKind == Self.ANIM_BECKON
        FaceSet(akActor, 10, 30)
    elseif aiKind == Self.ANIM_SKY
        FaceSet(akActor, 12, 40)
    elseif aiKind == Self.ANIM_SIGH
        FaceSet(akActor, 11, 45)
    elseif aiKind == Self.ANIM_CHIN
        FaceSet(akActor, 13, 55)
    elseif aiKind == Self.ANIM_SHOO
        FaceSet(akActor, 14, 55)
    elseif aiKind == Self.ANIM_FIST
        FaceSet(akActor, 0, 80)
    elseif aiKind == Self.ANIM_POINT
        FaceSet(akActor, 13, 20)
    elseif aiKind == Self.ANIM_BOW
        FaceSet(akActor, 10, 25)
    elseif aiKind == Self.ANIM_WEIGHTSHIFT
        FaceSet(akActor, 11, 15)
    elseif aiKind == Self.ANIM_RUBHANDS
        FaceSet(akActor, 9, 35)
    elseif aiKind == Self.ANIM_OPENPALMS
        FaceSet(akActor, 13, 25)
    elseif aiKind == Self.ANIM_COUNT
        FaceSet(akActor, 13, 35)
    elseif aiKind == Self.ANIM_CHOP
        FaceSet(akActor, 0, 55)
    elseif aiKind == Self.ANIM_WAVE
        FaceSet(akActor, 10, 45)
    elseif aiKind == Self.ANIM_LOOKPOINT
        FaceSet(akActor, 14, 25)
    elseif aiKind == Self.ANIM_WIPE
        FaceSet(akActor, 11, 10)
    endif
EndFunction

Function FaceSet(Actor akActor, int aiExpr, int aiValue)
    float V = aiValue * utility.RandomFloat(0.75, 1.2)
    int e = aiExpr
    if utility.RandomInt(0, 4) == 0
        if e >= 8 && e <= 14 && !(e == 13)
            e = e - 8
            V = V * 0.75
        elseif e >= 0 && e <= 6
            e = e + 8
        endif
    endif
    if V > 100.0
        V = 100.0
    elseif V < 5.0
        V = 5.0
    endif
    akActor.SetExpressionOverride(e, (V as int))
EndFunction

Function Face(Actor akActor, int aiEmotion, int aiAlt, float afChance)
    if !akActor || akActor == _player
        return
    endif
    if afChance < 1.0 && utility.RandomFloat(0.0, 1.0) > afChance
        return
    endif
    if aiAlt > 0 && utility.RandomInt(0, 9) < 3
        aiEmotion = aiAlt
    endif
    nsr_native.NSR_FaceFlash(akActor, aiEmotion, utility.RandomFloat(0.8, 1.05), utility.RandomFloat(0.05, 0.6))
EndFunction

Function NearbyAnim(Actor akCenter, float afRadius, int aiA, int aiB, int aiC, int aiMax)
    if !akCenter
        return
    endif
    Actor[] near = Scan(akCenter, afRadius)
    int n = 0
    int i = 0
    while near && i < near.Length && n < aiMax
        Actor a = near[i]
        if a && !(a == akCenter) && Bystander(a) && !_react.HasSlot(a) && a.HasLOS(akCenter)
            if MaybeNSRAnim3(a, aiA, aiB, aiC)
                n = n + 1
            endif
        endif
        i = i + 1
    endwhile
EndFunction

float Function GestureChance(Actor akActor)
    return 0.35 + 0.3 * math.LogicalAnd(akActor.GetFormID(), 255) / 255.0
EndFunction

int Function Sibling(int aiKind)
    int r = utility.RandomInt(0, 1)
    if aiKind == Self.ANIM_YAWN
        return PickOf2(r, Self.ANIM_STRETCH, Self.ANIM_WEIGHTSHIFT)
    elseif aiKind == Self.ANIM_NOD
        return PickOf2(r, Self.ANIM_WAVE, Self.ANIM_HEART)
    elseif aiKind == Self.ANIM_HEADSHAKE
        return PickOf2(r, Self.ANIM_SIGH, Self.ANIM_DISMISS)
    elseif aiKind == Self.ANIM_SHIVER
        return Self.ANIM_RUBHANDS
    elseif aiKind == Self.ANIM_SHRUG
        return PickOf2(r, Self.ANIM_OPENPALMS, Self.ANIM_CHIN)
    elseif aiKind == Self.ANIM_SHADEEYES
        return PickOf2(r, Self.ANIM_SKY, Self.ANIM_LOOKPOINT)
    elseif aiKind == Self.ANIM_STARTLE
        return Self.ANIM_GASP
    elseif aiKind == Self.ANIM_FACEPALM
        return PickOf2(r, Self.ANIM_SIGH, Self.ANIM_HEADSHAKE)
    elseif aiKind == Self.ANIM_ARMSCROSSED
        return Self.ANIM_HIPS
    elseif aiKind == Self.ANIM_FINGERWAG
        return PickOf2(r, Self.ANIM_CHOP, Self.ANIM_FIST)
    elseif aiKind == Self.ANIM_HANDSUP
        return Self.ANIM_STARTLE
    elseif aiKind == Self.ANIM_DISMISS
        return PickOf2(r, Self.ANIM_SHOO, Self.ANIM_HEADSHAKE)
    elseif aiKind == Self.ANIM_HIPS
        return Self.ANIM_ARMSCROSSED
    elseif aiKind == Self.ANIM_SCRATCH
        return Self.ANIM_CHIN
    elseif aiKind == Self.ANIM_STRETCH
        return PickOf2(r, Self.ANIM_WEIGHTSHIFT, Self.ANIM_YAWN)
    elseif aiKind == Self.ANIM_HEART
        return PickOf2(r, Self.ANIM_NOD, Self.ANIM_BOW)
    elseif aiKind == Self.ANIM_HILT
        return Self.ANIM_ARMSCROSSED
    elseif aiKind == Self.ANIM_GASP
        return Self.ANIM_STARTLE
    elseif aiKind == Self.ANIM_BECKON
        return PickOf2(r, Self.ANIM_WAVE, Self.ANIM_POINT)
    elseif aiKind == Self.ANIM_SKY
        return Self.ANIM_SHADEEYES
    elseif aiKind == Self.ANIM_SIGH
        return PickOf2(r, Self.ANIM_HEADSHAKE, Self.ANIM_WEIGHTSHIFT)
    elseif aiKind == Self.ANIM_CHIN
        return PickOf2(r, Self.ANIM_SCRATCH, Self.ANIM_COUNT)
    elseif aiKind == Self.ANIM_SHOO
        return Self.ANIM_DISMISS
    elseif aiKind == Self.ANIM_FIST
        return PickOf2(r, Self.ANIM_FINGERWAG, Self.ANIM_CHOP)
    elseif aiKind == Self.ANIM_POINT
        return Self.ANIM_LOOKPOINT
    elseif aiKind == Self.ANIM_BOW
        return PickOf2(r, Self.ANIM_HEART, Self.ANIM_NOD)
    elseif aiKind == Self.ANIM_OPENPALMS
        return PickOf2(r, Self.ANIM_COUNT, Self.ANIM_SHRUG)
    elseif aiKind == Self.ANIM_COUNT
        return Self.ANIM_OPENPALMS
    elseif aiKind == Self.ANIM_CHOP
        return PickOf2(r, Self.ANIM_FINGERWAG, Self.ANIM_OPENPALMS)
    elseif aiKind == Self.ANIM_WEIGHTSHIFT
        return PickOf2(r, Self.ANIM_STRETCH, Self.ANIM_SIGH)
    elseif aiKind == Self.ANIM_RUBHANDS
        return Self.ANIM_SHIVER
    elseif aiKind == Self.ANIM_WAVE
        return Self.ANIM_NOD
    elseif aiKind == Self.ANIM_LOOKPOINT
        return Self.ANIM_SHADEEYES
    elseif aiKind == Self.ANIM_NECKTOUCH
        return PickOf2(r, Self.ANIM_NECKTOUCH_L, Self.ANIM_FACETOUCH)
    elseif aiKind == Self.ANIM_NECKTOUCH_L
        return PickOf2(r, Self.ANIM_NECKTOUCH, Self.ANIM_FACETOUCH_L)
    elseif aiKind == Self.ANIM_ARMRUB
        return PickOf2(r, Self.ANIM_ARMRUB_L, Self.ANIM_FIDGET)
    elseif aiKind == Self.ANIM_ARMRUB_L
        return PickOf2(r, Self.ANIM_ARMRUB, Self.ANIM_FIDGET)
    elseif aiKind == Self.ANIM_FACETOUCH
        return PickOf2(r, Self.ANIM_FACETOUCH_L, Self.ANIM_NECKTOUCH)
    elseif aiKind == Self.ANIM_FACETOUCH_L
        return PickOf2(r, Self.ANIM_FACETOUCH, Self.ANIM_NECKTOUCH_L)
    elseif aiKind == Self.ANIM_SMOOTH
        return Self.ANIM_FIDGET
    elseif aiKind == Self.ANIM_FIDGET
        return PickOf2(r, Self.ANIM_SMOOTH, Self.ANIM_ARMRUB)
    elseif aiKind == Self.ANIM_LISTENNOD
        return Self.ANIM_HEADTILT
    elseif aiKind == Self.ANIM_HEADTILT
        return PickOf2(r, Self.ANIM_LISTENNOD, Self.ANIM_LEANIN)
    elseif aiKind == Self.ANIM_LEANIN
        return Self.ANIM_HEADTILT
    elseif aiKind == Self.ANIM_LIPTOUCH
        return Self.ANIM_FACETOUCH
    elseif aiKind == Self.ANIM_FOREHEADRUB
        return Self.ANIM_NECKTOUCH
    elseif aiKind == Self.ANIM_COLLARTUG
        return Self.ANIM_NECKTOUCH
    elseif aiKind == Self.ANIM_WRINGHANDS
        return Self.ANIM_FIDGET
    elseif aiKind == Self.ANIM_STEEPLE
        return Self.ANIM_THUMBSBELT
    elseif aiKind == Self.ANIM_THUMBSBELT
        return Self.ANIM_HIPS
    elseif aiKind == Self.ANIM_PALMSOUT
        return Self.ANIM_HANDSUP
    elseif aiKind == Self.ANIM_FOREARMACROSS
        return Self.ANIM_ARMSCROSSED
    elseif aiKind == Self.ANIM_COMEHERE
        return Self.ANIM_BECKON
    elseif aiKind == Self.ANIM_GOAWAY
        return Self.ANIM_SHOO
    elseif aiKind == Self.ANIM_COINS
        return Self.ANIM_COUNT
    endif
    return 0
EndFunction

int Function PickOf2(int aiR, int aiA, int aiB)
    if aiR == 0
        return aiA
    endif
    return aiB
EndFunction

bool Function KindTakenNearby(Actor akActor, int aiKind)
    float Now
    if !_recentActor || !(_recentActor.Length == 8)
        return false
    endif
    Now = Now()
    int i = 0
    while i < 8
        Actor o = _recentActor[i]
        if o && !(o == akActor) && _recentKind[i] == aiKind && Now - _recentAt[i] < 6.0 && o.GetDistance(akActor) < 1000.0
            return true
        endif
        i = i + 1
    endwhile
    return false
EndFunction

int Function VaryKind(Actor akActor, int aiKind)
    int alt = Sibling(aiKind)
    if alt > 0 && (utility.RandomInt(0, 9) < 3 || KindTakenNearby(akActor, aiKind))
        if !KindTakenNearby(akActor, alt)
            aiKind = alt
        else
            int alt2 = Sibling(aiKind)
            if alt2 > 0 && !KindTakenNearby(akActor, alt2)
                aiKind = alt2
            endif
        endif
    endif
    if !_recentActor || !(_recentActor.Length == 8)
        _recentActor = NewArr_Actor8()
        _recentKind = NewArr_int8()
        _recentAt = NewArr_float8()
        _recentNext = 0
    endif
    _recentActor[_recentNext] = akActor
    _recentKind[_recentNext] = aiKind
    _recentAt[_recentNext] = Now()
    _recentNext = (_recentNext + 1) % 8
    return aiKind
EndFunction

bool Function MaybeNSRAnim(Actor akActor, int aiKind)
    if !akActor || utility.RandomFloat(0.0, 1.0) > GestureChance(akActor)
        return false
    endif
    return PlayNSRAnim(akActor, aiKind, false, false)
EndFunction

bool Function MaybeNSRAnim2(Actor akActor, int aiKindA, int aiKindB)
    if !akActor || utility.RandomFloat(0.0, 1.0) > GestureChance(akActor)
        return false
    endif
    int lean = MoodLean(akActor, aiKindA, aiKindB, 0, 0)
    if lean > 0
        return PlayNSRAnim(akActor, lean, false, false)
    endif
    if utility.RandomInt(0, 1) == 0
        return PlayNSRAnim(akActor, aiKindA, false, false)
    endif
    return PlayNSRAnim(akActor, aiKindB, false, false)
EndFunction

bool Function MaybeNSRAnim3(Actor akActor, int aiKindA, int aiKindB, int aiKindC)
    if !akActor || utility.RandomFloat(0.0, 1.0) > GestureChance(akActor)
        return false
    endif
    int lean = MoodLean(akActor, aiKindA, aiKindB, aiKindC, 0)
    if lean > 0
        return PlayNSRAnim(akActor, lean, false, false)
    endif
    int r = utility.RandomInt(0, 2)
    if r == 0
        return PlayNSRAnim(akActor, aiKindA, false, false)
    elseif r == 1
        return PlayNSRAnim(akActor, aiKindB, false, false)
    endif
    return PlayNSRAnim(akActor, aiKindC, false, false)
EndFunction

bool Function MaybeNSRAnim4(Actor akActor, int aiKindA, int aiKindB, int aiKindC, int aiKindD)
    if !akActor || utility.RandomFloat(0.0, 1.0) > GestureChance(akActor)
        return false
    endif
    int lean = MoodLean(akActor, aiKindA, aiKindB, aiKindC, aiKindD)
    if lean > 0
        return PlayNSRAnim(akActor, lean, false, false)
    endif
    int r = utility.RandomInt(0, 3)
    if r == 0
        return PlayNSRAnim(akActor, aiKindA, false, false)
    elseif r == 1
        return PlayNSRAnim(akActor, aiKindB, false, false)
    elseif r == 2
        return PlayNSRAnim(akActor, aiKindC, false, false)
    endif
    return PlayNSRAnim(akActor, aiKindD, false, false)
EndFunction

int Function MoodLean(Actor akActor, int aiA, int aiB, int aiC, int aiD)
    if !nsr_native.NSR_IsOn(nsr_ids.G_DirMemory())
        return 0
    endif
    int band = nsr_native.NSR_MoodBand(akActor)
    if band == 0 || utility.RandomInt(0, 1) == 0
        return 0
    endif
    int Start = utility.RandomInt(0, 3)
    int n = 0
    while n < 4
        int idx = (Start + n) % 4
        int k = aiA
        if idx == 1
            k = aiB
        elseif idx == 2
            k = aiC
        elseif idx == 3
            k = aiD
        endif
        if k > 0 && MoodFits(band, k)
            return k
        endif
        n = n + 1
    endwhile
    return 0
EndFunction

bool Function MoodFits(int aiBand, int aiKind)
    if aiBand == 1
        return aiKind == Self.ANIM_NOD || aiKind == Self.ANIM_HEART || aiKind == Self.ANIM_BOW || aiKind == Self.ANIM_WAVE || aiKind == Self.ANIM_POINTLAUGH || aiKind == Self.ANIM_BECKON
    elseif aiBand == 2
        return aiKind == Self.ANIM_ARMSCROSSED || aiKind == Self.ANIM_HIPS || aiKind == Self.ANIM_FINGERWAG || aiKind == Self.ANIM_DISMISS || aiKind == Self.ANIM_HEADSHAKE || aiKind == Self.ANIM_SHOO || aiKind == Self.ANIM_FIST || aiKind == Self.ANIM_SIGH || aiKind == Self.ANIM_CHINUP || aiKind == Self.ANIM_TURNAWAY || aiKind == Self.ANIM_GOAWAY
    elseif aiBand == 3
        return aiKind == Self.ANIM_GLANCE || aiKind == Self.ANIM_HANDSUP || aiKind == Self.ANIM_STARTLE || aiKind == Self.ANIM_GASP || aiKind == Self.ANIM_HILT || aiKind >= Self.ANIM_NECKTOUCH && aiKind <= Self.ANIM_FIDGET || aiKind >= Self.ANIM_NECKTOUCH_L && aiKind <= Self.ANIM_BACKHEAD || aiKind == Self.ANIM_PALMSOUT || aiKind == Self.ANIM_FOREARMACROSS
    endif
    return false
EndFunction

bool Function PlayNSRAnim(Actor akActor, int aiKind, bool abStop, bool abAsIs)
    float Now
    if !akActor || !_facAnim || !_idleWave || akActor.IsDead() || akActor.IsInCombat() || akActor == _player
        return false
    endif
    if !nsr_native.NSR_IsOn(nsr_ids.G_CustomAnims()) || !nsr_native.NSR_AnimAddonInstalled() || !Hum(akActor)
        return false
    endif
    if !_pendActor || !(_pendActor.Length == 16)
        _pendActor = NewArr_Actor16()
        _pendKind = NewArr_int16()
        _pendAt = NewArr_float16()
        _pendUntil = NewArr_float16()
        _pendCount = 0
    endif
    if _pendActor.Find(akActor) >= 0
        return false
    endif
    int slot = _animActors.Find(akActor)
    if slot >= 0 && Now() < _animUntil[slot] && !GivesWay(slot, aiKind)
        return false
    endif
    int p = _pendActor.Find(None)
    if p < 0
        return false
    endif
    Now = Now()
    if !abAsIs
        aiKind = VaryKind(akActor, aiKind)
    endif
    _pendActor[p] = akActor
    _pendKind[p] = aiKind
    _pendAt[p] = Now + utility.RandomFloat(0.35, 1.2)
    _pendUntil[p] = Now + 4.0
    if abStop
        _pendUntil[p] = Now + 0.9
    endif
    _pendCount = _pendCount + 1
    return true
EndFunction

Function PendReset()
    _pendActor = NewArr_Actor16()
    _pendKind = NewArr_int16()
    _pendAt = NewArr_float16()
    _pendUntil = NewArr_float16()
    _pendCount = 0
EndFunction

Function PendTick(float afNow)
    int i = 0
    while i < _pendActor.Length
        Actor a = _pendActor[i]
        if a && afNow >= _pendAt[i]
            bool done = true
            if afNow > _pendUntil[i] + 1.0
            elseif !a.IsDead() && !a.IsInCombat() && a.Is3DLoaded() && a.GetSitState() == 0 && a.GetSleepState() == 0
                if nsr_native.NSR_IsMoving(a) && afNow < _pendUntil[i]
                    done = false
                    _pendAt[i] = afNow + 0.4
                elseif !PlayNSRAnimNow(a, _pendKind[i], afNow > _pendUntil[i] - 3.4) && afNow < _pendUntil[i]
                    done = false
                    _pendAt[i] = afNow + 0.5
                endif
            endif
            if done
                _pendActor[i] = None
                _pendCount = _pendCount - 1
                if _pendCount < 0
                    _pendCount = 0
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

bool Function PlayNSRAnimNow(Actor akActor, int aiKind, bool abForce)
    if !akActor || !_facAnim || !_idleWave || akActor.IsDead() || akActor.IsInCombat() || akActor == _player
        return false
    endif
    if !nsr_native.NSR_IsOn(nsr_ids.G_CustomAnims()) || !nsr_native.NSR_AnimAddonInstalled() || !(akActor.GetSitState() == 0) || !(akActor.GetSleepState() == 0)
        return false
    endif
    if !Hum(akActor)
        return false
    endif
    if aiKind >= Self.ANIM_NECKTOUCH && !nsr_native.NSR_BodyAddonInstalled()
        return false
    endif
    if aiKind >= Self.ANIM_LIPTOUCH && !nsr_native.NSR_Body2AddonInstalled()
        return false
    endif
    int slot = _animActors.Find(akActor)
    float ease = 0.0
    if slot >= 0 && Now() < _animUntil[slot]
        if !GivesWay(slot, aiKind)
            return false
        endif
        float left = _animUntil[slot] - 0.5 - Now()
        if left > 0.0 && left < 0.7
            return false
        endif
        ease = EaseTime(slot)
        AnimRelease(slot)
        abForce = true
    endif
    if slot < 0
        slot = _animActors.Find(None)
    endif
    if slot < 0 && aiKind < Self.ANIM_NECKTOUCH
        slot = BodySlot()
        if slot >= 0
            AnimRelease(slot)
        endif
    endif
    if slot < 0
        return false
    endif
    if !akActor.IsInFaction(_facAnim)
        akActor.AddToFaction(_facAnim)
    endif
    akActor.SetFactionRank(_facAnim, aiKind)
    akActor.ClearLookAt()
    if !akActor.PlayIdle(_idleWave)
        if !abForce || nsr_native.NSR_GetFurniture(akActor)
            akActor.RemoveFromFaction(_facAnim)
            return false
        endif
        if ease <= 0.0
            ease = 0.45
        endif
        debug.SendAnimationEvent(akActor, "IdleStop")
        utility.Wait(ease)
        if !akActor.PlayIdle(_idleWave)
            debug.SendAnimationEvent(akActor, "IdleForceDefaultState")
            utility.Wait(0.1)
            if !akActor.PlayIdle(_idleWave)
                akActor.RemoveFromFaction(_facAnim)
                return false
            endif
        endif
    endif
    akActor.SetDontMove(true)
    AnimFace(akActor, aiKind)
    if !_animActors[slot]
        _animCount = _animCount + 1
    endif
    _animActors[slot] = akActor
    _animUntil[slot] = Now() + AnimLength(aiKind) + 0.5
    if !_animKind || !(_animKind.Length == 16)
        _animKind = NewArr_int16()
    endif
    _animKind[slot] = aiKind
    RegisterForSingleUpdateGameTime(0.005)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Animation " + aiKind + " on " + akActor)
    endif
    return true
EndFunction

Event OnUpdateGameTime()
    if _animCount > 0
        AnimTick(Now())
    endif
    if _animCount > 0
        RegisterForSingleUpdateGameTime(0.005)
    endif
EndEvent

Function AnimTick(float afNow)
    int i = 0
    while i < _animActors.Length
        if _animActors[i] && afNow >= _animUntil[i]
            AnimRelease(i)
        endif
        i = i + 1
    endwhile
EndFunction

Function AnimRelease(int i)
    Actor a = _animActors[i]
    _animActors[i] = None
    _animCount = _animCount - 1
    if _animCount < 0
        _animCount = 0
    endif
    if a
        a.RemoveFromFaction(_facAnim)
        nsr_native.NSR_FadeExpression(a, 0.35)
        a.SetDontMove(false)
    endif
EndFunction

Function AnimClearAll()
    int i = 0
    while _animActors && i < _animActors.Length
        if _animActors[i]
            AnimRelease(i)
        endif
        i = i + 1
    endwhile
    _animCount = 0
EndFunction

float Function EaseTime(int aiSlot)
    if !_animKind || !(_animKind.Length == 16)
        return 0.45
    endif
    float elapsed = AnimLength(_animKind[aiSlot]) - (_animUntil[aiSlot] - 0.5 - Now())
    if elapsed < 0.3
        return 0.25
    endif
    return 0.45
EndFunction

bool Function GivesWay(int aiSlot, int aiKind)
    return aiKind < Self.ANIM_NECKTOUCH && _animKind && _animKind.Length == 16 && _animKind[aiSlot] >= Self.ANIM_NECKTOUCH
EndFunction

int Function BodySlot()
    if !_animKind || !(_animKind.Length == 16)
        return -1
    endif
    int i = 0
    while i < 16
        if _animActors[i] && _animKind[i] >= Self.ANIM_NECKTOUCH
            return i
        endif
        i = i + 1
    endwhile
    return -1
EndFunction

int Function Handed(Actor akActor, int aiKind)
    if (aiKind == Self.ANIM_NECKTOUCH || aiKind == Self.ANIM_ARMRUB || aiKind == Self.ANIM_FACETOUCH) && nsr_native.NSR_LeftHanded(akActor)
        return aiKind + 7
    endif
    return aiKind
EndFunction

bool Function Beat(Actor akActor, int aiKind, float afChance)
    if !akActor || akActor == _player || aiKind < Self.ANIM_NECKTOUCH || !_facAnim || akActor.IsDead()
        return false
    endif
    if !nsr_native.NSR_IsOn(nsr_ids.G_CustomAnims()) || !nsr_native.NSR_BodyAddonInstalled()
        return false
    endif
    if aiKind >= Self.ANIM_LIPTOUCH && !nsr_native.NSR_Body2AddonInstalled()
        return false
    endif
    float scale = nsr_native.NSR_GlobalValue(nsr_ids.G_DirAdaptors()) / 100.0
    if scale <= 0.0 || utility.RandomFloat(0.0, 1.0) > afChance * scale
        return false
    endif
    if !_beatActor || !(_beatActor.Length == 8)
        BeatReset()
    endif
    if _beatActor.Find(akActor) >= 0
        return false
    endif
    int b = _beatActor.Find(None)
    if b < 0
        return false
    endif
    _beatActor[b] = akActor
    _beatKind[b] = Handed(akActor, aiKind)
    _beatAt[b] = Now() + utility.RandomFloat(1.6, 2.6)
    _beatUntil[b] = _beatAt[b] + 8.0
    _beatCount = _beatCount + 1
    return true
EndFunction

bool Function Beat2(Actor akActor, int aiKindA, int aiKindB, float afChance)
    if (aiKindA >= Self.ANIM_LIPTOUCH || aiKindB >= Self.ANIM_LIPTOUCH) && !nsr_native.NSR_Body2AddonInstalled()
        if aiKindA >= Self.ANIM_LIPTOUCH
            aiKindA = aiKindB
        endif
        if aiKindB >= Self.ANIM_LIPTOUCH
            aiKindB = aiKindA
        endif
        if aiKindA >= Self.ANIM_LIPTOUCH
            return false
        endif
    endif
    if utility.RandomInt(0, 1) == 0
        return Beat(akActor, aiKindA, afChance)
    endif
    return Beat(akActor, aiKindB, afChance)
EndFunction

Function BeatReset()
    _beatActor = NewArr_Actor8()
    _beatKind = NewArr_int8()
    _beatAt = NewArr_float8()
    _beatUntil = NewArr_float8()
    _beatCount = 0
EndFunction

Function BeatTick(float afNow)
    int i = 0
    while _beatActor && i < _beatActor.Length
        Actor a = _beatActor[i]
        if a && afNow >= _beatAt[i]
            bool done = true
            if afNow <= _beatUntil[i] && !a.IsDead() && !a.IsInCombat() && a.Is3DLoaded()
                int slot = _animActors.Find(a)
                bool busy = slot >= 0 && afNow < _animUntil[slot] || _pendActor && _pendActor.Find(a) >= 0
                if busy || nsr_native.NSR_IsMoving(a) || !(a.GetSitState() == 0)
                    done = false
                    _beatAt[i] = afNow + 0.6
                else
                    PlayNSRAnimNow(a, _beatKind[i], false)
                endif
            endif
            if done
                _beatActor[i] = None
                _beatCount = _beatCount - 1
                if _beatCount < 0
                    _beatCount = 0
                endif
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function PostureHint(Actor akActor, int aiPosture, float afSeconds)
    if akActor && nsr_native.NSR_PostureAddonInstalled() && nsr_native.NSR_BodyAddonInstalled()
        nsr_native.NSR_PostureHint(akActor, aiPosture, afSeconds)
    endif
EndFunction

bool Function ShowcaseRunning()
    return _showRunning
EndFunction

Function StopShowcase()
    _showStop = true
EndFunction

Function StartShowcase(Actor akActor, int aiMode)
    if _showRunning
        debug.Notification("NSR showcase: one is already running (pick it again in the MCM to stop it).")
        return
    endif
    if !akActor || akActor == _player || akActor.IsDead() || akActor.IsInCombat() || !Hum(akActor)
        debug.Notification("NSR showcase: look at a standing person (not in a fight) before opening the menu.")
        return
    endif
    _showActor = akActor
    _showStop = false
    _showMode = aiMode
    GetOwningQuest().SendModEvent("NSR_Showcase", "", 0.0)
EndFunction

Event OnShowcase(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor a = _showActor
    if !a || _showRunning
        return
    endif
    _showRunning = true
    utility.Wait(0.5)
    nsr_native.NSR_ShowcaseActor(a)
    _react.ReleaseActor(a)
    a.SetLookAt(_player, false)
    if _showMode == 1
        debug.Notification("NSR faces showcase: " + a.GetDisplayName() + " - every expression and blend (about 5 minutes). MCM to stop.")
        utility.Wait(2.0)
    else
        debug.Notification("NSR showcase: " + a.GetDisplayName() + " - every walk, animation and expression (about 9 minutes). MCM to stop.")
        utility.Wait(2.0)
        ShowWalks(a)
        ShowAnims(a)
    endif
    ShowFaces(a)
    nsr_native.NSR_PostureShow(a, 0, 0.5)
    nsr_native.NSR_ShowcaseActor(None)
    nsr_native.NSR_FadeExpression(a, 0.35)
    a.ClearLookAt()
    a.SetDontMove(false)
    a.EvaluatePackage()
    if _showMarkA
        _showMarkA.Delete()
        _showMarkA = None
    endif
    if _showMarkB
        _showMarkB.Delete()
        _showMarkB = None
    endif
    if _showStop
        debug.Notification("NSR showcase: stopped.")
    else
        debug.Notification("NSR showcase: that's everything.")
    endif
    _showActor = None
    _showRunning = false
    _showStop = false
EndEvent

bool Function ShowOK(Actor a)
    return !_showStop && a && !a.IsDead() && !a.IsInCombat() && a.Is3DLoaded()
EndFunction

Function ShowFace(Actor a)
    a.SetAngle(0.0, 0.0, a.GetAngleZ() + a.GetHeadingAngle(_player))
    a.SetLookAt(_player, false)
EndFunction

Function ShowWalks(Actor a)
    if !nsr_native.NSR_PostureAddonInstalled() || !nsr_native.NSR_IsOn(nsr_ids.G_DirPosture())
        debug.Notification("NSR showcase: walks skipped - they need the postures (add-on, and Postures on in the MCM).")
        return
    endif
    float dx = _player.GetPositionX() - a.GetPositionX()
    float dy = _player.GetPositionY() - a.GetPositionY()
    float len = math.sqrt(dx * dx + dy * dy)
    if len < 1.0
        len = 1.0
    endif
    float step = 200.0
    if len > 260.0
        step = len - 120.0
        if step > 260.0
            step = 260.0
        endif
    else
        step = -180.0
    endif
    _showMarkA = a.PlaceAtMe(_xMarker, 1, false, false)
    _showMarkB = a.PlaceAtMe(_xMarker, 1, false, false)
    _showMarkB.SetPosition(a.GetPositionX() + dx / len * step, a.GetPositionY() + dy / len * step, a.GetPositionZ())
    bool body = nsr_native.NSR_BodyAddonInstalled()
    a.SetDontMove(false)
    int i = 0
    while i < 17 && ShowOK(a)
        int rank = ShowRank(i)
        if body || rank % 10 <= 5
            nsr_native.NSR_PostureShow(a, rank, 30.0)
            debug.Notification("Walk: " + PostureNameOf(rank))
            utility.Wait(0.4)
            bool walked = a.PathToReference(_showMarkB, 0.0)
            if walked && ShowOK(a)
                walked = a.PathToReference(_showMarkA, 0.0)
            endif
            if !walked && ShowOK(a)
                utility.Wait(3.0)
            endif
        endif
        i = i + 1
    endwhile
    nsr_native.NSR_PostureShow(a, 0, 30.0)
    ShowFace(a)
EndFunction

int Function ShowRank(int aiIndex)
    if aiIndex == 0
        return 0
    endif
    int k = (aiIndex + 1) / 2
    if aiIndex % 2 == 0
        return k + 10
    endif
    return k
EndFunction

string Function PostureNameOf(int aiRank)
    string[] n = NewArr_string9()
    n[0] = "Vanilla (no posture)"
    n[1] = "Injured"
    n[2] = "cold"
    n[3] = "rain"
    n[4] = "Sad"
    n[5] = "Tired"
    n[6] = "Wary"
    n[7] = "Nervous"
    n[8] = "Confident"
    string V = ""
    if aiRank > 10
        V = " (B)"
    elseif aiRank > 0
        V = " (A)"
    endif
    return n[aiRank % 10] + V
EndFunction

Function ShowAnims(Actor a)
    if !nsr_native.NSR_AnimAddonInstalled() || !nsr_native.NSR_IsOn(nsr_ids.G_CustomAnims())
        debug.Notification("NSR showcase: animations skipped - they need the add-on (and Use NSR's Animations on).")
        return
    endif
    bool body = nsr_native.NSR_BodyAddonInstalled()
    int kind = 1
    bool body2 = nsr_native.NSR_Body2AddonInstalled()
    while kind <= 68 && ShowOK(a)
        if !(kind == 38) && !(kind == 39) && (kind < Self.ANIM_NECKTOUCH || body) && (kind < Self.ANIM_LIPTOUCH || body2)
            ShowFace(a)
            utility.Wait(0.3)
            debug.Notification("Animation " + kind + ": " + AnimNameOf(kind))
            if PlayNSRAnimNow(a, kind, true)
                utility.Wait(AnimLength(kind) + 0.8)
                int slot = _animActors.Find(a)
                if slot >= 0
                    AnimRelease(slot)
                endif
                a.SetDontMove(true)
            else
                utility.Wait(0.5)
            endif
        endif
        kind = kind + 1
    endwhile
EndFunction

string Function AnimNameOf(int aiKind)
    string[] n = NewArr_string70()
    n[1] = "Yawn"
    n[2] = "Nod"
    n[3] = "Head Shake"
    n[4] = "Shiver"
    n[5] = "Shrug"
    n[6] = "Shade the Eyes"
    n[7] = "Startle"
    n[8] = "Facepalm"
    n[9] = "Point and Laugh"
    n[10] = "Arms Crossed"
    n[11] = "Finger Wag"
    n[12] = "Hands Up"
    n[13] = "Dismissive Wave"
    n[14] = "Hands on Hips"
    n[15] = "Lean In and Whisper"
    n[16] = "Glance Over the Shoulder"
    n[17] = "Scratch the Head"
    n[18] = "Stretch"
    n[19] = "Hand on Heart"
    n[20] = "Hand on the Hilt"
    n[21] = "Gasp"
    n[22] = "Beckon"
    n[23] = "Look Up at the Sky"
    n[24] = "Sigh"
    n[25] = "Rub the Chin"
    n[26] = "shoo"
    n[27] = "Shake a Fist"
    n[28] = "Point"
    n[29] = "Bow"
    n[30] = "Open-Palms Explaining"
    n[31] = "Counting on Fingers"
    n[32] = "Emphatic Hand Chop"
    n[33] = "Weight Shift"
    n[34] = "Rubbing Hands"
    n[35] = "Wave"
    n[36] = "Look Where Pointed"
    n[37] = "Wiping the Counter"
    n[40] = "Neck Touch (self-touch)"
    n[41] = "Arm Rub (self-touch)"
    n[42] = "Face Touch (self-touch)"
    n[43] = "Smoothing the Clothes (self-touch)"
    n[44] = "Fidgeting Hands (self-touch)"
    n[45] = "One-Shoulder Shrug (slip)"
    n[46] = "Tiny Head Shake (slip)"
    n[47] = "Neck Touch, left hand"
    n[48] = "Arm Rub, left hand"
    n[49] = "Face Touch, left hand"
    n[50] = "Lip Touch (pacifier)"
    n[51] = "Forehead Rub (pacifier)"
    n[52] = "Collar Tug (pacifier)"
    n[53] = "Wringing Hands (pacifier)"
    n[54] = "Rubbing the Back of the Head (sheepish)"
    n[55] = "Steepling the Fingers (confident)"
    n[56] = "Thumbs in the Belt (confident)"
    n[57] = "Chin Up (confident)"
    n[58] = "Palms Out, Easy (blocking)"
    n[59] = "Forearm Across (blocking)"
    n[60] = "Turning Away (distancing)"
    n[61] = "Listening Nod"
    n[62] = "Head Tilt (listening)"
    n[63] = "Leaning In (listening)"
    n[64] = "Come Here, Palm Down"
    n[65] = "Go-Away Flick"
    n[66] = "So-So"
    n[67] = "Counting Coins"
    n[68] = "Money (finger and thumb)"
    return n[aiKind]
EndFunction

Function ShowFaces(Actor a)
    ShowFace(a)
    a.SetDontMove(true)
    int e = 1
    while e <= 11 && ShowOK(a)
        int V = 0
        while V < 4 && ShowOK(a)
            debug.Notification(EmotionNameOf(e) + ": " + VariantNameOf(e, V) + " (macroexpression)")
            nsr_native.NSR_FaceShow(a, e, V, 0, 0)
            utility.Wait(3.4)
            V = V + 1
        endwhile
        e = e + 1
    endwhile
    e = 1
    while e <= 11 && ShowOK(a)
        debug.Notification(EmotionNameOf(e) + ": microexpression, then the polite smile that hides it")
        utility.Wait(1.0)
        nsr_native.NSR_FaceShow(a, e, 0, 1, 0)
        utility.Wait(2.6)
        e = e + 1
    endwhile
    e = 1
    while e <= 11 && ShowOK(a)
        debug.Notification(EmotionNameOf(e) + ": subtle (brows and eyes only)")
        utility.Wait(0.6)
        nsr_native.NSR_FaceShow(a, e, 0, 2, 0)
        utility.Wait(2.4)
        e = e + 1
    endwhile
    if ShowOK(a)
        ShowBlend(a, 2, 4, "Blend: grief, with fear in the eyes")
        ShowBlend(a, 1, 2, "Blend: a smile, with sorrow in the eyes")
        ShowBlend(a, 4, 10, "Blend: fear, with shame")
        ShowBlend(a, 9, 3, "Blend: pain, with anger")
        ShowBlend(a, 5, 4, "Blend: surprise, with fear in the eyes")
        ShowBlend(a, 3, 6, "Blend: anger, with disgust")
        ShowBlend(a, 1, 5, "Blend: a smile, with surprise in the eyes (delight)")
        ShowBlend(a, 7, 3, "Blend: contempt, with anger")
        ShowBlend(a, 2, 3, "Blend: sorrow, with anger in the eyes")
        ShowBlend(a, 1, 10, "Blend: a sheepish smile (happiness with shame)")
        ShowBlend(a, 8, 11, "Blend: puzzled, but interested")
        ShowBlend(a, 6, 4, "Blend: disgust, with fear")
    endif
    if ShowOK(a)
        debug.Notification("A real smile (the eyes narrow too)...")
        nsr_native.NSR_FaceShow(a, 1, 0, 0, 0)
        utility.Wait(3.4)
    endif
    if ShowOK(a)
        debug.Notification("...and a polite one (the mouth alone)")
        nsr_native.NSR_FaceShow(a, 1, 1, 0, 0)
        utility.Wait(3.4)
    endif
    if ShowOK(a)
        debug.Notification("Sizing you up: the eyes down to your feet and back")
        nsr_native.NSR_SizeUp(a, 1.0, 0.3)
        utility.Wait(2.0)
    endif
    if ShowOK(a)
        debug.Notification("Nervous blinking")
        nsr_native.NSR_FaceShow(a, 0, 0, 4, 0)
        utility.Wait(2.5)
    endif
    if ShowOK(a)
        debug.Notification("Glances aside: left, right, down")
        nsr_native.NSR_FaceShow(a, 0, 0, 5, 0)
        utility.Wait(1.5)
        nsr_native.NSR_FaceShow(a, 0, 1, 5, 0)
        utility.Wait(1.5)
        nsr_native.NSR_FaceShow(a, 0, 2, 5, 0)
        utility.Wait(1.5)
    endif
EndFunction

Function ShowBlend(Actor a, int aiMouth, int aiEyes, string asName)
    if ShowOK(a)
        debug.Notification(asName)
        nsr_native.NSR_FaceShow(a, aiMouth, 0, 3, aiEyes)
        utility.Wait(3.4)
    endif
EndFunction

string Function EmotionNameOf(int aiEmotion)
    string[] n = NewArr_string12()
    n[1] = "Happiness"
    n[2] = "Sadness"
    n[3] = "Anger"
    n[4] = "Fear"
    n[5] = "Surprise"
    n[6] = "Disgust"
    n[7] = "Contempt"
    n[8] = "Puzzled"
    n[9] = "Pain"
    n[10] = "Shame"
    n[11] = "Interest"
    return n[aiEmotion]
EndFunction

string Function VariantNameOf(int aiEmotion, int aiVariant)
    string[] n = NewArr_string48()
    n[4] = "warm smile"
    n[5] = "polite smile"
    n[6] = "broad grin"
    n[7] = "amused"
    n[8] = "sorrow"
    n[9] = "pressed lips"
    n[10] = "downcast"
    n[11] = "grief"
    n[12] = "Anger"
    n[13] = "glare"
    n[14] = "snarl"
    n[15] = "set jaw"
    n[16] = "Fear"
    n[17] = "wide eyes"
    n[18] = "flinch"
    n[19] = "worry"
    n[20] = "Surprise"
    n[21] = "brow flash"
    n[22] = "Gasp"
    n[23] = "double take"
    n[24] = "Disgust"
    n[25] = "nose wrinkle"
    n[26] = "lip curl"
    n[27] = "recoil"
    n[28] = "Contempt"
    n[29] = "eye roll"
    n[30] = "sneer"
    n[31] = "smirk"
    n[32] = "Puzzled"
    n[33] = "thinking"
    n[34] = "one brow"
    n[35] = "doubt"
    n[36] = "wince"
    n[37] = "grimace"
    n[38] = "bite back"
    n[39] = "eyes shut"
    n[40] = "embarrassed"
    n[41] = "abashed"
    n[42] = "sheepish"
    n[43] = "ashamed"
    n[44] = "Interest"
    n[45] = "intent"
    n[46] = "curious"
    n[47] = "one brow up"
    return n[aiEmotion * 4 + aiVariant]
EndFunction

Function NightYawn(Actor[] akNear)
    if !(utility.RandomInt(0, 2) == 0)
        return
    endif
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if a && a.IsGuard() && Bystander(a) && a.GetDistance(_player) < 2000.0 && !_react.HasSlot(a) && _player.HasLOS(a)
            int yawnKind = Self.ANIM_YAWN
            if utility.RandomInt(0, 2) == 0
                yawnKind = Self.ANIM_STRETCH
            endif
            if PlayNSRAnim(a, yawnKind, false, false)
                return
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function TestNSRAnim(Actor akActor, int aiKind)
    Actor a
    if !akActor
        Actor[] near = Scan(_player, 500.0)
        float best = 501.0
        int i = 0
        while near && i < near.Length
            a = near[i]
            if a && !(a == _player) && !a.IsDead() && Hum(a) && a.GetDistance(_player) < best
                akActor = a
                best = a.GetDistance(_player)
            endif
            i = i + 1
        endwhile
    endif
    if !akActor
        debug.Notification("NSR test: nobody under the crosshair or within 500 units.")
        return
    endif
    string who = akActor.GetDisplayName()
    if !nsr_native.NSR_AnimAddonInstalled()
        debug.Notification("NSR test: the NSR Animations add-on or Open Animation Replacer isn't installed.")
        return
    endif
    if !nsr_native.NSR_IsOn(nsr_ids.G_CustomAnims())
        debug.Notification("NSR test: the animations add-on toggle is off (MCM, Toggles page).")
        return
    endif
    if !_facAnim || !_idleWave
        debug.Notification("NSR test: setup missing (faction " + _facAnim + ", idle " + _idleWave + "). Load a save once more.")
        return
    endif
    if aiKind >= Self.ANIM_NECKTOUCH && !nsr_native.NSR_BodyAddonInstalled()
        debug.Notification("NSR test: this one needs the CP24 NSR Animations add-on (NSR.log says what's missing).")
        return
    endif
    if aiKind >= Self.ANIM_LIPTOUCH && !nsr_native.NSR_Body2AddonInstalled()
        debug.Notification("NSR test: this one needs the CP29 NSR Animations add-on (NSR.log says what's missing).")
        return
    endif
    if akActor.IsInCombat() || !(akActor.GetSitState() == 0) || !(akActor.GetSleepState() == 0)
        debug.Notification("NSR test: " + who + " is fighting, sitting or lying down - try someone standing.")
        return
    endif
    if !PlayNSRAnimNow(akActor, aiKind, true)
        debug.Notification("NSR test: the game refused IdleWave on " + who + ". Try someone standing still and idle.")
        return
    endif
    debug.Notification("NSR test: " + who + " marked rank " + akActor.GetFactionRank(_facAnim) + ", IdleWave started.")
    debug.Trace("[NSR] Animation test: kind " + aiKind + " on " + akActor + ", rank " + akActor.GetFactionRank(_facAnim), 0)
EndFunction

Function Round4Setup()
    _tpTorch = (nsr_util.F(nsr_ids.V2_TorchTopic()) as Topic)
    _tpPassing = (nsr_util.F(nsr_ids.V2_PassingTopic()) as Topic)
    _tpBloody = (nsr_util.F(nsr_ids.V2_BloodyTopic()) as Topic)
    _tpUnderdressed = (nsr_util.F(nsr_ids.V2_UnderdressedTopic()) as Topic)
    _tpSeat = (nsr_util.F(nsr_ids.V2_SeatTopic()) as Topic)
    _tpRunIndoors = (nsr_util.F(nsr_ids.V2_RunIndoorsTopic()) as Topic)
    _tpHealed = (nsr_util.F(nsr_ids.V2_HealedTopic()) as Topic)
    _tpFall = (nsr_util.F(nsr_ids.V2_FallTopic()) as Topic)
    _tpDrawnIndoors = (nsr_util.F(nsr_ids.V2_DrawnIndoorsTopic()) as Topic)
    _tpMagicLight = (nsr_util.F(nsr_ids.V2_MagicLightTopic()) as Topic)
    RegisterForModEvent("NSR_MagelightCast", "OnMagelightCast")
    _kwTemple = (nsr_util.V(nsr_ids.V_LocTypeTemple()) as Keyword)
    _kwStore = (nsr_util.V(nsr_ids.V_LocTypeStore()) as Keyword)
    _kwPlayerHouse = (nsr_util.V(nsr_ids.V_LocTypePlayerHouse()) as Keyword)
    _facPriestP4 = (nsr_util.V(nsr_ids.V_JobPriestFaction()) as Faction)
    RegisterForModEvent("NSR_PlayerHealed", "OnPlayerHealed")
    RegisterForAnimationEvent(_player, "JumpFall")
    RegisterForAnimationEvent(_player, "JumpLand")
    RegisterForAnimationEvent(_player, "JumpLandEnd")
    _fallHP = -1.0
    _runTicks = 0
    _drawnTicks = 0
    _seatFurn = None
EndFunction

int Function PlaceKind()
    Location loc = PlayerLoc()
    if !loc || !PlayerInside() || _kwPlayerHouse && loc.HasKeyword(_kwPlayerHouse)
        return 0
    elseif _kwInn && loc.HasKeyword(_kwInn)
        return 1
    elseif _kwTemple && loc.HasKeyword(_kwTemple)
        return 2
    elseif _kwStore && loc.HasKeyword(_kwStore)
        return 3
    elseif _kwHouse && loc.HasKeyword(_kwHouse) || _kwDwelling && loc.HasKeyword(_kwDwelling)
        return 4
    endif
    return 0
EndFunction

Actor Function P4Speaker(Actor[] akNear, float afRange, float afOwnerRange, int aiPlace, bool abCivOnly, string asCooldown, float afCooldown)
    Actor best = None
    float bestD = afRange
    Actor Owner = None
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if a && !(a == _player) && Bystander(a) && !a.IsInCombat() && !a.IsPlayerTeammate() && !_react.HasSlot(a) && !a.IsInDialogueWithPlayer() && !(abCivOnly && a.IsGuard())
            float d = a.GetDistance(_player)
            if d < afOwnerRange && !Owner && (aiPlace == 1 && a.IsInFaction(_facInnkeeper) || aiPlace == 2 && _facPriestP4 && a.IsInFaction(_facPriestP4) || aiPlace == 3 && IsVendor(a)) && a.HasLOS(_player)
                Owner = a
            elseif d < bestD && a.HasLOS(_player)
                best = a
                bestD = d
            endif
        endif
        i = i + 1
    endwhile
    if Owner && nsr_util.Cooldown(Owner, asCooldown, afCooldown)
        return Owner
    endif
    if best && nsr_util.Cooldown(best, asCooldown, afCooldown)
        return best
    endif
    return None
EndFunction

Function EverydayFast(float afNow)
    if _player.IsInCombat()
        _runTicks = 0
        _drawnTicks = 0
        return
    endif
    if afNow >= _torchReadyAt && V2On(nsr_ids.G_V2_Torch(), nsr_ids.G_MediumEnabled())
        if _player.GetEquippedItemType(0) == 11
            TorchCheck(afNow, false)
        elseif nsr_native.NSR_HasLightEffect(_player)
            TorchCheck(afNow, true)
        endif
    endif
    int place = PlaceKind()
    bool sprinting = _player.IsSprinting()
    if place > 0 && (sprinting || _player.IsRunning()) && !_player.IsSneaking() && V2On(nsr_ids.G_V2_RunIndoors(), nsr_ids.G_QuickFixesEnabled())
        _runTicks = _runTicks + 1
        if _runTicks >= 1 && afNow >= _runReadyAt
            RunIndoors(afNow, place, sprinting)
        endif
    else
        _runTicks = 0
    endif
    if place > 0 && _player.IsWeaponDrawn() && V2On(nsr_ids.G_V2_DrawnIndoors(), nsr_ids.G_MediumEnabled())
        _drawnTicks = _drawnTicks + 1
        if _drawnTicks >= 2 && afNow >= _drawnReadyAt
            DrawnIndoors(afNow, place)
        endif
    else
        _drawnTicks = 0
    endif
EndFunction

Function TorchCheck(float afNow, bool abMagic)
    float d = Days()
    float hour = (d - math.Floor(d)) * 24.0
    if !PlayerInside() && hour >= 6.0 && hour < 20.0
        return
    endif
    Actor[] near = Scan(_player, 200.0)
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if a && !(a == _player) && Bystander(a) && !a.IsInCombat() && !a.IsPlayerTeammate() && !a.IsInDialogueWithPlayer() && a.GetSleepState() == 0 && a.GetDistance(_player) < 140.0 && math.abs(a.GetHeadingAngle(_player)) < 50.0 && a.HasLOS(_player)
            if nsr_util.Cooldown(a, "NSR_TorchCD", 120.0)
                _torchReadyAt = afNow + 20.0
                a.SetLookAt(_player, false)
                MaybeNSRAnim3(a, Self.ANIM_SHADEEYES, Self.ANIM_SHADEEYES, Self.ANIM_DISMISS)
                if abMagic
                    nsr_util.SetValue(nsr_ids.G_V2_LightKind(), 1.0)
                    a.Say(_tpMagicLight, None, false)
                    Crowd(a, _tpMagicLight, Self.CROWD_NUISANCE, 1000.0, None, true)
                else
                    a.Say(_tpTorch, None, false)
                    Crowd(a, _tpTorch, Self.CROWD_NUISANCE, 1000.0, None, true)
                endif
                if nsr_native.NSR_Debug()
                    nsr_util.Log("Bright light in the face (magic: " + abMagic + "): " + a)
                endif
                return
            endif
        endif
        i = i + 1
    endwhile
EndFunction

Function RunIndoors(float afNow, int aiPlace, bool abSprinting)
    float range = 300.0
    if abSprinting
        range = 800.0
    endif
    Actor a = P4Speaker(Scan(_player, range), range, range, aiPlace, false, "NSR_RunCD", 600.0)
    if !a
        return
    endif
    _runReadyAt = afNow + 45.0
    _runTicks = -1000
    nsr_util.SetValue(nsr_ids.G_V2_PlaceKind(), aiPlace)
    a.SetLookAt(_player, false)
    GazeAdd(a, _player, None, 4.0)
    MaybeNSRAnim3(a, Self.ANIM_FINGERWAG, Self.ANIM_SIGH, Self.ANIM_HIPS)
    a.Say(_tpRunIndoors, None, false)
    Crowd(a, _tpRunIndoors, Self.CROWD_NUISANCE, 1500.0, None, false)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Running indoors (place " + aiPlace + "): " + a)
    endif
EndFunction

Function DrawnIndoors(float afNow, int aiPlace)
    Actor a = P4Speaker(Scan(_player, 1200.0), 900.0, 1200.0, aiPlace, false, "NSR_DrawnCD", 300.0)
    if !a
        return
    endif
    _drawnReadyAt = afNow + 45.0
    _drawnTicks = -1000
    nsr_util.SetValue(nsr_ids.G_V2_PlaceKind(), aiPlace)
    a.SetLookAt(_player, false)
    GazeAdd(a, _player, None, 6.0)
    if a.IsGuard()
        MaybeNSRAnim3(a, Self.ANIM_HILT, Self.ANIM_POINT, Self.ANIM_FINGERWAG)
    elseif aiPlace == 1 && a.IsInFaction(_facInnkeeper) || aiPlace == 2 && a.IsInFaction(_facPriestP4) || aiPlace == 3 && IsVendor(a) || aiPlace == 4
        MaybeNSRAnim3(a, Self.ANIM_POINT, Self.ANIM_FINGERWAG, Self.ANIM_HIPS)
    else
        MaybeNSRAnim3(a, Self.ANIM_HANDSUP, Self.ANIM_GASP, Self.ANIM_FINGERWAG)
    endif
    Beat(a, Self.ANIM_PALMSOUT, 0.35)
    a.Say(_tpDrawnIndoors, None, false)
    Crowd(a, _tpDrawnIndoors, Self.CROWD_ALARM, 1500.0, None, false)
    nsr_native.NSR_FaceNear(a, 1200.0, Self.FACE_FEAR, Self.FACE_ANGER, 0.6)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Weapon out indoors (place " + aiPlace + "): " + a)
    endif
EndFunction

Function PartFour(Actor[] akNear, float afNow)
    if _player.IsInCombat()
        _seatFurn = None
        return
    endif
    bool town = InSettlement(_player)
    if town && afNow >= _passReadyAt && V2On(nsr_ids.G_V2_Passing(), nsr_ids.G_AmbientEnabled())
        _passReadyAt = afNow + 15.0
        PassingCheck(akNear)
    endif
    if town && afNow >= _bloodyReadyAt && nsr_util.IsOn(nsr_ids.G_PlayerBloodied()) && V2On(nsr_ids.G_V2_Bloody(), nsr_ids.G_MediumEnabled())
        BloodyCheck(akNear, afNow)
    endif
    if town && afNow >= _underReadyAt && V2On(nsr_ids.G_V2_Underdressed(), nsr_ids.G_ClothingEnabled()) && Underdressed()
        UnderdressedCheck(akNear, afNow)
    endif
    if V2On(nsr_ids.G_V2_Seat(), nsr_ids.G_MediumEnabled())
        SeatCheck(akNear, afNow)
    endif
EndFunction

Function PassingCheck(Actor[] akNear)
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if P4Walker(a) && a.GetDistance(_player) < 2000.0
            int j = i + 1
            while j < akNear.Length
                Actor b = akNear[j]
                if P4Walker(b) && a.GetDistance(b) < 220.0
                    int rank = a.GetRelationshipRank(b)
                    if rank == 0 && nsr_native.NSR_IsOn(nsr_ids.G_DirMemory())
                        float between = nsr_native.NSR_PairOpinion(a, b) + nsr_native.NSR_PairOpinion(b, a)
                        if between >= 20.0
                            rank = 1
                        elseif between <= -20.0
                            rank = -1
                        endif
                    endif
                    if !(rank == 0) || utility.RandomInt(0, 3) == 0
                        if nsr_util.Cooldown(a, "NSR_PassCD", 300.0) && nsr_util.Cooldown(b, "NSR_PassCD", 300.0)
                            GazeAdd(a, b, None, 4.0)
                            GazeAdd(b, a, None, 4.0)
                            if rank > 0
                                nsr_util.SetValue(nsr_ids.G_V2_PassKind(), 1.0)
                                MaybeNSRAnim3(a, Self.ANIM_NOD, Self.ANIM_WAVE, Self.ANIM_HEART)
                                MaybeNSRAnim2(b, Self.ANIM_NOD, Self.ANIM_WAVE)
                                Face(a, Self.FACE_HAPPY, 0, 1.0)
                                Face(b, Self.FACE_HAPPY, Self.FACE_SURPRISE, 1.0)
                                a.Say(_tpPassing, None, false)
                            elseif rank < 0
                                nsr_util.SetValue(nsr_ids.G_V2_PassKind(), 2.0)
                                MaybeNSRAnim2(a, Self.ANIM_GLANCE, Self.ANIM_FIST)
                                MaybeNSRAnim3(b, Self.ANIM_GLANCE, Self.ANIM_ARMSCROSSED, Self.ANIM_HEADSHAKE)
                                Face(a, Self.FACE_CONTEMPT, Self.FACE_ANGER, 1.0)
                                Face(b, Self.FACE_ANGER, Self.FACE_CONTEMPT, 1.0)
                                a.Say(_tpPassing, None, false)
                            else
                                MaybeNSRAnim2(a, Self.ANIM_NOD, Self.ANIM_WAVE)
                                MaybeNSRAnim2(b, Self.ANIM_NOD, Self.ANIM_WAVE)
                                Face(a, Self.FACE_HAPPY, 0, 0.5)
                            endif
                            if nsr_native.NSR_Debug()
                                nsr_util.Log("Passing in the street: " + a + " and " + b + " (relationship " + rank + ")")
                            endif
                            return
                        endif
                    endif
                endif
                j = j + 1
            endwhile
        endif
        i = i + 1
    endwhile
EndFunction

bool Function P4Walker(Actor akActor)
    return akActor && Civ(akActor) && !akActor.IsInCombat() && !_react.HasSlot(akActor) && akActor.GetSitState() == 0 && !akActor.IsInDialogueWithPlayer() && nsr_native.NSR_IsMoving(akActor)
EndFunction

Function BloodyCheck(Actor[] akNear, float afNow)
    Actor a = P4Speaker(akNear, 700.0, 0.0, 0, true, "NSR_BloodyCD", 600.0)
    if !a
        return
    endif
    _bloodyReadyAt = afNow + 40.0
    a.SetLookAt(_player, false)
    GazeAdd(a, _player, None, 6.0)
    if kid(a)
        MaybeNSRAnim2(a, Self.ANIM_POINT, Self.ANIM_STARTLE)
    else
        MaybeNSRAnim3(a, Self.ANIM_GASP, Self.ANIM_SHOO, Self.ANIM_HEADSHAKE)
    endif
    Beat(a, Self.ANIM_FACETOUCH, 0.3)
    nsr_native.NSR_SizeUp(a, 0.6, 0.0)
    a.Say(_tpBloody, None, false)
    Crowd(a, _tpBloody, Self.CROWD_GRISLY, 1500.0, None, false)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Bloodied in town: " + a)
    endif
EndFunction

bool Function Underdressed()
    if _player.GetWornForm(4)
        return false
    endif
    Race r = _player.GetRace()
    return r && r.IsPlayable() && nsr_native.NSR_GetSubmergeLevel(_player) < 0.3
EndFunction

Function UnderdressedCheck(Actor[] akNear, float afNow)
    Actor a = P4Speaker(akNear, 800.0, 0.0, 0, false, "NSR_UnderCD", 900.0)
    if !a
        return
    endif
    _underReadyAt = afNow + 45.0
    a.SetLookAt(_player, false)
    GazeAdd(a, _player, None, 5.0)
    if kid(a)
        MaybeNSRAnim(a, Self.ANIM_POINTLAUGH)
    else
        MaybeNSRAnim3(a, Self.ANIM_GASP, Self.ANIM_FACEPALM, Self.ANIM_POINTLAUGH)
    endif
    Beat2(a, Self.ANIM_FACETOUCH, Self.ANIM_SHAKESLIP, 0.25)
    nsr_native.NSR_SizeUp(a, 0.7, 0.0)
    a.Say(_tpUnderdressed, None, false)
    Crowd(a, _tpUnderdressed, Self.CROWD_SCANDAL, 1500.0, None, false)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Underdressed in town: " + a)
    endif
EndFunction

Function SeatCheck(Actor[] akNear, float afNow)
    if !(_player.GetSitState() == 3)
        _seatFurn = None
        return
    endif
    ObjectReference furn = nsr_native.NSR_GetFurniture(_player)
    if !(furn == _seatFurn)
        _seatFurn = furn
        _seatSince = afNow
        return
    endif
    if !furn || afNow - _seatSince < 5.0 || afNow < _seatReadyAt
        return
    endif
    Actor Owner = SeatOwner(furn, akNear)
    if Owner && nsr_util.Cooldown(furn, "NSR_SeatCD", 600.0)
        _seatReadyAt = afNow + 60.0
        SeatReact(Owner, 1)
    endif
EndFunction

Function SeatAfterSleep()
    if !V2On(nsr_ids.G_V2_Seat(), nsr_ids.G_MediumEnabled())
        return
    endif
    ObjectReference bed = nsr_native.NSR_GetFurniture(_player)
    if !bed
        return
    endif
    Actor Owner = SeatOwner(bed, Scan(_player, 2000.0))
    if Owner && Owner.GetSleepState() == 0 && nsr_util.Cooldown(bed, "NSR_SeatCD", 600.0)
        SeatReact(Owner, 2)
    endif
EndFunction

Actor Function SeatOwner(ObjectReference akFurn, Actor[] akNear)
    ActorBase ab = akFurn.GetActorOwner()
    if !ab || ab == _player.GetActorBase()
        return None
    endif
    int i = 0
    while akNear && i < akNear.Length
        Actor a = akNear[i]
        if a && !(a == _player) && (a.GetActorBase() == ab || a.GetLeveledActorBase() == ab) && !a.IsDead() && !a.IsInCombat() && !a.IsPlayerTeammate() && a.GetDistance(_player) < 1500.0 && a.HasLOS(_player)
            return a
        endif
        i = i + 1
    endwhile
    return None
EndFunction

Function SeatReact(Actor akOwner, int aiKind)
    nsr_util.SetValue(nsr_ids.G_V2_SeatKind(), aiKind)
    akOwner.SetLookAt(_player, false)
    GazeAdd(akOwner, _player, None, 6.0)
    if aiKind == 2
        MaybeNSRAnim3(akOwner, Self.ANIM_GASP, Self.ANIM_SHOO, Self.ANIM_HIPS)
    else
        MaybeNSRAnim3(akOwner, Self.ANIM_HIPS, Self.ANIM_POINT, Self.ANIM_SHOO)
    endif
    akOwner.Say(_tpSeat, None, false)
    Crowd(akOwner, _tpSeat, Self.CROWD_NUISANCE, 1200.0, None, true)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Their seat (kind " + aiKind + "): " + akOwner)
    endif
EndFunction

Event OnPlayerHealed(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor a = (akSender as Actor)
    if !a || a.IsDead() || a.IsInCombat() || !Hum(a) || !V2On(nsr_ids.G_V2_Healed(), nsr_ids.G_QuickFixesEnabled())
        return
    endif
    if !nsr_util.Cooldown(a, "NSR_HealedCD", 300.0)
        return
    endif
    a.SetLookAt(_player, false)
    GazeAdd(a, _player, None, 6.0)
    MaybeNSRAnim3(a, Self.ANIM_HEART, Self.ANIM_BOW, Self.ANIM_NOD)
    Beat(a, Self.ANIM_SMOOTH, 0.35)
    a.Say(_tpHealed, None, false)
    Crowd(a, _tpHealed, Self.CROWD_MARVEL, 1500.0, None, true)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Healed by the player: " + a)
    endif
EndEvent

Function FallEvent(string asEventName)
    float Now
    Now = Now()
    if asEventName == "JumpUp" || asEventName == "JumpFall"
        if _fallHP < 0.0 || Now - _fallAt > 15.0
            _fallHP = _player.GetActorValue("Health")
            _fallAt = Now
        endif
        return
    endif
    if _fallHP < 0.0
        return
    endif
    float before = _fallHP
    _fallHP = -1.0
    utility.Wait(0.4)
    float lost = before - _player.GetActorValue("Health")
    if lost < 8.0 || Now < _fallReadyAt || _player.IsInCombat() || !InSettlementCheck(_player)
        return
    endif
    if !V2On(nsr_ids.G_V2_Fall(), nsr_ids.G_QuickFixesEnabled())
        return
    endif
    Actor a = P4Speaker(Scan(_player, 1200.0), 1200.0, 0.0, 0, false, "NSR_FallCD", 300.0)
    if !a
        return
    endif
    _fallReadyAt = Now + 30.0
    bool bad = _player.GetActorValuePercentage("Health") < 0.4 || lost >= 60.0
    if bad
        nsr_util.SetValue(nsr_ids.G_V2_FallKind(), 2.0)
    else
        nsr_util.SetValue(nsr_ids.G_V2_FallKind(), 1.0)
    endif
    a.SetLookAt(_player, false)
    GazeAdd(a, _player, None, 5.0)
    if bad
        MaybeNSRAnim3(a, Self.ANIM_GASP, Self.ANIM_HEART, Self.ANIM_STARTLE)
        Face(a, Self.FACE_PAIN, 0, 0.4)
        Beat(a, Self.ANIM_FACETOUCH, 0.25)
    elseif kid(a)
        MaybeNSRAnim(a, Self.ANIM_POINTLAUGH)
    else
        MaybeNSRAnim2(a, Self.ANIM_POINTLAUGH, Self.ANIM_GASP)
    endif
    a.Say(_tpFall, None, false)
    Crowd(a, _tpFall, Self.CROWD_MISHAP, 1500.0, None, false)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Fall in town (" + lost + " health): " + a)
    endif
EndFunction

Event OnMagelightCast(string asEventName, string asStrArg, float afNumArg, Form akSender)
    if !V2On(nsr_ids.G_V2_Torch(), nsr_ids.G_MediumEnabled()) || _player.IsInCombat()
        return
    endif
    Actor target = (game.GetCurrentCrosshairRef() as Actor)
    if !target || !Bystander(target) || target.GetDistance(_player) > 1500.0
        target = None
        float best = 1500.0
        Actor[] near = Scan(_player, 1500.0)
        int i = 0
        while near && i < near.Length
            Actor a = near[i]
            if a && !(a == _player) && Bystander(a) && math.abs(_player.GetHeadingAngle(a)) < 12.0
                float d = a.GetDistance(_player)
                if d < best
                    target = a
                    best = d
                endif
            endif
            i = i + 1
        endwhile
    endif
    if !target || target.IsInCombat() || target.IsPlayerTeammate() || target.IsInDialogueWithPlayer() || !target.HasLOS(_player)
        return
    endif
    if !nsr_util.Cooldown(target, "NSR_TorchCD", 120.0)
        return
    endif
    utility.Wait(0.6)
    _torchReadyAt = Now() + 20.0
    nsr_util.SetValue(nsr_ids.G_V2_LightKind(), 2.0)
    target.SetLookAt(_player, false)
    GazeAdd(target, _player, None, 5.0)
    MaybeNSRAnim3(target, Self.ANIM_SHADEEYES, Self.ANIM_SHADEEYES, Self.ANIM_STARTLE)
    target.Say(_tpMagicLight, None, false)
    Crowd(target, _tpMagicLight, Self.CROWD_CURIOUS, 1200.0, None, true)
    if nsr_native.NSR_Debug()
        nsr_util.Log("Magelight thrown at: " + target)
    endif
EndEvent

Actor[] Function NewArr_Actor10()
    return new Actor[10]
EndFunction

Actor[] Function NewArr_Actor2()
    return new Actor[2]
EndFunction

Actor[] Function NewArr_Actor3()
    return new Actor[3]
EndFunction

Actor[] Function NewArr_Actor4()
    return new Actor[4]
EndFunction

Actor[] Function NewArr_Actor5()
    return new Actor[5]
EndFunction

Actor[] Function NewArr_Actor6()
    return new Actor[6]
EndFunction

Actor[] Function NewArr_Actor16()
    return new Actor[16]
EndFunction

float[] Function NewArr_float16()
    return new float[16]
EndFunction

int[] Function NewArr_int16()
    return new int[16]
EndFunction

Actor[] Function NewArr_Actor8()
    return new Actor[8]
EndFunction

Faction[] Function NewArr_Faction3()
    return new Faction[3]
EndFunction

Faction[] Function NewArr_Faction7()
    return new Faction[7]
EndFunction

Faction[] Function NewArr_Faction8()
    return new Faction[8]
EndFunction

Form[] Function NewArr_Form5()
    return new Form[5]
EndFunction

Keyword[] Function NewArr_Keyword15()
    return new Keyword[15]
EndFunction

ObjectReference[] Function NewArr_ObjectReference4()
    return new ObjectReference[4]
EndFunction

Race[] Function NewArr_Race64()
    return new Race[64]
EndFunction

bool[] Function NewArr_bool64()
    return new bool[64]
EndFunction

float[] Function NewArr_float4()
    return new float[4]
EndFunction

float[] Function NewArr_float5()
    return new float[5]
EndFunction

float[] Function NewArr_float8()
    return new float[8]
EndFunction

int[] Function NewArr_int15()
    return new int[15]
EndFunction

int[] Function NewArr_int4()
    return new int[4]
EndFunction

int[] Function NewArr_int7()
    return new int[7]
EndFunction

string[] Function NewArr_string9()
    return new string[9]
EndFunction

string[] Function NewArr_string12()
    return new string[12]
EndFunction

string[] Function NewArr_string48()
    return new string[48]
EndFunction

string[] Function NewArr_string50()
    return new string[50]
EndFunction

string[] Function NewArr_string70()
    return new string[70]
EndFunction

int[] Function NewArr_int8()
    return new int[8]
EndFunction

Function Round5Setup()
    RegisterForModEvent("NSR_DirectorIdle", "OnDirectorIdle")
    RegisterForModEvent("NSR_DirectorGesture", "OnDirectorGesture")
    RegisterForModEvent("NSR_DirectorMood", "OnDirectorMood")
    RegisterForModEvent("NSR_DirectorTell", "OnDirectorTell")
    RegisterForModEvent("NSR_Showcase", "OnShowcase")
    RegisterForModEvent("NSR_CrowdSay", "OnCrowdSay")
    RegisterForModEvent("NSR_CrowdAct", "OnCrowdAct")
    RegisterForModEvent("NSR_NormAct", "OnNormAct")
    RegisterForModEvent("NSR_NormArrive", "OnNormArrive")
    _idleSearchBody = (nsr_util.V(nsr_ids.V_IdleSearchBody()) as Idle)
    _idleKneelIn = (nsr_util.V(nsr_ids.V_IdleKneelingEnter()) as Idle)
    _idleKneelOut = (nsr_util.V(nsr_ids.V_IdleKneelingExit()) as Idle)
    _idlePointClose = (nsr_util.V(nsr_ids.V_IdlePointClose()) as Idle)
EndFunction

Function Crowd(Actor akFirst, Topic akTopic, int aiFlavor, float afRadius, ObjectReference akFocus, bool abPersonal)
    if _ready && nsr_native.NSR_IsOn(nsr_ids.G_DirCrowd())
        nsr_native.NSR_Crowd(akFirst, akTopic, aiFlavor, afRadius, akFocus, abPersonal)
    endif
EndFunction

Event OnCrowdSay(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor a = (akSender as Actor)
    if !a || !_ready || a.IsDead() || a.IsInCombat() || a.IsInDialogueWithPlayer() || !a.Is3DLoaded()
        return
    endif
    Topic t = (nsr_native.NSR_CrowdTopic(a) as Topic)
    if !t
        return
    endif
    a.Say(t, None, false)
    if (afNumArg as int) > 0
        PlayNSRAnim(a, (afNumArg as int), false, true)
    endif
EndEvent

Event OnCrowdAct(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor a = (akSender as Actor)
    if a && _ready && nsr_native.NSR_CrowdFresh(a) && !_react.HasSlot(a)
        int k = (afNumArg as int)
        if k == 201 || k == 202
            if a.GetSitState() == 0 && !a.IsInCombat()
                if k == 201
                    a.PlayIdle(_idleCheer)
                else
                    a.PlayIdle(_idleApplaud)
                endif
            endif
        else
            PlayNSRAnim(a, k, false, true)
        endif
    endif
EndEvent

Event OnNormAct(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor a = (akSender as Actor)
    int act = (afNumArg as int)
    if !a || !_ready || a.IsDead() || !a.Is3DLoaded() || a.IsInDialogueWithPlayer() || _react.HasSlot(a) && !(act == 5)
        nsr_native.NSR_NormDone(a)
        return
    endif
    ObjectReference t = nsr_native.NSR_NormTarget(a)
    if !t
        return
    endif
    if act == 15
        Topic tpWord = (nsr_native.NSR_NormTopic(a) as Topic)
        if tpWord && !a.IsInCombat()
            ObjectReference toWhom = nsr_native.NSR_NormTarget(a)
            if !toWhom
                toWhom = _player
            endif
            a.SetLookAt(toWhom, false)
            Face(a, Self.FACE_HAPPY, Self.FACE_INTEREST, 0.8)
            a.Say(tpWord, None, false)
            nsr_native.NSR_NormDone(a)
            utility.Wait(3.0)
            a.ClearLookAt()
            return
        endif
        nsr_native.NSR_NormDone(a)
        return
    endif
    if act == 12
        Topic tp = (nsr_native.NSR_NormTopic(a) as Topic)
        if tp
            a.Say(tp, None, false)
        endif
        Actor foe = (t as Actor)
        if foe && !foe.IsDead() && !(foe == a)
            a.StartCombat(foe)
        endif
        nsr_native.NSR_NormDone(a)
        return
    endif
    int mode = _react.MODE_SHELTER
    float secs = 40.0
    if act == 3
        mode = _react.MODE_FLEE
        secs = 15.0
    elseif act == 4
        mode = _react.MODE_BACKAWAY
        secs = 10.0
    elseif act == 5
        mode = _react.MODE_KEEPEYE
        secs = 20.0
    elseif act == 11
        Topic tpCall = (nsr_native.NSR_NormTopic(a) as Topic)
        if tpCall
            a.Say(tpCall, None, false)
        endif
        Face(a, Self.FACE_FEAR, 0, 1.0)
    endif
    if !_react.Request(a, t, mode, secs, _react.TAG_NORM)
        nsr_native.NSR_NormDone(a)
    endif
EndEvent

Event OnNormArrive(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor a = (akSender as Actor)
    int act = (afNumArg as int)
    if !a
        return
    endif
    if act == 3 || act == 4 || act == 5 || act == 15
        nsr_native.NSR_NormDone(a)
        return
    endif
    ObjectReference t = nsr_native.NSR_NormTarget(a)
    if !_ready || !t || a.IsDead() || a.IsInCombat() || !_react.HasSlot(a)
        nsr_native.NSR_NormDone(a)
        return
    endif
    if act == 11
        _react.Request(a, t, _react.MODE_FLEE, 15.0, _react.TAG_NORM)
        nsr_native.NSR_NormDone(a)
        return
    endif
    if a.GetDistance(t) > 170.0
        a.PathToReference(t, 0.6)
    endif
    if !_react.Request(a, t, _react.MODE_HOLD, 15.0, _react.TAG_NORM) || a.IsInCombat()
        nsr_native.NSR_NormDone(a)
        return
    endif
    Topic tp = (nsr_native.NSR_NormTopic(a) as Topic)
    if act == 6 || act == 8
        if act == 6
            Face(a, Self.FACE_SADNESS, Self.FACE_FEAR, 1.0)
        else
            Face(a, Self.FACE_SADNESS, 0, 1.0)
        endif
        if a.GetSitState() == 0 && _idleKneelIn
            a.PlayIdle(_idleKneelIn)
        endif
        if tp
            utility.Wait(0.8)
            a.Say(tp, None, false)
        endif
        if act == 6
            utility.Wait(4.0)
        else
            utility.Wait(7.0)
        endif
        if _idleKneelOut && !a.IsDead()
            a.PlayIdle(_idleKneelOut)
        endif
    elseif act == 7
        Face(a, Self.FACE_SADNESS, 0, 1.0)
        if tp
            a.Say(tp, None, false)
        endif
        utility.Wait(1.0)
        MaybeNSRAnim(a, Self.ANIM_SIGH)
        utility.Wait(4.0)
    elseif act == 9
        if a.GetSitState() == 0 && _idleSearchBody
            a.PlayIdle(_idleSearchBody)
        endif
        if tp
            utility.Wait(1.2)
            a.Say(tp, None, false)
        endif
        utility.Wait(3.0)
    elseif act == 10
        if _idlePointClose && a.GetSitState() == 0
            a.PlayIdle(_idlePointClose)
        endif
        if tp
            a.Say(tp, None, false)
        endif
        Face(a, Self.FACE_FEAR, Self.FACE_ANGER, 1.0)
        utility.Wait(2.5)
    elseif act == 16
        Face(a, Self.FACE_INTEREST, Self.FACE_FEAR, 1.0)
        if tp && utility.RandomInt(0, 1) == 0
            utility.Wait(1.0)
            a.Say(tp, None, false)
        endif
        utility.Wait(6.0)
    elseif act == 17
        Face(a, Self.FACE_INTEREST, 0, 1.0)
        if tp
            a.Say(tp, None, false)
        endif
        MaybeNSRAnim(a, Self.ANIM_HIPS)
        utility.Wait(3.0)
    elseif act == 14
        Face(a, Self.FACE_ANGER, Self.FACE_DISGUST, 1.0)
        if tp
            a.Say(tp, None, false)
        endif
        MaybeNSRAnim2(a, Self.ANIM_FINGERWAG, Self.ANIM_HEADSHAKE)
        utility.Wait(3.0)
    endif
    nsr_native.NSR_NormDone(a)
    _react.ReleaseActor(a)
EndEvent

Event OnDirectorTell(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor a = (akSender as Actor)
    if a && _ready && nsr_native.NSR_IsOn(nsr_ids.G_Director()) && (!_pendActor || _pendActor.Find(a) < 0)
        PlayNSRAnimNow(a, (afNumArg as int), false)
    endif
EndEvent

Event OnDirectorGesture(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor a = (akSender as Actor)
    if a && _ready && nsr_native.NSR_IsOn(nsr_ids.G_Director()) && nsr_native.NSR_IsOn(nsr_ids.G_DirTalk())
        PlayNSRAnim(a, (afNumArg as int), false, false)
    endif
EndEvent

Event OnDirectorIdle(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor a = (akSender as Actor)
    if a && _ready && DirectorIdlesOn()
        if (afNumArg as int) == Self.ANIM_PRAY
            if _idlePray && !a.IsInCombat() && a.GetSitState() == 0 && !_react.HasSlot(a)
                a.PlayIdle(_idlePray)
                Face(a, Self.FACE_SADNESS, Self.FACE_HAPPY, 0.5)
            endif
        else
            PlayNSRAnim(a, (afNumArg as int), false, false)
        endif
    endif
EndEvent

bool Function DirectorIdlesOn()
    return nsr_native.NSR_IsOn(nsr_ids.G_Director()) && nsr_native.NSR_IsOn(nsr_ids.G_DirIdles())
EndFunction

Event OnDirectorMood(string asEventName, string asStrArg, float afNumArg, Form akSender)
    Actor a = (akSender as Actor)
    if a && _ready && nsr_native.NSR_IsOn(nsr_ids.G_Director()) && nsr_native.NSR_IsOn(nsr_ids.G_DirMemory())
        PlayNSRAnim(a, (afNumArg as int), false, false)
    endif
EndEvent

Function Round6Setup()
    _tpLWViews = (nsr_util.F(nsr_ids.LW_ViewsTopic()) as Topic)
    _tpLWWeather = (nsr_util.F(nsr_ids.LW_WeatherTopic()) as Topic)
    _tpLWPlaces = (nsr_util.F(nsr_ids.LW_PlacesTopic()) as Topic)
    _tpLWSightings = (nsr_util.F(nsr_ids.LW_SightingsTopic()) as Topic)
    _tpLWJourney = (nsr_util.F(nsr_ids.LW_JourneyTopic()) as Topic)
    _tpLWFight = (nsr_util.F(nsr_ids.LW_FightTopic()) as Topic)
    _kwSiteDwemer = (nsr_util.V(nsr_ids.V_LocTypeDwarvenAutomatons()) as Keyword)
    _kwSiteBarrow = (nsr_util.V(nsr_ids.V_LocTypeDraugrCrypt()) as Keyword)
    _kwSiteFalmer = (nsr_util.V(nsr_ids.V_LocTypeFalmerHive()) as Keyword)
    _kwSiteGiants = (nsr_util.V(nsr_ids.V_LocTypeGiantCamp()) as Keyword)
    _kwSiteHagraven = (nsr_util.V(nsr_ids.V_LocTypeHagravenNest()) as Keyword)
    _kwSiteWarlock = (nsr_util.V(nsr_ids.V_LocTypeWarlockLair()) as Keyword)
    RegisterForModEvent("NSR_DirectorBeyond", "OnDirectorBeyond")
EndFunction

bool Function LWBeyondOn()
    return nsr_native.NSR_IsOn(nsr_ids.G_Director()) && nsr_native.NSR_IsOn(nsr_ids.G_DirBeyond())
EndFunction

bool Function LWFollowersOn()
    return nsr_native.NSR_IsOn(nsr_ids.G_Director()) && nsr_native.NSR_IsOn(nsr_ids.G_DirFollowers())
EndFunction

Event OnDirectorBeyond(string asEventName, string asWhat, float afNum, Form akSender)
    if !_ready || !nsr_util.IsOn(nsr_ids.G_MasterEnabled())
        return
    endif
    Actor a = (akSender as Actor)
    if asWhat == "greet" && a && LWBeyondOn()
        PlayNSRAnim(a, (afNum as int), true, false)
    elseif asWhat == "aside" && a && LWBeyondOn() && !_react.HasSlot(a)
        _react.Request(a, _player, _react.MODE_BACKAWAY, 1.5, _react.TAG_ROADASIDE)
    elseif asWhat == "hunt" && a && LWBeyondOn()
        PlayNSRAnim(a, Self.ANIM_POINT, true, false)
    elseif asWhat == "sight" && a && LWFollowersOn()
        Actor F = LWFollower()
        if F && (_player.HasLOS(a) || F.HasLOS(a))
            F.SetLookAt(a, false)
            if !LWSay(F, _tpLWSightings, 3, (afNum as int), Self.ANIM_POINT)
                PlayNSRAnim(F, Self.ANIM_POINT, false, false)
            endif
        endif
    elseif asWhat == "loot" && LWFollowersOn()
        Actor mangled_f_0 = LWFollower()
        if mangled_f_0
            if utility.RandomInt(0, 1) == 0
                PlayNSRAnim(mangled_f_0, Self.ANIM_GASP, false, false)
            else
                PlayNSRAnim(mangled_f_0, Self.ANIM_CHIN, false, false)
            endif
        endif
    endif
EndEvent

Actor Function LWFollower()
    Actor[] near = Scan(_player, 1500.0)
    Actor best = None
    float bestDist = 1501.0
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if a && !(a == _player) && a.IsPlayerTeammate() && !a.IsDead() && !a.IsInCombat() && Hum(a) && !a.IsInDialogueWithPlayer()
            float d = a.GetDistance(_player)
            if d < bestDist
                best = a
                bestDist = d
            endif
        endif
        i = i + 1
    endwhile
    return best
EndFunction

float Function LWNextOf(int aiWhich)
    if aiWhich == 0
        return _lwNext0
    elseif aiWhich == 1
        return _lwNext1
    elseif aiWhich == 2
        return _lwNext2
    elseif aiWhich == 3
        return _lwNext3
    elseif aiWhich == 4
        return _lwNext4
    endif
    return _lwNext5
EndFunction

Function LWSetNext(int aiWhich, float afAt)
    if aiWhich == 0
        _lwNext0 = afAt
    elseif aiWhich == 1
        _lwNext1 = afAt
    elseif aiWhich == 2
        _lwNext2 = afAt
    elseif aiWhich == 3
        _lwNext3 = afAt
    elseif aiWhich == 4
        _lwNext4 = afAt
    else
        _lwNext5 = afAt
    endif
EndFunction

bool Function LWSay(Actor akFollower, Topic akTopic, int aiWhich, int aiKind, int aiAnim)
    float Now
    Now = Now()
    if !akFollower || !akTopic || Now < _lwAnyNext || Now < LWNextOf(aiWhich) || !LWFollowersOn()
        return false
    endif
    nsr_util.SetValue(nsr_ids.G_LW_Kind(), aiKind)
    akFollower.Say(akTopic, None, false)
    _lwAnyNext = Now + 300.0
    LWSetNext(aiWhich, Now + 1200.0)
    if aiAnim > 0
        PlayNSRAnim(akFollower, aiAnim, false, false)
    endif
    if nsr_native.NSR_Debug()
        nsr_util.Log("Follower remark: " + akFollower + " topic " + aiWhich + " kind " + aiKind)
    endif
    return true
EndFunction

Function LWSite(Location akNewLoc)
    _lwSiteKind = 0
    if !akNewLoc
        return
    endif
    if _kwSiteDwemer && akNewLoc.HasKeyword(_kwSiteDwemer)
        _lwSiteKind = Self.LW_DWEMER
    elseif _kwSiteFalmer && akNewLoc.HasKeyword(_kwSiteFalmer)
        _lwSiteKind = Self.LW_FALMER
    elseif _kwSiteBarrow && akNewLoc.HasKeyword(_kwSiteBarrow)
        _lwSiteKind = Self.LW_BARROW
    elseif _kwSiteGiants && akNewLoc.HasKeyword(_kwSiteGiants)
        _lwSiteKind = Self.LW_GIANTS
    elseif _kwSiteHagraven && akNewLoc.HasKeyword(_kwSiteHagraven) || _kwSiteWarlock && akNewLoc.HasKeyword(_kwSiteWarlock)
        _lwSiteKind = Self.LW_WITCH
    endif
    _lwSiteAt = Now() + 4.0
EndFunction

bool Function LWColdHold()
    return _player.IsInLocation(_locPale) || _player.IsInLocation(_locWinterhold) || _player.IsInLocation(_locEastmarch)
EndFunction

Function BeyondTick(float afNow)
    if !_tpLWViews || !nsr_native.NSR_IsOn(nsr_ids.G_Director())
        return
    endif
    if LWFollowersOn()
        LWFollowers(afNow)
    endif
    if LWBeyondOn() && afNow >= _lwHomeNext
        _lwHomeNext = afNow + 120.0
        LWHomes()
    endif
EndFunction

Function LWFollowers(float afNow)
    bool outside = !PlayerInside()
    bool town = InSettlement(_player)
    bool wilds = outside && !town
    float x = _player.GetPositionX()
    float y = _player.GetPositionY()
    float moved = math.sqrt((x - _lwX) * (x - _lwX) + (y - _lwY) * (y - _lwY))
    _lwX = x
    _lwY = y
    if moved < 30.0
        if _lwStillSince <= 0.0
            _lwStillSince = afNow
        endif
    else
        _lwStillSince = 0.0
        _lwWaitDone = false
    endif
    float still = 0.0
    if _lwStillSince > 0.0
        still = afNow - _lwStillSince
    endif
    float hour = (Days() - math.Floor(Days())) * 24.0
    if wilds && moved < 1500.0 && !_player.IsOnMount()
        _lwWalked = _lwWalked + moved
        if hour >= 22.0 || hour < 5.0
            _lwNightWalked = _lwNightWalked + moved
        endif
    elseif town
        _lwWalked = 0.0
    endif
    if hour >= 6.0 && hour < 22.0
        _lwNightWalked = 0.0
    endif
    Actor F = LWFollower()
    if _player.IsInCombat()
        _lwFight = true
        _lwFightEnd = 0.0
        float hp = _player.GetActorValuePercentage("Health")
        if hp < _lwMinPlayer
            _lwMinPlayer = hp
        endif
        Actor[] near = Scan(_player, 2000.0)
        int i = 0
        while near && i < near.Length
            Actor a = near[i]
            if a && !(a == _player) && a.IsPlayerTeammate() && !a.IsDead()
                float fhp = a.GetActorValuePercentage("Health")
                if fhp < _lwMinFollower
                    _lwMinFollower = fhp
                endif
            endif
            i = i + 1
        endwhile
    elseif _lwFight
        if _lwFightEnd <= 0.0
            _lwFightEnd = afNow + 3.0
        elseif afNow >= _lwFightEnd
            if F && _lwMinPlayer < 0.25
                LWSay(F, _tpLWFight, 5, Self.LW_FIGHTYOU, Self.ANIM_HEART)
            elseif F && _lwMinFollower < 0.25
                LWSay(F, _tpLWFight, 5, Self.LW_FIGHTME, Self.ANIM_SIGH)
            endif
            _lwFight = false
            _lwMinPlayer = 1.0
            _lwMinFollower = 1.0
        endif
    endif
    weather sky = weather.GetCurrentWeather()
    int cls = -1
    bool fog = false
    bool aurora = false
    if sky
        cls = sky.GetClassification()
        fog = _flFog && _flFog.HasForm(sky)
        aurora = _flAurora && _flAurora.HasForm(sky) && (hour >= 20.0 || hour < 5.0)
    endif
    int weatherKind = 0
    if _lwLastClass >= 0 && cls == 2 && !(_lwLastClass == 2)
        weatherKind = Self.LW_RAIN
    elseif _lwLastClass >= 0 && cls == 3 && !(_lwLastClass == 3)
        weatherKind = Self.LW_SNOW
    elseif fog && !_lwWasFog
        weatherKind = Self.LW_FOG
    elseif aurora && !_lwWasAurora
        weatherKind = Self.LW_AURORA
    endif
    _lwLastClass = cls
    _lwWasFog = fog
    _lwWasAurora = aurora
    if !F
        return
    endif
    if weatherKind > 0 && wilds
        int anim = Self.ANIM_SKY
        if weatherKind == Self.LW_SNOW
            anim = Self.ANIM_SHIVER
        elseif weatherKind == Self.LW_FOG
            anim = Self.ANIM_GLANCE
        endif
        LWSay(F, _tpLWWeather, 1, weatherKind, anim)
        return
    endif
    if _lwSiteKind > 0 && afNow >= _lwSiteAt
        int siteAnim = 0
        if _lwSiteKind == Self.LW_DWEMER
            siteAnim = PickOf2(utility.RandomInt(0, 1), Self.ANIM_GLANCE, Self.ANIM_SCRATCH)
        elseif _lwSiteKind == Self.LW_FALMER || _lwSiteKind == Self.LW_WITCH
            siteAnim = PickOf2(utility.RandomInt(0, 1), Self.ANIM_GLANCE, Self.ANIM_SIGH)
        elseif _lwSiteKind == Self.LW_BARROW
            siteAnim = PickOf2(utility.RandomInt(0, 1), Self.ANIM_GLANCE, Self.ANIM_SHIVER)
        elseif _lwSiteKind == Self.LW_GIANTS
            siteAnim = PickOf2(utility.RandomInt(0, 1), Self.ANIM_POINT, Self.ANIM_LOOKPOINT)
        endif
        LWSay(F, _tpLWPlaces, 2, _lwSiteKind, siteAnim)
        _lwSiteKind = 0
        return
    endif
    if !wilds
        return
    endif
    if still >= 4.0 && _player.GetPositionZ() >= nsr_native.NSR_GlobalValue(nsr_ids.G_LW_ViewHeight())
        float far = 4001.0
        if _lwViewSet
            far = math.sqrt((x - _lwViewX) * (x - _lwViewX) + (y - _lwViewY) * (y - _lwViewY))
        endif
        if far > 4000.0 && LWSay(F, _tpLWViews, 0, 0, Self.ANIM_SHADEEYES)
            _lwViewSet = true
            _lwViewX = x
            _lwViewY = y
            return
        endif
    endif
    if still >= 60.0 && !_lwWaitDone
        _lwWaitDone = true
        MaybeNSRAnim3(F, Self.ANIM_STRETCH, Self.ANIM_SIGH, Self.ANIM_WEIGHTSHIFT)
    endif
    if afNow >= _lwSwimNext && nsr_native.NSR_GetSubmergeLevel(_player) >= 0.6 && (cls == 3 || LWColdHold())
        _lwSwimNext = afNow + 600.0
        LWSay(F, _tpLWJourney, 4, Self.LW_SWIM, Self.ANIM_SHIVER)
        return
    endif
    int nightId = math.Floor(Days() - 0.25)
    if hour >= 1.0 && hour < 5.0 && _lwNightWalked >= 8000.0 && !(_lwNightDone == nightId)
        if LWSay(F, _tpLWJourney, 4, Self.LW_NIGHT, Self.ANIM_YAWN)
            _lwNightDone = nightId
        endif
        return
    endif
    if _lwWalked >= 60000.0
        if LWSay(F, _tpLWJourney, 4, Self.LW_LONG, Self.ANIM_SIGH)
            _lwWalked = 0.0
        endif
    endif
EndFunction

Function LWHomes()
    float hour = (Days() - math.Floor(Days())) * 24.0
    if hour >= 5.0 || !PlayerInside() || !(utility.RandomInt(0, 2) == 0)
        return
    endif
    Location loc = PlayerLoc()
    if !loc || _kwPlayerHouse && loc.HasKeyword(_kwPlayerHouse) || !(_kwHouse && loc.HasKeyword(_kwHouse) || _kwDwelling && loc.HasKeyword(_kwDwelling))
        return
    endif
    Actor[] near = Scan(_player, 2500.0)
    Actor pick = None
    int seen = 0
    int i = 0
    while near && i < near.Length
        Actor a = near[i]
        if a && !(a == _player) && !a.IsPlayerTeammate() && a.GetSleepState() == 3 && Hum(a) && !_react.HasSlot(a)
            seen = seen + 1
            if utility.RandomInt(1, seen) == 1
                pick = a
            endif
        endif
        i = i + 1
    endwhile
    if !pick
        return
    endif
    if pick.IsChild()
        _react.Request(pick, pick, _react.MODE_HOLD, 6.0, _react.TAG_NIGHTUP)
    else
        ObjectReference exitDoor = nsr_native.NSR_NearestDoor(pick)
        if exitDoor
            _react.Request(pick, exitDoor, _react.MODE_SHELTER, 14.0, _react.TAG_NIGHTUP)
        endif
    endif
    if nsr_native.NSR_Debug()
        nsr_util.Log("Up in the night: " + pick)
    endif
EndFunction

Function Round7Setup()
    _tpKidDragon = (nsr_util.F(nsr_ids.AM_KidDragonTopic()) as Topic)
EndFunction

bool Function AftermathOn()
    return nsr_native.NSR_IsOn(nsr_ids.G_Director()) && nsr_native.NSR_IsOn(nsr_ids.G_DirAftermath())
EndFunction

bool Function AMYesterday(int aiId)
    float age = nsr_native.NSR_AftermathAge(aiId)
    if age < 0.0
        return false
    endif
    float today = Days()
    return math.Floor(today) - math.Floor(today - age) == 1
EndFunction

Function AftermathTick(float afNow)
    if !_tpKidDragon
        return
    endif
    if !AftermathOn()
        if _amPostedGuard
            _react.ReleaseTag(_react.TAG_POSTED)
            _amPostedGuard = None
            _amPostedId = 0
        endif
        nsr_util.SetValue(nsr_ids.G_AM_Gossip(), 0.0)
        nsr_util.SetValue(nsr_ids.G_AM_Round(), 0.0)
        return
    endif
    bool town = InSettlement(_player)
    bool inside = PlayerInside()
    float hour = (Days() - math.Floor(Days())) * 24.0
    Location here = PlayerLoc()
    bool inInn = here && _kwInn && here.HasKeyword(_kwInn)
    if town && !inside && _player.IsInCombat()
        _amFightOn = true
        _amFightEnd = 0.0
    elseif _amFightOn && !_player.IsInCombat()
        if _amFightEnd <= 0.0
            _amFightEnd = afNow + 3.0
        elseif afNow >= _amFightEnd
            _amFightOn = false
            if town && !inside && _xMarker
                ObjectReference marker = _player.PlaceAtMe(_xMarker, 1, false, false)
                if marker
                    if _amFightMarker && !(_amFightMarker == marker) && _amPostedGuard == None
                        _amFightMarker.Delete()
                    endif
                    _amFightMarker = marker
                    nsr_native.NSR_AftermathNote(Self.AM_FIGHT, marker, None, None, 1.0)
                endif
            endif
        endif
    endif
    int fid = nsr_native.NSR_AftermathFind(Self.AM_FIGHT, 0.04, 1.0, false)
    if fid > 0 && !(fid == _amPostedId)
        ObjectReference spot = nsr_native.NSR_AftermathWhere(fid)
        Actor guard = None
        if spot
            Actor[] around = Scan(spot, 6000.0)
            float best = 6001.0
            int i = 0
            while around && i < around.Length
                Actor a = around[i]
                if a && a.IsGuard() && !a.IsDead() && !a.IsInCombat() && !_react.HasSlot(a) && a.GetDistance(spot) < best
                    guard = a
                    best = a.GetDistance(spot)
                endif
                i = i + 1
            endwhile
        endif
        if guard && _react.Request(guard, spot, _react.MODE_SHELTER, 0.0, _react.TAG_POSTED)
            _amPostedId = fid
            _amPostedGuard = guard
            if nsr_native.NSR_Debug()
                nsr_util.Log("Aftermath: " + guard + " posted where the fight was")
            endif
        endif
    elseif fid <= 0 && _amPostedGuard
        _react.ReleaseTag(_react.TAG_POSTED)
        _amPostedGuard = None
        _amPostedId = 0
    endif
    int stolen = nsr_native.NSR_GetPlayerStolenItemCount()
    if here && _kwStore && here.HasKeyword(_kwStore) && _amStolen >= 0 && stolen > _amStolen
        ObjectReference inner = nsr_native.NSR_NearestDoor(_player)
        ObjectReference outer = None
        if inner
            outer = nsr_native.NSR_DoorDestination(inner)
        endif
        Actor Owner = None
        Actor[] near = Scan(_player, 3000.0)
        int j = 0
        while near && j < near.Length && !Owner
            if near[j] && !(near[j] == _player) && IsMerchant(near[j]) && !near[j].IsDead()
                Owner = near[j]
            endif
            j = j + 1
        endwhile
        if outer
            nsr_native.NSR_AftermathNote(Self.AM_ROBBERY, outer, Owner, None, 1.5)
        endif
    endif
    if stolen >= 0
        _amStolen = stolen
    endif
    int rid = nsr_native.NSR_AftermathFind(Self.AM_ROBBERY, 0.0, 1.5, false)
    if rid > 0
        ObjectReference shopDoor = nsr_native.NSR_AftermathWhere(rid)
        bool morningAfter = AMYesterday(rid) && hour < 11.0
        if shopDoor && morningAfter && !(rid == _amLockedId)
            if shopDoor.GetLockLevel() <= 0
                shopDoor.SetLockLevel(25)
            endif
            shopDoor.Lock(true, true)
            _amLockedId = rid
            if nsr_native.NSR_Debug()
                nsr_util.Log("Aftermath: the robbed shop stays shut this morning (" + shopDoor + ")")
            endif
        elseif shopDoor && !morningAfter && rid == _amLockedId && !(rid == _amUnlockedId)
            shopDoor.Lock(false, false)
            _amUnlockedId = rid
        endif
        Actor owner2 = nsr_native.NSR_AftermathWho(rid)
        if owner2 && !(rid == _amWatchedId) && AMYesterday(rid) && !owner2.IsDead() && owner2.Is3DLoaded() && here && owner2.GetCurrentLocation() == here && !_react.HasSlot(owner2)
            _react.Request(owner2, _player, _react.MODE_KEEPEYE, 90.0, _react.TAG_SHOP)
            _amWatchedId = rid
        endif
    endif
    if inInn && hour >= 16.0 && _flSongScenes && nsr_native.NSR_AftermathFind(Self.AM_DEATH, 0.0, 0.6, false) > 0
        int k = 0
        while k < _flSongScenes.GetSize()
            scene sc = (_flSongScenes.GetAt(k) as scene)
            if sc && sc.IsPlaying()
                sc.Stop()
            endif
            k = k + 1
        endwhile
    endif
    float Gossip = 0.0
    if town && hour >= 6.0 && hour < 14.0
        int bid = nsr_native.NSR_AftermathFind(Self.AM_BLOODY, 0.3, 2.0, false)
        int uid = nsr_native.NSR_AftermathFind(Self.AM_UNDERDRESSED, 0.3, 2.0, false)
        if bid > 0 && AMYesterday(bid)
            Gossip = 1.0
        elseif uid > 0 && AMYesterday(uid)
            Gossip = 2.0
        endif
    endif
    nsr_util.SetValue(nsr_ids.G_AM_Gossip(), Gossip)
    float round = 0.0
    if inInn && hour >= 17.0
        int wid = nsr_native.NSR_AftermathFind(Self.AM_ROUND, 0.2, 2.0, true)
        if wid > 0 && AMYesterday(wid)
            round = 1.0
        endif
    endif
    nsr_util.SetValue(nsr_ids.G_AM_Round(), round)
    if town && !inside && hour >= 8.0 && hour < 19.0 && afNow >= _amKidNext && nsr_native.NSR_AftermathFind(Self.AM_DRAGON, 0.02, 1.0, false) > 0
        _amKidNext = afNow + 180.0
        Actor[] kids = Scan(_player, 2500.0)
        Actor dragon = None
        Actor runner = None
        int m = 0
        while kids && m < kids.Length && !runner
            Actor c = kids[m]
            if c && c.IsChild() && !c.IsDead() && !_react.HasSlot(c) && c.GetSleepState() == 0
                if !dragon
                    dragon = c
                else
                    runner = c
                endif
            endif
            m = m + 1
        endwhile
        if dragon
            dragon.Say(_tpKidDragon, None, false)
            MaybeNSRAnim2(dragon, Self.ANIM_FIST, Self.ANIM_SHOO)
            if runner
                _react.Request(runner, dragon, _react.MODE_FLEE, 5.0, _react.TAG_KIDDRAGON)
                MaybeNSRAnim2(runner, Self.ANIM_POINTLAUGH, Self.ANIM_STARTLE)
            endif
            if nsr_native.NSR_Debug()
                nsr_util.Log("Aftermath: children playing dragon - " + dragon + " and " + runner)
            endif
        endif
    endif
EndFunction

