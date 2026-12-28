---
name: keyboard-process-scancode-crash
description: SkyrimSE.exe+0CDE0A2 = BSWin32KeyboardDevice::Process indexing curState[dwOfs] with a bogus scancode; caused by Alt-Tab Stuck Key Fix calling Poll(0) off the input thread; FIXED 09-08 by a 3-byte DLL patch, NOT by disabling the mod (disabling it restores the vanilla Alt+Tab guard = load freeze).
metadata:
  type: project
---

`SkyrimSE.exe+0CDE0A2` (1.6.1170, AddrLib ID 68782 +0xF2 - CrashLogger's ID labels are right; my quick versionlib parser was off by one, always confirm an ID by instruction shape) = **BSWin32KeyboardDevice::Process**, instruction `movzx r8d, byte ptr [r14+rbp*1]`.

Layout proven from the decrypted exe (see [[steamstub-exe-decrypt-for-disasm]]):
- device+0x70 = the `IDirectInputDevice8*`
- device+0x78 = 10 buffered `DIDEVICEOBJECTDATA` entries, 24 bytes each (dwOfs = scancode, dwData = state)
- device+0x168 = prevState[256], device+0x268 = curState[256]

Process sets the event count to 10, calls the GetDeviceData wrapper (ID 68678 @0xCDA6F0: Acquire -> Poll -> GetDeviceData, **return value ignored**), then loops `curState[dwOfs]` with **no bounds check**. Any dwOfs outside 0-255 is an instant access violation. Read the live count straight off the crash log: it is the dword at `[RSP+0x80]`.

Vanilla polls input on a **BSJobs worker thread** (thread proc 0xCD0D80 -> job dispatch 0xCF77B0 -> PollInputDevices ID 68617 @0xCD8F40 -> Process). So the device and its one shared buffer are owned by that thread.

**Alt-Tab Stuck Key Fix (AltTabFix.dll)** is the only thing in the load order that touches it from elsewhere: on WM_ENABLE (0x0A), WM_SHOWWINDOW (0x18) and WM_ACTIVATEAPP (0x1C) its WndProc hook runs `ResetInput()`, which calls the keyboard's `Reset()` (zeroes 512 bytes of prev/cur state) and then `Process(0.0f)` **on the message thread**. The 2026-08-26 crash log has exactly that in the stack. Its `FocusTheft` block additionally detours the GetDeviceData/GetDeviceState wrappers (IDs 68677/68678), but `AltTabFix.ini [FocusTheft] bEnable=False` here, so those are NOT installed - only the off-thread `ResetInput` path is live. There is no ini switch for it; `[AltTabFix] bEnable` is all-or-nothing.

Better AltTab is unrelated - it only does cursor/XAudio on focus change, never touches the input device.

2026-09-08 instance: count=1, entry[0].dwOfs=0xFFFFFFFF, dwData=0, pure-engine stack. Mechanism certain, culprit strongly suspected but not proven for that one. See [[authoria-machine-instability-14900k]].

**DO NOT fix this by turning the mod off (tried 09-08, game froze on the first load).** `AltTabFix::Install` also NOPs a 6-byte `js` at `Main::Update+0x61` (ID 36564 @0x645EA0 -> 0x645F01). Vanilla there is `if (KeyState(VK_TAB)<0 && KeyState(VK_MENU)<0) return;` - while Alt+Tab reads as held the WHOLE frame is skipped. With the mod off, the game hung at 06:54:15 as Save32 finished loading (main thread's last line 06:54:14.7, Papyrus silent from 06:54:15, Liita's worker still ticking; Winsrv 10002 + the user restarted the PC at 06:54:59 - no bugcheck, no driver event, no dump). **The user states they did NOT alt-tab**, so the guard is NOT a confirmed cause; the freeze cause is UNKNOWN. Facts only: it happened once, on the only launch ever made with the mod fully off; plugin set/order identical to the working session; only other launch-time change was MO2's normal profile rewrite + CRDW cache LOAD (clean). Do not present the Alt+Tab-guard story as established.

**Fix in place 2026-09-08:** `_tools\alttabfix-poll-patch\patch_poll.py` NOPs the 3-byte `call [rax+0x10]` (`Device->Poll(0)`, AltTabFix.hpp:29) at DLL RVA 0x240F7. `[AltTabFix] bEnable` back to True. Everything else in the mod stays (ClearInputState, PeekMessage flush, event-queue clear, Input_DispatchEvent sinkhole, Main_Update_Post, the Alt+Tab-guard NOP). Run `--check` after any update of the mod (v1.3.1 now; script refuses on a context mismatch). Backup `AltTabFix.dll.bak-20260908` beside it. Test pending.

**If the game hangs again:** before it is killed, run `python "C:\1. AUTHORIA\_tools\hang-dump\dump_hung.py"` (few-MB minidump of SkyrimSE.exe, self-tested 09-08), then `read_dump.py <dmp>` prints every thread's RIP and stack frames as module+offset; engine offsets are readable from the decrypted exe. That gives the real main-thread stack instead of inference. CrashLogger's Ctrl+Shift+F12 thread dump is the in-game alternative.
