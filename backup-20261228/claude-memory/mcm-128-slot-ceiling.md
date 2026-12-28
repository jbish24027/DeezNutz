---
name: mcm-128-slot-ceiling
description: "SkyUI caps MCM menus at 128 and Authoria sits at ~125; menus past the cap silently never register, so MCM Recorder cannot drive them"
metadata: 
  node_type: memory
  type: project
  originSessionId: 243ba987-db5c-42fa-a585-d9a4467d7005
  modified: 2026-10-17T19:20:04.373Z
---

SkyUI's `SKI_ConfigManager` refuses registration past **128 menus** and returns -1 silently. The menu simply never appears. MCM Recorder looks a menu up by display name in that same registered list, so a menu past the cap can never be played back — playback stalls on "Waiting for X MCM to load".

The CS profile census on 2026-08-19 was **~125 of 128**: 85 SkyUI-native + 38 MCM Helper + 2 NL_MCM. Full census in `C:\1. AUTHORIA\MCM-CENSUS-AND-CUT-CANDIDATES-20260819.md`; the cut analysis is in `MCM-CUT-VERIFICATION-20260819.md`.

**Why:** the obvious fix, *MCM Limit Upgraded*, is listed by MCM Recorder's own author as incompatible with it. So the only lever is removing menus.

**How to apply:**
- Count MCM Helper menus from the real `MCMHelper.log` (it lists every registered config), not from disk.
- To kill a menu without touching the mod: override its quest and clear Start Game Enabled, in a plugin enabled only in the target profile. Takes effect on a **new game** only.
- Before cutting any menu, check three things or it will break the mod: (1) does the menu script do work in `OnGameReload`/`LoadSettings` — the Xtudo-style "settings loader" mods put the mod's entire settings engine inside the MCM script; (2) does any other script name it — sweep loose scripts *and* every BSA; (3) is its quest menu-only, or does it also carry aliases/objectives the mod needs.
- Most menus fail at least one of those. Of 16 candidates only 6 survived.

**Never cut a menu the MCM recordings drive** — playback finds a menu by name and stalls when it is not registered. 31 menus are currently driven; **Dirt & Blood is explicitly needed for initialization** (user, 2026-08-19) and so are Frostfall, SunHelm, Kaidan, Devotion, Wounds, Simply Knock, Survival Control Panel, CBBE 3BA and the OStim set. Re-derive the live list from the recording step files before proposing any cut.

**REVERTED 2026-08-19.** The MCM Slot Trim mod (VioLens / OBody NG / Bow Rapid Combo) was pulled out completely after the user reported the Dirt & Blood MCM missing on three new games in a row and identified the trim as the cause. Profile entries removed from all four profiles; folder parked at `C:. AUTHORIA\_REVERTED - houseCARL - Authoria - MCM Slot Trim`. **Do not re-add it without the user asking.** Whether it was actually responsible is unresolved.

**SUPERSEDED 2026-08-28 - the user asked, and a new trim is live.** `houseCARL - Authoria - MCM Slot Trim` (`Authoria - MCM Slot Trim.esp`, ESPFE, 3 override records) clears Start Game Enabled on three menu-only quests: `000D62:BetterThirdPersonSelection.esp`, `000D6B:OBody.esp`, `005901:VioLens SE.esp`. Enabled in all six profiles, backups `*.bak-mcmtrim-20260828`. **New game only.** The 08-19 Dirt & Blood incident was later traced to the BUSY race, not the trim, and Dirt & Blood registers fine now.

Two were deliberately NOT cut:
- **Outfit Recognition** - verified safe, but cutting it locks ORF to "everything on, maximum chattiness" and undoes the ORF patch work.
- **Bow Rapid Combo** - the 08-19 list was WRONG about this one. `BowBBConfigScript` is the mod's keybind store; `BCKey1`/`BCKey2` ship unbound at 888 and `BowRapidCQCScript` reads them at runtime. Cutting it silently kills the whole CQC combo system. Never cut it.

**Standing user constraints on MCM cuts:** never At Your Own Pace, never anything an MCM Recorder recording drives. Re-derive that protected set from the step files each time - it was 32 menus on 08-28, across the four Init Sequence recordings plus AUTHORIA_OSTIM in `Authoria - Ostim tweaks and Patches`.


**ROOT CAUSE of a single missing MCM (2026-08-20).** Not the cap. SkyUI's `SKI_ConfigManager.RegisterMod` does `GotoState("BUSY")` while it works, and the BUSY state overrides `RegisterMod` to `return -2` — so every menu that answers the same `SKICP_configManagerReady` broadcast during that window is silently dropped. Dropped menus retry on later broadcasts (sent every 5s x6 then every 30s, forever) BUT only until one succeeds: `SKI_ConfigBase.OnConfigManagerReady` returns early once `_configManager` is set. `CleanUp()` then blanks any slot whose menu reads `GetFormID() == 0`. A menu that registers and is later blanked is gone for the session and never retries. With ~125 menus it is a lottery with a stable loser — here, Dirt & Blood, every new game, while the mod itself worked fine.

**FIX SHIPPED AND CONFIRMED WORKING 2026-08-20** (user verified on a new game): `_Authoria_Init_MasterSequence` now calls `RebuildMcmRegistrations()` before MCM Recorder playback — fetches SKI_ConfigManagerInstance (`000802:SkyUI_SE.esp`), calls `ForceReset()` (which sends `SKICP_configManagerReset`, clearing the per-menu latch, then wipes all 128 slots and re-broadcasts), then waits for the registered count to hold steady for 4 polls (max 180s). Backup: `_Authoria_Init_MasterSequence.pex.bak-pre-mcmrebuild-20260820`.

**Papyrus compile setup that works here** (the D: source tree is gone): compiler + full vanilla source + `TESV_Papyrus_Flags.flg` live in the Steam CK install at `C:\Program Files (x86)\Steam\steamapps\common\Skyrim Special Edition 489830` (sources under `Data\Source\Scripts`). Import order: Init Sequence Source; a stub dir; MCM Recorder Fix; MCM Recorder; **SKSE64 Scripts\Source (must precede vanilla or every SKSE member fails)**; JContainers AE; PapyrusUtil AE - Scripting Utility Functions; PO3 Extender; CK vanilla. SkyUI ships no sources, so `SKI_QuestBase.psc` and `VRIK.psc` need compile-time stubs (kept in the session scratchpad; recreate as needed). NOT MCM Helper.

**NOW AT THE CAP — 128/128, measured 2026-08-28** from a live Papyrus log, not estimated.
The init sequence's own trace read `MCM rebuild: 127 menu(s) registered before reset` then
`128 menu(s) registered after 12.0s`, and **134 distinct menus logged a successful
registration across the session** — so six are locked out at any moment. Array bounds in the
log confirm the size: `error: Array index -1 is out of range (0-127)`. Installing Conditional
Expressions Extended's menu took the list to the ceiling.

This is now a DIFFERENT failure from the 08-20 BUSY race: at the cap `RegisterMod` returns -1
on the first line, before the BUSY state matters, and `ForceReset()` can only reshuffle who
holds the 128 — it cannot create a slot. The rebuild fix is still correct and should stay.

**Symptom to recognise:** menus swap identity across the reset. On 2026-08-28 `Requiem` and
`Requiem - Skills Menu` came back as the raw tokens `$REQ_modname` / `$REQ_modname_skills`
(translation not loaded at re-registration), while `$_CFAnim_Title`, `$_FP_Title`,
`Skyrim Got Talent - UI` and `Tent Pitcher` were displaced by `$StressAndFear`, `$_ih_Title`,
`Dirt & Blood` and `Honed Metal`. Harmless for manual use — the Flash layer translates at
render — but MCM Recorder is Papyrus and sees the raw token, so a step naming "Requiem" would
miss. No recording currently drives Requiem.

**Diagnosing a failed recorder step:** `McmRecorder.GetMcmInstance` does
`skiConfigManager.ModNames.Find(modName)` then `ModConfigs[index]`. A miss gives
`Array index -1 is out of range (0-127)` plus `[Play Action] MCM not loaded: <name> (waiting...)`
— the log names the exact string it could not find. `Array.Find` on strings is
case-insensitive, so `devotion`/`sunhelm` registering lowercase is fine. Each miss then spins a
30s timeout and floods the VM: 682 dumped stacks came from one bad name.

**Get the menu name from the LOG, never from the plugin.** A script can assign over the VMAD
`ModName` property in `OnConfigInit` — CEE's VMAD says "Conditional Expressions" while
`condiexp_MCM.psc` line 147 sets `ModName="Conditional Expressions Extended"`. The
`Registered X at MCM` trace is the only authority. See [[mcm-recorder-uses-raw-keys]].

Related: [[authoria-full-plugin-cap]], [[mo2-plugingroups-must-be-updated]], [[ask-before-batch-load-order-writes]], [[mcm-recorder-uses-raw-keys]], [[cee-install-2026-08-28]]

**2026-10-14 new failure mode (NOT the cap): Papyrus starvation at low real fps.** First new game on PureDark B20 (DLAA + 2 NR
passes at 4K + DLSS-G) popped "Could not find MCM - Mod name: $MODNAME" (= CBBE 3BA, step 0016 sets $P_KEYMAP/$NPC_KEYMAP to 70
= Scroll Lock). 3BBB.esp active; 3BA registered at 12:41:34, but after RebuildMcmRegistrations' ForceReset (12:58:57 - the init
had taken 17 min) the VM hit "Suspended stack count is over our warning threshold" with OnCrosshairRefChange backlogs climbing
27 -> 84 per script. Real engine fps (SkyrimUpscaler.log FPS_PROFILE) 25 paused/play, 16 by 13:0x vs ~80-99 before. Papyrus
gets a fixed per-frame budget, so throughput fell ~4x. User: "i havent gotten an issue with MCM's before". Workaround: NR off (F8)
during the init sequence, then Try again. If NR stays, consider longer recorder/rebuild waits or a higher Papyrus budget.

**2026-10-17 - same "$MODNAME" prompt on a new game, and this time it was the CAP, measured.** 141 distinct menus
registered across the session; 126 before the init rebuild, 128 after. 3BA held a slot before `ForceReset()` and lost
it after: its `OnConfigManagerReset` sat queued behind its own `OnCrosshairRefChange` backlog, so faster menus took all
128. Every other Authoria_Base step's menu was present after the reset. Answer in game = Skip (Try again can never
succeed - no free slot); the step only binds 3BA's player/NPC keys to Scroll Lock. Real fix = MCM Bridge (still not
installed on 10-17). Check script: compare "Registered X at MCM" lines before/after the "registered before reset" line.

**2026-10-14 - the user chose MCM Bridge (Nexus 193476) to lift the cap.** "in my files should actually be MCM
bridge which allows more than 128 mcm." Facts read from the mod page and its 1.1.0 scripts: Bridge replaces
`SKI_ConfigManager` + `SKI_ConfigBase` (must win over MCM Recorder's copies and over `Authoria - Papyrus - MCM
Recorder Fix`); its manager has NO `ModNames`/`ModConfigs` arrays, so stock MCM Recorder (reads them) and the init
sequence's `RebuildMcmRegistrations()`/`CountRegisteredMcms()` break - 1.2.0 (2026-10-14) ships an optional
"MCMRecorder Patch (beta)" that must not be overwritten; the init script must be rebuilt without the rebuild
step. Frontend: FLICK >= 1.6.0 (installed folder `Fuzz's Legally Intelligible Core Kit`, 1.6.0 in the batch) or
SMF >= 3.18 (user has 3.8). MCM Helper 1.6.2 supported. DBReV's MCM shows raw label keys under Bridge. The MCM
Slot Trim becomes unnecessary (retire on a new game). Plan: `C:\1. AUTHORIA\HORSE-SC-PLAN.md` section 6.

**2026-10-23 - STILL NOT INSTALLED, and I wasted the user's time by not checking.** New game stalled at 128/128 again
(recorder looping on "$MODNAME" = 3BA, no prompt shown). User: "we should have mcm bridge... you are not listening to my
rules about remember and rechecking". Checked: MCM Bridge absent from modlist; archives in `Downloads\skywim\` (Bridge
1.2.0 + MCMRecorder Patch 1.2.0beta + FLICK NG 1.6.0); installed FLICK is only 1.2.0. FIRST thing on any MCM/new-game
stall: check whether Bridge is installed, and say so.

**2026-10-23 INSTALLED.** `MCM Bridge` 1.2.0 + `MCM Bridge - MCMRecorder Patch` (beta; wins SKI_ConfigBase/Manager +
McmRecorder*) placed directly above `Authoria - Papyrus - MCM Recorder Fix`; enabled in PICTA + Preset Studio, added
disabled in the other 7. Recorder Fix OFF and `Authoria - MCM Slot Trim.esp` unticked in both live profiles. FLICK
1.2.0 -> 1.6.0 (backup in `_backups\2026-10-23 - MCM Bridge install`). Init script: `RebuildMcmRegistrations()` now
just waits 10s (no SKI_ConfigManager/ModNames use); `CountRegisteredMcms` deleted; compiled with stubs SKI_QuestBase
(needs CheckVersion()) and VRIK (VrikAddGestureAction global native). New game needed. Untested in game.

**2026-10-23 05:3x - MCM Bridge FAILED in game and is now DISABLED** (left installed, '-' in all profiles). Its
recorder patch (beta) could not drive Frostfall's page ("Native MCM is unavailable or busy"), then refused every
later call; the init froze at step 5/19. User: "we need the bridge... look at my friend's github". Friend (Lewis-ARR-Shared,
Rule 11 doc) actually uses **MCM Unlocked** (Nexus 180186, v2.1.6, 490k DLs, keeps SkyUI's Flash frontend, supports
MCM Recorder; nxm-only download; writes SKI_ConfigManager.pex/MCMRecorder.pex into overwrite at runtime - delete
those on uninstall). Plan: install MCM Unlocked; Recorder Fix back ON; Slot Trim stays off; init script keeps the
10s-wait version (no ModNames use, so it is fine with Unlocked). FLICK 1.6.0 kept.
**2026-10-23 MCM Unlocked 2.1.6 INSTALLED** (place_batch, mod above Recorder Fix, ESL plugin after SkyUI_SE.esp,
live in PICTA + Preset Studio). BSA's ski_configmanager.pex copied LOOSE into the mod (MCM Recorder's loose copy would
beat the BSA). Stock McmRecorder.pex still reads ModNames, which Unlocked's manager lacks - the DLL
(bOverwriteInvalidScripts=1) is meant to write a fixed McmRecorder.pex into overwrite at runtime: verify after first
launch before trusting a new game.
