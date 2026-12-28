---
name: dsfg-190154-switch-staged-20260917
description: DynamicShaderFrameGen (Nexus 190154 v1.0, plugin 0.48) SWITCHED ON 2026-09-17 08:13 in the PBR profile on the user's go (Build 13 disabled, folder kept) - first launch UNTESTED; FSR3 2x + DLAA + built-in DLSS 5 NR; genuine-signed NR dll swapped in; Provider must stay 0, QualityMode 0
metadata:
  type: project
---

**What it is (verified 2026-09-17):** JET654/ElderJiang's open-source SKSE plugin, a fork of Community Shaders' own
Upscaling feature (same D3D12 swap-chain proxy, same `Shaders/Upscaling/` paths) plus doodlum's ENBFrameGeneration
FSR 3.1 code. v1.0 = DLL 0.48.0.0 with DLSS 5 NR built in (from a CS `feature/dlssnr-vr` fork). The public GitHub
(jatelop8/DynamicShaderFrameGen) stops at v0.40 and has NO NR code - the shipped NR path is unpublished. Unsigned DLL,
imports d3d11/d3d12/nvngx only, no `DynamicShaderCore` dependency (the zip's meta.ini note is the author's own MO2 junk).
CS 1.8's blacklist probe list does NOT include `DynamicShaderFrameGen.dll` (checked the AIO DLL strings), so no rename
is needed. Supersedes the 08-31 "don't install" verdict in [[dlss5-reshade-addons-190077-190154]]: the user asked to
switch on 09-17 ("it looks beautiful").

**SWITCHED ON 2026-09-17 08:13 (user: "go")** - PBR modlist line 47 `+DynamicShaderFrameGen - FSR3 FG and DLSS5 NR`, line 49 `-Skyrim Upscaler AIO Build 13` (backup `modlist.txt.bak-dsfg-on-20260917-081306`). First launch not yet done. After it, read `Documents/My Games/Skyrim Special Edition/SKSE/DynamicShaderFrameGen.log` BEFORE any relaunch (SKSE logs are overwritten): success = `[DLSSNR] initialized version=310.8.0.0` + `DLSSNR ... status=initialized`, `FPS probe: real=X | FSR3 2x | present~=2X`, `D3D12 proxy active`; failure markers = `status=parameter-allocation-failed`, `Feature 18 create failed 0xBAD00002` (dll signature), `slSetConstants failed: 27`, a collapsing `FPS probe real=` (the 4090 rampdown). Also check that `Skyrim Upscaler AIO Build 13` stays `-` (never both).

**Staging record:** `mods/DynamicShaderFrameGen - FSR3 FG and DLSS5 NR/` (422 MB) with a proper meta.ini
(modid 190154, fileid 803620). Not in any modlist yet. Backups of modlist/SkyrimUpscaler.ini/tuned DisplayTweaks/
SettingsUser.json in `_backups/2026-09-17 - DSFG switch prep/`. Flip helper: scratchpad `flip_dsfg.py on|off|status`
(inserts `+` line above the B14H2 line, sets Build 13 to `-`, guards on MO2/game processes, backs up the modlist).

**NR dll decision:** the zip's `nvngx_dlssnr.dll` (md5 58df574b, 310.8.0.0) is a THIRD variant, Authenticode
HashMismatch (RenoDX-style patch) - different from PureDark B14's patched copy (5f90f4fb). Nexus reports on RTX 5090/
5080/5070 Ti: NR `status=parameter-allocation-failed` / `Feature 18 create failed 0xBAD00002` with the bundled copy; a
5090 user and a 5080 user fixed it by dropping in a genuine signed copy. So the staged mod carries Build 13's genuine
Valid copy (md5 5b944399, same version) as the live dll; the bundled one is parked next to it as
`nvngx_dlssnr.dll.bundled-190154-hashmismatch`. The plugin only checks the file VERSION (310.8.x).

**Prepared ini** (`SKSE/Plugins/DynamicShaderFrameGen.ini`, CRLF, shipped copy kept as `.shipped-1.0`): Enable 1,
ForceEnable 1, ForceBorderless 1, **Provider 0** (FSR3 - the DLSSG provider flickers at boot on RTX 50, Nexus bug
1132658 and 5 posts), FrameGeneration 1, EnableUpscale 1, **QualityMode 0** (DLAA - any upscaling level on the CS
profiles = small image top-left, same as PureDark mQualityLevel != 5), PresetDLSS 0, Sharpness 0.5, FpsOverlay 1,
NR on with the author's defaults (intensity 0.8, tone 0.75, structure 0.9, skin 1.03, style 0, automask 1, UI
correction 0, render scale 1.0). Parser: exact key match, `1/0/true/false`, `;`/`#` comments; in-game Save to INI
rewrites the file (users report FpsOverlay not saved - set it in the ini).

**Environment already satisfies the mod's blocklist:** CS Upscaling parked + Disable at Boot, CS HDR Display disabled
at boot + enableHDR false, ENB Anti-Aliasing and ENB Frame Generation disabled in the PBR profile, NVIDIA App FG
override off, borderless 3840x2160. Only the PureDark Build 13 line must go `-` (never both). Tuned DisplayTweaks copy
left untouched; the author's optional DisplayTweaks ini (file 804392) wants VSync on / tearing off / MaxFrameLatency 1
- the proxy presents the D3D12 chain itself (`Present(1)` hardcoded on the FSR3 path in v0.40), so it is moot for
pacing; a copy sits in the prep backup folder.

**Known risks from Nexus (v1.0, 09-11 to 09-17):** several users say FSR3 FG "doesn't feel like it works" (overlay 2x,
motion feels base); a 4090 user's NR collapsed fps to 0.3 within minutes ("FPS Rampdown freeze", bug 1135029); lockpick
UI black under FG; black screen at boot when game res != monitor res (not this rig); Home menu = HOLD ~1 s (a short
TAP toggles FG). ReShade coexists: it attaches to the game-facing proxy and its effects (Northman II incl. depth
effects) land in the shared D3D11 texture BEFORE DLAA/NR/FG - F7 overlay works with no HUD-fix trade-off.

**Rollback:** `flip_dsfg.py off` (or `-` the new line, `+` Build 13). Build 13's folder, ini and NR dlls are untouched.

Related: [[upscaler-b14h2-install-20260902]], [[cs-puredark-dlss-upscaling-wrong-size]], [[upscaler-build13-nr-artifacts]]

**UPDATE 2026-09-24:** still never launched; the folder was updated in place to the Experimental branch (plugin 0.57, 0.48 parked, full 35-key ini, genuine NR dll kept) - see [[dsfg-experimental-057-update-20260924]]. The MFG root file is staged disabled (dinput8 proxy collision).
