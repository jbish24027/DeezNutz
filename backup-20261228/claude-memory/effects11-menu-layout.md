---
name: effects11-menu-layout
description: "How the Effects 11 (CS ENB emulation) in-game menu is laid out and what it can/cannot save - two columns, left = ini categories (Main/Weather/Debug tabs), right = per-shader-file trees with raw '|-'/'|::' row labels; NO [VEGETATION]/[OBJECT]/[GRASS] sections; only 'Save & Apply' writes to disk (Data-folder preset copies)"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 00fc459b-2e84-4971-ae41-9a71847c60f7
  modified: 2026-08-17T09:09:41.829Z
---

Read from the CS source (src/Features/Effects11/MenuManager.cpp, EffectManager.cpp, ExtendedEffect.cpp, ENBExtender.cpp, Effects11.cpp) on 2026-08-17.

**Layout.** The Effects 11 panel is a two-column ImGui table. LEFT column ("Settings", fixed 400 px): buttons (Save & Apply, ...), then tabs **Main / Weather / Debug** with the enbseries.ini-style categories (BLOOM, ENVIRONMENT, SKY, PARTICLE, RAIN, FIRE, VOLUMETRICRAYS, PROCEDURALSUN, ...). Time-of-day settings (e.g. BLOOM AmountDawn..InteriorNight) are on the Weather tab, with an IgnoreWeatherSystem checkbox per category. RIGHT column ("Effects", stretch): first the merged top-level technique dropdowns, then one tree per compiled shader file named literally **enbbloom.fx, enblens.fx, enbadaptation.fx, enbeffect.fx, enbeffectpostpass.fx**; inside, groups follow the dot path of the UIName (e.g. "Bloom", "Bloom Blending", "Tonemap", "CG" > "HDR"/"AGIS"/"KiSuite"/"LUTs") and rows keep the raw label incl. prefix, e.g. **"|- Day - Intensity"**, **"|:: Enable Linear Blending"** ("|::" = static/define, changing it recompiles). Rows for a period only matter while that period is active (Day at gamehour 12). **If the CS window is narrow the right column is pushed off-screen — the user only saw the left column and concluded the shader controls did not exist (2026-08-17).**

**What Effects 11 does NOT have.** No `[VEGETATION]`, `[OBJECT]`, `[GRASS]`, `[SKYLIGHTING]`... The Root enbseries.ini blocks for those are inert. Sections it registers: ENVIRONMENT, SKY, GAMEVOLUMETRICRAYS, LIGHTSPRITE, PARTICLE, EFFECT, VOLUMETRICRAYS, RAIN, FIRE, PROCEDURALSUN, SUNGLARE, VOLUMETRICFOG, GLOBAL, plus [BLOOM] Amount* via the bloom effect.

**Saving.** Only the "Save & Apply" button writes: SettingManager.Save() + EffectManager.Save() -> the loaded preset's ini files. In this instance the loaded preset is the DATA-folder copy (`mods\[NoDelete] Soul Core ENB - Data\enbseries*.ini` and `enbseries\*.fx.ini`, last written 2026-08-16 12:16); the `[NoDelete] Soul Core ENB\Root` copies are older (08-10) and untouched. Menu edits without Save & Apply vanish on exit (verified 2026-08-17: two sessions of edits, zero files written). CS's own settings file is `overwrite\SKSE\Plugins\CommunityShaders\SettingsUser.json`.

Related: [[cs-flora-color-investigation]], [[cs-auto-hdr-overrides-saved-setting]]
