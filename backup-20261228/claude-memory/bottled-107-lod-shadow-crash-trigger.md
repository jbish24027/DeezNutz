---
name: bottled-107-lod-shadow-crash-trigger
description: "The two nvgpucomp64.dll game crashes (2026-10-08, 10-11) both came 1-3 s after Bottled 1.0.7's terrain-shadows 'LOD shadow capture' (default ON, author-admitted buggy); that crash type never existed before 1.0.7 and the feature is absent from the 1.0.11 DLL - user's diagnosis is software, not hardware"
metadata:
  node_type: memory
  type: project
  originSessionId: e4556cce-f5d1-44c7-8bc9-e39b38c252f1
  modified: 2026-10-12T09:41:37.340Z
---

**User's diagnosis (2026-10-12): "i don't think we are crashing from my specs. it's almost certainly something else we did."**
Their call leads ([[never-override-user-diagnosis]]); my hardware concern ([[authoria-machine-instability-14900k]]) was stated once.

**What the timeline shows.** Of 22 CrashLoggerSSE logs since August, the only two in NVIDIA's shader compiler are 2026-10-08 and
2026-10-11. Bottled Shaders 1.0.7 was installed 2026-10-06 and introduced the Terrain Shadows "LOD shadow capture" (distant LOD
shadows captured from the water reflection cubemap via draw hooks; `EnableLODShadow = true` by default in the 1.0.7 source; the
author's 1.0.8 note: "LOD shadows off by default, kind of buggy at the moment"). Both crash logs show a capture seconds before
the crash: 10-08 captures at 04:55:09 / :19 / :27.8 with the crash at 04:55:27 (right after a 15.9 s LANDSCAPE_SEAMS Lighting
compile); 10-11 "LOD shadows: active" 15:02:50, capture 1 at 15:02:52, crash 15:02:53. The 1.0.11 DLL contains zero LOD-shadow
strings (1.0.7 had 32) and LODShadowCapture.hlsl is gone - the feature was removed upstream, so the 2026-10-12 update to 1.0.11
removes this trigger without any setting.

**How to apply:** if 1.0.11 still crashes in the compiler, the next software candidate is Landscape Seams (user chose it ON
10-06; a define that creates extra Lighting permutations) - propose turning it OFF as the A/B, do not just do it. Keep the
compile-thread trim (16/4) either way. Check the first 1.0.11 log for "Invalid settings for Terrain Shadows" (its 1.0.7
block had only EnableTerrainShadow). Related: [[bottled-shaders-switch-20260924]], [[picta-lane-profile-and-shipped-rebuild-20260930]].
