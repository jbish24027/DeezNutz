---
name: cs-auto-hdr-overrides-saved-setting
description: "Community Shaders silently auto-enables HDR10 output over a saved enableHDR:false, washing out SDR-authored ENB presets"
metadata: 
  node_type: memory
  type: project
  originSessionId: 72e75d16-bbcb-4543-974d-348e2dfb39de
  modified: 2026-08-11T10:21:18.321Z
---

Community Shaders runs its own HDR auto-detection at `SetupResources` and will turn HDR10 output ON even when the saved settings say `"enableHDR": false`. The gate is `hdrAutoDetected`, not `enableHDR` — while `hdrAutoDetected` is `false`, detection re-runs every launch and re-enables HDR. Diagnosed 2026-08-11 on profile DEEZ CS NUTZ.

**Why:** the AUTHORIA CS lane (Effects 11 + Silent Horizons 2 Shader Core + Soul Core) is an SDR-authored ENB preset chain. With CS output in HDR10 the grade is fed to a display-mapping stage it was never built against, and every capture is PQ/BT.2020 read as sRGB.

**How to apply:** the symptom is a flat, milky, desaturated frame with no white point — NOT a hue cast (mean R/G/B stay within ~3 of each other). Confirm by measuring a screenshot: luminance P99 stuck near code 130/255 and median saturation ~0.10. Decode through the PQ curve — code 130 = 101.7 nits, code 47 = 1.9 nits — a clean PQ signature. `CS_*.png` captures come out 16-bit RGB when the HDR path is live. In `CommunityShaders.log` look for `[HDR] Auto-configured HDR based on display: enabled` followed by `[DX12SwapChain] Set color space to HDR10 (PQ/BT.2020)`; a healthy SDR run stops at `Set color space to SDR (sRGB)`.

Fix applied: partial `"HDR Display"` block in `overwrite/SKSE/Plugins/CommunityShaders/SettingsUser.json` setting `enableHDR:false` + `hdrAutoDetected:true`. Partial blocks merge over `SettingsDefault.json` — the pre-existing `Menu` block carried only 2 of ~20 keys, which is what proves the merge works. Write it with NO BOM and LF endings. Backup of the 77-byte original: `SettingsUser.json.bak-pre-sdr-20260811`.

Windows HDR being ON for the display is the upstream trigger — turn it off while tuning an SDR preset or CS can keep re-detecting it. Related: [[nat-weather-swap-assessment]], [[oes-ng-cosave-authoritative]] (same no-BOM rule).
