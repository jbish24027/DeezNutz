---
name: cs-puredark-dlss-upscaling-wrong-size
description: "On the Community Shaders profiles, PureDark DLSS upscaling (mQualityLevel != 5) presents a small un-upscaled image in the top-left corner - DLAA is the only working setting"
metadata: 
  node_type: memory
  type: project
  originSessionId: d6732ee6-3db0-4c52-9f0f-657f3b161dbb
  modified: 2026-10-29T16:00:54.148Z
---

**HARD: on the Community Shaders profiles, `mQualityLevel` must stay `5` (Native/DLAA).** Any upscaling quality level renders the game at DLSS's internal resolution and presents it **un-upscaled in the top-left corner** of the 3840x2160 window. Proven 2026-09-01 at Quality (2560x1440 = exactly 0.667 on both axes).

**It is NOT frame generation.** Reproduced with `mEnableFrameGeneration` both true and false.

**It is NOT the proxy swapchain.** `SkyrimUpscaler.log` logs `created proxy SwapChain : 2560 x 1440` in Quality mode, but disassembly shows that is correct: `hk_IDXGIFactory_CreateSwapChain` (RVA 0x1f31e0) prints width/height from the plugin object's **render-size** fields (+0x2c/+0x30), not the swapchain desc. `UpdateTargetSize` (RVA 0x1efd90) writes display size to +0x24/+0x28 and target size to +0x34/+0x38. Only Format/BufferCount come from the desc.

**DLSS itself initialises correctly** — the log shows `Creating DLSS instance: (2560 x 1440) -> (3840 x 2160)` and `NGX_D3D11_CREATE_DLSS_EXT = Success`. Nothing downstream stretches it back.

**The init-order theory was TESTED AND DISPROVEN.** The mechanism is that the upscaler shrinks the render via Skyrim's own dynamic resolution (`DRS::GetGameSettings`, game setting `bEnableAutoDynamicResolution:Display`) and DLSS is supposed to blit it back full-size. That key was absent from SkyrimPrefs.ini, so DRS only got forced on ~116s into the session, long after Community Shaders sized its render targets at `Renderer::InitD3D`. Adding `bEnableAutoDynamicResolution =1` under `[Display]` **did** take effect (the log stops printing `Forcing DynamicResolution on.`, because the plugin skips forcing when it is already true) and the corner image **still happened**. So init order is not the cause.

**Most likely remaining cause (unproven):** Community Shaders' deferred pipeline does not composite a dynamic-resolution sub-rect. CS's own upscale shaders (`UpscaleVS.hlsl`, `DepthRefractionUpscalePS.hlsl`, `UnderwaterMaskUpscalePS.hlsl`, plus `Upscaling.ini`) were removed on 2026-08-29 to hand upscaling to PureDark, and CS logs `Upscaling.ini failed to load, feature disabled` plus `dynRes ratio 1.000x1.000, upscale scale 1.000x1.000` — i.e. CS believes there is no dynamic resolution and composites at 1.0 over a 0.667 render. The removed files are intact in `_backups\2026-08-29 - CS Upscaling removed for PureDark\`.

**GOTCHA - the mip bias persists.** A Quality-mode run sets `mMipLodBias` to `-0.584962` (`MIP LOD Bias changed from 0 to -0.5849624, recreating samplers`) and it stays in the ini after reverting to DLAA. That value is wrong at native and makes textures over-sharpen and shimmer. **Always reset `mMipLodBias = 0.000000` when going back to `mQualityLevel = 5`**, even with `mUseOptimalMipLodBias = true`.

**Consequence:** these profiles run native 4K only, so framerate must be bought elsewhere ([[authoria-framerate-levers]]). The alternative - restoring CS's own upscaler and dropping PureDark - is rejected because CS ships **no** DLSS Neural Reconstruction (only NRD/REBLUR, a denoiser for its own SSGI/SSR), and PureDark cannot be loaded NR-only: `"Enable Upscaling"` is a runtime UI toggle with no ini key, and the plugin installs `UpscalerHooks::D3D11CreateDeviceAndSwapChain_Hook` unconditionally at load. CS installs its own separate `hk_D3D11CreateDeviceAndSwapChainUpscaling` and branches its whole pipeline on it - two owners of swapchain creation, which is exactly what CS blacklists PureDark to prevent.

Related: [[upscaler-build13-nr-artifacts]], [[authoria-machine-instability-14900k]]

**RECURRED 2026-10-15 on PICTA with Build 20 (1.20.15).** The user's in-game F6 overlay change at 16:01 on 10-14 left
`mQualityLevel = 1` in the B20 ini; it did not apply live (that session logged quality=5 native to the end) but the next
launch (10-15 04:12) read it: log `quality=1 render=2227x1252 display=3840x2160`, main menu drawn in the top-left 58% of the
4K window, black below with the UI particles over the whole window (user: "wtf"). `mMipLodBias` had drifted to -0.785875
(= log2 of 2227/3840). Fixed with the game and MO2 closed: quality back to 5, mip bias back to 0.000000; backup in
`_backups6-10-15 - Upscaler B20 quality back to DLAA`. Lesson: after ANY overlay fiddling, read the two keys before
the next launch - an overlay change lands in the ini immediately and bites one launch later.

**RECURRED 2026-10-29 (top-left QUARTER, render 1920x1080).** Cause: the 10:36 "dynmfg" edit (mEnableDynamicMFG false) dropped
the BOM-prefixed `[Settings]` header on line 1, so B20 found no settings and APPENDED a default [Settings] block (quality 0 =
Performance, mip -1.0). Fixed 10-29: restored from `.bak-dynmfg-20261029` + DynamicMFG false; broken file kept as
`.bak-quarterscreen-20261029`. **Any script edit of SkyrimUpscaler.ini must keep line 1 = BOM + `[Settings]`; verify there is
exactly one [Settings] and mQualityLevel = 5 afterwards.**

