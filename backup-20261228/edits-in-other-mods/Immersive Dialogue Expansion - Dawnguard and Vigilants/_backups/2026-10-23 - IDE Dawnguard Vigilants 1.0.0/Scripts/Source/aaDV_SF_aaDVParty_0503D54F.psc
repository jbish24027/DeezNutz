;BEGIN FRAGMENT CODE - Do not edit anything between this and the end comment
;NEXT FRAGMENT INDEX 3
Scriptname aaDV_SF_aaDVParty_0503D54F Extends Scene Hidden

;BEGIN FRAGMENT Fragment_1
Function Fragment_1()
;BEGIN CODE
aaDV.MoveParty(Isran)
aaDV.MoveParty(Sorine)
aaDV.MoveParty(Celann)
aaDV.MoveParty(Gunmar)
aaDV.MoveParty(Florentius)
aaDV.MoveParty(Agmaer)
aaDV.MoveParty(Durak)
aaDV.MoveParty(Lylanos)
aaDV.MoveParty(Tilde)
aaDV.MoveParty(Vori)
aaDV.MoveParty(Vanik)
;END CODE
EndFunction
;END FRAGMENT

;BEGIN FRAGMENT Fragment_2
Function Fragment_2()
;BEGIN CODE
aaDVPartySceneDone.Value = 1
GetOwningQuest().SetObjectiveCompleted(10)
;END CODE
EndFunction
;END FRAGMENT

;END FRAGMENT CODE - Do not edit anything between this and the begin comment

ReferenceAlias Property Isran  Auto  

ReferenceAlias Property Sorine  Auto  

ReferenceAlias Property Celann  Auto  

ReferenceAlias Property Gunmar  Auto  

ReferenceAlias Property Florentius  Auto  

ReferenceAlias Property Agmaer  Auto  

ReferenceAlias Property Durak  Auto  

ReferenceAlias Property Lylanos  Auto  

ReferenceAlias Property Vori  Auto  

ReferenceAlias Property Vanik  Auto  

ReferenceAlias Property Steinolf  Auto  

ReferenceAlias Property Tilde  Auto  

ObjectReference Property Marker  Auto  

aaDVScript Property aaDV  Auto  

GlobalVariable Property aaDVPartySceneDone  Auto  
