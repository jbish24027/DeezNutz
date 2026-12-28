---
name: sh2-115-grafting-breaks-effects11
description: "HARD: Silent Horizons 2 v1.15 is INCOMPATIBLE with Community Shaders Effects 11 - its shader grafting pragmas are baked into the encrypted .fx files and all 4 shaders fail to compile. Stay on 1.10. It is NOT fixable from enbfxcompiler.ini, which Effects 11 never reads."
metadata:
  type: project
---

Hit 2026-08-25, first launch of the PICTA EXPERIMENT profile, after I had updated the core
1.10 -> 1.15 earlier the same day. Self-inflicted.

**Symptom:** `ERROR: 4 effect(s) failed to compile` — enbbloom.fx, enbadaptation.fx,
enbeffect.fx, enbeffectpostpass.fx. Two signatures together:
`warning X3568: 'graft' : unknown pragma ignored`, then `error X3004 / X3000: undeclared
identifier` on obfuscated names (dOhpGpSb, u8wdNnmo, epSnZMgp, tkoYNaiH, eobXlr6t).

**CAUSE.** SH2 1.15's sole feature is **shader grafting**, and the `#pragma graft` directives
live inside its **encrypted** .fx/.fxh files. Effects 11 decrypts and compiles them with the
plain D3D compiler, which ignores the unknown pragma and then fails on every symbol the graft
would have injected. **Nothing in a preset can prevent this.**

**★ THE WRONG DIAGNOSIS, RECORDED SO IT IS NOT REPEATED.** I first blamed the core's
`enbfxcompiler.ini`, which in 1.15 gains `EnableShaderGrafting = true` where 1.10 has no such
key — and Soul Core ships its own copy without it, which looked like the explanation for why
the CS profile survived. **It is wrong. Effects 11 NEVER READS enbfxcompiler.ini.** Grepping
CommunityShaders.dll returns ZERO hits for `enbfxcompiler`, `EnableShaderGrafting`,
`RetryWithoutGrafingOnError`, `EnableFileRelativeInclude`, `AllowMissingIncludeFiles`,
`PreferNewestD3DCompiler` and `graft`. That file is an ENB Extender config; under Community
Shaders it is inert. Check what the RENDERER reads before blaming a config file.
(Soul Core also ships no KiSU/shader-core files of its own — only 3 preset includes — so it was
never masking anything. The CS profile simply had not been launched again after the update.)

**FIX: stay on SH2 1.10.** Both copies restored from
`_backups\2026-08-24 - SH2 core 1.10 to 1.15` and verified byte-identical.
Update BOTH `[NoDelete] Silent Horizons 2 - Data` (enabled, what Effects 11 reads) and
`Silent Horizons 2 - Shader Core` (the disabled Root Builder copy the other profiles use).
meta.ini set to version=1.10 / newestVersion=1.15 so MO2 still shows the update as available.

**★ DO NOT UPDATE THE SHADER CORE ON A COMMUNITY SHADERS PROFILE.** 1.15 buys this build
nothing — grafting is unusable under Effects 11 — and costs every shader. Applies to DEEZ CS
NUTZ identically. Only update it if the build ever moves to real ENBSeries.

Related: [[picta-swap-assessment]], [[cs-aio-build-update-traps]], [[effects11-menu-layout]].
