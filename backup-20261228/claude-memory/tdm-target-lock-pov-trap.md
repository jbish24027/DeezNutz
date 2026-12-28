---
name: tdm-target-lock-pov-trap
description: "Target locking flipped the camera to first person. Two layers: (1) TDM POV-button lock hands a long hold to vanilla as a FRESH press; (2) R3 stayed bound to Toggle POV in the BINARY Data\ControlMap_Custom.txt that Padborn/CCS ship (engine applies it over the text controlmap). Fixed 2026-09-08 in THREE files + Padborn.dll 2.1.0 first-person block (engine-level: first person can no longer happen at all)"
metadata:
  type: project
  modified: 2026-09-08
---

**Symptom:** "I target locked and got put in first person." Not a camera mod - Third Person First
Person Aiming is OFF in the CS/PBR/PICTA profiles, Improved Camera absent, SmoothCam has no POV code,
Gamepad++ keyhandler has no POV logic, the TDM add-on mods (Lock-on Fixes, First Person Target Locking
Fix, Simpler Dragon Targeting) are toml/esp only.

**Mechanism 1 (TDM, read from ersh1 master Hooks.cpp TogglePOVHook::ProcessButton):** with
`bTargetLockUsePOVSwitchGamepad = 1`, R3 = tap lock / hold POV. When the hold crosses
`fTargetLockPOVHoldDuration` TDM sets `heldDownSecs = 0` and passes the event to vanilla, which reads
it as a NEW press-down, so releasing then toggles POV. Raising the slider only moves the trap.

**Mechanism 2 (the one the 09:30 text-only fix missed):** the engine loads the text
`Interface\controls\pc\controlmap.txt` and THEN applies `Data\ControlMap_Custom.txt` (binary, the
in-game remap file; string present in SkyrimSE.exe). Complete Controller Setup ships one and Padborn's
Layout 402 option ships its own copy (329 bytes). Every row it covers beats the text file. Its
gamepad section still bound Toggle POV to 0x0080 (R3), so R3 fired TDM lock (raw key 273) AND vanilla
POV on the same press. Tested 10:08-10:29 on the text-only fix: still flipped. Padborn's README even
warns "hand-editing the text controlmap does nothing - the binary must change too".

**Binary format (decoded 09-08, verified by diffing CCS 406 vs Padborn 402):** three sections
(keyboard, mouse, gamepad), each `02 00 <len>` (len = section bytes incl. header) then 5-byte
records `<u8 gameplay-event index> <u16 BE modifier> <u16 BE key>`, sorted by key. Event index =
row number within the Gameplay context (Forward = 0; Toggle POV = 0x0b). Unbound = 0x00ff (the
mouse section uses it). Gamepad section starts at 0x10a; Toggle POV record at 0x130 = `0b 00 00 00 80`.

**Fix applied 2026-09-08 (backups `.bak-r3lock-20260908` beside each file):**
- `mods\Authoria - MCM and INI Settings\MCM\Settings\TrueDirectionalMovement.ini`:
  `[TargetLock] bTargetLockUsePOVSwitchGamepad = 0`, `[Keys] uTargetLockKey = 273`
  (273 = right-thumb click, TDM Events.cpp GetGamepadIndex: 266 + 7). Toggles lock on press-down.
- `mods\Authoria - Padborn\Interface\controls\pc\controlmap.txt`: Toggle POV gamepad 0x0080 -> 0xff.
- `mods\Authoria - Padborn\ControlMap_Custom.txt` byte 0x134: 0x80 -> 0xff (Toggle POV gamepad =
  unbound; 0x00ff keeps the sorted order between 0x0080 and 0x1000). Only Padborn ships this file at
  a winning priority in the four gamepad profiles; no copy in overwrite or Stock Game\Data.
- POV toggle is now keyboard F only. Better Third Person Selection still shares raw 273 (iCycleUpKey).
- The two legacy Requiem Reforged profiles have Padborn AND CCS disabled -> vanilla map, R3 = lock +
  POV together. Legacy, not fixed.

**Reinstall trap:** the install archive `D:\1. MOD STUFF\1. SKYRIM FILES\authoria own mods and
patches\Authoria Padborn.zip` still carries the OLD binary and text controlmap under `Layout 402\`.
Reinstalling Padborn from it reverts both controlmap edits (the TDM ini survives). The user decides
whether to repack; not done.

**Belt over the braces (same day):** the user then ruled "I WANT PADBORN AND NO FIRST PERSON SWITCH", so
Padborn.dll 2.1.0 blocks the first-person camera state at engine level (Detours on
PlayerCamera::ForceFirstPerson + TESCamera::SetState, vfunc swallow of Toggle POV, per-frame watchdog).
Even if a controlmap or the TDM ini regresses, target lock cannot end in first person any more; the
FPI lever-pull path and the other 80 `Game.ForceFirstPerson()` scripts on the list are covered too.
Details, source and build: [[padborn-dll-source-and-build]]. The archive `Authoria Padborn.zip` was
repacked as 3.1.0 with the fixed controlmaps, so a reinstall no longer reverts the R3 fix (3.0.0 kept
beside it).

**Second path to the same symptom, now covered by the DLL block:** First Person Interactions calls
`Game.ForceFirstPerson()` at the end of every lever pull (`FP_PlayerAliasScript.psc:886`) without
checking where you started. The script is untouched; the engine call it makes is a no-op now.

**Why:** a settings fix for a threshold trap only moves the threshold, and a text controlmap edit is
inert for any row the binary remap file covers. Check the binary FIRST on any gamepad binding
question. Related: [[papyrus-crosshair-event-backlog]], [[mo2-files-are-crlf-sed-flattens-them]],
[[mo2-plugingroups-must-be-updated]].
**How to apply:** if it comes back, check in order: `xxd -s 0x130 -l 5 ControlMap_Custom.txt` (must
read `0b00 0000 ff`; the in-game Controls menu rewrites this file in place), the text controlmap
Toggle POV gamepad column (0xff), then the two TDM ini values (an MCM reset puts the POV switch back
to 1 and the key back to 258).
