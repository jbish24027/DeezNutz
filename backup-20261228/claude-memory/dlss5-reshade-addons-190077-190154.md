---
name: dlss5-reshade-addons-190077-190154
description: Nexus 190077 "DLSS 5 - Skyrim SSE" and 190154 "DLSS5 reshade" are the same two ReShade add-ons (DX11 bridge + RenoDX NR post-pass) - no upscaler, no frame gen, they NEED an existing NGX D3D11 DLSS provider; NOT a PureDark replacement. Assessed 2026-09-02, verdict: do not switch
metadata:
  type: project
---

**What they are (verified by disassembly, 16-agent fan-out 2026-09-02):**
- `dlss5-dx11-bridge.addon64` (190077: 1.0.20; 190154: 1.0.14) - ReShade add-on that inline-patches whatever module exports `NVSDK_NGX_D3D11_CreateFeature/EvaluateFeature(_C)`, forwards/takes over the DLSS evaluate and mirrors it onto a private D3D12 NGX session so a D3D12-only NR pass can run. Its own DESCRIPTION export says so. With shipped defaults (`stage=3 mode=2 skip_game=1`) it REPLACES the game's DLAA evaluate once its D3D12 session is up.
- `renodx-dlss5-*.addon64` (190077: v2.5; 190154: v4.55) - "Generic experimental DLSS Neural Rendering post-pass" - Detours on nvngx D3D12 Create/Evaluate/Release + `slEvaluateFeature/slSetTag/slSetTagForFrame`; post-processes only Streamline features 0 (DLSS) and 0x3E9 (RR); passes 0x3E8 (DLSS-G) through untouched.
- Bundled NGX/Streamline DLLs are byte-identical to PureDark Build 13's (nvngx_dlss/dlssg/dlssnr 310.8.0, sl.* 2.13). 190154's `nvngx_dlssnr.dll` is the HashMismatch RenoDX patch and it bundles an unsigned ReShade 6.8.0.2155 dxgi.dll.
- NR knobs = the same snippet keys PureDark drives (Preset/Style/Intensity/LocalTone/LocalStructure/SkinStructure/AutoMask/UICorrection); the only extra, "Enable Upscaling", runs NR at half res = quality loss, not a capability.

**Why NOT on this stack:** no frame generation at all (zero DLSS-G strings/feature-id handling); the bridge has nothing to hook without a D3D11 NGX DLSS provider - on the CS profiles that provider IS PureDark (CS Upscaling was removed 08-29). Removing PureDark = no DLAA, no DLSS-G/MFG. Stacking on PureDark = both add-ons DO load (ReShade 6.7.3.2148 accepts API 1..18, both request 18 - the page's "needs 6.8.0" is not encoded in the binaries), the bridge hooks PDPerfPlugin.dll's own NGX exports and copies a second DLAA+NR result over PureDark's output, then PureDark runs NR again: double NR, a second 165 MB snippet, a cross-device fence wait in front of the FG proxy, renodx HDR codec armed by PureDark's IsHDR=1 flag. Only coherent "switch" (restore CS Upscaling from `_backups/2026-08-29 - CS Upscaling removed for PureDark/`, drop PureDark, use FSR3 FG) trades DLSS-G for FSR3 and is untested by the author.

**190154** (JET654, "DynamicShaderFrameGen") also has an open-source SKSE plugin doing FSR 3.1 FG + DLSS/DLAA - its page says "not compatible with other frame-generation/upscaler plugins (SkyrimUpscaler...) - use one at a time". Assessed 08-31: don't install.

Related: [[upscaler-build13-nr-artifacts]], [[cs-puredark-dlss-upscaling-wrong-size]]

**UPDATE 2026-09-17:** 190154's v1.0 main file is now the standalone SKSE plugin with NR built in (no ReShade add-ons). The user asked to switch; it is staged and assessed in [[dsfg-190154-switch-staged-20260917]] - the 08-31 'don't install' verdict no longer applies to that file.
