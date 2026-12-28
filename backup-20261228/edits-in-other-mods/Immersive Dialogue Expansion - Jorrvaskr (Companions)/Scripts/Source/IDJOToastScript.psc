Scriptname IDJOToastScript extends Quest  

Event OnInit()
	RegisterForSingleUpdateGameTime(3)
EndEvent


Event OnUpdateGameTime()
	if PlayerRef.GetParentCell() == WhiterunJorrvaskr
		CheckToast()
		if aaJorrvaskrToastCount.Value >= aaJorrvaskrToastCountTarget.Value && aaJorIsToasting.Value == 0 && PlayerRef.GetDistance(CenterMarker.GetRef()) < 3000
			Int Ran = Utility.RandomInt(0, aaJorrvaskrPotentialToaster.GetSize())
			Actor Toaster = aaJorrvaskrPotentialToaster.GetAt(Ran) as Actor
			Toast(Toaster)
		else
			RegisterForSingleUpdateGameTime(5)
		endif
	else
		RegisterForSingleUpdateGameTime(5)
	endif
EndEvent

Function Toast(Actor akActor)
;;;	Kodlak
	aaJorIsToasting.Value = 1
	if akActor == Kodlak.GetActorRef()
		if ToastSub(akActor, Skjor, aaJorrvaskrKodlakToast1Done, aaJorrvaskrKodlakToast2Done, aaJorMQ305KodlakDone) == 1
			;
		else
			GenericToast(akActor)
		endif
;;;	Aela
	elseif akActor == Aela.GetActorRef()
		if C06.IsCompleted() && aaJorAelaC06Done.Value == 0
			Responder.ForceRefTo(PlayerRef)
			aaToastPlayerHarbinger.Start()
		elseif ToastSub(akActor, Skjor, aaJorAelaSkjor1Done, aaJorAelaSkjor2Done, aaJorMQ305AelaDone) == 1
			;
		elseif ToastSub(akActor, Farkas, aaJorAelaFarkas1Done, None, None) == 1
			;
		else
			GenericToast(akActor)
		endif
;;;	Skjor
	elseif akActor == Skjor.GetActorRef()
		if ToastSub(akActor, Aela, aaJorSkjorAela1Done, None, aaJorMQ305SkjorDone) == 1
			;
		else
			GenericToast(akActor)
		endif
;;;	Athis
	elseif akActor == Athis.GetActorRef()
		if ToastSub(akActor, Farkas, aaJorAthisFarkas1Done, None, aaJorMQ305AthisDone) == 1
			;
		elseif ToastSub(akActor, Ria, aaJorAthisRia1Done, None, None) == 1
			;
		elseif ToastSub(akActor, Vignar, aaJorAthisVignar1Done, None, None) == 1
			;
		else
			GenericToast(akActor)
		endif
;;;	Farkas
	elseif akActor == Farkas.GetActorRef()
		if ToastSub(akActor, Aela, aaJorFarkasAela1Done, None, aaJorMQ305FarkasDone) == 1
			;
		elseif ToastSub(akActor, Vilkas, aaJorFarkasVilkas1Done, None, None) == 1
			;
		elseif ToastSub(akActor, Skjor, None, aaJorFarkasSkjor1DeadDone, None) == 1
			;
		elseif ToastSub(akActor, Tilma, aaJorFarkasTilma1Done, None, None) == 1
			;
		else
			GenericToast(akActor)
		endif
;;;	Njada
	elseif akActor == Njada.GetActorRef()
		if ToastSub(akActor, Farkas, aaJorNjadaFarkas1Done, None, aaJorMQ305NjadaDone) == 1
			;
		elseif ToastSub(akActor, Torvar, aaJorNjadaTorvar1Done, None, None) == 1
			;
		elseif ToastSub(akActor, Ria, aaJorNjadaRia1Done, None, None) == 1
			;
		else
			GenericToast(akActor)
		endif
;;;	Ria
	elseif akActor == Ria.GetActorRef()
		if ToastSub(akActor, Athis, aaJorRiaAthis1Done, None, aaJorMQ305RiaDone) == 1
			;
		elseif ToastSub(akActor, Torvar, aaJorRiaTorvar1Done, None, None) == 1
			;
		elseif ToastSub(akActor, Ria, aaJorRiaBandit1Done, None, None) == 1
			;
		else
			GenericToast(akActor)
		endif
;;;	Torvar
	elseif akActor == Torvar.GetActorRef()
		if ToastSub(akActor, Kodlak, aaJorTorvarKodlak1Done, aaJorTorvarKodlak2DeadDone, aaJorMQ305TorvarDone) == 1
			;
		elseif ToastSub(akActor, Njada, aaJorTorvarNjada1Done, None, None) == 1
			;
		elseif ToastSub(akActor, Ria, aaJorTorvarRia1Done, None, None) == 1
			;
		else
			GenericToast(akActor)
		endif
;;;	Vignar
	elseif akActor == Vignar.GetActorRef()
		if ToastSub(akActor, Kodlak, None, aaJorVignarKodlak1DeadDone, aaJorMQ305VignarDone) == 1
			;
		elseif ToastSub(akActor, Njada, aaJorVignarNjada1Done, None, None) == 1
			;
		elseif ToastSub(akActor, Vignar, aaJorVignarUlfric1Done, None, None) == 1
			;
		elseif ToastSub(akActor, Vilkas, aaJorVignarVilkas1Done, None, None) == 1
			;
		else
			GenericToast(akActor)
		endif
;;;	Vilkas
	elseif akActor == Vilkas.GetActorRef()
		if ToastSub(akActor, Farkas, aaJorVilkasFarkas1Done, None, aaJorMQ305VilkasDone) == 1
			;
		elseif ToastSub(akActor, Torvar, aaJorVilkasTorvar1Done, None, None) == 1
			;
		elseif ToastSub(akActor, Kodlak, aaJorVilkasKodlak1Done, None, None) == 1
			;
		else
			GenericToast(akActor)
		endif
	endif
	aaJorrvaskrPotentialToaster.Revert()
EndFunction


Function GenericToast(Actor akActor)
	Responder.ForceRefTo(akActor)
	aaToastGeneric.Start()
EndFunction

Function CheckToast()
	int Count = 0
	int i = 0
	While i < 9
		if Companions[i].GetActorRef().GetDistance(CenterMarker.GetRef()) < 2000
			Count += 1
			aaJorrvaskrPotentialToaster.AddForm(Companions[i].GetActorRef())
		endif
		i += 1
	EndWhile

	aaJorrvaskrToastCount.Value = Count
EndFunction


Int Function ToastSub(Actor Toaster, ReferenceAlias RespondAlias, GlobalVariable AliveGlobal, GlobalVariable DeadGlobal, GlobalVariable MQ305Global)
	Actor Respond = RespondAlias.GetActorRef()
	Speaker.ForceRefTo(Toaster)
	if MQ305Global != None && MQ305.IsCompleted() && MQ305Global.Value == 0
		aaToastMQ305.Start()
		MQ305Global.Value = 1
		UnregisterForUpdateGameTime()
		RegisterForSingleUpdateGameTime(9)
		Return 1
	elseif AliveGlobal != None && Respond.IsDead() == 0 && Respond.Is3DLoaded() && AliveGlobal.Value == 0 && Respond.GetDistance(CenterMarker.GetRef()) < 2000
		Responder.ForceRefTo(Respond)
		aaToastAlive.Start()
		UnregisterForUpdateGameTime()
		RegisterForSingleUpdateGameTime(9)
		Return 1
	elseif DeadGlobal != None && DeadGlobal.Value == 0 && ((RespondAlias == Skjor && SkjorRef.IsDead()) || (RespondAlias == Kodlak && KodlakWhitemaneRef.IsDead()))
		aaToastToDead.Start()
		UnregisterForUpdateGameTime()
		RegisterForSingleUpdateGameTime(9)
		Return 1
	else
		Return 0
	endif

EndFunction


Function ToastAnim(Actor akActor)
	akActor.AddToFaction(aaJorToastingFaction)
	akActor.PlayIdle(OffsetCarryMQ201DrinkR)
	akActor.PlayIdle(IdleMQ201ToastStart)
EndFunction

Function ToastStop(Actor akActor)
	aaJorIsToasting.Value = 0
	if akActor.IsInFaction(aaJorToastingFaction)
		akActor.PlayIdle(IdleMQ201ToastStart)
		akActor.PlayIdle(OffsetCarryMQ201DrinkR)
		akActor.PlayIdle(OffsetStop)
		akActor.RemoveFromFaction(aaJorToastingFaction)
	endif
EndFunction


Function ToastTest()
	ToastTestScene(Aela.GetActorRef())
	ToastTestScene(Kodlak.GetActorRef())
	ToastTestScene(Vilkas.GetActorRef())
	ToastTestScene(Farkas.GetActorRef())
	ToastTestScene(Skjor.GetActorRef())
	ToastTestScene(Athis.GetActorRef())
	ToastTestScene(Njada.GetActorRef())
	ToastTestScene(Ria.GetActorRef())
	ToastTestScene(Torvar.GetActorRef())
	ToastTestScene(Tilma.GetActorRef())
	ToastTestScene(Vignar.GetActorRef())
EndFunction

Function ToastTestScene(Actor akActor)
	if akActor.GetDistance(CenterMarker.GetRef()) < 2000
		Debug.MessageBox(akActor + " " + akActor.GetCurrentScene())
	else
		Debug.MessageBox(akActor + " is too far away " + akActor.GetDistance(CenterMarker.GetRef()))
	endif
EndFunction


ReferenceAlias Property Kodlak  Auto  

ReferenceAlias Property Skjor  Auto  

ReferenceAlias Property Vilkas  Auto  

ReferenceAlias Property Farkas  Auto  

ReferenceAlias Property Vignar  Auto  

ReferenceAlias Property Aela  Auto  

ReferenceAlias Property Ria  Auto  

ReferenceAlias Property Athis  Auto  

ReferenceAlias Property Tilma  Auto  

ReferenceAlias Property Torvar  Auto  

ReferenceAlias Property Njada  Auto  
Cell Property WhiterunJorrvaskr  Auto  

ReferenceAlias[] Property Companions  Auto  

GlobalVariable Property aaJorrvaskrToastCount  Auto  

GlobalVariable Property aaJorrvaskrToastCountTarget  Auto  

GlobalVariable Property aaJorrvaskrKodlakToast1Done  Auto  

GlobalVariable Property aaJorrvaskrKodlakToast2Done  Auto  

Idle Property IdleMQ201ToastStart  Auto  

Idle Property OffsetCarryMQ201DrinkR  Auto

Idle Property OffsetStop  Auto

ReferenceAlias Property CenterMarker  Auto  

Actor Property PlayerRef  Auto
FormList Property aaJorrvaskrPotentialToaster  Auto  

Quest Property MQ305  Auto  

ReferenceAlias Property Speaker  Auto  

ReferenceAlias Property Responder  Auto  

GlobalVariable Property aaJorMQ305KodlakDone  Auto  

GlobalVariable Property aaJorMQ305SkjorDone  Auto  

GlobalVariable Property aaJorMQ305AelaDone  Auto  

GlobalVariable Property aaJorMQ305FarkasDone  Auto  

GlobalVariable Property aaJorMQ305VilkasDone  Auto  

GlobalVariable Property aaJorMQ305VignarDone  Auto  

GlobalVariable Property aaJorMQ305AthisDone  Auto  

GlobalVariable Property aaJorMQ305NjadaDone  Auto  

GlobalVariable Property aaJorMQ305RiaDone  Auto  

GlobalVariable Property aaJorMQ305TorvarDone  Auto  

GlobalVariable Property aaJorAelaSkjor1Done  Auto  

GlobalVariable Property aaJorAelaSkjor2Done  Auto  

GlobalVariable Property aaJorAelaFarkas1Done  Auto  

GlobalVariable Property aaJorAelaC06Done  Auto  

GlobalVariable Property aaJorAthisFarkas1Done  Auto  

GlobalVariable Property aaJorAthisRia1Done  Auto  

GlobalVariable Property aaJorAthisVignar1Done  Auto  

GlobalVariable Property aaJorFarkasAela1Done  Auto  

GlobalVariable Property aaJorFarkasSkjor1DeadDone  Auto  

GlobalVariable Property aaJorFarkasVilkas1Done  Auto  

GlobalVariable Property aaJorNjadaFarkas1Done  Auto  

GlobalVariable Property aaJorNjadaRia1Done  Auto   

GlobalVariable Property aaJorNjadaTorvar1Done  Auto   

GlobalVariable Property aaJorRiaAthis1Done  Auto   

GlobalVariable Property aaJorRiaBandit1Done  Auto   

GlobalVariable Property aaJorRiaTorvar1Done  Auto   

GlobalVariable Property aaJorSkjorAela1Done  Auto   

GlobalVariable Property aaJorTorvarKodlak1Done  Auto   

GlobalVariable Property aaJorTorvarKodlak2DeadDone  Auto   

GlobalVariable Property aaJorTorvarRia1Done  Auto   

GlobalVariable Property aaJorTorvarNjada1Done  Auto   

GlobalVariable Property aaJorVignarKodlak1DeadDone  Auto   

GlobalVariable Property aaJorVignarNjada1Done  Auto   

GlobalVariable Property aaJorVignarUlfric1Done  Auto   

GlobalVariable Property aaJorVignarVilkas1Done  Auto   

GlobalVariable Property aaJorVilkasFarkas1Done  Auto   

GlobalVariable Property aaJorVilkasKodlak1Done  Auto   

GlobalVariable Property aaJorVilkasTorvar1Done  Auto  

Scene Property aaToastAlive  Auto  

Scene Property aaToastMQ305  Auto  

Scene Property aaToastGeneric  Auto  

GlobalVariable Property aaJorIsToasting  Auto  

Scene Property aaToastToDead  Auto  

Scene Property aaToastPlayerHarbinger  Auto  

Quest Property C06  Auto  

GlobalVariable Property aaJorFarkasTilma1Done  Auto  

Faction Property aaJorToastingFaction  Auto  

Actor Property SkjorREF  Auto  

Actor Property KodlakWhitemaneREF  Auto  
