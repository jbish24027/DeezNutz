Scriptname AuthoriaRegionalMaps extends Quest
{Authoria - Regional Maps (2026-11-12). The world map only opens when the player carries the map of the region
they are standing in. Four regions: Northern, Western, Eastern Holds and Solstheim. Other lands stay open.
The four maps are added once to the general goods merchants' stock list.}

String sPlugin = "Authoria - Regional Maps.esp"
Int iLastRegion = 0          ; 0 unknown, 1 north, 2 west, 3 east, 4 Solstheim
Bool bVendorsDone = False

Event OnInit()
	Start_()
EndEvent

Function Start_()
	RegisterForMenu("MapMenu")
	RegisterForSingleUpdate(5.0)
	If !bVendorsDone
		LeveledItem vendorList = Game.GetFormFromFile(0x0009AF0A, "Skyrim.esm") as LeveledItem   ; LItemMiscVendorMiscItems75
		If vendorList
			Int i = 1
			While i <= 4
				Form m = MapFor(i)
				If m
					vendorList.AddForm(m, 1, 1)
				EndIf
				i += 1
			EndWhile
			bVendorsDone = True
		EndIf
	EndIf
EndFunction

Form Function MapFor(Int region)
	If region < 1 || region > 4
		Return None
	EndIf
	Return Game.GetFormFromFile(0x800 + region - 1, sPlugin)
EndFunction

Bool Function InHold(Location here, Int holdId)
	Location hold = Game.GetFormFromFile(holdId, "Skyrim.esm") as Location
	Return hold && (here == hold || hold.IsChild(here))
EndFunction

; 0 = cannot tell here, -1 = a land that needs no map, 1..4 = region
Int Function RegionHere()
	Actor player = Game.GetPlayer()
	Location here = player.GetCurrentLocation()
	WorldSpace ws = player.GetWorldSpace()
	WorldSpace solstheim = Game.GetFormFromFile(0x00000800, "Dragonborn.esm") as WorldSpace
	Location solstheimLoc = Game.GetFormFromFile(0x00016E2A, "Dragonborn.esm") as Location
	If (ws && ws == solstheim) || (here && solstheimLoc && (here == solstheimLoc || solstheimLoc.IsChild(here)))
		Return 4
	EndIf
	If here
		; Haafingar, Hjaalmarch, the Pale, Winterhold
		If InHold(here, 0x00016770) || InHold(here, 0x0001676E) || InHold(here, 0x0001676D) || InHold(here, 0x0001676B)
			Return 1
		EndIf
		; the Reach, Whiterun, Falkreath
		If InHold(here, 0x00016769) || InHold(here, 0x00016772) || InHold(here, 0x0001676F)
			Return 2
		EndIf
		; Eastmarch, the Rift
		If InHold(here, 0x0001676A) || InHold(here, 0x0001676C)
			Return 3
		EndIf
	EndIf
	WorldSpace tamriel = Game.GetFormFromFile(0x0000003C, "Skyrim.esm") as WorldSpace
	If ws && ws != tamriel
		Return -1            ; another land (Wyrmstooth, Bruma, ...): no map needed
	EndIf
	Return 0                 ; Skyrim wilderness or an interior with no hold: use the last known region
EndFunction

Event OnUpdate()
	Int r = RegionHere()
	If r != 0
		iLastRegion = r
	EndIf
	RegisterForSingleUpdate(5.0)
EndEvent

Event OnMenuOpen(String menuName)
	If menuName != "MapMenu"
		Return
	EndIf
	Int r = RegionHere()
	If r == 0
		r = iLastRegion
	Else
		iLastRegion = r
	EndIf
	If r < 1
		Return               ; unknown or a land that needs no map: allow
	EndIf
	Form m = MapFor(r)
	If !m || Game.GetPlayer().GetItemCount(m) > 0
		Return
	EndIf
	UI.InvokeString("HUD Menu", "_global.skse.CloseMenu", "MapMenu")
	Debug.Notification("You have no map of this region.")
EndEvent
