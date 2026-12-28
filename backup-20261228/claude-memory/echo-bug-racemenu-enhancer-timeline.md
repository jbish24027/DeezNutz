---
name: echo-bug-racemenu-enhancer-timeline
description: FG echo/halo bug 2026-08-31 - the only on-disk change in the window was Racemenu Enhancer re-enabled 07:12 Mon, but the Enhancer test was never run with FG on (user wants it ALWAYS on); resolved 09-02 by FG off (user never wanted FG - goal is NR only); base fps 32 at 4K native, bad indoors too, ReShade costs nothing; ReShade F7 needs mEnableHUDFix=false
metadata:
  type: project
---

**Symptom (first reported Mon 2026-08-31 07:47 local):** "warped halo around my character as she moves", "floating subtitles", later "echo of the previous frame as I move". FG on = echo, FG off = no echo but base fps unbearable. Skylighting off reduced it.

**Timeline (local = UTC-4; transcript timestamps are UTC):**
- Fri 08-29 07:20 upscaler Build 13 installed; 16:22 driver 616.56 + NVIDIA App 11.0.8.299 installed. ReShade added the same day.
- Sun 08-30 06:47 hard crash (Kernel-Power 41) -> 07:42 I flipped **Racemenu Enhancer OFF** (chargen-light A/B, `modlist.txt.bak-enhancer-20260830`) and never restored it. Sun 11:15-12:55 play = fine.
- Mon 08-31 03:48 boot. 04:28-06:52 play (Solitude ext, interiors) = fine. **07:12 session 549922eb flipped Racemenu Enhancer back ON** (`modlist.txt.bak-rmenhancer-20260831`), user then used showracemenu for a face edit. 07:42-07:45 exterior play = BUG. Still ON through every buggy session incl. 09-01 14:34 ("didn't improve the frames").
- The Sunday-07:42 vs Monday-07:12 modlist backups differ in exactly ONE line: Racemenu Enhancer.

**Everything else was ruled out with evidence:** no other instance file changed Sun 12:00 -> Mon 07:47 (profiles/overwrite/Stock Game sweep); Defender: no detections; no Windows updates installed (only Defender intel 03:59); no sleep/resume or driver/TDR events in the 06:50-07:45 gap; NVIDIA DRS via NVAPI: Skyrim profile has only 6 default settings, base profile empty -> no Smooth Motion / no DLSS override (App flags: Disable_FG_Override=1 for Skyrim); GPU healthy (no replays, no throttle reasons; PCIe x8 Gen5 is M.2 lane sharing, not a fault); CS uses its disk cache (no recompile storm); NGX OTA pulled model set 20318081 at 09:10 Mon = AFTER the bug. Parsec VDD exists but no virtual monitor is active. Windows HDR is OFF per the user (dxdiag AdvancedColorEnabled != HDR); global AutoHDREnable=1 is moot with HDR off.

**What FUCK-RACE.dll does (source github.com/Fuzzlesz/FUCK-RACE):** vfunc hooks on `TESIdleForm::SetFormEditorID` and `RaceSexMenu::AdvanceMovie` (camera revert/apply + widgets only while RaceSexMenu is up); RACE-Light edits the RaceMenu.esp:0x803 LIGH base form; RACE-Anims plays/freezes idles; needs host FUCK.dll (FUCK-QTY uses the same host and was on during the good sessions, so the host is not the variable). No Present/DXGI hooks of its own. Mechanism unknown - it may be a state it leaves in the save after the RaceMenu session, which is why the test loads a pre-07:12 save first.

**Test set up 2026-09-01 (one launch):** `-Racemenu Enhancer` in the PBR modlist (backup `.bak-rmenhanceroff-20260901`), `mEnableHUDFix = false` (ReShade F7 overlay - proven Mon 08:46 "f7 works for reshade now"), `UpscalerBasePlugin/Streamline/sl.interposer.json` logLevel 1 -> `Documents/My Games/Skyrim Special Edition/SKSE/sl.log`. Load the 06:52 Riverwood Trader save first, then the 07:45 Tamriel save.

**Base framerate is a separate fact:** ShadowPlay 08-28 recording (CS upscaling, pre-PBR) = 40-60 distinct fps; 08-31 recording (FG on) = ~21 distinct presented fps, 63% duplicate frames. Native-4K CS + PBR since 08-29 is the expected cost ([[cs-puredark-dlss-upscaling-wrong-size]]). Grass distance cut is the user's declared last resort.

**Methods that worked:** distinct-frames/s from a ShadowPlay mp4 with cv2 (dup threshold 0.35 mean abs diff at 480x270); NVAPI DRS dump with ctypes (`nvapi_QueryInterface` ids 0x0150E828/0x0694D52E/0x375DBD6B/0x7E4A9A0B/0xAE3039DA/0xD61CBE6E/0xDA8466A0, NVDRS_SETTING ver 0x13020); `dxdiag /t` for current mode/HDR; save-file mtimes = when they actually played; my own `.bak-<tag>-<date>` files = when a Claude session changed something.

Related: [[upscaler-build13-nr-artifacts]], [[authoria-machine-instability-14900k]], [[racemenu-light-still-unsolved]]

**OUTCOME 2026-09-02:** the user never wanted frame generation or upscaling - only DLSS NR. `mEnableFrameGeneration = false` (backup `.bak-prefgoff-20260902`) -> echo GONE (session 04:06: DLAA 3840x2160 + NR created at ratio 1.0, no interpolation). **Racemenu Enhancer must ALWAYS stay enabled** (user's explicit rule; re-enabled 09-02, backup `modlist.txt.bak-rmenhanceron-20260902`) - the Enhancer/echo correlation was never A/B-tested with FG on, treat it as unproven. Hotfix1 runs NR fine with FG off (the FG method + DX12 interop are created regardless of the toggle). **Remaining problem = base framerate: ~32 fps exterior at native 4K, "sucked even inside"; ReShade on/off made no difference.** NR's own per-frame cost is the untested suspect (constant cost = matches "bad indoors too"); the F6 NR toggle was never done. A GPU/CPU sampler script exists (scratchpad gpu_samples_*.csv pattern: waits for SkyrimSE.exe, nvidia-smi + Processor(_Total) once a second) to tell GPU-bound from CPU-bound. Streamline's production build ignores sl.interposer.json - no sl.log possible.
