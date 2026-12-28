# Authoria — Instance State and Architecture, September 2026

**Class:** ARCHIVE field note. What the Authoria instance IS as of 2026-09-10, and where the detailed
ledgers live. Successor to [AUTHORIA_2026_08_STATE.md](AUTHORIA_2026_08_STATE.md) (2026-08-31), which
stays for its history but is superseded wherever the two disagree. Read
[AUTHORIA_WORKING_AGREEMENTS.md](AUTHORIA_WORKING_AGREEMENTS.md) first.

## Instance layout

- Portable MO2 2.5.2 at **`C:\1. AUTHORIA`**, game root `C:\1. AUTHORIA\Stock Game`. ~3,900 mods.
- **Six profiles**; `selected_profile` in `ModOrganizer.ini` is **`DEEZ CS NUTZ - PBR`** (the main play
  profile since 2026-08-28). The CS trio (`DEEZ CS NUTZ`, `DEEZ CS NUTZ - PBR`, `PICTA EXPERIMENT`) runs
  Community Shaders + Light Placer + the `[NoDelete]` block and is where Outfit Wheeler, MFO, the arrow
  suite and the upscaler live. `DEEEZ NUTTZZZ` and the two `Authoria - Requiem Reforged - *` profiles
  are legacy ENB profiles without the `[NoDelete]` twins; the two Reforged profiles also lack Padborn
  and Complete Controller Setup (vanilla gamepad map there — R3 = lock + POV together, not fixed).
- **Full-plugin census 2026-09-04** (of 254): Main 199 · NSFW 208 · DEEEZ NUTTZZZ 232 · DEEZ CS NUTZ 240
  · PBR 242 · PICTA 243. Never quote a count taken while MO2 is open.
- **The user's archives live in `D:\1. MOD STUFF\1. SKYRIM FILES\`** (reorganised 2026-09-03 into
  `animation / armor / CS / creatures and npcs / gameplay and quests / pbr textures / racemenu / tools and
  frameworks / ui / voice and dialogue / weapons / weather / world and homes / authoria own mods and
  patches / _projects / _not skyrim / _DUPLICATES (safe to delete)`; `_ORGANIZE-LOG-20260903.csv` maps every
  old path). `C:\Users\User\Downloads` is nearly empty now. Five `- ` prefixed folders there are
  hands-off. Only byte-identical duplicates were quarantined — older versions can be the LIVE one.
- Authored work: `houseCARL - Authoria - <thing>` (houseCARL-generated) or `Authoria - <thing>`
  (hand-built / asset-only). Backups: `_backups\<date> - <label>\` per job, profile files as
  `*.bak-<tag>-<date>` beside the originals, `D:\AUTHORIA 2.0 DELTA RECOVERY` for hotfix bundles.
- **The machine is unstable** (i9-14900K, four DDR5-6400 DIMMs; kernel faults zero-fill open files —
  see [SKYRIM_CRASHES_INPUT_AND_UPSCALING.md](SKYRIM_CRASHES_INPUT_AND_UPSCALING.md)). Hardware tests
  recommended 09-01 and not yet done. Back up before every write.

## Helper tooling (yours to run, never the user's)

`_tools\` — `alttabfix-poll-patch`, `blackreach-grass` (bake driver + NR land-patch builder),
`dav-cosave`, `dynamicsnow`, `eleonora-dbvo`, `hang-dump`, `home-containers`, `ifd-lydia`,
`magic-pariah-mm-rig` (nifrw / graft / clothrig), `magpie-manor`, `mfo-heal-patch`, `mirele-water`,
`mod-install-helpers` (fomod_tool, pex_patch, esl_candidates, plugin_census, choice files),
`oes-cosave`, `orf`, `outfit-wheeler` (add_keepers + three patch scripts), `padborn` (source + build),
`requiem-clothing-patch` (esp_tools writer), `save-forensics` (save_plugins / save_globals /
save_inventory), `smp-audit`, `ube-neck-pin`; plus `tools\nifcheck` (trishape_cut, nifdump).
Scratch scripts referenced in notes (the SteamStub decrypt, runbooks) lived in session scratchpads and
may be gone — the notes carry the method.

## The plugin budget

Unchanged in mechanics from the August note (254 full-plugin cap, Class A exhausted, author every
override-only patch light at creation, recount before and after). Every September addition shipped
light. `.esl`-EXTENSION files are hoisted into the master block, so a patch that must load after an ESP
master is a FULL `.esp` with the light FLAG.

## The Requiem layer

Unchanged: `Authoria - Reqtificated - Armor Folder.esp` is the outfit comparable; `Authoria - Patch -
Reqtificator Masterlist Relief.esp` must never be disabled; the arrow suite and Archery Locational
Damage are load-bearing; `Authoria - Starting Kit.esp` free entries carry NO conditions. Added since:

- `Requiem - Essential Stay Down` (EssentialStayDown.esp) makes any downed essential whose combat state
  never clears effectively permanent — Ashe stuck for five minutes on 09-08. Revive: reload (combat
  state is not saved), `prid <ref>` + `stopcombat`, or the mod's own plug item on activate. Removing or
  re-tuning the ESP is the user's call.
- `Authoria - Requiem - Companions Giant` — one SkyPatcher line (`healthMult=2`) on the training-dummy
  giant; the armour skills are the next dial.
- `houseCARL - Authoria - Patch - Rovan Market Stall - Requiem` (price multiplier 1.0, Speech curve
  mirrored to Requiem's barter, the "Market Stall Bag" standing in for the author's craftable kit),
  `Authoria - Burlesque Dress - Requiem Clothing.esp`, `houseCARL - Authoria - Isekai Novice Adventurer -
  Requiem`, and the 08-27 weapons batch in `Authoria - Patch - New Weapons - Requiem.esp`.
- Reqtificator reruns are owed after any of these change an NPC/armour/weapon input; the user runs it.

## Visual stack (CS profiles)

- Renderer: the **Community Shaders AIO dev build of 2026-08-24** (`CommunityShaders_AIO-2026-08-24T14-31Z`)
  + Effects 11 + Silent Horizons 2 **1.10** core + Soul Core ENB preset data + Lux CS + Astralite
  Weathers + Seasonal Weathers Framework. ENB binary, KiLoader, EVLaS disabled. The 08-24 build has NO
  fire melt (removed upstream, unpatchable) and adds Procedural Grass, which is **ON by the user's
  explicit choice**.
- **Local edits to the AIO** (ledger `LOCAL-SHADER-EDITS.md` in `[NoDelete] Community Shaders AIO`):
  `ApplyVolumetricRaysPS.hlsl` negative clamp only; `Shaders\SnowCover\Skyrim.dds` valley clamp; the six
  `SnowCover\*.json` worldspace configs (snow line pinned, Tamriel tree tint off). **`SnowCover.hlsli`
  is STOCK since 08-24 — the user instructed that no foliage-hue edit be forwarded**, so grass hues above
  198° still double by choice. **`Sky.hlsl` is stock again since 08-27** (the Picta atmosphere reverted,
  hash-verified); the ledger's section 5 predates that revert. Clear the shader cache after any shader
  edit.
- **Upscaler: PureDark Skyrim Upscaler AIO Build 13 Hotfix1 — ACCEPTED STATE 2026-09-02, DO NOT TOUCH
  WITHOUT ASKING.** `SkyrimUpscaler.ini` in the mod folder: FG on, `mEnableDynamicMFG = true` (user's
  choice, it reduces the trail), `mDynamicTargetFrameRate 60`, `mFGFrames 2`, `mFPSCap 0`,
  `mEnableHUDFix = false` (the user wants the ReShade menu on F7), `mHUDFixMethod 0`,
  `mRenderReShadeBeforeUpscaling = true`, NR on (style 2, automask, UI correction, intensity 2.0 since
  09-07), `mQualityLevel 5` (DLAA), `mMipLodBias 0`, DLSS preset as saved. `SSEDisplayTweaks` = the tuned
  copy with `EnableVSync=false` / `EnableTearing=true`; NVCP VSync on + G-SYNC (user side); DoF 1. CS
  Upscaling parked in `_backups\2026-09-02 - CS Upscaling removed for PureDark B14H2\` AND locked with
  `Disable at Boot → Upscaling`. Build 14 Hotfix2 folder kept DISABLED (posterizes); Build 13's folder
  holds the genuine `nvngx_dlssnr.dll` / `sl.dlss_nr.dll` — never clean-reinstall.
- **Racemenu Enhancer stays enabled** (rule). Hair Specular is OFF (ported hairs). Unified Water is
  disabled at boot (the missing-water fix, re-asserted 08-27). `iNumFocusShadow = 4`.
- `DEEZ CS NUTZ - PBR` has its own `Authoria - PG Output - PBR` plus `Authoria - Embers XD PBR Revert`;
  the other profiles share `Authoria - PG Output`. A mesh replacer is invisible until its PG copies are
  removed.
- Weather colour: the Astralite dawn/dusk patch is a NO-OP (all 146 records byte-authored again); the
  exterior cast was Screen Space GI. Val Serano maples red in three seasons via
  `Authoria - Val Serano Red Maples`.
- DynamicSnow trial live in the two CS profiles (classifier patched 09-06; rollback = flip 3 modlist
  lines, never restore the stale `.bak-snow-20260827`).
- Light Placer additions since August: `Authoria_SpellHandLights.json` (casting-art lights, 09-09, test
  pending), Blackreach flora/mushroom lights, oil-lamp trap lights with a 74-ref blacklist, Embers via
  Light Placer; iLluminous Elementals owns the three vanilla atronachs (Glow Coverage cut back).

## Body and outfit architecture

Unchanged from August (two lanes; UBE races have `ArmorRace = null`; rigid items need only the race on
the original ARMA; the neck pin; the lash retype). Added:

- New outfits since 08-31: Magic Pariah (with grafted Meadowlark-then-Helga-style physics, v4 09-06, in
  game unconfirmed), Burlesque Dress, Isekai Novice Adventurer — each with a BodySlide group, a UBE
  converter output above the curated one, and a Requiem clothing patch. Converter outputs of 09-03 had
  the SMP-xml BOM mangled and collision-proxy shaders minted; both fixed by hand and both regress on a
  re-run.
- `Authoria - SMP Restored (…)` carries the hand-fixed `!UBE` shawl (purple-square fix) and the
  strip-collision-shaders script.
- Serana: UBE replacer's Wine Duchess outfit restored (the Haberdashery redirects removed), hood = Obi's
  Hood & Steel wired into SDA (the UBE hood mesh must be BodySlide-built by the user or it equips
  invisible), Wet and Cold hood distribution excluded by SPID. `Universal Serana Hood Patches` is inert
  for her.

## Runtime systems in play (and their patches)

- **Outfit Wheeler 3.0** (CS profiles only): INI at
  `Authoria - MCM and INI Settings\SKSE\Plugins\OutfitWheeler.ini` (Shift+Y edit, Shift+Z play, RB +
  D-pad Down). Three binary/JS patches live — forceEquip lock removed, re-select-to-unequip restored, the
  auto system OFF (the test of the user's water diagnosis) — plus the chest REFR renumbered to `0x800`
  (file offset `0x156`) and made persistent. Auto-stash ON. `add_keepers.py --snapshot / --reindex /
  --calibrate` reads both JSON shapes; 12 outfits / 86 items as of 09-04.
- **OES NG**: Automatic mode; the player is tracked again since the new character (harmless no-op
  lines); followers keep their outfits.
- **MFO 1.1.4** with the conservative posture and the heal-strip patch; the board's per-follower
  checkbox is the exclusion.
- **Helmet Toggle 2** with every trigger ON; a cloak can orphan its slot-31 DAV override (cleared 09-06
  in two saves). **Dirt and Blood** bath-undress ON (rule). **Skyrim Souls** sleep/wait menu now PAUSED
  (`bSleepWaitMenu = false`) — the MWM crash fix.
- **Padborn 3.1.0 / Padborn.dll 2.1.0** (`Authoria - Padborn`, source in `_tools\padborn`): Layout 402,
  first-person block at engine level, R3 = TDM target lock only (`uTargetLockKey 273`,
  `bTargetLockUsePOVSwitchGamepad 0`), Toggle POV unbound in both controlmaps; the archive on D: was
  repacked with the fixed maps.
- **Alt-Tab Stuck Key Fix** with the off-thread `Poll` NOPed. **DynamicSnow** classes patched.
- **Stances**: Bear = High, Wolf = Mid, Hawk = Low; eleven Nolvus Fantasy movesets placed by measured
  pace (09-09), sword stances on the two Witcher packs. Pandora output current as of 09-09.
- **Crafting Pulls From Containers** with the merged LotD ini (Range 500, ownership respected); a
  player-home chest permalink plan awaits the user's decision.
- **Svimex (Swimming Extensions)** installed to all profiles but DORMANT until the user runs Pandora with
  its patch ticked. **Grassreach** live in 34 of 68 cells; the Northern Roads land patch
  (`Authoria - Patch - Grassreach Northern Roads Land`) is built and waits on a Synthesis worldspace
  re-run + re-bake. **Banner wind sound** silenced by `Authoria - No Banner Wind Sound` (test pending).
- **MCM ceiling** still ~126–128/128; **CRDW Automatic** rebuilds only on MO2 events — delete
  `data_textures_.cache` after scripted loose-file changes.
- Papyrus budget on the PBR profile raised to 2.4 ms (09-09, untested); Papyrus logging ON there
  (instrument + freeze cost).

## Register of patched third-party files — re-check on EVERY update of that mod

| File | What was changed | Check |
|---|---|---|
| Outfit Wheeler `OutfitWheeler.dll` | 6 forceEquip bytes → 0, toggle-unequip → 1; auto-system master flag → 0 | `patch_forceequip.py --check`, `patch_autosystem.py --check` |
| Outfit Wheeler `app.js` / `index.html` / `modals.js` | re-select-to-unequip blocks; auto-system modal default false | `patch_reselect_unequip.py --check` |
| Outfit Wheeler `OutfitWheeler.esp` | chest REFR → `0x000800`, persistent | hex at `0x156`; houseCARL resolves `000800:OutfitWheeler.esp` |
| MFO `MFO.dll` | `HealExcludedWeapon` creature-only (2 bytes at `0x9E79F`) | `patch_heal.py --check` |
| DynamicSnow `DynamicSnow.dll` | sand/mud classes → other (2 bytes) | `patch_classes.py --check` |
| AltTabFix `AltTabFix.dll` | `Device->Poll(0)` NOPed at RVA `0x240F7` | `patch_poll.py --check` |
| Time Flies `TimeFliesMCM.pex` | `spell_learning_hour` default 2.0 → 0.0 (own mod above Time Flies) | `pex_patch.py`, decompile |
| iLluminous `Wispmother.json` | U+3000 indentation → spaces | byte scan |
| Everdamned `meter.swf` | replaced with Vel'dun's reskinned SkyUI meter | hash |
| Embers XD 3.2.6 | `textures\EmbersHD\mx_torchfire01.dds` copied back into core | `asset_status` |
| CEE | `mfgfix.ini` and `CEE_rename.bat` deleted; `Expression_Random.json` blink indices zeroed | diff on update |
| Rovan's Market Stall ESP + voice files | CELL/WRLD groups dropped; `.fuz` renamed to current INFO IDs | record list; archive names vs INFO IDs |
| Rite of Arcana ESP | 8 stray REFR nudges removed, `ROA_cost_mult` 0.85 | record count 185 |
| VibrantWeaponsExpansion.esp | absent CC masters swapped; compacted; SEQs written (also base VW) | masters; `.seq` present |
| `AFB_ScarSliderHP.esp` | 40 dangling head parts removed in place | record count 166 |
| CS AIO shaders / Snow Cover map / worldspace jsons | see Visual stack | `LOCAL-SHADER-EDITS.md` |
| Padborn controlmaps (text + binary) | Toggle POV gamepad → unbound | `xxd -s 0x130 -l 5 ControlMap_Custom.txt` = `0b00 0000 ff` |
| `Accuracy.ini` | two `bEnableFeatures = true` flips | diff on update |
| Stealth Detection Fixes (3 `_DISTR.ini`), Brawling - No Hitting Bystanders, Ash Nomad bedroll BOS patch, Simply Order Summons, Swiftly Order Squad (one `_DISTR.ini` each) | `-SkyrimFairNPC` added to the every-NPC Spell line (The Wanderer's Fair freeze fix, 2026-09-30) | `_tools\skyrimfair-spid\skyrimfair_spid_patcher.py "C:. AUTHORIA\mods" --dry-run` → 7 × "already done" |
| `Authoria - MCM and INI Settings\SKSE\Plugins\GrassControl.ini` | `SkyrimFairWorld` appended to Only-pregenerate-world-spaces (2026-09-30) | grep; `.bak-fair-20260930` beside it |

## Where the long-form ledgers live

`C:\1. AUTHORIA\*.md`. Since 08-31: `MODS-ADDED-20260903-BLACKREACH-HEARTH-PADBORN.md`,
`MODS-ADDED-20260903-MAGIC-PARIAH-BURLESQUE.md`, `MODS-ADDED-20260903-ROVAN-MARKET-STALL.md` (+ `-131`,
`-141`), `MODS-ADDED-20260904-APC-ACCURACY-BACKPOCKET-SDS-SVIMEX.md`, `MODS-ADDED-20260905-SVIMEX-101.md`,
`MODS-ADDED-20260906-CPFC-LOTD-INI.md`, `MODS-ADDED-20260906-LUNA-WEAPONS-SKIRT-V3.md`,
`MODS-ADDED-20260909-ISEKAI-NOVICE-ADVENTURER.md`, `DYNAMICSNOW-DIRT-CARVING-20260906.md`,
`MFO-HEAL-PATCH-20260907.md`, `SPELL-HAND-LIGHTS-20260909.md` (+ `-COVERAGE`),
`STANCES-NOLVUS-FANTASY-20260909.md`. The August ledgers are listed in the August note.

## Known-open items as of 2026-09-10

- Hardware stability tests (XMP off, BIOS, MemTest86) not done; base framerate at native 4K is the
  standing complaint and only base fps shrinks the FG trail.
- In-game tests pending: spell hand lights, Magic Pariah skirt v4, banner silence, Outfit Wheeler auto
  system off (the water-outfit test), AltTabFix poll patch, DynamicSnow class patch, Papyrus budget.
- `Devotion - PatchHub` still ENABLED in the three non-CS profiles, winning 38 stale paths over Devotion
  1.5.0e — the user's call, unanswered since 08-18.
- Wounds Rejoined: the cut-treatment payoff effects (9 per spell, ~35 spells) are still stripped;
  awaiting go-ahead.
- Svimex Pandora run; Grassreach Synthesis re-run + re-bake; Vindicator HIMBO BodySlide group; the
  Obi hood UBE mesh build.
- RaceMenu chargen light — still unsolved (three theories killed in August).
- Player-home chest permalinks (which homes, persistence patch yes/no).

## Addendum 2026-09-24 - the batch switch (supersedes the Visual stack bullets above where they disagree)

Ledger `MODS-ADDED-20260924-BATCH-BOTTLED-DSFG-GRASS-DTD.md`. **None of it has been launched yet.**

- **Renderer:** `[NoDelete] Bottled Shaders` 1.0.0 (Nexus 192816, the AIO fork's Nexus release) is live
  in the three CS profiles; `[NoDelete] Community Shaders AIO` (08-24) is DISABLED and kept as the
  rollback. Local edits forwarded (ledger inside the Bottled folder); its `Shaders\Upscaling` parked +
  JSON lock. `Disable at Boot` = HDRDisplay, UnifiedWater, Upscaling, **ScreenSpaceGI** (moved schema),
  **ReverseZ** (first launch only). After the first launch the moved blocks (Light Limit Fix, Grass
  Lighting, Volumetric Lighting, Wetness Effects, Sky Sync) must be re-pinned from the regenerated file.
  No fire melt in this build. Fallback twins (CS 1.9.1, Effects 11 192760, Grass Optimizations 188628)
  are disabled everywhere and must never be layered over Bottled.
- **Frame generation / NR:** DynamicShaderFrameGen 0.57 experimental live on the PBR profile (0.48
  parked beside it), FSR3 2x + DLSS 5 NR chained, native 4K, MFG off; PureDark Build 13 stays disabled.
  The MFG root file (DLSSG-Transfusion) is staged DISABLED - it would replace the game root's dinput8
  proxy. The accepted 09-02 PureDark state is no longer the live config; the user chose DSFG on 09-17.
- **Grass:** NGIO 100000 / fade 0 (grid 25) + Grass Optimizations thinning off.
- **Terrain:** Dynamic Terrain Deformation SKSE live in PBR + DEEZ CS NUTZ with an Authoria Surfaces.ini
  (489 names); the DynamicSnow trial trio is OFF; Smooth Terrain back on the tuned ini.
- **Added everywhere:** OII Patch Collection (30 options), Use Special Markers (light esp, `--
  Animations --` group, before Lux), HSF Female Cross Legged (OAR), Animated Bound Weapons (light esp,
  Late Loaders; runs on SKSE Menu Framework 3.8), Bloodpool for Dismembering Framework (2 light esps,
  Early Loaders), BH farmhouse 4K (above Nordic Stonewalls), BH windmills Op3 (above Skyrim 3D
  Windmill). QuickLoot Redesigned is enabled only in the two Reforged profiles (4.x reskin; the play
  profiles run the 3.4.1 controller downgrade).
- Full-plugin census unchanged at 242/254 (all new plugins light).

## Addendum 2026-09-25

- Pre-launch re-check of the 09-24 batch (skeptic pass, all held): grass = NGIO 100000/0 wins over Grass Cache Helper by plugin load order (GrassCacheHelperNG.dll loads before NGIO-NG.dll and sets 6144/14128 at DataLoaded; NGIO applies its override at the first grass grid update), grid 25 is inside the NGIO 32-radius guard, the Bottled Grass Optimizations block keys all exist in the 1.9 DLL, the culling shader thins nothing at MinDensity 1.0 and hard-culls below 1 px, and the five seasonal caches cover Tamriel (8184 cells in spring/default). Deformation = DLL loads on 1.6.1170 via Address Library, parser is std::ifstream (no line cap, CR trimmed), Authoria Surfaces.ini has 0 overlap with the shipped lists, folder order is a lower-cased std::sort (A_Base < Authoria), Patches/ is order-proof. Renderer = Bottled wins every file it ships, Disable-at-Boot names match the DLL, the Version key upgrades instead of resetting. Watch items: ReShade (dxgi proxy, Northman II preset) is enabled in the PBR profile and has never run with DynamicShaderFrameGen; DTD SnowSparkle and Bottled Footstep Particles both throw snow; grass keeps land height under DTD-raised Type=Snow ground.
- Batch 2 installed: Ufok Sorceress Attire (Clothing lane, 3BA + native UBE lane, Skirt Fix 1.31, PBR 4K on the PBR profile) with a per-outfit Requiem economy patch `Authoria - Reqtificated - Sorceress Attire.esp` (ESL, forwards the UBE-patched ARMOs); High Quality Hearth PBR 1.2 above the 1.1 mod (PBR profile only, 02 pit shadowed by the PG output until a rerun); Upper Class Furniture Upgrade 4k above The Royal Seat - AIO (benches now from it; PG output shadows 11 meshes until a rerun). Ledger: `MODS-ADDED-20260925-BATCH2-SORCERESS-HEARTH-UCFU.md`. BodySlide builds and the PGPatcher rerun are owed by the user.
