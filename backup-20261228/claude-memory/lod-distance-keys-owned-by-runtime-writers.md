---
name: lod-distance-keys-owned-by-runtime-writers
description: "HARD-WON 2026-09-26: in the PBR profile the object-LOD distance keys in SkyrimPrefs.ini (fBlockLevel0Distance, fBlockLevel1Distance, fBlockMaximumDistance, fSplitDistanceMult, fTreeLoadDistance) are rewritten at runtime by the DynDOLOD Settings Loader (MCM\Settings\DynDOLOD.ini) and by SSE FPS Stabilizer (ten [Level] blocks); iNumFocusShadow is forced by Community Shaders. Editing SkyrimPrefs for these is a no-op; the prefs file only shows the last written state"
metadata:
  node_type: memory
  type: project
  originSessionId: 44b7cfb5-b3c6-4d20-af39-2729433b285f
---

**Found 2026-09-26 by the fps investigation (verified from Papyrus logs and the Stabilizer ini).** SkyrimPrefs.ini read
fBlockLevel0Distance=10000 / fBlockLevel1Distance=350000 / fBlockMaximumDistance=250000, which looks inverted, but:
- `mods\Authoria - MCM and INI Settings\MCM\Settings\DynDOLOD.ini` (DynDOLOD Settings Loader, SHESON_DynDOLOD_MCM.pex Load())
  pushes Utility.SetINIfloat one second after every save load: fBlockLevel0Distance 62048, fBlockLevel1Distance 100975,
  fSplitDistanceMult 1.5 and more ("Settings applied!" in Papyrus.N.log every session).
- `mods\Authoria - MCM and INI Settings\SKSE\Plugins\SSEFpsStabilizer.ini` (SSE FPS Stabilizer 1.1.12, TargetFps 60,
  BackDownWait 1 s) rewrites fBlockLevel0Distance between 40000 and lower values across ten [Level] blocks as fps
  falls; at a 22 fps floor it sits at the bottom level, which is what SkyrimPrefs ends up recording.
- iNumFocusShadow: Community Shaders sets it at render-target creation (src/Hooks.cpp), so the prefs value is moot.
- Grass ini keys are overridden by NGIO GrassControl.ini (100000 / fade 0 / min size 40 / cache-only).

**Why:** every earlier plan that "fixed" these in SkyrimPrefs changed nothing; the prefs file is a mirror, not a source.
**How to apply:** to change LOD distances edit MCM\Settings\DynDOLOD.ini AND every [Level] block of the winning
SSEFpsStabilizer.ini (or disable the Stabilizer); uLargeRefLODGridSize (SkyrimPrefs [General]) has no runtime writer and
is the one prefs LOD lever that works (11 = Ultra; 9 = High; never 5 with DynDOLOD large-ref workarounds on).
Related: [[grass-lod-generation-project-20260926]], [[interior-shadow-detail-inumfocusshadow]], [[grass-dense-far-plan-20260924]].
