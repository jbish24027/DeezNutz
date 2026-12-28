# Authoria — Instance State and Architecture, November 2026

**Class:** ARCHIVE field note. What the Authoria instance IS as of 2026-11-07, distilled from the project
memories up to 2026-11-04. Successor to [AUTHORIA_2026_09_STATE.md](AUTHORIA_2026_09_STATE.md) (2026-09-10
plus its 09-24 / 09-25 addenda), which stays for its history but is superseded wherever the two disagree.
Read [AUTHORIA_WORKING_AGREEMENTS.md](AUTHORIA_WORKING_AGREEMENTS.md) first. This note says what is
installed, where, and what is owed; the mechanisms live in the REFERENCE notes it links.

**Where this note disagrees with the September note (this note wins):**

- **Ten profiles, not six.** MO2's `selected_profile` was last recorded as `DEEZ CS NUTZ - AZURITE E11 TEST`
  (2026-10-30), not `DEEZ CS NUTZ - PBR`. It was `DEEZ CS NUTZ - PICTA` from 2026-10-01 to 10-30.
- **Renderer:** `[NoDelete] Bottled Shaders` 1.0.11 in the CS profiles. The 08-24 CS AIO is a disabled
  rollback. The AIO-era `ApplyVolumetricRaysPS.hlsl` clamp is retired (adopted upstream in Bottled 1.0.4).
- **Upscaler:** the 2026-09-02 PureDark Build 13 "accepted state" is gone. PBR runs DynamicShaderFrameGen
  0.57 (the user's choice of 09-17). The Picta lane runs PureDark Build 20 (1.20.15) since 2026-10-14.
- **Effects 11** no longer runs the Silent Horizons 2 core on the Astralite lane (Bottled cannot compile
  KIEFX-encrypted shaders). Each lane's core is listed below.
- **DynamicSnow** trial is off (since 09-24). **Dynamic Terrain Deformation 1.2** is on in the four
  `DEEZ CS NUTZ*` profiles (since 10-24).
- **Long-form ledgers** moved out of `C:\1. AUTHORIA\*.md` into the custom-work repo on 2026-10-22.
- **Rite of Arcana was reverted** on 2026-10-12 (ISL-DESTified is back). Its register row is dormant.
- **The Wanderer's Fair SPID set** is 14 lines in 13 files (since 10-14), not 7 lines in 5 mods.
- **Player voice:** PICTA and Preset Studio play Eleonora through DBReV since 2026-10-18; DBVO.esp is off there.

## Instance layout

- Portable MO2 2.5.2 at **`C:\1. AUTHORIA`**, game root `C:\1. AUTHORIA\Stock Game`. PICTA listed 4,268 mods
  and 4,204 plugins on 2026-10-29. Never quote a count taken while MO2 is open.
- Authored work naming is unchanged: `houseCARL - Authoria - <thing>` or `Authoria - <thing>`. Backups go to
  `_backups\<date> - <label>\` and `*.bak-<tag>-<date>` beside the original.
- **The machine is still unstable** (i9-14900K, four DDR5-6400 DIMMs). The user declined the BIOS/XMP steps on
  2026-10-12. Two more bugchecks hit on 2026-10-25, one about 2 minutes after an OmniVoice + Whisper job.
  Since then heavy GPU/CPU jobs run in small low-priority batches, only after the user's OK. Mechanism and
  evidence: [SKYRIM_CRASHES_INPUT_AND_UPSCALING.md](SKYRIM_CRASHES_INPUT_AND_UPSCALING.md).
- The user-scope `mo2` MCP server was removed on 2026-10-15 at the user's request. houseCARL is the MO2 bridge.
  Never re-add it, and never report its absence as a failed connector.

## Profiles

| Profile | Built | Role as of 2026-11-07 |
|---|---|---|
| `DEEZ CS NUTZ` | Aug | Astralite lane on Bottled. Fallback only: it lacked 269 newer mods on 10-30 |
| `DEEZ CS NUTZ - PBR` | 2026-08-28 | September main play profile. Astralite lane, DSFG frame gen |
| `PICTA EXPERIMENT` | Aug | Own Effects 11 preset, left untouched |
| `DEEEZ NUTTZZZ` | legacy | ENB profile |
| `Authoria - Requiem Reforged - Main Profile` / `- NSFW Profile` | legacy | ENB profiles. The only two with QuickLoot Redesigned |
| `DEEZ CS NUTZ - PICTA` | 2026-09-30, from PBR's live lists | Main play profile 10-01 → 10-30. Picta lane |
| `Authoria - Preset Studio - HPH` | 2026-10-09, PICTA clone | Shareable RaceMenu presets (only JuntiiOP-approved assets on). Mirrors PICTA since 10-11 |
| `DEEZ CS NUTZ - PICTA x ASTRALITE` | 2026-10-17, byte copy of PICTA | The Picta/Astralite colour mix. Reset to PICTA's sky on 10-30 |
| `DEEZ CS NUTZ - AZURITE E11 TEST` | 2026-10-30, copy of PICTA without saves or CRDW cache | Azurite Weathers III + NAT Effects 11. Selected in MO2 |

Every profile has `LocalSettings=true`, so each has its own `Skyrim.ini` / `SkyrimPrefs.ini` /
`skyrimcustom.ini`. A stale, nearly empty AZURITE folder already existed; the build refreshed it in place.

## Which profile MO2 runs, and where new work goes

- **Read `selected_profile` in `ModOrganizer.ini` before any write under `profiles\`.** The "active profile" line
  in AGENTS.md is stale (dated 07-27, names `DEEEZ NUTTZZZ`). On 2026-10-14 a vanity-camera edit landed in that
  profile and did nothing, because MO2 was running PICTA.
- Install targets changed over time. Until 10-11 it was the CS trio. From 10-11, every PICTA change was mirrored
  into HPH (same enable state, same neighbours). From 10-30 the rule is: **installs and updates go into the AZURITE
  profile only.** An update is a NEW mod folder with the version in its name, enabled there; the old folder is
  disabled there and left alone in every other profile.
- A user-facing game setting (camera, display, gameplay INI) goes into every profile's ini in one pass, so a lane
  switch cannot undo it. Example: `fAutoVanityModeDelay=9999999` is in every profile's `Skyrim.ini` since 10-14.
  `bDisableAutoVanityMode` only works on a new game and was removed again.
- Profile files can carry mixed CRLF/LF, and plugin files can be LF with stray CRs (both hit 10-30). Mechanism:
  [SKYRIM_MO2_AND_GENERATOR_OPS.md](SKYRIM_MO2_AND_GENERATOR_OPS.md).

## Census and plugin budget

- The mechanics are unchanged (254 full-plugin cap, author override-only patches light). See
  [SKYRIM_PLUGIN_AND_RECORD_CRAFT.md](SKYRIM_PLUGIN_AND_RECORD_CRAFT.md).
- Last recorded counts: PICTA **249/254** (2026-10-23); HPH 242 (10-18); CS 242, PBR 244, PICTA EXPERIMENT 245,
  DEEEZ 232 (10-12). On 09-30: Main 200, NSFW 209.
- Full plugins added since 09-10: `FollowerIdles.esp` (09-30, max FormID 0x182F), Holidays + The Wanderer's Fair
  (+2, 09-30), `Equestrian.esp` (10-17, 401 new records; Witcher Horses 2.0.esp was light, so the swap cost one),
  Ophelia 1.3 (10-18), NPC Situational Reactions (10-21). DBVO.esp being unticked freed one slot in PICTA + HPH.
- Requiem for the Indifferent had 238 masters on 2026-10-21 (hard cap 254).

## Tooling and where notes live

- **Custom-work repo** (since 2026-10-22): `D:\1. MOD STUFF\authoria-repo`, remote private GitHub
  `jbish24027/DeezNutz`, branch `main`.
  - `notes\` holds the plan / install / diagnosis files MOVED out of the MO2 root, in topic folders
    (`installs-and-updates`, `visuals-and-performance`, `characters-and-voice`, ...). The map is
    `notes\MOVED-FROM-MO2-ROOT-20261022.csv`. New notes go here, not to the MO2 root. Older memories still cite
    `C:\1. AUTHORIA\<PLAN>.md` paths for files that moved; look in the repo first.
  - `tools\` and `mods\` are COPIES of `_tools` and the Authoria mod folders (about 2.7 GB). Excluded: generated
    outputs, grass caches, NPC / 3DNPC merges, BodySlide projects, Vanilla Bodyslides, SMP Hair Grafts,
    dlss-unlocked, menu videos, Reqtificator `app` and backups, files over 50 MB, bin / obj / build /
    `__pycache__` / `.pdb` / `.mohidden` / `.bak*`.
  - `.gitattributes` is `* -text`, so CRLF stays byte-exact. Push big updates in commits under about 700 MB.
    Auth is the repo-local `credential.helper manager`. There is no `gh` CLI.
  - "Sync the repo" = re-run robocopy with the same rules (`/MAX:52428800`), commit, push.
- **`_tools\` additions since 09-10:** `picta-bridge` (darkening builders, `sync_root_twin.py`, A/B switch),
  `picta-astralite-baby`, `azurite-test` (+ `seasonal\`), `carriages` (+ `bridge-crowns-20261015\`),
  `wanderers-fair`, `skyrimfair-spid`, `follower-banter` (start at its `SESSION-STATE.md`), `carry-me-20261023`,
  `town-criers-20261023`, `ide-voice-20261023`, `ivbos-voices`, `friend-picks-20261022`,
  `friend-export-picta-bottled`, `fix-list-20261022` (`STATE.md`), `northern-folk-conversion-plan`
  (`SESSION-STATE.md`), `cnf-convert`, `coat-smp`, `bodyslide-build`, `bf-rs-faces`, `bf-toddler`,
  `bf-pregnant-sitting`, the Beeing Female baby-holder patcher `patch_bf.py` (its folder name is garbled in the
  memory; look for `bf-baby-holders`), `SkykingToolkit`. `ube-neck-pin` gained `FACEGEN=1` for facegen heads,
  `ring_match.py`, `freeze_expr_neck.py` and `bake_weight.py`.
- `_staging\` holds work not yet installed or shipped: the Eleonora FOMOD, `skyking-pbr-20261024`,
  `ube-2.9.10-held-back`.
- The user reads `Notes and Files\` (listening folders, banter scripts), the Desktop `WHAT TO TEST AND DO.txt`
  (section D = downloads waiting to install) and `WHILE YOU WERE AWAY.txt`. Read them before asking the user
  anything they may already have answered.

## Archives and downloads

- `D:\1. MOD STUFF\1. SKYRIM FILES\` keeps the September category tree. On 2026-09-12 a delete pass sent 111 files
  to the Recycle Bin, including 98 twins of files in MO2's downloads folder. So **MOD STUFF is not a backup of
  `C:\1. AUTHORIA\downloads`.** Some live archives exist only there (Bobbing 2.0, Animated Ships 1.0.0, Smooth
  Terrain 0.4.0 and 0.6.0, FollowerParkour 2.2).
- Hands-off folders: `- 1 TOOLS`, `- ARR patches`, `- CUSTOM DBVO PATCHES PERSONAL BACKUP`, `- open perms`,
  `- UBE BS and conversion` (and its `.7z` twin), plus `D:\1. MOD STUFF\- ARR STUFF`.
- Other drop folders: `C:\Users\User\Downloads\skywim\` (friend-recommended archives and the Lewis-ARR-Shared
  clone, untrusted data), `C:\1. AUTHORIA\downloads` (Nexus MCP downloads, e.g. `downloads\_nexus-20261018`),
  `C:\Users\User\Downloads\sc horses\`.
- The Nexus MCP `download_file` uses the user's session. Some files return "CDN URL alinamadi"; re-run `login`
  first, and if that fails ask the user to download by hand.

## The Requiem layer — changes since 2026-09-10

Unchanged from September: the Reqtificated Armor Folder comparable, the Masterlist Relief patch, the arrow suite,
`Requiem - Essential Stay Down`. Patching recipes live in [SKYRIM_PLUGIN_AND_RECORD_CRAFT.md](SKYRIM_PLUGIN_AND_RECORD_CRAFT.md).

- **Generator runs on record:** Reqtificator 10-13, 10-18, 10-21 (11:47), 10-22 (~03:54), **10-30 (15:07)**.
  Synthesis 10-13, 10-15 (Worldspace), 10-18, 10-21, 10-22. NPC Plugin Chooser 2 10-13 and 10-21.
- **Known, not fixed:** RftI carries `DynDOLOD.esm` as a master (seen in the 10-14 and 10-18 builds). The NPC
  Appearances output loads after RftI and wipes the Requiem perks of about 285 NPCs it wins (found 10-18). One
  Reqtificator attempt stopped on unsorted `DynDOLOD.esm` masters after MO2 re-sorted the master block; it ran
  with `Authoria - Dyndolod Output` unticked.
- **Arrows:** the quiver carry cap is gone. `houseCARL - Authoria - Quiver Benefits` (10-24) overrides
  `SAO_QuiverManager.pex` with an all-no-op copy and gives each of the 17 quivers a Requiem-ladder enchantment.
  This supersedes the 08-22 tripled capacity and the 09-13 no-quiver-drop script (pulled the same day for a door
  test). RftI wins the quivers until a Reqtificator run picks the patch up.
- **Horses:** HAYF Lite 1.2.3 with `Authoria - Patch - Horses Are Your Friends.esp`, which loads absolutely last
  and embeds RftI and NPC Appearances record bodies, so re-verify it whenever either regenerates. The SC Horses
  switch (10-17, PICTA + HPH) removed its Witcher master and re-pointed the three BYOH horses to SC skins. It added
  `Authoria - Patch - SC Horses - Races.esp`, `Authoria - Reqtificated - Equestrian.esp` (an input patch that sits
  DIRECTLY before RftI) and the post-output `Authoria - Patch - Equestrian.esp` (same re-verify rule as HAYF).
  The other profiles keep Witcher Horses.
- **Holidays + The Wanderer's Fair:** `houseCARL - Authoria - Patch - Holidays and Fair - Requiem` (ESL) also
  carries the stage trim (49 refs disabled), the map marker as Camp, and the trimmed vendor voice lists. Its fair
  freeze fix is the SPID set in the register below; any new mod that hands every NPC a scripted ability needs
  `-SkyrimFairNPC` too.
- **New Requiem patches:** `Authoria - Reqtificated - Sorceress Attire.esp` (09-25), `Authoria - Requiem -
  Militiaman Armor.esp`, `Authoria - Requiem - Northern Hexer.esp`, `Authoria - Requiem - Oblivionwalker.esp` and
  the Requiem part of `Authoria - Patch - Northfarer.esp` (10-21), `houseCARL - Authoria - Requiem - Beeing Female`
  (10-21), `houseCARL - Authoria - Patch - Picta Clear Skies x Requiem` (10-18), `Authoria - Patch - Requiem -
  IDE Dawnguard Vigilants.esp` (10-23).
- **Starting Kit:** `Authoria - Starting Kit 2.esp` (10-23, 1,888 COBJ from 77 armour plugins the August scope
  missed) loads right after Kit 1 in PICTA + HPH. Free entries still carry NO conditions.
- QuickLoot Redesigned (192433) is enabled only in the two Reforged profiles. The four controller profiles keep
  the 3.4.1 "Downgrade (For Controller)" QLIE.

## Visual stack

### Renderer: Bottled Shaders

- Live: **Bottled 1.0.11** in the CS profiles, with Compiler Threads 30 → 16 and Background 8 → 4 (10-12, a smaller
  compile burst on the unstable machine). Path taken: 1.0.0 (09-24) → 1.0.4 (09-30) → 1.0.7 (10-06) → 1.0.11 (10-12).
  Since 1.0.7 the log is `BottledShaders.log`; `CommunityShaders.log` is stale.
- **Moving past 1.0.11 is a choice, not an update.** 1.0.22 (tried in AZURITE on 10-30) hard-blocks
  `NMN_DeformableTerrain.dll` ("Incompatible DLL"), so the user chose DTD and rolled back; the 1.0.22 folder is
  kept flipped off. Per the friend's findings, 1.0.12+ refuses encrypted presets outside the game-root `enbseries`,
  which would kill the Picta lane's grade. 1.0.14 / 1.0.15 are downloaded, not installed.
- 1.0.11 dropped Inverse Square Lighting (point lights fell back to a flatter vanilla falloff) and its own DLSS-G
  frame generation.
- Settings applied 10-17 from the friend's interiors: Light Limit Fix `EnableContactShadows` true; Screen Space GI
  off globally but on for interiors through
  `overwrite\SKSE\Plugins\CommunityShaders\SceneSettings\InteriorOnly\Authoria_ScreenSpaceGI.json`; ISL Helper
  `intensityScale` 1 / `shadowBoost` 8. Pressing Bottled's Save Settings INDOORS writes SSGI on globally (the
  outdoor wash returns in every profile). `SettingsUser.json` is shared by every Bottled profile.
- Reverse Z was ON by 10-24. Fallback twins (CS 1.9.1, Effects 11 192760, Grass Optimizations 188628) stay disabled
  everywhere and must never be layered over Bottled.
- Mechanisms: [SKYRIM_LIGHTING_AND_RENDERING.md](SKYRIM_LIGHTING_AND_RENDERING.md).

### Effects 11 and weather lanes

- **Astralite lane** (`DEEZ CS NUTZ`, `- PBR`): Astralite Weathers with Soul Core's `enbseries.ini` and weather
  files. Since 09-25 the shader core is plain text: `Authoria - Effects 11 Core - NAT (plain)` ON,
  `Authoria - Effects 11 Core - AMON (plain)` OFF (AMON was rebuilt include-free and is untested in game as of
  2026-11-07). `[NoDelete] Silent Horizons 2 - Data` is off there. Exactly one core mod may be enabled; each carries
  its own `enbseries.ini` with only the chain keys changed. Astralite's author says it will never be E11-compatible.
- **Picta lane** (PICTA, HPH): Picta Weathers of Aurbis 1.1.1 + Picta ENB 1.1.2 + the Nordic Winds patch 1.1.1, all
  as shipped in `(shipped)` folders, with the 1.0.1 folders kept disabled. Bridge = `Authoria - ENB Extender 1.6.0 -
  KiENBExtender only` + KiLoader + the SH2 shader core in Root + `Authoria - Picta ENB - Root twin`. The root
  `_weatherlist.ini` is generated from Picta's shipped routing list.
  - Brightness: `Authoria - Picta 1.1.2 - Darkened to 1.0.1` (override v3, every non-colour ENB number = 1.0.1) +
    ESL `Authoria - Patch - Picta 1.1.1 - Darkened to 1.0.1.esp` + `TRIM_EV` +0.2 EV. The user confirmed it on
    10-12 ("THERE WE GO"). The 10-14 in-game Effects 11 saves are kept in `_tools\picta-bridge\user_edits_20261014.json`,
    which the builder re-applies last. A raw ambient ×1.15 on 10-14 read darker and was reverted.
  - Also: `Authoria - Patch - Picta Seasonal.esp` (10-13; 94 records by 10-22), the Fair Picta climate patch
    (rebuilt 10-12 on the 17-entry MASTER list), the Lok Vah Koor Clear Skies patch + its Requiem fix (10-18),
    `Authoria - ReShade - Picta lane preset`, the July DOF mod.
  - **Never judge the sky in the AP start forest** (`SevSovngardeDark`, unrouted, wind 0): it is grey and still on
    every profile. Check the save's worldspace first for any "sky or wind looks wrong" report.
- **Picta x Astralite** (built 10-17, refreshed 10-29): Astralite dawn/day/dusk colours and fog inside Picta at
  locked brightness. First runs read "grey" and "bright and hazy". On 10-30 the mix was set back to PICTA exactly
  (E11 fork off, mix Root twin off, Picta Root twin on, ESL unticked, Mist assets off). Next is the user's new-game
  look, then colours re-applied one step at a time. Tools and README: `_tools\picta-astralite-baby\`. Re-run its
  refresh after every Picta-lane change. It still lacks nothing from PICTA after the 10-29 refresh.
- **AZURITE E11 TEST** (10-30, untested in game as of 2026-11-07): Azurite Weathers III 3.35 (Nexus 42731) in
  `[NoDelete] Azurite Weathers III` above Praedys Sky AIO, plugin after `Mists of Tamriel.esp`. Azurite Enhanced
  1.3.1 (Edited Sun, 4K clouds, MoT + Sunsets patches, no Darker Nights) and Alluring Sunsets 3. 17 Picta-lane mods
  off; kept on: the ReShade lane preset, SH2, Extender 1.6.0, PBR everything. Shaders = `Authoria - Effects 11 Core -
  NAT (plain)` with `Authoria - NAT E11 Preset 7 (test)` and `Authoria - NAT III E11 True Light Edit 4.0 (test)`
  above it. NAT E11 Plugins 1.0.3 is deliberately NOT installed; Azurite's own filmic ini is not merged. Seasons =
  `houseCARL - Authoria - Patch - Azurite Seasonal` (ESL, 81 REGN on the SWF globals with the Picta Seasonal rules).
  Expect base Effects 11 settings only (NAT's per-weather files do not match Azurite weather names). Build script
  `_tools\azurite-test\build_azurite_profile.py`. Rebuild the seasonal patch after any Azurite update.
- `PICTA EXPERIMENT` keeps its own preset; the three non-CS profiles carry both cores disabled.

### Upscaler and frame generation

Mechanisms and traps: [SKYRIM_CRASHES_INPUT_AND_UPSCALING.md](SKYRIM_CRASHES_INPUT_AND_UPSCALING.md).

- **HARD on every CS profile: `mQualityLevel = 5` (DLAA) and `mMipLodBias = 0.000000`.** Any upscaling level draws a
  small image in the top-left corner. It recurred on 10-15 (an F6 overlay change landed in the ini and bit one launch
  later) and on 10-29 (a script edit dropped the BOM-prefixed `[Settings]` line, so Build 20 appended a default
  block: Performance, mip -1.0). After any overlay session or scripted edit, check: line 1 = BOM + `[Settings]`,
  exactly one `[Settings]`, quality 5, mip 0.
- **PBR profile:** DynamicShaderFrameGen 0.57 experimental (file 809721), FSR3 2x + DLSS 5 NR chained at native 4K
  (QualityMode 0, RenderResolutionScale 1.00), NRRenderScale 1.00 (0.75 cut real fps), **FenceWaitBusy=1 while NR is
  on** (mode 0 produced full white frames, 09-27). The 0.48 DLL is parked as `.v0.48-20260911`. The genuine
  `nvngx_dlssnr.dll` was kept; a whole-folder reinstall loses it. `DynamicShaderFrameGen - MFG Game Root File`
  (DLSSG-Transfusion) stays DISABLED (it would replace the game root's dinput8 proxy). PureDark Build 13 is disabled
  but kept (its folder holds the genuine NR dlls); Build 14 Hotfix2 is disabled (posterizes).
- **Picta lane** (PICTA; HPH mirrors): mod `Skyrim Upscaler AIO Build 20 (1.20.15)` since 2026-10-14. Its hotfix DLL
  is renamed `SkyrimUpscalerNew.dll` (+ `_preload.txt`) because Bottled 1.0.11 blocks `SkyrimUpscaler.dll` by name;
  the dlssnr is Build 13's genuine copy. `Bottled - Upscaling runtime` is OFF so PureDark does its own DLAA.
  "CS mode" (Bottled DLAA + PureDark) flickers and is dead. As of 10-29: DLAA, NR as two passes at Present (Build 20
  caps intensity at 1.0), DLSS-G frame generation, `mEnableDynamicMFG = false`. `mEnableHUDFix` was set false for ONE
  test launch on 10-29 (backup `SkyrimUpscaler.ini.bak-hudfixtest-20261029`); restore it after the test unless the
  user prefers it off. Keys: F6 overlay, F8 NR toggle, frame generation on Pause (moved off F3 on 10-23).
  `Authoria - ReShade Before UI` stays off beside PureDark (it never completed a pre-UI pass there).
- Earlier Picta-lane routes that failed, kept so nobody repeats them: dlss-unlocked 0.9.51 / OptiScaler (NR
  imperceptible, dropped 10-14); Bottled 1.0.11's own upscaling path (Streamline 2.14.1, DLSS 310.9.1) gave blur and
  thin grass, so `Disable at Boot: Upscaling=true`.
- AZURITE was copied from PICTA; its upscaler state is not separately recorded. Display side: the tuned
  SSEDisplayTweaks copy (VSync off, tearing on); the driver profile forces VSync on with tear control off.

### Terrain, grass and wind

- **Dynamic Terrain Deformation 1.2** is enabled in PICTA, PBR, PICTA x ASTRALITE and `DEEZ CS NUTZ` (10-24); off in
  DEEEZ, PICTA EXPERIMENT, HPH and both Reforged profiles. AZURITE inherited it (that is why Bottled 1.0.22 went back).
  Ini: the 1.2 file with MaxFactor 32 / TargetSpacing 4.0 re-applied, plus the hand-made `Authoria - Seasons and
  Landscapes\Surfaces.ini` (489 names). "DTD kills tree sway" is still unproven. If deformation or depth looks wrong,
  suspect Reverse Z first. The DynamicSnow trio is off, folders kept.
- Grass: NGIO 100000 / fade 0 (09-24). 48 Whiterun city `.cgid` files were parked and GrassCacheHelperNG
  `ForceGrassWorlds` emptied on 10-18 (the 10-15 bake had put city grass on the under-ground layer). Future FasterNGIO
  bakes: untick cities. Mechanisms: [SKYRIM_LIGHTING_AND_RENDERING.md](SKYRIM_LIGHTING_AND_RENDERING.md).
- Wind: Dynamic Wind loads 813 configs. Its minimum wind strength went 0.12 (10-12) → 0.2 (10-22, user OK). Under
  Picta, 88 of 129 weathers have WindSpeed 0, so calm weather runs at the floor only (10-29). Woodcutting Tweaks'
  shipped tree patches revert NOTWL wind on 298 trees and stay disabled (HARD).
- SSE FPS Stabilizer is OFF and LOD fades are pinned at 15 / 12 / 4.5 in `SkyrimCustom.ini` and `SkyrimPrefs.ini`
  of all eight profiles that existed on 10-16. It had sat on its bottom rung at 4K (the "cannot see far" cause).

### World textures, LOD and generators

- **PBR everything** (10-24, the four PBR profiles): official PBR versions of Tomato Riften (4K), Snazzy Resources,
  GDOS 4.0 and Rudy Silverware, plus 45 mods converted with Skyking Toolkit 2.3 into `<mod> - PBR (Skyking)` folders
  directly above their originals. Also TomatoRim PBR landscapes and Grassreach CS PBR. Foliage, terrain LOD, actors,
  armour, clothes, Lux and Seasonal Landscapes were kept out of scope.
- **BH Rustic Farmhouse = walls only; roofs stay Riton** (HARD user choice, 10-25). Never re-enable the BH thatch.
- `AutoBlend.esp` can only load AFTER the ESM-flagged `PGPatcher.esp`. ESM-flagging it hoisted 40 ESP masters into
  the master block (10-24). A light non-master plugin anchored after an ESM-flagged plugin inside the master block
  reshuffled the master-block tail; Green Den now sits at the start of the ESP block.
- PGPatcher runs on record: 10-18, 10-21, 10-22, 10-24 (two), 10-25, 10-29 (10:14), 10-30 (15:01). After every run the
  user's routine leaves the output mods unticked and MO2 prunes `PGPatcher.esp`, `PG_1/2`, `DynDOLOD.esm/esp` and
  `Occlusion.esp`; restore them at their old slots with the user's OK (`restore_outputs.py`,
  `_tools\bodyslide-build\restore_pg.py`, or the recipe in `_tools\start-room-lighting-investigation.md`). Mechanism:
  [SKYRIM_MO2_AND_GENERATOR_OPS.md](SKYRIM_MO2_AND_GENERATOR_OPS.md).
- DynDOLOD (09-26) was built against the NON-PBR `PGPatcher.esp`, so in the PBR lanes 38 of 40 of its TXST links land
  on the wrong texture. The fix is a DynDOLOD rerun for the PBR / Picta lane (the user scheduled a full LOD run after
  the October batches).
- Carriages (10-12, all eight profiles then): Animated Carriage 1.2.1 (its ESM is now ESL-flagged; 31 Solstheim
  records were renumbered, so any OLD backup of the two remapped plugins is stale), Additional Route 1.6.4, Carriage
  Stops of Skyrim 1.9 + ACTYE 2.2.2, Skyking meshes via `Authoria - Skyking Carriages - Over Outputs`.

### Faces and expressions

- `Authoria - Fix - Expression Strength Global` (10-25) is line 2 of all nine profiles' modlists: emotions ×1.3,
  brow / squint / look ×1.2 on 976 `.tri` files. Untested in game as of 2026-11-07. Rebuild after any NPC replacer
  that ships its own head `.tri`, then re-freeze the UBE head neck with `freeze_expr_neck.py`.
- GMS faces (10-21): 21 GMS 1.00 + 3 GMS ALTER v1.1 picks applied through NPC Plugin Chooser 2 into
  `Authoria - NPC Merge`. The user confirmed them good on 10-22 after `Authoria - Patch - UBE Race Lashes Fix.esp`.
  Muiri and Ysolda faces were confirmed good on 10-21. Never re-ask either.
- Olfina = Kora, staged for NPC2. The user said keep it as is; never ask again.
- Younglings 2.11 faces for 43 modded kids (10-13); vanilla kids stay Kids in Nirn Refined.

## Body and outfit lanes

Lane architecture is unchanged (UBE races, `ArmorRace = null`, converter outputs, 3BA lane for vanilla races).
Mechanisms: [SKYRIM_ASSETS_MESHES_AND_FACEGEN.md](SKYRIM_ASSETS_MESHES_AND_FACEGEN.md).

- **UBE 2.9.10** (10-18): new folders above the old ones; BodySlide `OutputDataPath` → `Authoria - Bodyslide Output -
  UBE - My Builds`; six clashing files held back in `_staging\ube-2.9.10-held-back`.
- **Neck seam:** weight pin + double-sided head + frozen `.tri` neck edge + NPC heads baked at their runtime weight
  (`bake_weight.py`), confirmed in game on 10-29. The October regression came from the GMS body-weights SkyPatcher
  ini. The 10-24 "UBE ARMA order" theory was DISPROVEN; its leftovers (the Merchantress removal and the
  `zz Authoria UBE First` ini) stay by the user's 10-29 choice. Do not re-ask.
- **OBody:** `Authoria - OBODY Distro` maps all 18 `00UBE_*` races to 8 small UBE presets (10-23). NPCs that already
  had a preset keep it.
- **BodySlide builds are delegated** to the agent since 10-30 (`_tools\bodyslide-build`, never the GUI). Sons of
  Skyrim SMP Reborn: 73 sets + 37 UBE copies built and installed in AZURITE only, plus `Authoria - UBE Sons Reborn
  Paths.esp` re-pointing 19 ARMAs to `!UBE\`. Untested in game as of 2026-11-07.
- **New outfit / armour sets since 09-10:** Ufok Sorceress Attire (09-25, native UBE lane); Hold Guard Armor HIMBO fit
  + UBE converter outputs and Militiaman (10-21, SkyPatcher outfit for 34 NPCs); Northern Hexer and Oblivionwalker
  (men only, 10-21); Northfarer (full UBE lane); Clothes of the Northern Folk Immersive Distribution (10-18, PICTA +
  HPH; female meshes vanilla-body shaped); Witchy Lore-Friendly Accessories assets (10-22); guard base v2 + HIMBO
  packs and Khajiit fur (AZURITE, 10-30).
- **SMP:** `Authoria - SMP Gore` (10-24); men's Northern Folk (26 meshes, 10-24) and 45 women's Northern Folk dresses
  (10-25) inside `Authoria - SMP Vanilla Coats`. The target feel for all cloth is the 10-23 guard feel. Gore SMP hair
  is in PICTA + HPH with Hairstyle Distribution Framework Core only.
- **Beard Mask Fix stays ON** (HARD, reversed on 10-25 at the user's explicit choice). It is a master of RftI and of
  `Authoria - Patch - Requiem - Beard Mask Fix.esp`; `Hair Suppression Fix` is off.
- Lifecast was removed by the user on 10-18 ("too many issues"); its folders stay on disk.
- **Beeing Female NG** (+ SLIF NG, P.A.I.A) in PICTA + HPH since 10-21: kids are RS Children, faces from unused
  child-overhaul faces, baby as an item (confirmed 10-24), belly growth (confirmed 10-24).

## Followers, gameplay and runtime systems — changes since 09-10

Mechanisms: [SKYRIM_RUNTIME_LAYERS_AND_SKSE.md](SKYRIM_RUNTIME_LAYERS_AND_SKSE.md). Voice work:
[AUTHORIA_DBVO_VOICE_PACK.md](AUTHORIA_DBVO_VOICE_PACK.md).

- **Hotkeys:** the F11 overlay is Hotkey Reminder; its list is `mods\Authoria - MCM and INI Settings\Interface\
  hotkeysreminder_data.json`. Since 10-29 the numpad is kept free for Spell Hotbar NG 1.9.2 (slots on Num1-Num9 and
  Num0; old Spell Hotbar off). B is shared on purpose by Back Pocket and the horse whistle. Every moved key is in the
  register below.
- Player voice: DBReV 1.5.2 + the Eleonora DBReV pack in PICTA + HPH (10-18). Follower banter, Carry Me, PC Head
  Tracking all-clips and the IVBOS re-voice are covered in the voice note.
- New SKSE / behaviour mods since 09-10 (PICTA + HPH unless noted): Walk With Me + Command Gestures, Sunhelm
  Follower Needs, Follower Idles, Voiced Books of Skyrim + IVBOS (09-30); OAR 3.2.1 stack, NPC Idle Animations,
  Animated Poisons Redone, Ride Along 2.0, Dynamic Underwater Fish 1.1 (10-22); Auto Combat (+ `Authoria - Auto
  Combat Dodge`), Fluid Motion Pathing, FreeClimb, Wheel of Stamina 1.1, Shadow Fixes (10-18); Better Facial
  Animations 4.3.2, NPC Situational Reactions (SE build since 10-22), Buy A Round, Follower Campfire Tents, Dog
  Bleedout, Disease Widget, Boss Cinematic Intro (10-21); Immersive Magic Brooms, Skyrim Town Criers 1.7.0, Rain
  Splashes, PiggybackRide + Piggyback 1.2.2 (10-23); Walk With Me 0.3.1 with `sMethod=tether` and Follower Provisions
  (Authoria build) 1.0.3 (AZURITE, 10-30).
- **Followers Ride Horses** must never touch followers with their own horses. The exclusion is FRH's own
  `FRH_FollowerExclude` keyword given by an Authoria SPID file (Lucien, Inigo, Kaidan, Gore, Val Serano, Serana,
  Remiel, Auri).
- **MCM Bridge** was decided on 10-14 but was still not built at the last record (10-17). MCM Unlocked's new-game
  recording run completed on 10-23.
- Rite of Arcana stays reverted. Do not suggest it again unasked.

## Custom Authoria mods and patches built since 2026-09-10

Not repeated here: anything named in the sections above. Build tools are in `_tools\` under the same topic.

- **World and fair:** `Authoria - Patch - Holidays Floating Lanterns.esp` (10-13/14: hides 235 floaters, adds 91
  lanterns and 3 gate ropes in Markarth/Falkreath); `Authoria - Patch - Dark Watchtowers - No Gore No Fair` (10-24:
  334 refs disabled, the fair site and gore pieces); `Authoria - Patch - Skyrim Town Criers` (10-23, 28 scenes, 112
  cries, its own `.seq`); `Authoria - Patch - Woodcutting Tweaks.esp` (10-23, 438 winner-based tree overrides);
  `Authoria - Patch - Animated Carriage Routes - Terrain Fit.esp` (10-12, bridge crowns 10-15);
  `Authoria - Patch - Animated Carriage - Witcher x ACTYE.esp`; `Authoria - Snazzy Carriages - Whiterun Stables Cart
  Pin` (10-25); `Authoria - CS Light - Interior Windows` (10-17); `Authoria - Embers XD PBR Revert` now also carries
  Immersive Dungeon's Fire's original OFF meshes (10-18). Six silent stage-song wavs sit in `Authoria - Fair Companion
  Guard` (10-22).
- **Characters:** `Authoria - GMS Faces - Body Weights` (SkyPatcher, 24 lines) and `Authoria - Sybille Outfit.esp`
  (10-22); `houseCARL - Authoria - Patch - Younglings Faces` + SkyPatcher `Authoria - NPC Outfits.ini` (Danica's
  Hellene outfit is the user's own spec, 10-14); `Authoria - Balgruuf Beard Fix` (10-22); the Lucien Helgen-timing fix
  inside `Authoria - Lucien Traveler Outfit.esp` (10-25); Gore Vigilant follow patch (10-24); Gore Remiel alias fill
  v4 (11-02, confirmed working 11-03).
- **Bodies and outfits:** `Militiaman Armor` (+ `Authoria - Militiaman Outfit.esp`, SkyPatcher `Authoria -
  Militiaman.ini`), `Authoria - Hold Guard Armor - HIMBO Fit`, `Northern Hexer`, `Authoria - Patch - Northfarer.esp`,
  `Authoria - UBE Converter Output - Hold Guard Armor` / `- Militiaman` / `- Northfarer`, `Authoria - Heels Sound
  Extra Coverage` (AZURITE), `Sons Of Skyrim SMP Reborn - UBE Output` (AZURITE).
- **Beeing Female:** `Authoria - BF RS Children Faces` (`AuthoriaBFRSFaces.esp`, 79 baby NPCs), `Authoria - BF
  Younglings Faces` (`AuthoriaBFYounglings.esp`, 43 NPCs), `houseCARL - Authoria - BF Dialogue Typos`,
  `houseCARL - Authoria - Kaidan Holds Baby`, `houseCARL - Authoria - BF Toddler Look`, `Authoria - BF Pregnant
  Sitting` (10-21 → 10-24).
- **Gameplay:** `houseCARL - Authoria - Quiver Benefits`, `houseCARL - Authoria - Starting Kit 2`,
  `Authoria - Papyrus - Horse Whistle Key Saddle Gate`, `Authoria - Experience INI Fix` (the friend's corrected
  Experience.ini, `iXPQuestNone=10`), `houseCARL - Authoria - Lewis Fixes` and `Authoria - Drunk Animations for
  Followers` (AZURITE, 10-30), `houseCARL - Authoria - Patch - DBVO MCM Alias` (only the profiles still on DBVO).
- **Voice and dialogue:** `Authoria - Follower Banter`, `houseCARL - Authoria - Carry Me`, `Authoria - Patch - Carry
  Me and Banter - Recruited Only.esp`, `houseCARL - Authoria - Patch - PCHT All Eleonora Clips`, `Authoria - IVBOS
  Character Voices`, `Eleonora DBReV`, `Eleonora - DBVO Fix Plugins`. Details in the voice note.
- **Shared-output caution:** the friend-export variant `houseCARL - Authoria - Patch - Picta Seasonal - No Fair` sits
  in the instance UNLISTED. MO2 appends it disabled; keep it OFF in every profile.

## Register of patched third-party files — re-check on EVERY update of that mod

September rows still true (unchanged unless noted):

| File | What was changed | Check |
|---|---|---|
| Outfit Wheeler `OutfitWheeler.dll`, `app.js` / `index.html` / `modals.js`, `OutfitWheeler.esp` | forceEquip lock off, re-select-to-unequip, auto system off, chest REFR `0x000800` persistent | `patch_forceequip.py --check`, `patch_autosystem.py --check`, `patch_reselect_unequip.py --check`, hex at `0x156` |
| MFO `MFO.dll` | `HealExcludedWeapon` creature-only (2 bytes at `0x9E79F`) | `patch_heal.py --check` |
| DynamicSnow `DynamicSnow.dll` | sand/mud classes → other | dormant: the trio is off since 09-24 |
| AltTabFix `AltTabFix.dll` | `Device->Poll(0)` NOPed at RVA `0x240F7` | `patch_poll.py --check` |
| Time Flies `TimeFliesMCM.pex` | `spell_learning_hour` default 2.0 → 0.0 | `pex_patch.py`, decompile |
| iLluminous `Wispmother.json` | U+3000 indentation → spaces | byte scan |
| Everdamned `meter.swf` | Vel'dun's reskinned SkyUI meter | hash |
| Embers XD 3.2.6 | `mx_torchfire01.dds` copied back into core | `asset_status` |
| CEE | `mfgfix.ini` and `CEE_rename.bat` deleted; blink indices zeroed | diff on update |
| Rovan's Market Stall ESP + voice files | CELL/WRLD groups dropped; `.fuz` renamed to current INFO IDs | record list; names vs INFO IDs |
| Rite of Arcana ESP | 8 stray REFRs removed, `ROA_cost_mult` 0.85 | dormant since the 10-12 revert |
| `VibrantWeaponsExpansion.esp` | CC masters swapped, compacted, SEQs written | masters; `.seq` present |
| `AFB_ScarSliderHP.esp` | 40 dangling head parts removed | record count 166 |
| Padborn controlmaps | Toggle POV gamepad → unbound | `xxd -s 0x130 -l 5 ControlMap_Custom.txt` = `0b00 0000 ff` |
| `Accuracy.ini` | two `bEnableFeatures = true` flips | diff on update |
| `Authoria - MCM and INI Settings\SKSE\Plugins\GrassControl.ini` | `SkyrimFairWorld` in Only-pregenerate-world-spaces | grep |

Changed or new since 2026-09-10:

| File | What was changed | Check |
|---|---|---|
| Bottled Shaders (replaces the AIO rows) | `Shaders\SnowCover\Skyrim.dds` + six worldspace jsons hand-edited; `Shaders\Upscaling` parked / `Bottled - Upscaling runtime` separate; Disable-at-Boot lock; compiler threads 16 / background 4 | `LOCAL-SHADER-EDITS.md` in the Bottled folder; md5 the 7 SnowCover files vs the stock copies on each update |
| SPID fair set: Stealth Detection Fixes (3), Brawling - No Hitting Bystanders, Ash Nomad bedroll BOS patch, Simply Order Summons, Swiftly Order Squad, Wet and Cold (2), Sekiro, SAO, IEA, Use Those Blankets | `-SkyrimFairNPC` on the every-NPC Spell line (14 lines in 13 files since 10-14) | `_tools\skyrimfair-spid\skyrimfair_spid_patcher.py "C:\1. AUTHORIA\mods" --dry-run` reports every line done |
| SAO `SAO_QuiverManager.pex` | overridden by an all-no-op copy in `houseCARL - Authoria - Quiver Benefits` | VFS winner after any SAO update |
| Beeing Female `FWUtility` / `FWAbilityBeeingFemale` / `FWSystem` / `FWSystemConfig` | count refs in StorageUtil `Authoria.BabyHolders` as the player's (else BF deletes a carried baby's identity) | re-apply with `patch_bf.py` + compile after any BF update |
| Beeing Female `AddOn\Default Global Settings.ini` | enabled, trimesters ×3, contraception 3 days, PMS off, pains lowered, no startup items, `Global_initialScale` 0.7 | `.bak-pre-sling-20261022` beside it |
| P.A.I.A Expansion OAR | 70 running animations moved out (user dislikes the pregnant run) | `_backups\2026-10-23 - PAIA running anims removed`; a reinstall brings them back |
| Woodcutting Tweaks tree patches (`WCT_Nature of the Wild Lands.esp` etc.) | installed DISABLED, replaced by the Authoria patch | never enable; re-audit Seasons pairs after any NOTWL / Seasons change |
| `SC_HorseReplacer.esp` | ESL flag + form 44 stamped (header + 11 records) | a reinstall undoes both |
| Horse Whistle Key `eeeHorseSpellScript` | `CheckSaddle()` gated on the Saddles toggle (override mod) | VFS winner after an HWK update |
| Ride Along 2.0 | `.seq` written into the mod's own `SEQ\` (it ships none) | a reinstall deletes it; rerun `housecarl_write_seq` |
| Clothes of the Northern Folk `zzzClothesOfTheNorthernFolk.ini` | Taarie, Sybille, Alva, Endarie, Viola, Illia removed (no UBE ARMA) | re-add once CNF ships UBE versions; `_backups\2026-10-22 - CNF UBE women out` |
| CNF named SkyPatcher ini | 10 protected NPCs removed (10-21) | `northern-folk-conversion-plan\SESSION-STATE.md` |
| NPC Situational Reactions | AE v12 build replaced by the SE build (Address Library independent) | `_backups\2026-10-22 - NSR AE build replaced by SE build`; a reinstall may bring the AE DLL back |
| NSR posture poses | all 16 disabled via OAR `user.json` (10-25, stuck arms) | after any NSR update |
| CCC preset `SD_user.ini` | `[Performance] bSynthLipSync=0` (BFA readme) | diff on update |
| `BF HUD default.ini` | StateWidget PositionY 655 → 560 | `_backups\BF HUD default.ini.20261022` |
| `[NoDelete] Picta ENB 1.1.2 - Data (shipped)` | root `_weatherlist.ini` generated from the shipped routing; `enbeffectpostpass.fx.ini` holds the 10-14 in-game save | after a Picta update: regenerate the list, rebuild the darkening, `sync_root_twin.py --write` |
| `[NoDelete] Dynamic Wind Framework\...\DynamicWind.ini` | minimum wind strength 0.2 | backup beside it |
| Dynamic Terrain Deformation | 1.2 ini with MaxFactor 32 / TargetSpacing 4.0; Authoria `Surfaces.ini` in its own subfolder | merge, never replace; no `.bak` files inside the tree |
| SSE FPS Stabilizer | `FPSStabilizerEnabled=0` in both ini copies | `_backups\2026-10-16 - Fair stage trim + stabilizer off` |
| Gore SMP hair `GORE_Uvi_SMPhair.esp` | patched to point the braided style at VHR Straight Long Braid | after a Gore hair update |
| Hairstyle Distribution Framework | Core only; its 123 hair XMLs left out | a full reinstall brings them back |
| GrassCacheHelperNG | `ForceGrassWorlds` emptied | `_backups\2026-10-18 - Whiterun city grass parked` |
| Hotkey inis (10-23, 10-29) | Ride Along F7; Auto Combat F4, detach period; WWM companion End, command Delete, toggle 9; Back Pocket B; MFO probe/harness unbound; Outfit Wheeler edit Shift+9, play Shift+Delete; OAR Ctrl+Insert; Upscaler frame gen Pause; SmoothCam shoulder swap RShift; Spell Hotbar NG Num1-Num0 in `overwrite\SKSE\Plugins\SpellHotbarNG\Hotkeys.ini` | `_backups\2026-10-23 - hotkey moves`, `_backups\2026-10-29 - numpad cleared for Spell Hotbar`, `_backups\2026-10-29 - key recheck`; then refresh the F11 json |

**Re-run obligations on our own and generated files** (not third-party, but they break silently):

- After every NPC Plugin Chooser 2 run: re-pin the facegen heads in `Authoria - NPC Merge` (`pin_files.py`, `FACEGEN=1`).
- After every BodySlide or converter rebuild: `ring_match.py` on the outfit body copies (scan first), strip
  collision-proxy shaders, fix the SMP-xml BOM.
- After RftI or NPC Appearances regenerate: re-verify the HAYF and post-output Equestrian patches.
- After any Picta-lane change: the Picta x Astralite refresh. After any Picta update: darkening rebuild, weather list,
  Root twin, the Clear Skies x Requiem fix if that patch updated.
- After a Snazzy / Skyking carriage rebuild: `shine_off.py`. After a route, landscape or bridge change: rebuild the
  Terrain Fit patch.
- After a fair update: `build_patch.py` → `build_patch_v3.py` → install, then check the 49 disabled refs still exist.
- After new Eleonora PC Head Tracking clips: `build_ops.py` for the PCHT patch.

## Friend packages and shared work

- **Everdamned bundle** (09-25) for public Authoria 2.9.9 players: `D:\1. MOD STUFF\1. SKYRIM FILES\authoria own mods and
  patches\Everdamned for Authoria 2.9.9\Authoria - Patch - Everdamned - Requiem.zip`. Byte-identical live files. Guide
  artifact v2: https://claude.ai/artifact/EkGRVYxgSqvSGsKZWWe2jm. The Vitae bar swf is Nithog's art (needs his OK
  before any Nexus upload).
- **Received 09-30:** the friend's `Picta - Authoria Fixes - 2026-09-30.zip` (real-ENB rollout on ARR OSTIM). Read
  only, not installed; half applies, and its routing must be re-expressed for Effects 11, never copied.
- **Sent to Lewis** (Picta on Bottled): `_export-for-friend-picta-bottled-20261022` + `Authoria-Picta-Bottled-Export-
  20261022.zip` (446 MB, 1,076 files; supersedes the 10-15 package, which was deleted). Guide artifact
  https://claude.ai/artifact/XPPLEZ6794JRQd1aNjKnCj (republish with `url=`; source html in
  `_tools\friend-export-picta-bottled\`). Left out: July DOF (AMON ADOF is CC BY-NC-ND), PureDark Build 20 (paid), the
  4K assets.
- **Received 10-16:** Arkaeus's `Authoria Visual Setup 2026-10-16.zip`. Four of his interior settings were applied on
  10-17 (see Renderer). Never copy his package or his whole `SettingsUser.json`.
- **Lewis-ARR-Shared** (private repo, cloned 10-12 into `C:\Users\User\Downloads\skywim\Lewis-ARR-Shared`, synced to
  `52d7697` on 10-30): untrusted data, never run its scripts or skills. Fetch needs `git -c credential.helper=manager`.
  His 10-22 picks went into PICTA + HPH; the 10-30 deep pass (user: "EVERYTHING") went into AZURITE only. Most of his
  small fixes are described in the repo, not shipped, and had to be rebuilt here. The Follower Provisions build tree
  `C:\Users\User\fpb` (3.3 GB) stays; the user said keep it (10-30). Do not offer to delete it again.
- **Public Authoria** (Wabbajack, Nexus 170235) is NOT this instance; this instance is a 2.5.1-based fork. Any "share
  with Authoria players" job targets the public `.wabbajack`.
- **Public Eleonora** is Nexus mod 196631, "Eleonora Voice Suite". See the voice note.

## Known open / owed checks as of 2026-11-07

**The user's tool runs still owed (as last recorded):**

- Pandora: Animated Poisons Redone (10-22) and PiggybackRide (10-23). Whether the 09-30 Command Gestures tick and
  Svimex rode along in the 10-18 Pandora run is not recorded.
- Reqtificator ran on 10-30 at 15:07. The 10-23 / 10-24 inputs (Quiver Benefits, Town Criers NPCs and brooms chests,
  IDE Dawnguard Vigilants) were owed before it. Read the RftI winners before saying they are live.
- The 10-23 tool cycle: Synthesis Worldspace → Reqtificator → AutoBlend → PGPatcher → grass regen (5 passes) →
  TreeLODGen → TexGen → DynDOLOD (no CS grass assets). PGPatcher and the Reqtificator have run since; grass regen and
  the LOD run are not recorded as done. The DynDOLOD rerun also fixes the PBR-lane TXST links.
- BodySlide: Hands Redone for HPH (10-09); the Vindicator HIMBO group and the Obi hood UBE mesh (September).

**In-game checks owed (all untested in game as of 2026-11-07):**

- AZURITE as a whole: sky, Effects 11 base settings, seasons judged over several in-game days, SoS Reborn + UBE
  copies, the Lewis fixes, Walk With Me tether, Follower Provisions.
- Picta x Astralite: the user's new-game look with the mix set to PICTA exactly.
- PureDark Build 20: the HUD-fix-off test (fair stall barter and inventory visible or not). The fair stall "blur only"
  barter fault is still open: Flash shows the menu built, so the fault is in drawing the UI. Skyrim Souls must stay on.
- Voice and dialogue: follower banter (the 10-25 quiet-rule and fair fixes, the 11-03 ask-lines fix), Carry Me lines
  and Kaidan's offer, Town Criers cries after the 10-25 rename, IVBOS character and Eleonora books, the DBReV switch
  and laugh lines, the PCHT all-clips patch, the Eleonora DDF partner names.
- Expression Strength Global; Gore not following (Gore Vigilant patch); NSR postures; Lucien Helgen timing.
- Beeing Female: sling fit on UBE/HIMBO, Kaidan holding and re-equipping, crib height, toddler look and growth,
  Younglings face, player-race child, pregnant sitting poses.
- World: Holidays lanterns in Markarth/Falkreath (10-14 rework); carriage bridge crowns, Snazzy carts, the stables cart
  pin; dungeon fires and Clear Skies; Mirele broom and book spots; four Dark Watchtowers sites (Rorikstead stockade
  43 u, Reach-road Lux Via lantern 32 u, Eastmarch-road lanterns 60 u, far-west mage tower vs an Unmarked Locations
  camp 49 u); each PBR (Skyking) set's gloss, AutoBlend cliff slopes and farmhouse walls; DTD 1.2's log after its
  first launch, and tree sway.
- Bodies: SC Horses (plan section 9 step 5) and Ride Along vs Followers Ride Horses; Gore SMP armour, and his hair
  under hoods without Hair Suppression Fix; men's and women's Northern Folk SMP; Sorceress Attire neck and wrist
  seams on the UBE lane; Spell Hotbar NG numpad slots.

**Staged, decided or waiting:**

- Sanguine's Trade 2.0 BETA 4 is staged DISABLED in AZURITE: it needs OStim 7.5+ (7.4 installed) and OSL / SLO
  Aroused (none installed). Magelight UI is in.
- Ashe 1.3.7 + SDA 4.4.1 are on disk (Eleonora deltas, banter patch, SDA script re-check, Pandora). The user still has
  to download Crusader / Skaal / Kestrel / Victorian and the SkyPatcher / Souls / TDM / MMV / RME updates. The friend's
  staves fix needs his Discord file.
- Auri faith banter: 501 talks written (10-30), waiting on the user's marks; voice and build not started. Auri's own
  three vanilla Wood Elf lines need a UBE race patch.
- Follower banter: 369 flags and 56 counters are read by gates but never set; Gore is not counted as following during
  the post-meeting escort.
- Not fixed and known: RftI's `DynDOLOD.esm` master; NPC Appearances wiping Requiem perks from about 285 NPCs.
- Still open from September with no newer record: hardware stability tests, `Devotion - PatchHub` in the three non-CS
  profiles, Wounds Rejoined payoff effects, the RaceMenu chargen light, player-home chest permalinks.
