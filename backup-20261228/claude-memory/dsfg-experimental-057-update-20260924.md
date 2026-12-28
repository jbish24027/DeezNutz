---
name: dsfg-experimental-057-update-20260924
description: "DynamicShaderFrameGen updated in place to the Experimental branch (plugin DLL 0.57, file 809721) on 2026-09-24 - 0.48 parked as a one-file rollback, genuine signed NR dll KEPT, full 35-key ini for FSR3 2x + NR chained; the MFG root file is DLSSG-Transfusion and must stay disabled (dinput8 proxy collision); author's DisplayTweaks ini not applied; known 4K edge-blur"
metadata:
  node_type: memory
  type: project
  originSessionId: 44b7cfb5-b3c6-4d20-af39-2729433b285f
  modified: 2026-09-24T21:54:51.884Z
---

Mod `DynamicShaderFrameGen - FSR3 FG and DLSS5 NR` (PBR profile only). Only three payload files differ
between v1.0 (803620) and the Experimental branch (809721): `DynamicShaderFrameGen.dll` 0.48 -> 0.57
(md5 382d763c...; the old one parked beside it as `.v0.48-20260911`), the ini, and
`NeuralRendering/CopyDepthGuideCS.hlsl` (scale-aware). All Streamline / FidelityFX DLLs byte-identical.
The archive's `nvngx_dlssnr.dll` is the SAME HashMismatch build as v1.0 - the genuine Valid copy
(md5 5b944399...) was kept; a whole-folder reinstall would lose it. Backups `_backups\2026-09-24 - DSFG exp update`.

**The shipped ini is the author's test bench** (Provider 1 DLSS-G, 4x, QualityMode 1, PixelProbe on,
"THIS RUN: DLSSG + 4x"). Kept as `.shipped-exp-20260922`. The live ini is a hand-written full 35-key file
(the 0.57 DLL reads exactly 35 keys; 12 are new since 0.48 and MUST be stated - `NRAllowWithFrameGen=1`
above all, or NR is suppressed whenever FG runs): Provider 0 (FSR3 2x; DLSS-G flickers at boot on RTX 50
and the author says stay at 2x at 4K), QualityMode 0 + RenderResolutionScale 1.00 (native - any
upscaling level on the CS profiles draws a small image top-left), DLSSGFramesToGenerate 1,
MFGMaxFramesOverride 0, PixelProbe 0, ForceBackBufferCopy 1 (readme: 0 freezes the picture),
MvecScaleOverride 1.00, InteropFenceWait 1, FenceWaitBusy 0 (the faster Sep-11 wait; set 1 only if
Present freezes), NR on: intensity 2.0 / tone 0.75 / structure 0.9 / skin 1.03 / style 2 / auto mask /
UI correction / render scale 1.00 (= the accepted PureDark NR look; 0.75 is the author's perf sweet
spot), NRLayers 1, FpsOverlay 1, ToggleKey 0xC7 (Home). In-game Save rewrites all 35 keys and drops
comments - back the ini up before any Save.

**Known from the author:** this branch has a 4K camera-turn edge blur he has not fixed
(`clipToPrevClip[3].w = 1.003906`), the archive is labelled "2K usable". The "clean" DLL still carries
the XRAY/PIXEL/watchdog probe strings and writes timestamped logs + `DynamicShaderFrameGen.watchdog.log`
+ `DynamicShaderFrameGen-NGX\nvngx_dlssnr.log`. The 0.57 DLL treats ANY loaded dinput8.dll as an "MFG
unlocker" - xSHADOWMANx's proxy trips that; harmless while MFGMaxFramesOverride is 0.

**MFG Game Root File (810039) = DLSSG-Transfusion 1.4.1** (`Root/dinput8.dll` + json forcing 6x): an
RTX 40 kernel-retargeting unlocker that Detours the Streamline interposer and NGX. Staged as a disabled
Root Builder mod in all six profiles. It is mutually exclusive with the game root's existing dinput8.dll
proxy (xSHADOWMANx DLL Loader - both chain to System32, neither looks for a renamed original), dead
weight on FSR3 (the author's own ini says so), and 6x smears at 4K. Do not enable. (That loader currently
loads nothing - no Plugins\Sumwunn\*.dll anywhere - so it is not load-bearing either.)

**Author's optional SSE Display Tweaks ini (804392) NOT applied:** 14 keys differ from the tuned copy, 9
are pacing (VSync on / tearing off / MaxFrameLatency 1 / 300 caps) with no rationale; it is his 2K/165 Hz
test config, and the plugin owns the flip cap through Reflex. The tuned copy (VSync off, tearing on)
stays. An A/B, if ever wanted, changes only EnableVSync / EnableTearing / MaxFrameLatency.

First launch still owed: read DynamicShaderFrameGen.log BEFORE any relaunch - success =
`[DLSSNR] initialized version=310.8.0.0`, `FPS probe: real=X | FSR3 2x`, `D3D12 proxy active`;
failure = `status=parameter-allocation-failed`, `Feature 18 create failed 0xBAD00002`, a collapsing
`FPS probe real=`. Rollback = rename the parked 0.48 DLL back (and the `.v0.48` shader).

Related: [[dsfg-190154-switch-staged-20260917]], [[bottled-shaders-switch-20260924]], [[upscaler-b14h2-install-20260902]].

**Launch 1 (2026-09-25 15:02) = GPU TDR on the loading screen, not a crash of the plugin.** Watchdog: render thread
stuck in the D3D12 Present from 15:02:47, picture frozen, black at 15:02:51, nvlddmkm 153 'Resetting TDR' at
15:02:56.9, device removed -> every plugin that touched the device afterwards failed (CS 'Failed to create pixel
shader' x hundreds, NR 'BeginD3D12 failed', Detection Meter null-deref at DataLoaded = the crash log's face). The
CPU was pegged by CS's 30-thread first-launch compile (real fps 3.2 at that second). The ini was on
`FenceWaitBusy=0` (queue-side d3d11Context->Wait); the AUTHOR'S shipped note: mode 0 'can stall the D3D11 QUEUE if
the fence is never signalled', mode 1 (CPU poll) 'can only drop a frame' at ~8% base fps. Set to 1 on 2026-09-25
(backup `_backups\2026-09-25 - DSFG fence mode after launch-1 TDR\`). Escalation order if it freezes again:
NeuralRenderingEnabled=0 -> ReShade off (it hooks the FG D3D12 device, queues and swap chain - ReShade.log) ->
FrameGeneration=0. Read ReShade.log in `mods\Reshade - DLL\ROOT\` (Root Builder syncs it back there).
HRESULT 0x88760870 = D3DERR_DEVICEREMOVED. The WER LiveKernelEvent/BlueScreen floods in the Application log are
periodic re-uploads of old reports, not new faults - check LiveKernelReports/ and Minidump/ mtimes instead.

**09-26 14:20:** NRRenderScale 1.00 -> 0.75 applied in the DSFG mod ini (backup .bak-nr075-20260926) after launch 7 measured a steady 22 real fps in the open at native 4K; the user found NR at 1.00 looked good, so revert if 0.75 shows.

**09-26 15:55 LESSON:** NRRenderScale is NOT a render-resolution lever. At 0.75 the game still rendered native 4K (Render scale 1.000) while NR ran with 2880x1620 guides plus a 3840x2160 copy path, and real fps FELL from a 22 floor to 15-18. Reverted to 1.00. Upscaling stays off (QualityMode 0 / RenderResolutionScale 1.00): the ini notes record that any DLSS level draws a small image top-left on the CS profiles. The only NR lever left is NeuralRenderingEnabled itself.

**09-26 16:42:** FenceWaitBusy back to 0 (backup .bak-perf-20260926): the watchdog shows the render thread in the CPU poll 80-95 percent of the time in every session, the author documents 8.4-9.9 ms per frame for mode 1 at 2K, and the 09-25 TDR happened during the first-launch shader compile storm (CS disk caches now valid). If a loading screen freezes again: back to 1, then NR off, then ReShade off.

**09-27:** FenceWaitBusy=0 measured: silent p50/p90 12/25 ms (mode 1: 15-20/36-40), real fps floor 22 -> 34-35 together with the grass atlas mips; no NR skips or present errors in the log. A flicker was reported the same session; not attributable from logs. Keep 0 unless the flicker survives the ReShade/skylighting reverts.

**09-27 RULE: FenceWaitBusy must stay 1 while Neural Rendering is on.** Mode 0 (queue-side wait) ran one session at +13 real fps but produced an occasional full white frame on the main menu and in play (a frame presented before the NR/FG work had written it); the author's docs have no targeted fix. Reverted to 1 (backup .bak-flash-revert-20260927). Mode 0 is only an option with NR off.
