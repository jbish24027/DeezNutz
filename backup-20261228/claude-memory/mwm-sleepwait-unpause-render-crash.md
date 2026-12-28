---
name: mwm-sleepwait-unpause-render-crash
description: Sleep/wait CTDs (09-05, 09-06 x2) = GFx null text-format read while the Modern Wait Menu wheel re-lays-out its HTML text every frame on a Skyrim-Souls-UNPAUSED menu; FIXED 09-06 by bSleepWaitMenu=false. NOT the skin, NOT the font.
metadata:
  type: project
---

**Symptom:** EXCEPTION_ACCESS_VIOLATION on the render thread a few seconds (2-19s) after the sleep/wait wheel opens, at a bed. Three instances: 2026-09-05 10:08, 09-06 04:12, 09-06 05:20, all at the Winking Skeever bed.

**Proven crash site (disassembled the DECRYPTED exe - see [[steamstub-exe-decrypt-for-disasm]]):** every one is inside `GFxEditTextCharacter::Display` (Address Library ID 85611) -> the text-layout cluster ID 88576/88580/88583/88584/88615/88619, reading a 16-bit flags word off a NULL pointer (`movzx ...,word ptr [null+0x1a]` / `[null+0x42]` / `[null+0x08]`, then the recurring `and 0x8080 / cmp 0x8080` format-flag test). It is a null TEXT-RUN FORMAT/font pointer during HTML edit-text re-layout - the wheel's own CurTime/NewTime/WaitTime/CurrentDate fields.

**Root cause (mechanism):** the winning `SkyrimSoulsRE.ini` (`Authoria - MCM and INI Settings`, modlist ~147, beats `Skyrim Souls RE - Unpaused Menus` ~1082) had `bSleepWaitMenu = true` -> the sleep/wait menu is UNPAUSED, so game time keeps advancing while the wheel is open. Modern Wait Menu's DLL redraws the menu on every `kUpdate` (its `ProcessMessage` hook calls `TimeManager::UpdateMenuTime` + `WeatherManager::updateCurrentWeather`). While PAUSED, `UpdateMenuTime` early-returns every frame (hour/minute unchanged) so nothing re-lays-out; while UNPAUSED the minute/hour tick in real time, so AS2 `setTimeAndDate` fires repeatedly -> `WaitTime/CurTime/NewTime/CurrentDate.SetText(...)` + `drawMask` re-layout on a live, full-framerate, unpaused menu. The renderer reads a run format that SetText just freed -> null. High fps (RTX 5090 + PureDark frame-gen) widens the render/update interleave, so it hits fast. This is why the mod author (Nexus 117661) says "Skyrim Souls compatible: Yes" yet can't repro the v2.1.1 "crash when I change the wait time" reports from unpaused-menu users.

**NOT the skin:** disabling the Dragonborn reskin and forcing the STOCK Modern Wait Menu SWF still crashed (09-06 05:20). The [[mwm-reskin-sleep-menu-render-crash]] skin theory is WRONG - superseded by this. **NOT the font:** the winning gfxfontlib.swf (Vel'dun UI, modlist ~127) DOES export `$EverywhereMediumFont/$EverywhereFont/$EverywhereBoldFont` and fontconfig maps them to Lato (1538 glyphs, complete). Import resolves.

**FIX APPLIED 2026-09-06 (MO2 closed):** `mods/Authoria - MCM and INI Settings/SKSE/Plugins/SkyrimSoulsRE.ini` -> `bSleepWaitMenu = false` (CRLF+BOM preserved, backup `_backups/2026-09-06 - SkyrimSouls sleep unpause fix/`). Sleep/wait menu now pauses like vanilla -> MWM's per-frame redraw early-returns -> no race. KEEPS the wheel. The Skeever bed also fires a harmless missing-script error `BedrollForNPCsDBR` (Ash Nomad UTB patch) - unrelated marker, not the crash.

**Modlist state:** RESTORED to original (user asked for the reskin back 09-06) - `Dragonborn Reskin - Modern Wait Menu` ticked at 168 (its 112,755 B SWF wins again), `Modern Wait Menu` DLL/plugin at 3881. The stock-skin experiment is fully reverted; the ini fix (separate file) stands. So the fix in play is bSleepWaitMenu=false ALONE, with the Dragonborn reskin - the user's intended look. Pending: user tests the Skeever bed.
