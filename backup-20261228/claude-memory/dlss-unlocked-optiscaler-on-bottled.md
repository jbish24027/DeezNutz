---
name: dlss-unlocked-optiscaler-on-bottled
description: "The Nexus 192945 route to DLSS 5 NR (dlss-unlocked = ShyVortex OptiScaler NR fork, NR-v0.9.32): Bottled's OWN Upscaling (Streamline 2.10.3 DLSS + FidelityFX FSR3 FG, restored as a PBR-ONLY mod, never into the shared Bottled folder) + a game-root winmm.dll proxy. Verified traps: the package ini ships [FrameGen] External=true + [DLSSG] AmpereMfgUnlock=true (forces FG OFF, unhooks Streamline - set both false); the proxy finds nvngx_dlss.dll on the PHYSICAL disk at attach before usvfs exists (put a copy at Root\\OptiScaler\\nvngx_dlss.dll or DLSS silently degrades to FSR 2.2 without NR); [ProcessFilter] TargetProcessName=SkyrimSE.exe; DSFG's whole mod off first; B0 = Bottled's own upscaling alone before the proxy. BUILT 2026-10-01 in the Picta profile (launch owed)"
metadata:
  node_type: memory
  type: project
  originSessionId: e4556cce-f5d1-44c7-8bc9-e39b38c252f1
  modified: 2026-09-30T19:51:35.698Z
---

Read 2026-09-30 from the fork's source (ShyVortex/OptiScaler-DLSSNR-PreSR-Multipass), dlss-unlocked's
README/build script/installer, Bottled's live Upscaling source and local PE reads; confirmed by three refuters.

- **Interception.** OptiScaler answers LoadLibrary of `nvngx.dll`/`_nvngx.dll` with itself and exports
  `NVSDK_NGX_D3D11_*`; if NGX is already loaded at attach it only wraps it -> the proxy must load BEFORE
  Bottled loads Streamline (device creation). `SkyrimSE.exe` imports WINMM directly and NOT version.dll
  (version.dll enters only via ReShade's dxgi.dll, and also into skse64_loader.exe / the launcher / CK) ->
  **winmm.dll**. winhttp/dinput8 are taken.
- **NR needs D3D12**: `Dx11Upscaler=dlss_12` (background D3D12 device, reuses the queue Bottled's FG creates).
  Native `dlss` has no NR. `[DlssNr] RunBeforeSR=true` (default) = NR on the render-size input BEFORE DLSS
  (not "on the DLSS output"); keys: Enabled, RunBeforeSR, FinishedPicture false, Passes 1, WorkingScale 1.0,
  Intensity/Style/LocalTone/LocalStructure/SkinStructure/AutoMask/Preset (accepted look = 2.0/2/0.75/0.9/1.03/true/0).
- **FGInput=fsrfg** Detour-hooks ffx* on `amd_fidelityfx_loader_dx12.dll` + `amd_fidelityfx_framegeneration_dx12.dll`
  = the names Bottled loads; FG is D3D12-only, works because Bottled's FG has its own D3D12 device + swap chain
  (windowed + >= 120 Hz or `frameGenerationForceEnable`); Bottled hands a premultiplied UI texture and no
  HUD-less colour -> `DrawUIOverFG=true` mandatory; `DisableUI` must stay auto. XeFG 2x on NVIDIA needs no
  unlock ASI (3x-6x only). FGOutput=dlssg would load a second Streamline (2.14.1) beside Bottled's 2.10.3 - untested.
- **Package traps (verified in build-optiscaler.ps1 / the .iss / dllmain.cpp):** (1) shipped ini `[FrameGen]
  External=true` + `[DLSSG] AmpereMfgUnlock=true` -> `externalFrameGeneration` -> FGInput/FGOutput forced NoFG,
  sl.* loads refused, log "External frame generation: leaving Streamline/Reflex and MFG control..." -> set BOTH
  false. (2) DLSS availability is decided in DllMain by a physical-filesystem search from the exe folder before
  usvfs injects -> Bottled's `nvngx_dlss.dll` (only inside a mod folder) is never found -> "nvngx_dlss.dll not
  found, disabling DLSS" -> silent FSR 2.2.1 native D3D11, no bridge, no NR. Fix: byte-identical copy at
  `Root\OptiScaler\nvngx_dlss.dll` (NOT under OptiScaler\streamline, which the search skips); log must say
  "nvngx_dlss.dll found at" + "Enabling DLSS" + "Creating new DLSS w/Dx12 feature". (3) `[ProcessFilter]
  TargetProcessName=SkyrimSE.exe`. (4) the zip's root `nvngx_dlssnr.dll` is a PATCHED copy + an obsolete
  `nvngx.dll_dlssnr.dll` forwarder -> replace with our genuine 310.8 (Build 13 / live DSFG copy, SHA-256
  E16BCF15...1FC8E, Valid) and drop the forwarder. (5) `[Log] LogFileName` = an absolute path outside the
  game root, or the log is synced into `overwrite\Root` and deployed into every profile.
- **Bottled side:** blacklist = 11 `Data/SKSE/Plugins/*.dll` names only. **The parked Upscaling runtime goes
  into a NEW mod `Bottled - Upscaling runtime (PBR only)`** (20 files: Features\Upscaling.ini + Shaders\
  Upscaling\Streamline 2.10.3 + FidelityFX 2.3 + hlsl), `+` in PBR only - a feature whose Features ini is
  absent never loads, so PICTA stays upscaling-free whatever the shared SettingsUser.json says. **DSFG's whole
  mod must be OFF first** (its Streamline 2.13 + FFX DLLs sit in the same Data\Shaders\Upscaling paths).
  qualityMode 0 = DLAA, 1 = Quality; upscaleMethod 3 = DLSS; frameGenerationMode 1 = FSR3 FG; Reflex forced
  off under FG; Reverse Z honoured. Trim the Root mod (drop OptiScaler\streamline, dlssg_sm86, nvfp4, the
  dlss-enabler/dlssg_to_fsr3/nvsmooth DLLs, plugins\; drop its amd_fidelityfx_*.dll so Bottled's build is hooked).
- **Log markers** (`OptiScaler.log`): "OptiScaler working as winmm.dll, system dll loaded", "nvngx call: ...,
  returning this dll!", "Captured D3D12 device from command queue", "Creating new DLSS w/Dx12 feature" +
  "Render Resolution", "DLSS-NR: feature created at WxH through NVIDIA NGX driver", "DLSS-NR: the D3D11 bridge
  reached the hand-off", "UiResource found", "XeFG swapchain created", "Max supported interpolations",
  "SetEnabled: true, result: XEFG_SWAPCHAIN_RESULT_SUCCESS (0)". Overlay Insert; FG shortcut End; `[Hotfix]
  ManualInputPolling=true` if the overlay ignores input. ReShade on the D3D12 swap chain post-FG may lose its
  depth effects - open check; wiki `LoadReshade` route = fallback.
- **Root Builder hygiene:** overwrite\Root is deployed into EVERY profile and receives every new root file on a
  clean exit; a crash leaves the PBR root in place (no clear) -> before any profile switch check the game root
  = 12 vanilla files and `BuildData.json` absent.

**Why:** the user wants NR kept and fps back; DSFG has no upscaler and CS's own DLSS was ruled out on 09-27
only because it had no NR - the proxy supplies exactly that, and the hidden ini flag / physical-search /
process-filter traps would each have produced a silent "it runs but nothing happened" launch.

**How to apply:** plan doc workstream B (B0 = Bottled alone, B1 = proxy), rollback = DSFG on + both new mods off.
Related: [[dsfg-experimental-057-update-20260924]], [[fps-budget-4k-pbr-profile-20260926]],
[[cs-puredark-dlss-upscaling-wrong-size]], [[bottled-sh2-extender-bridge]].

## BUILT 2026-10-01 in profile DEEZ CS NUTZ - PICTA (not PBR; launch owed)

The user asked for the fps stage directly in the Picta lane ("drastically improve the fps. it used to be
so good" = the pre-08-29 CS DLSS Quality + FSR3 FG). Mods: `Bottled - Upscaling runtime 1.0.4` (20 parked
files) + `Authoria - dlss-unlocked 0.9.32 (OptiScaler NR)` (Root), DSFG off in that profile, boot lock off,
both stages in one launch. As-built detail, PASS lines and the four-step fallback ladder are in the plan's
"As built" block. Extra facts from the 5-agent verification:
- Bottled's `DX12SwapChain.cpp` does not null-check a failed `ffx::CreateContext`: any XeFG/XeLL runtime
  failure is a crash at device creation. `frameGenerationMode` 0 skips the D3D12 proxy path entirely.
- `GetUpscaleMethod()` returns `upscaleMethodNoDLSS` (2 = FSR) when Streamline does not report DLSS:
  a silent FSR 3.1 fallback with no NR. "[FidelityFX] Created FSR3 context" in the log is the tell.
- OptiScaler default hotkeys: Insert (menu), End (FG toggle, polled with no modifier check, so Shift+End
  for the Bottled editor also toggles FG), PageUp/PageDown (fps overlay). Set to -1 / Alt+Insert here.
- `[Log] LogLevel=2` hides the debug-level markers "UiResource found" and "nvngx_dlss.dll found at".
- `[Hotfix] CheckForUpdate` defaults true (GitHub call each launch): set false.
- Frame limiter: `frameLimitMode` 1 caps real frames at refresh/2 = 82.5 when FG ran.
- Effects 11's post chain runs at output resolution after the upscale; its cost does not shrink.
- `streamlineLogLevel` 0 = Streamline SDK logging off; 1 for a first launch.
- The package ini has two bare-LF lines: edit it with per-line terminators preserved.

## winmm.dll PATCHED 2026-10-02 - NR on the finished picture (launch owed)

User after session 2: "just fucking get NR working nicely" (pre-SR NR at 1440p was invisible). FinishedPicture=true is
refused by the fork for a DX11 bridge + DX12 swap chain, but on Bottled both share ONE D3D12 device. 3-byte patch of
`Root\winmm.dll` (orig sha256 7c4897a0...72e3c, patched 08e563b4...aac1792): 0x3186E2 75->EB (skip the refusal),
0x32234D / 0x32235C 59->10 (model MV scale = game MV scale, not x workWidth/width). Ini: RunBeforeSR=false,
FinishedPicture=true, WorkingScale=0.6667 (must equal render width / 3840; change it with the DLSS mode). Originals in
`C:\1. AUTHORIA\_backups\2026-10-02 - dlss-unlocked 0.9.32 originals (pre NR finished-picture patch)`. Any proxy update
silently replaces the DLL: the refusal line returns in the log, but nothing logs the MV patch - check the hash.
Full PASS lines and fallback in the plan's session-2 block.

Session 3 result (2026-10-02): finished-picture NR ran every frame but the frame went near-black + speckled. Not the
patch. Leading suspect: the model is handed Bottled's 10-bit R10G10B10A2 back buffer (SDR passthrough; fork converts
only HDR to FP16 on DX12) and the SDR resolve's 0.5x guard lets a too-dark answer through. Session 4 (2026-10-04, user
pick): SpatialCompression = true, Center 98 / Work 99 (FP16 model textures, model 2536x1426). If black again: restore
the original DLL + session-2 ini (pre-SR) - visible NR has only ever worked through DSFG.

FINISHED ROUTE DEAD (2026-10-06): the FP16 spatial variant also went near-black/blotchy. Reverted to the original DLL +
pre-SR ini (identical to the 10-02 pre-patch file). Do not retry the finished-picture route on this proxy; visible NR
has only ever worked through DSFG (session 1).

## Session 6 BUILT 2026-10-06: NR after DLSS at 4K (config A)
Research: the guide author's OptiScaler menu pictures (v10.0.0-dev) are Dagherbou's older fork, which can ONLY run NR
after the upscale at 4K. dlss-unlocked defaults to before the upscale since 09-14, where DLSS averages NR away. Built:
RunBeforeSR false, Style 0, Intensity 1.0, LocalStructure 1.0, LocalTone 1.0, SkinStructure -1.0 (user pick "Guide
author's"); no Compare wipe; original DLL. Backup OptiScaler.ini.bak-pre-postsr-20261006. User: if still invisible,
CHECK WITH THEM before the DSFG lane. PASS lines: "DLSS-NR after SR", composition "model 3840x2160".

## Session 6 RESULT + session 7 BUILT (2026-10-07)
S6: NR after SR at 4K ran right (8.0-8.5 ms, 46 real / 92 shown normal) BUT a separate HALF-SPEED GPU STATE hit:
99% util at ~345 W (vs 575), mem-controller ~21%, clock up, +20-23 ms per real frame, 22.6 real / 45 shown, 17.8 in
an inn. Seen in RaceMenu (FG off) and from 2 min into play to quit; a cell load did not clear it. NR's own time did not
grow; CPU/VRAM/heat/other apps/shaders/location ruled out; cause UNKNOWN (bridge wait vs serial work vs PCIe); whether it
needs post-SR NR is untested. Body-rebuild link = co-occurrence only. ToggleKey is dead code in 0.9.32 (overlay checkbox
only). Full digest scratch wf12_digest.txt. S7 BUILT: WorkingScale 0.6667 (MUST equal DLSS render size: Quality 0.6667,
Performance 0.5, never Balanced) + 3-byte patched DLL (motion-scale fix = PR #109 fix 2) + stage-3 trims pulled forward
(skylighting 66/0.5, local shadow samples 4, Burley 8; shared SettingsUser.json). Backups *.bak-pre-s7-20261007.
Logger v3 (adds mem clock, PCIe gen/width, clock reasons, dmon pucvt stream). User declined the picks dialog and said
"continue" -> built the recommended option.
Save compare (scratch wf13_digest.txt, s7_saves): fast saves vs slow inn save differ only in camera (first person in
fast saves - the forced default after chargen - not first person in the slow one). Appearance, overlays, morphs, gear,
effects identical; no shader/light/art effects on the player. Hair/overlay "more drawing" is refuted by energy (slow
state adds ~0 J). Cause still unknown; cheapest test = first/third person toggle in the slow state.

## Session 8 RESULT (2026-10-08 04:47-04:55): S7 build ran right, then an NVIDIA compiler crash
NR after SR at 2560x1440: 4.1 ms (model 3.9). Inn (Vilemyr) 39 real / 78 shown with XeFG; pause-menu-after-loading
held 70 s at 42 real with FG off; load screen 150 s (Windows Update installing at the same time). Stepping out of the
inn: Bottled compiled a new Lighting pixel permutation (LANDSCAPE_SEAMS + wetness + water + volumetric shadows + SSS +
snow cover + skin + hair...) in 15.9 s -> 328 KB DXBC written to overwrite\ShaderCache\DDC at 04:55:22; the NVIDIA
driver's background shader compiler (nvgpucomp64 via nvwgf2umx worker thread, priority idle) crashed 5 s later
(AV write at a wild address). Private bytes 34 GB. Driver 616.56. First nvgpucomp64 crash ever here. User: "fps wasn't
good either". LOGGER LESSON: the background logger (fps_logger3.ps1) died with the 10-07 Windows-Update reboot, so the
launch had NO capture; restarted 10-08 05:00 with WaitMinutes 100000 - CHECK IT IS ALIVE (Get-CimInstance ... fps_logger)
right before giving launch steps. 3099 of 3112 cache files get their mtime touched at load (not a recompile).

## 2026-10-11 PEELED BACK (user: "take of dlss5 and it's framegen. peel back to just testing picta and cs")
Proxy mod '-' in PICTA and Preset Studio (line 48), Bottled frameGenerationMode 1 -> 0 in SettingsUser.json and
SettingsDefault.json (backups *.bak-peelback-20261011). DLSS upscaling Quality, ReShade preset, Bottled 1.0.7 all stay.
The old "NR stays ON" rule is SUPERSEDED by this choice. The proxy folder is kept for a later return. Crash diagnosis
workflow for the 10-08 nvgpucomp64 crash was never finished (session ended); the 328 KB Lighting permutation is now in
the disk cache, so stepping outside the Vilemyr Inn may crash again - watch for it.

## 2026-10-14 BACK ON: NR-v0.9.51 + DLAA + XeFG 2x, ReShade OFF (PICTA only; launch owed)
User: "we still wanted DLSS5"; picks "Frame gen, ReShade off" + download 0.9.51. KEY FINDING (guide 192945 v1.2, 10-06):
CS frame generation + ReShade = FG stops after a few minutes and fps collapses until restart -> almost certainly the
unexplained S6 "half-speed GPU state" (from ~2 min into play). So FG lanes run WITHOUT ReShade.
Built mod `Authoria - dlss-unlocked 0.9.51 (OptiScaler NR)` (above the 0.9.32 one, which stays '-' as rollback):
winmm.dll = package dxgi.dll UNPATCHED (zip sha256 8bc5ae65...97514 = GitHub digest; MV-scale patch moot at DLAA),
genuine dlssnr 310.8, OptiScaler\nvngx_dlss.dll = byte copy of Bottled 1.0.11's 310.9.1 (the old copy was stale),
OptiScaler.ini = package 0.9.51 + all 29 lane keys, WorkingScale 1.0 (DLAA; model at 4K, ~8 ms). Package diff 0.9.32->0.9.51:
only dxgi.dll + ini changed (new DlssNr DenoiseFirst* keys, default off; XeMFG keys). PICTA modlist: ReShade DLL, lane
preset, Northman, ReShade Before UI all '-'. SettingsUser.json frameGenerationMode 0 -> 1 (SHARED: Preset Studio also has the
Upscaling runtime AND ReShade on -> FG + ReShade there; told the user). Builder scratchpad dlssu_tools\build_051.py; backups
`_backups\2026-10-14 - DLSS5 NR 0.9.51 frame gen on ReShade off`; zip archived to D:\1. MOD STUFF\1. SKYRIM FILES.
After launch read C:\1. AUTHORIA\logs\OptiScaler.log (DLSS w/Dx12 feature, DLSS-NR after SR, XeFG swapchain) + CS log.

## 2026-10-14 RESULT: 0.9.51 NR "basically imperceptible", ~40 fps -> DROPPED for PureDark
Log: NR after SR on linear-HDR DLAA output at 3840 (~8 ms), XeFG running. User: "so reshade wasn't the cause" (of the
fps collapse) and "the ONLY time NR showed up a way I liked it was with puredarks". Next lane = PureDark Build 20 -
see [[upscaler-b14h2-install-20260902]] section "Build 20".
