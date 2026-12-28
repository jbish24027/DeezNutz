---
name: refraction-shimmers-under-cs-upscaling
description: "Soul gems 'vibrating' (2026-08-16) = Crystalline Soul Gems refraction shell + CS DLSS/FSR-FG; CS upsamples the refraction-normals buffer per frame with no temporal accumulation, so ANY SLSF1_Refraction shape shimmers under CS upscaling"
metadata: 
  node_type: memory
  type: project
  originSessionId: 13618f27-9400-44ee-bd90-11c4ad2c5fcd
  modified: 2026-08-16T17:01:38.350Z
---

Reported 2026-08-16: JK's Dragonsreach static soul gems (XJKDragonsSoulGem* STATs, JK's Dragonsreach.esp) looked like they were vibrating / doubled in game.

**Facts pulled from files (not theory):**
- Mesh winner for every `meshes\clutter\soulgem\*.nif` is mod `Crystalline Soul Gems` (Nexus 144743, installed v1.0.1). Each of its 17 gem meshes = one MultiLayer-Parallax crystal shape + a second shape (`*:11` / `*:20` / `*:9`) with `SF1 Refraction`, refraction strength 0.65. Vanilla soul gem meshes have NO refraction shape (one env-mapped shape + glow-pulse controllers). No animation controllers on the empty meshes; STAT refs, no physics; no stacked refs; nearest havok'd gem is a filled petty gem 32 units away.
- Session render config: game TAA off (`bUseTAA=0`), CS 1.8.0 Upscaling ON: `upscaleMethod 3` = DLSS, `qualityMode 1` = Quality (log: screen 3840x2160, render 2560x1440), `frameGenerationMode 1` = FSR Frame Generation ON ("Frame Generation enabled, using D3D12 proxy"). Settings file: `overwrite/SKSE/Plugins/CommunityShaders/SettingsUser.json`; log: `Documents/My Games/Skyrim Special Edition/SKSE/CommunityShaders.log`. Active CS mod is `[NoDelete] Community Shaders AIO`.
- Mechanism in CS's own shader source: `Shaders/Utility.hlsl` RENDER_NORMAL writes the refraction-normals buffer per object at internal (jittered) resolution; `Shaders/Upscaling/DepthRefractionUpscalePS.hlsl` only subtracts the Halton jitter and bilinearly upsamples it. DLSS temporally accumulates colour, but this buffer is single-frame — so the refraction distortion (and the displaced ghost copy of the crystal seen through the shell) re-samples every frame and reads as vibration; FG interpolates the wobble further.

**Status (2026-08-16, later same day): FIX APPLIED, in-game confirmation pending.** User chose: install `Crystalline Soul Gems - Community Shaders Adapted` (Nexus 181945, r2-candy, FOMOD main = **Modest**, no empty overwrite — glow fix only, every variant KEEPS the refraction shell) AND hide the shells now. Built as two mods, MO2 closed, base mod untouched:
- `mods/Crystalline Soul Gems - Community Shaders Adapted/` = faithful Modest output (10 tier meshes).
- `mods/Authoria - Crystalline Soul Gems - No Refraction/` = 17 winning meshes (10 Modest + black×2 + pieces×5 from base 1.0.1) with the shell shape's NiAVObject flag bit 0 set (0xC000E → 0xC000F, one byte each; README inside). **Disable this mod to A/B the vibration.**
- modlist: both inserted directly ABOVE `+Crystalline Soul Gems` (line 1 of modlist.txt = highest priority); enabled in DEEZ CS NUTZ, `-` disabled in the other 3 profiles (they are ENB profiles; the mechanism is CS-specific). No plugin involved.
- Backups: `_backups/2026-08-16 - Crystalline No Refraction pristine/` (17 pristine meshes, 4 modlists, the r2 archive).
- Not included: the r1-f1 petty micro-fix (empty petty glossiness 1.0 → peach in bright light) is a separate Nexus MISC download.
- Byte-level nif edit pattern that worked: BSTriShape flags at block+12+4*numExtra; shader ref at block+92+4*numExtra; refraction = BSLightingShaderProperty SF1 bit 15 (script: scratchpad build_csg.py).

**Why:** the JK STAT record, the mesh, and the CS settings each looked innocent alone; the answer only appeared by joining mesh flags to the CS pipeline. Any other mesh with SLSF1_Refraction (ice, glass, invisibility, some ENB-light glass) will show the same shimmer on this build.
**How to apply:** for any "static object shimmers/vibrates/doubles" report on DEEZ CS NUTZ, first check the winning mesh for an SF1 Refraction shape (parser: scratchpad nifdump.py pattern — walk header block sizes, decode BSLightingShaderProperty SF1/SF2) and whether CS Upscaling/FG is on. Do not chase havok or duplicate refs first. Related: [[cs-preplay-audit-20260813]], [[two-light-systems-check-mesh-first]], [[never-launch-mo2-or-game]].
