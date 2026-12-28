---
name: picta-bottled-friend-package-20261015
description: "2026-10-15 friend package: the whole Picta-on-Bottled lane for Lewis (ARR list, real ENB) = C:\\1. AUTHORIA\\_export-for-friend-picta-bottled-20261015 + Authoria-Picta-Bottled-Export-20261015.zip (420 MB, 1032 files, md5 manifest, 7z-tested, re-verified after the game quit: 0 drift); 18 mod folders byte-for-byte incl. a NEW 'Picta Seasonal - No Fair' variant (88 records forwarded by houseCARL, ESL, 12 masters, no SkyrimFair) because the user said 'he needs picta seasonal patch'; 2 optional, 10 stock archives, settings seed, PICTA profile snapshot, LANE-STATE table, picta-bridge tools, plan doc, README + INSTALL-GUIDE for his agent; EXCLUDED July DOF (AMON CC BY-NC-ND), PureDark B20, 4K assets. The No Fair mod folder also sits in the instance, UNLISTED - keep it OFF in every profile"
metadata:
  node_type: memory
  type: project
  originSessionId: b0918db8-8697-470e-ac6f-5738323b2b38
  modified: 2026-10-22T08:29:41.705Z
---

User's ask: "grab patches needed for picta and bottled for Authoria for my friend ... take files from me and be
ready to play with bottled and picta". Friend = the 09-30 Picta-fixes friend / Lewis-ARR-Shared owner
([[picta-friend-package-20260930]], [[skywim-batch-and-friend-repo-20261012]]); he runs real ENB, Picta lane off.

**Layout.** `mods/` (18): Authoria - ENB Extender 1.6.0 - KiENBExtender only, Picta ENB - Root twin (incl. its
enbcache\extexternal.sc), Picta 1.1.2 - Darkened to 1.0.1, Patch - Picta 1.1.1 - Darkened to 1.0.1, Picta - Bottled
raindrop, ReShade - Picta lane preset, Helios - Picta exit weather, houseCARL Picta Seasonal + Picta Seasonal - No Fair, Fair Picta Climate,
Picta over NAT, [NoDelete] Picta - Cloudy Windy panoramas (his own 2K), [NoDelete] Picta ENB 1.1.2 - Data (shipped)
(generated _weatherlist.ini + 10-14 postpass save), [NoDelete] Silent Horizons 2 - Data, Silent Horizons 2 - Shader
Core (ROOT), [NoDelete] Picta Aurbis - Nordic Winds - Patch 1.1.1, [NoDelete] Bottled Shaders (1.0.11 + 7 SnowCover
edits, Upscaling parked), KiLoader for Skyrim. `optional/`: Bottled - Upscaling runtime 1.0.4 (1.0.11 files),
Authoria - ReShade Before UI. `downloads/`: Bottled 1.0.11, Picta Weather Mod 1.1.1 / ENB 1.1.2 / Nordic patch
1.1.1, Extender 1.6.0 Legacy, KiLoader 1.2, SH2 core 1.10, Improved Sky Meshes 1.0.2, Nordic Winds 1.21, Northman
II. `overwrite-seed/` SettingsUser.json (10-14). `reference/`: profile-snapshot (7 PICTA files), LANE-STATE.md
(generated mod rows + plugin anchors), tools/picta-bridge + tools/reshade-before-ui (no build/), the plan doc.
meta.ini* skipped everywhere (the only omission). The Weathers 1.1.1 mod (341 MB stock) ships as its archive only.

**Rules applied.** [[ship-built-patches-as-is]] (byte copies, md5 source==dest for all 1027 copied files, then a
second pass vs live = 0 differences); July DOF left out because AMON's ADOF shader is CC BY-NC-ND
([[july-look-was-amon-enb-dof]]); PureDark B20 is paid; 4K assets 3 GB and stock. SkyrimFair.esp dependency of
two patches flagged in both guides, files NOT rebuilt (suggestion only, per [[never-override-explicit-choices]]).

**No Fair variant (same day, user: "he needs picta seasonal patch").** The original seasonal patch masters
SkyrimFair.esp for ONE record (CLMT 000A15 SkyrimFairWorldClimate). Built `houseCARL - Authoria - Patch - Picta
Seasonal - No Fair\Authoria - Patch - Picta Seasonal - No Fair.esp` with housecarl_forward (source = the original,
formids = the other 88; Mutagen derives the master list from content, so the fair drops out), then set the ESL flag
+ CNAM/SNAM with scratch `esl_header.py` (houseCARL's new patch came out FULL with no author/description).
Verified: housecarl_records delta vs the original = 88/88 identical; housecarl_check = 0 dangling, 0 missing
masters; 12 masters; same plugin slot (after Reverb Interior Sounds - Astralite). Original kept untouched and
shipped beside it; guides say install exactly one. The write waited until MO2 + the game were closed (the user
confirmed). The variant's mod folder stays in the instance unlisted/disabled - MO2 will append it disabled to each
profile's modlist on open; never enable it on the user's lanes.

**Build history.** MO2 and SkyrimSE were running during the first copy pass (reads only). After the quit a
freshness pass found exactly one drifted file (the Extender's `enbcache\extexternal.sc` in the Root twin, rewritten
by the game session); it was refreshed, the manifest rebuilt and the zip remade: 1032 files, 0 drift.

**REFRESH 2026-10-22 (supersedes the 10-15 zip):** `_export-for-friend-picta-bottled-20261022` +
`Authoria-Picta-Bottled-Export-20261022.zip` (446 MB, 1076 files, 7z-tested, freshness 0 differ). Adds CS Light -
Interior Windows, Picta Clear Skies x Requiem, ISL Helper archive, overwrite-seed InteriorOnly SSGI json + SKSE_ISL.ini;
Lok Vah Koor (Nexus 195758) NOT shipped (no local archive). No Fair variant REBUILT in the instance from the live 94-record
seasonal patch (93 forwarded, delta 93/93 identical, 0 dangling, ESL via esl_header.py; old copy in `_backups\2026-10-22 -
No Fair seasonal (pre refresh)`). Guides carry a "What changed" block. Human guide = artifact
https://claude.ai/artifact/XPPLEZ6794JRQd1aNjKnCj - source html now `_tools\friend-export-picta-bottled\picta-bottled-guide.html`
(copy in the 10-22 package); republish with `url=` that link, since the original publish path no longer exists.
build_export.py now has SEEDS list; OUT = ...-20261022 (bump the date for the next refresh). The 10-15 folder was
DELETED 10-22 on the user's OK (its zip was already gone from the instance root).

**Rebuild.** Scripts copied to `C:\1. AUTHORIA\_tools\friend-export-picta-bottled\` (build_export.py = copy +
verify + manifest, lane_state.py <out.md> = LANE-STATE, finish_export.py = full manifest + freshness check). Zip:
`7z a -tzip -mx=3 <zip> <folder>` from the instance root WITHOUT -r ([[sevenzip-recurse-flag-trap]]).
Pattern continues [[friend-cs-build-exports]] (v1/v2 CS builds, ORF side package).
