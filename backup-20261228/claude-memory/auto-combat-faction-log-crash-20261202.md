---
name: auto-combat-faction-log-crash-20261202
description: "Auto Combat - SKSE (Nexus 195681 v1) crashes reproducibly when it engages Creation Club goblins: junk faction pointer on the actor's base faction list; fixed in source in authoria-repo, rebuild notes inside; mod switched off by the user 12-02"
metadata:
  node_type: memory
  type: project
  originSessionId: 76992862-5718-47b9-a781-36bdb0887030
  modified: 2026-12-03T09:49:58.631Z
---

Two identical crashes 2026-12-02 (06:09:36 and 06:27:55), each seconds after the mod logged "Engaging Goblin" (`ccbgssse040-advobgobs.esl`). **Reproducible, Goblin trigger.** My first reading (a rare timing race with Xelzaz/SOS) was WRONG; the user's second crash disproved it.

**Verified:** stack frames 3-7 in `AutoCombat.dll` (original md5 14333AB3...), run from an SKSE task. +4930F = CommonLib `TESForm::GetName()`; caller +24340 loops the actor base's faction list to build the `Not hostile: name (aggression N, faction/...)` log line. One faction pointer was garbage. Likely the levelled goblin's generated base (unproven).

**Fix (mine):** source at `D:\1. MOD STUFF\authoria-repo\mods\Auto Combat - source 195681 v1\Source`; `CollectBaseFactions` in `src\Manager.cpp` now only accepts pointers present in the data handler's faction array and skips lists over 512 entries (search "Authoria fix"). Build compat edits for CommonLibVR ng v13 (search "Authoria build compat"): `RE::DebugNotification` -> `RE::SendHUDMessage::ShowHUDMessage`, `rayInput.filterInfo = x` -> `.filterInfo.filter = x`; defines `NOMINMAX WIN32_LEAN_AND_MEAN`.

**Build:** `authoria-build\build-ninja.cmd [tries]` (Ninja, one file per compiler process, retry loop; cl.exe crashes at random on this PC, worse while the game runs; MSBuild /MP never finishes). Build dir `D:\Mods\Code\autocombat-ninja`, reuses CommonLib source at `D:\Mods\Code\_deps-ecc\commonlibsse-src`. See [[cpp-toolchain-available]].

**Built 12-02 07:02:** `...\Auto Combat - source 195681 v1\built\AutoCombat.dll` (719,360 bytes, md5 C64FC4F0...), exports OK. **Installed 12-02** as mod `Authoria - Patch - Auto Combat Faction Crash Fix`, directly above `+Auto Combat - SKSE` in the AZURITE profile only (backup `modlist.txt.bak-autocombat-fix-20261202`); original DLL untouched. PICTA, PICTA x ASTRALITE and Preset Studio HPH also run Auto Combat but do NOT have the fix. Never run in game yet: check owed (loads, goblin fight, `AutoCombatDodge.log` scan line).

**Fix 1 FAILED: third identical crash 12-03 04:39:17** (Winking Skeever, 1 s after "Engaging Jaree-Ra", actor being checked = Belrand, `IsBandit` -> `GetName`, Manager.cpp:246 via PDB). The bad pointer IS in the data handler faction array (passed the known-set filter) but its memory is not a live faction. All three crashes come ~1-3 s after an "Engaging" line; "SOS Smurf Average" faction sits next to it on the stack each time. Root source of the dead entry still unknown.
**Fix 2 (12-03, installed, md5 AC3626BA..., 720,896 bytes, untested):** `IsLiveFaction` = SEH-guarded raw read of formID/formType, must be type Faction and `LookupByID(id) == pointer`; `SafeFactionName` wraps GetName in SEH; skipped entries log `Authoria fix: skipped a dead faction entry` in AutoCombat.log (read that line after the next run to learn what the entry is). Unknown whether CrashLoggerSSE would still fire on an SEH-caught fault.
Dodge add-on with the rebuilt DLL: memory scan does not validate, it falls back to the F4 hotkey mirror (works, logged "following Auto Combat through its hotkey").

**State:** user said "turn off auto combat" 12-02: `AutoCombat.ini` `Enabled=0` (backup `.bak-enabled-20261202`), F4 toggles in game. User said "Turn it on" after the fix was installed: `Enabled=1` 12-02. After the third crash the user said "Turn it off" 12-03: `Enabled=0` again. Leave it off until the user says otherwise; fix 2 stays installed. My Auto Combat Dodge add-on finds Auto Combat by scanning its memory (offsets in `AutoCombatDodge.log`), so check that log after any rebuilt DLL is installed.

**PROVEN 12-03:** unattended run goblin2 (Save19, player.placeatme FE014806 3 etc.) logged Engaging Goblin 6 times over ~4 min, game kept running 2 more minutes and exited cleanly, no crash log. Original crashed seconds after the first such line. player.moveto FE014A01 does NOT work (non-persistent ref). User keeps Enabled=0 in AutoCombat.ini since 12-03 04:49; I flipped it to 1 only for the test and restored it (backup .bak-goblintest-20261203). Dodge add-on still on hotkey fallback with the rebuilt DLL.

**2026-12-07/08:** the dead faction entry is explained by [[dcc-vr-slot-fix-20261207]] (Dynamic Combat Collision destroyed follower factions in memory). The user reminded me 12-08 they had ALREADY supplied the source; it is in the repo and fix 2 is built. Do not list 'source owed' again. Auto Combat stays off by the user's choice.
