---
name: upscaler-build13-nr-artifacts
description: Skyrim Upscaler AIO Build 13 - Hotfix2 breaks rendering on this rig (NR dll mismatch); stay on Hotfix1, never clean-reinstall
metadata:
  type: project
---

Skyrim Upscaler AIO Build 13 (PureDark, Patreon) is the live upscaler+framegen in the CS profiles.
DLL is renamed to `SkyrimUpscalerNew.dll` so Community Shaders does not hard-detect it. Menu is **F6** (`mToggleMenu = 577`), framegen toggle **F3** (574).

**HARD: Hotfix2 is BROKEN on this rig - do not install it.** Tried 2026-08-31, reverted the same hour: it gave a blown-out, posterized, cyan/magenta main menu. `SkyrimUpscaler.log` shows why - Hotfix1 allocates 3 shared textures / 4 `DX12 OpenSharedHandle`, Hotfix2 allocates 4 / 6. Hotfix2's PDPerfPlugin creates an EXTRA NR output share pair, and the `nvngx_dlssnr.dll` / `sl.dlss_nr.dll` installed here came from PureDark's separate patched-NR post built against **Hotfix1**, so they do not match its layout. Only revisit Hotfix2 alongside a matching patched-NR pair. Its dll is parked at `_backups/2026-08-31 - Upscaler Build13 Hotfix1 pre-Hotfix2/PDPerfPlugin.dll.HOTFIX2-DO-NOT-USE`.

**Build 14 (2026-09-01) — ASSESSED, NOT INSTALLED, nothing in it reaches this rig.** Changelog: (1) unlocked DLSS MFG for RTX **40** series via the RTX40MFG-Unlock project, (2) support for a **second GPU** to run FrameGen and/or DLSS NR. This rig is a single RTX 5090 — MFG was never locked, and there is no GPU2. Hash-diff of all 24 files vs Build 13: only 4 differ (`SkyrimUpscaler.dll` 14054912->13928448, `SkyrimUpscaler.ini` 6278->6636, `PDPerfPlugin.dll` 721920->789504, `nvngx_dlssnr.dll` same size / different hash); the other 20 are byte-identical.

Build 14 details worth keeping:
- It **bundles** `nvngx_dlssnr.dll` — the RenoDX-discord community patch "that works for RTX 20/30/40/50". That copy is Authenticode **HashMismatch**; the one installed here is **Valid** (genuine NVIDIA). The patch exists so RTX 20/30/40 can run NR at all, so on a 5090 the Valid copy is the correct one to keep either way.
- Build 14's plugin has **zero** references to `sl.dlss_nr.dll` (it loads nvngx_dlssnr directly), so the separate-NR-post fragility above only applies to Build 13.
- New ini keys `mAdapterName` / `mDLSSNRAdapterName` (multi-GPU). PureDark ships the ini with **his own** `mAdapterName = NVIDIA GeForce RTX 4070 Ti` — never copy his ini over a tuned one.
- New NR option "NR Before Upscaling" (NR at render res pre-upscale vs on the upscaled result at Present). Moot at DLAA.
- NR strength ranges widened 0.0-1.0 -> 0.0-2.0 (skin -1.0-2.0).
- ReShade requirement: "anything newer than 6.6.2". Installed here is 6.7.3.2148.
- String-diff of both changed DLLs found **nothing** touching the present/resolution path beyond the multi-GPU present rework — Build 14 does **not** fix the wrong-size DLSS-upscaling bug (see [[cs-puredark-dlss-upscaling-wrong-size]]).

**Hotfix2 is a ONE-FILE delta over Hotfix1.** Only `UpscalerBasePlugin/PDPerfPlugin.dll` differs (721,920 -> 727,040 bytes); all 21 other files, `SkyrimUpscaler.dll` included, are byte-identical. Hotfix2's build adds the strings `DLSSNR: missing output share pair for immediate evaluate.`, `d3d12Interop.m_D3D11NROutput`, `nrDepthSrcWrapper` - the "DLSS NR without DLSS FG" path.

**HARD: never clean-reinstall this mod.** `UpscalerBasePlugin/nvngx_dlssnr.dll` (165 MB) and `Streamline/sl.dlss_nr.dll` come from PureDark's SEPARATE patched-NR post and are in NO hotfix zip. A clean install deletes them and NR stops loading. Update by swapping only the differing file.

**NORMAL log lines, not faults:** `SL not initialised or DLSSG not available.` (printed once before slInit completes) and ReShade's `IDXGIFactory::CreateSwapChain failed with error code E_FAIL` on the first DX12-queue attempt (BufferCount 6, Flags 0x42) followed by the D3D11 3-buffer chain that ReShade attaches to - both appear in the good-state 08-29/08-30 logs too. The upscaler registers itself as a ReShade add-on (`Registered add-on "Skyrim Upscaler AIO Build"`). Streamline's own log can be enabled with `UpscalerBasePlugin/Streamline/sl.interposer.json` (`{"showConsole":false,"logLevel":1,"logPath":"..."}`) - placed 2026-09-01.

**DLSS NR runs half-initialized on this rig** even though it "succeeds". Every session `SkyrimUpscaler.log` shows:
`DLSSNR snippet GetCapabilityParameters = 0xbad00007 FAIL_NotInitialized` and
`NGX_DLSSNR_GET_SCALING_RATIO = 0xbad0000c ratio=0.0000`, then NR is created anyway at ratio 1.0.
Rig is an RTX 5090 at 3840x2160 DLAA (`mQualityLevel = 5`), DLSS FG (`mFrameGenType = 2`) with Dynamic MFG.

Four NR keys are ON that ship OFF by default: `mEnableDLSSNR`, `mDLSSNRStyle = 2`, `mDLSSNRUseAutoMask`, `mDLSSNRUICorrection`. AutoMask builds a per-frame skin mask around the character; UICorrection reconstructs the UI. Those two map onto the reported "warped halo around the character" and "floating subtitles".

PureDark's own rules: get DLSS FG working BEFORE enabling DLSS NR, and **DLSS FG does not need the HUD Fix** - `mEnableHUDFix` on is what kills the ReShade menu. ReShade IS in this stack (mod `Reshade - DLL`, ROOT/dxgi.dll).

Live ini: `mods/Skyrim Upscaler AIO Build 13/SKSE/Plugins/SkyrimUpscaler.ini` - MO2 writes it in place, it never lands in overwrite. Log: `Documents/My Games/Skyrim Special Edition/SKSE/SkyrimUpscaler.log`.

Related: [[cs-aio-build-update-traps]], [[refraction-shimmers-under-cs-upscaling]], [[fomod-install-diff-check]]
