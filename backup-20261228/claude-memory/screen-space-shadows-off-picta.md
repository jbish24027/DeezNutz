---
name: screen-space-shadows-off-picta
description: "SOLVED 10-14: far-snow black dashes / outlines on everything = NO anti-aliasing (CS Upscaling disabled at boot since 10-12, bUseTAA 0). Fixed by Upscaling ON as DLAA (qualityMode 0) - user: spots WAAAAY better. NOT SSS, shadow map, ReShade, CS features, Effects 11 or the July DOF (all ruled out live). Keep DLAA on; shared SettingsUser.json"
metadata:
  node_type: memory
  type: project
  originSessionId: 133ea3c3-2449-44be-a97e-02f9a1ab9460
  modified: 2026-10-14T13:12:51.857Z
---

Black broken horizontal dashes on far, flat snow (Picta profile, no anti-aliasing running: upscaler disabled at boot since
10-12 because Bottled 1.0.11's DLSS blurred the picture and thinned the grass).

1. 10-13: user turned Screen Space Shadows off and picked "leave it off" - set `"Screen Space Shadows": {"Enable": 0}` in
   `overwrite\SKSE\Plugins\CommunityShaders\SettingsUser.json` (shared by ALL CS/Bottled profiles). An in-game toggle
   without "Save Settings" does NOT persist.
2. 10-14: user: "still getting the lines with screen space shadows off" - so SSS was NOT the cause. Picked "sharper far
   shadows": PICTA profile `SkyrimPrefs.ini` iShadowMapResolution 2048 -> 4096 and iNumFocusShadow 0 -> 4 (it had drifted
   to 0 AGAIN, see [[interior-shadow-detail-inumfocusshadow]]), `Skyrim.ini` iShadowMapResolutionPrimary 2048 -> 4096.
   fShadowDistance left at 10000. Backup `_backups\2026-10-14 - Picta shadow ini pre-4096`. Untested in game.
3. If dashes persist: remaining levers are anti-aliasing (re-enable upscaling - user disliked the blur) or a shorter
   fShadowDistance. Related: [[bottled-shaders-switch-20260924]], [[picta-111-update-20261012]].
4. 10-14 08:15: 4096 did NOT fix it. User: "applying to everything but worse far away... like everything is getting an
   outline". Full-res crop: 1-pixel-tall dark horizontal dashes on snow + faint horizontal stripes on dark walls. PRIME
   SUSPECT = ReShade GloomAO (SSDO_Plus) + RadiantGI (PCGI_One): depth-reconstructed AO/GI, back ON since 10-13 when the
   Picta lane preset became the original Northman II (same day the lines were first reported). In-game A/B = Ctrl+Delete
   (toggles both). If confirmed: remove both from Techniques= in the lane preset (user's pick) and consider reverting the
   4096/focus change. See [[reshade-before-ui-plugin]].
5. 10-14 RULED OUT by the user's live tests: every ReShade effect one by one (no change), Effects 11 off (Shift+Num*),
   ALL CS effects off (Num*) - lines stay. Also not the July DOF mod (lines in the 10-13 05:00 shot, before it). Snow
   textures have full mip chains. CONCLUSION: undersampling with NO anti-aliasing at all since 10-12 (Upscaling disabled
   at boot, bUseTAA 0, FXAA 0). Every earlier setup had DLSS/DLAA (Sept PureDark DLAA, 09-17 DSFG DLAA, 10-01 Picta DLSS
   Quality). Proposed: Upscaling ON with qualityMode 0 = DLAA (never tried on Bottled 1.0.11; the 10-12 blur was DLSS
   Quality) + shadow map back to 2048. Awaiting the user's go; SettingsUser.json is shared by all CS profiles.
   iNumFocusShadow read 0 again at 08:14 (game rewrote SkyrimPrefs on screenshot) - a runtime writer resets it.
6. APPLIED 10-14 (user "go"): SettingsUser.json Disable at Boot Upscaling true -> false, qualityMode 1 -> 0 (DLAA;
   upscaleMethod 3 DLSS, presetDLSS 2, frameGenerationMode 0 unchanged); PICTA shadow map back to 2048 (both inis).
   Script scratchpad dlaa_on.py, backups `_backups\2026-10-14 - DLAA on + shadow map 2048`. NOTE: SettingsUser.json is
   CRLF. Lane Northman preset restored to the original byte copy (live overlay toggling had rewritten TechniqueSorting).
   User asked about DLSS 5 NR "if it helps": told them NR does not smooth; DLAA first. Watch: grass thinning, softness,
   ReShade Before UI log on the D3D11 chain. Launch owed.
7. RESULT 10-14 09:2x launch: user "spots are WAAAAY better". CS log: Upscaling loaded, Streamline 2.14.1, DLSS 310.9.1
   (4.5), DLSS available, no FSR fallback. Effects 11 logs "Failed to load ... KiSU/Textures/SMAAAreaTexDX10.dds /
   SMAASearchTex.dds" - HARMLESS: Picta 1.1.2 ships `AA - Enable SMAA=false` in enbeffectpostpass.fx.ini (it expects
   DLAA/TAA from elsewhere); the textures exist only in the disabled August Picta data. Next lever if residual specks
   bother the user: post-DLAA sharpening (ReShade CAS 0.83 + Clarity, Picta postpass Sharp Amount 0.7). LESSON: on any
   Picta/CS profile, "upscaling off" = zero AA; never leave Upscaling disabled at boot without another AA.
