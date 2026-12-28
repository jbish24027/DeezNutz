---
name: crash-dump-analysis-toolkit
description: "How to read a Skyrim crash that CrashLoggerSSE did NOT log (fail-fast 0xC0000409 etc.): WER event 1000 + the dump in %LOCALAPPDATA%\\CrashDumps, cdb.exe is installed, CET shadow stack via 'dps @ssp'; the NVIDIA driver compiles shaders lazily at first use on its own idle-priority threads, so Bottled's compile-thread setting cannot cap that burst"
metadata:
  node_type: memory
  type: reference
  originSessionId: e4556cce-f5d1-44c7-8bc9-e39b38c252f1
  modified: 2026-11-13T15:36:06.860Z
---

**When there is no crash-*.log** (2026-10-12 crash 3): CrashLoggerSSE cannot catch fail-fast exceptions (0xC0000409
`int 29h`, e.g. FAST_FAIL_STACK_COOKIE_CHECK_FAILURE subcode 2). Windows still records it:
- Application event log, Id 1000 (faulting module + offset) and 1001 (WER bucket, type BEX64) - read with
  `Get-WinEvent -FilterHashtable @{LogName='Application'; StartTime=...}`.
- Dump: `C:\Users\User\AppData\Local\CrashDumps\SkyrimSE.exe.<pid>.dmp` (239 MB on 10-12; WER also keeps a
  ReportArchive\AppCrash_SkyrimSE.exe_* folder with Report.wer).
- Debugger: `C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\cdb.exe` IS installed. Non-interactive:
  `cdb -z <dump> -c ".exr -1; .ecxr; k 60; dps @ssp L80; !analyze -v; q"` (~1-2 min to load). The machine supports
  hardware-enforced stack protection, so `dps @ssp` gives the CET shadow stack = true return addresses even when
  the normal stack is corrupted. nvgpucomp64 has no symbols (shows as nvGetCompilerInterface+offset; report RVAs).
- The fps logger (`scratchpad\s2\fps\fps_logger3.ps1`, per-second proc/gpu/threads CSVs) records the exit second;
  Papyrus.0.log gives "player changed cells" timing.

**Mechanism learned from the 10-12 capture:** Bottled compiles HLSL -> DXBC on its own threads (settings `Compiler
Threads` / `Background Compiler Threads`), but the NVIDIA driver compiles each created shader LAZILY at first use on
its OWN idle-priority (-15) thread pool sized to the machine. With Bottled at 16 startup threads the capture still
showed all 32 logical cores >90% for 3.5 min at startup, and 11 cores >90% in the 10 s before crash 3 while NO new DDC
blobs were written (cell change -> first-use driver compiles). So lowering Bottled's threads does not cap the driver
burst; the three nvgpucomp64 crashes all sit in that driver-side burst (see [[authoria-machine-instability-14900k]],
[[bottled-107-lod-shadow-crash-trigger]] - the LOD-shadow trigger theory died with crash 3 on 1.0.11).

**Tools that exist:** `scratchpad\s10_blobs\blobcheck.exe` (modes scan / hw <blob> / hwbatch <list> <log> / drs) -
hardware CreateShader + forced draw per DXBC blob on the RTX 5090, read-only on the cache; `s10_system\pe_rva.py` /
`disasm_nv.py` (capstone) for on-disk byte checks at a crash RVA.

**FREEZES (no crash log), learned 2026-11-06:** Magelight.log has a stall watchdog (1500 ms) that dumps the MAIN-thread stack while the game hangs (search 'Magelight stall'), and SkyrimUpscaler.log writes '[LOADHANG ...]' GPU fence-wait lines. Papyrus.0.log 'player changed cells' gives the trigger time. In the 11-06 Whiterun-exit freeze (14:50:06 cell change, no frame for 36 s), the main-thread stack ran NMN_DeformableTerrain -> hdtsmp64 -> OverlayFix -> SkyrimSE.exe+0xFA405A wait; those three DLLs are hook pass-throughs on the same game function, so the stack does NOT single out one mod. **2026-11-13 Dead Man's Drink load freeze (2x, black + frozen spinner):** same main-thread stack as 11-06; the LOADING-SCREEN thread (not main) was stuck in SkyrimUpscalerNew -> PDPerfPlugin, LOADHANG active-call = host-EvaluateUpscaling > EvaluateInternal > BeginCommandList, cpu-fence-wait one short (after 'nr-input-copy' = DLSS NR path, NOT frame gen; user rightly rejected "turn off framegen"). Hang began ~40 s after save load while main thread was still loading inn actors. FIXED 11-13 (user confirmed): Build 20 SkyrimUpscaler.ini `mDLSSNRAdapterName` blanked (was "NVIDIA GeForce RTX 5090", which made NR run on a 'companion' D3D12 device with cross-device fence waits); NR off via F6 menu also loaded fine. BUT the log after the fix STILL says onCompanion=1 (adapterIndex -1 instead of 0), so the mechanism is unproven and ONE good load could be timing luck - if a load freeze recurs, do not assume this fix holds. Keep that key EMPTY; backup .bak-nradapter-20261113. F8 NR toggle also hides the user's UI - use the F6 menu. User will NOT re-freeze the game for a dump (boot is slow): use logs only. 'BlueScreen' Application events at boot are just reports of old C:\Windows\Minidump files: check the dump dates before calling it a new BSOD.
