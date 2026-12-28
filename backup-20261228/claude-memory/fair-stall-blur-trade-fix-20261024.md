---
name: fair-stall-blur-trade-fix-20261024
description: "Wanderer's Fair stall barter = blur only. 10-25: '&' rename AND dialogue-first both DISPROVEN in game; menu data proven present; cause sits at SkyUI's onConfigLoad panel gate; PROBE READ 10-29: menu fully shown in Flash, so rendering layer; inventory blank too; same family as 'inventory blank after fair'. Skyrim Souls must stay on"
metadata:
  node_type: memory
  type: project
  originSessionId: 02d64a00-5645-494f-a8c6-c39b92407992
  modified: 2026-10-29T16:33:37.453Z
---

**Symptom:** using a fair stall counter (or the keeper's spoken trade line, per SESSION-STATE 10-20) opens the
BarterMenu but only the background blur shows. Belethor trade works (user-established 10-20, re-confirmed 10-24 -
NEVER ask again). User REFUSED turning off any Skyrim Souls menu ("those are crucial") - never suggest it.

**Disproven by in-game tests (user can see):**
- 10-24 12:35 dialogue-first script (`Authoria - Fair Stall Trade Fix`, keeper.Activate then ShowBarterMenu): Souls log
  "Dialogue mode: true", still blur.
- 10-25 07:32 keeper renamed by SkyPatcher (`Authoria - Fair Stall Names`, Souls target "Fruit and Produce Stall"),
  dialogue=TRUE after 0.0 s, menu open 21 s (Back Pocket ITEM_MENU_OPENED 07:32:09 -> CLOSED 07:32:30), still blur.
  So the "&" theory is dead too. Both mods are harmless and stay enabled.
- Ruled out 10-24: stall data (vendor faction, 0-24 h, stocked persistent chest), Sanguine's Trade.

**Proven 10-25 from logs (same 07:32 open):** the SWF loaded (InfinityUI: BarterMenu movie, 0 patches; winner =
`Vel'dun UI` loose bartermenu.swf, a SkyUI-5.2-style build with Frostfall elements, identical timeline to the
Campfire/Frostfall copy); the item data reached it (Description Framework looked up the 7 produce items + 14 player
items at 07:32:09); Back Pocket's integration reported READY (category_index 21, footer hook). So data is present and
the ActionScript runs - nothing is drawn. Papyrus VM calm at the moment (27 lines/30 s; 10-24 12:34 also calm).

**Mechanism found in the SWF (disassembled 10-25):** ItemMenu shows the item panel ONLY from `onConfigLoad`:
`skyui.util.ConfigManager` loads `skyui/config.txt` via LoadVars (`_loadPhase` 0 -> 1 after parse), starts a 3 s
`setInterval` timeout for SkyUI's Papyrus overrides, then dispatches `configLoad` (phase 2) -> `inventoryLists.showPanel`
(state 3 -> "PanelShow" animation -> 1). Blur-with-data = that gate never passed: config never loaded, timer never
fired / movie not advancing, or showPanel/animation stuck. Nothing vendor-specific is in that path.

**Same family:** 10-24 the ordinary INVENTORY went blank later in the same game session (user 17:24 "GOING TO MY
INVENTORY IS BLANK"; session "Inventory blank after fair"; the 1000-arrow flood came AFTER, not the cause). Precedent:
[[blank-inventory-list-20260908]] (transient, reload fixed). Item-menu hookers present: Back Pocket 0.2.2 (patches
`_global.InventoryLists/BarterMenu/CategoryListEntry.prototype`, footer, IsQuestObject thunk; 0 pocketed items; 0.2.2.8
exists, changelog only GOG/packaging), Description Framework (BarterMenu ProcessMessage hook), moreHUD IE, Skyrim Souls
(barter + inventory unpaused, blur on), InfinityUI (0 patches).

**PROBE BUILD INSTALLED 10-25 08:22** (MO2 + game verified closed): `mods/Authoria - Fair Stall Trade Fix/Scripts/
SkyrimFairStallCounter.pex` now logs `SkyrimFairProbe` lines at 0.5/2/5/10 s after ShowBarterMenu: ConfigManager
`_loadPhase`/`_initialized`, Menu_mc visible/alpha/x/y/bFadedIn/gold, inventoryLists state/frame/visible/alpha/
panelContainer/cats/items, itemCard/bottomBar/navPanel/searchWidget visibility, realElapsed (VM congestion).
Source + README (how to read): `_staging/fair-stall-probe-20261025`. Backup of the 10-24 build:
`_backups/2026-10-25 - fair stall probe`. Test protocol is in Desktop `WHAT TO TEST.txt`: inventory BEFORE, E once on
the Fruit and Produce counter, wait 12 s, inventory AFTER, quit. **Next: read Papyrus.0.log for SkyrimFairProbe.**
Then A/B by what it says: phase 0/1 or frame frozen -> Back Pocket off for one run, then stock SkyUI bartermenu.swf as a
top-priority test mod; phase 2 + state 1 + visible -> rendering side (upscaler/FG/CS), not the menu.
Keeper record for reference: NPC 0013CC:SkyrimFair.esp (Traits template SkyrimFairFacesFemale, factions Produce traders
+ JobMerchantFaction, no voice, Invulnerable/Protected, script SkyrimFairKeeper); faction 090063 (NearSelf r0, chest
090061 persistent in SkyrimFairSandbox, buys list = VendorNoSale, NotSellBuy true like Belethor's).

**PROBE RESULT 10-29 10:58 (user: "inventory broken too"):** every probe at 0.5/2/5/10 s: config loadPhase 2 (done),
Menu_mc visible alpha 100 fadedIn, inventoryLists state 1 (SHOWN) frame 11, panel visible alpha 100, 22 categories,
21 items, bottom bar + nav visible. The menu is fully built and shown inside Flash, yet nothing on screen -> the fault is
in drawing the UI to the screen, NOT the menu, NOT the fair. Inventory opened only AFTER the stalls (10:59:40, no
inventory open before the stall), so "before" is still unknown. VM lag: 2 s wait took 4.1 s real.
Active renderer: PureDark Upscaler AIO Build 20 (1.20.15, since 10-14): FG on (DLSS-G dynamic MFG), NR on companion GPU,
mEnableHUDFix=true mHUDFixMethod=0 (renders game UI to a separate texture; log "Game UI target hook native=false").
Next A/B (user-visible, no relaunch): F6 -> untick Enable HUD Fix -> open inventory; then retry method 1. Only a test,
no file change yet.

**10-29 ~12:20 HUD FIX OFF FOR ONE TEST LAUNCH (user: "set it off for me").** SkyrimUpscaler.ini mEnableHUDFix true -> false
(only change; FrameWarp mode 0 so it is not force-enabled). Backup `SkyrimUpscaler.ini.bak-hudfixtest-20261029` beside it.
The 11:57 launch was NOT a valid test (quarter-screen Performance mode, see [[cs-puredark-dlss-upscaling-wrong-size]]).
Result owed: stall + inventory visible? If yes -> HUD Fix is the cause, try method 1 next; if no -> restore and look elsewhere.
Either way restore HUD Fix afterwards unless the user prefers it off (UI ghosting under FG).

**SOLVED 10-29 (user: "stalls workin now") with upscaler HUD Fix OFF** (mEnableHUDFix=false in SkyrimUpscaler.ini, backup
`.bak-hudfixtest-20261029`). Cause = PureDark HUD Fix (method 0) not drawing item menus. HUD Fix left OFF; whether to
try method 1 (keeps FG UI ghosting fix) is the user's call. Probe .pex still installed (harmless logging); 10-24 build in
`_backups/2026-10-25 - fair stall probe`. TEMP trace mod still disabled, can be deleted.
**Fertility potions at fair stalls 10-29:** Beeing Female SPID gives 12 BF items to every JobMerchantFaction NPC; barter
shows the merchant's own inventory, so all 59 SkyrimFair.esp merchants sold them. Fix mod `Authoria - BF Fair Merchant
Exclusion` = copy of `BeeingFemaleSE-Opt-SPID_DISTR.ini` with `,-SkyrimFair.esp` in the Form filter of all 12 lines,
placed directly above Beeing Female NG in HPH, PICTA, PICTA x ASTRALITE (backups `modlist.txt.bak-pre-bf-fair-exclusion-20261029`).
Staging `_staging/bf-fair-exclusion-20261029`. Re-make after any BF update. In-game confirm owed.
