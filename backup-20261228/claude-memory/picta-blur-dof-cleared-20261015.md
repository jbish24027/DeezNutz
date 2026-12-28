---
name: picta-blur-dof-cleared-20261015
description: "10-15: user 'still a little blurry, like I need glasses - maybe the DOF?' - DOF ini = AMON July values (104/104 equal; the 10-14 15:18 E11 in-game save only reformatted numbers), wins in MO2, loads clean. What changed = the 10-14 ~16:00 F6 menu save, still live: sharpening off/0.5 -> ON 5.0 (max), NR pass 1 Present -> Pre-Upscale, FG target 60 -> 120, HUD fix on. In-game A/B owed: E11 DOF untick, F3 FG, F8 NR, F6 sharpen 0"
metadata:
  node_type: memory
  type: project
---

User 10-15: "it still feels a little blurry almost like I need glasses. maybe the DOF isn't quite right anymore?"
Ledger: user's stated cause = the DOF | status: settings proven unchanged by file diff; behaviour under Effects 11
untested (only an in-game toggle shows it). See [[never-override-user-diagnosis]].

**Proven from files (Picta lane, `DEEZ CS NUTZ - PICTA`):**
- `Authoria - Picta - July Depth of Field (AMON ADOF)\enbseries\enbdepthoffield.fx.ini` vs
  `AMON ENB REBORN\ROOT\enbseries\enbdepthoffield.fx.ini`: 104 keys, 0 value differences. The file's mtime is
  2026-10-14 15:18 because the in-game E11 save the user kept rewrote it (0.5 -> 0.500000 only). The stale
  `DOF: ...` block at its tail belongs to an older shader and is not read (UINames differ).
- The July DOF mod (modlist line 3343) wins over `[NoDelete] Picta ENB 1.1.2 - Data (shipped)` (3345), which
  ships an ini for ENB's default DOF shader. enbseries.ini [DEPTHOFFIELD] FocusingTime 0.5 / ApertureTime 5.0 =
  AMON's July values. CommunityShaders.log 04:24: enbdepthoffield.fx applied, 96 UI variables, no errors.
- Picta's weather imagespaces carry no vanilla DOF (IMGS DepthOfField unset on all 45). CS Post Processing
  "Depth of Field" feature is disabled. ReverseZ disabled at boot.
- ReShade lane preset = byte copy of the original Northman II (GaussianBlur 20% strength, CAS 0.83, Clarity on,
  MagicDOF off) - same as July.
- Upscaler B20 this morning: quality 5 (DLAA), render 3840x2160, mip bias 0, NR 2 passes, FG DLSS 2x + Dynamic MFG.

**What the 10-14 ~16:00 F6 overlay save changed (vs the 14:00 backup), all still live on 10-15:**
`mSharpening false -> true`, `mSharpness 0.5 -> 5.0` (range max), `[NR PASS 1] ExecutePoint 2 -> 0`
(Present -> Pre-Upscale), `mDLSSNRResolveMethod 0 -> 1`, `mDLSSNRInputResolutionScale 0 -> 1.0`,
`mEnableHUDFix false -> true`, `mDynamicTargetFrameRate 60 -> 120`, `mPDFrameWarpRenderFPSCap 0 -> 120`,
`mRenderReShadeBeforeUpscaling` back to true. Backups of the earlier states: `_backups\2026-10-14 - PureDark B20
CS mode` (13:33), `... no camera hooks` (13:57), `... test reshade after upscale` (14:00).

**Structural differences from the July look:** E11 hosts the DOF instead of real ENB; DLAA + max sharpen + NR +
FG replace TAA; ReShade runs before DLAA so Northman's CAS/Clarity get temporally smoothed and only PureDark's
sharpen lands post-AA. No screenshot from the 10-15 session exists; the 10-14 15:00 ReShade shots (pre menu
save) already look soft/dreamy (DOF + Northman blur by design).

**How to apply:** when the user reports the A/B result (1 E11 editor DOF untick, 2 F3 frame gen off, 3 F8 NR
off, 4 F6 sharpening 0), write the matching key to the B20 ini with game + MO2 closed ([[check-selected-profile-
before-profile-writes]]); after ANY overlay session re-read the B20 ini, not just quality/mip
([[cs-puredark-dlss-upscaling-wrong-size]]). Related: [[july-look-was-amon-enb-dof]],
[[reshade-before-ui-plugin]], [[screen-space-shadows-off-picta]].

**10-15 (later, user "reset sharpening"):** B20 ini written with game + MO2 closed (process check): `mSharpening
true -> false`, `mSharpness 5.000000 -> 0.500000`, nothing else; quality 5 / mip bias 0 intact; BOM + CRLF kept.
Backup `_backups\2026-10-15 - Upscaler B20 sharpening off\SkyrimUpscaler.ini.before`. Launch result owed; the
other A/B toggles (E11 DOF untick, F3 FG, F8 NR) still apply if the picture is still soft.
