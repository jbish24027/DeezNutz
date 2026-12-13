# Batch install 30 Oct 2026 - profile "DEEZ CS NUTZ - AZURITE E11 TEST" ONLY

Rule used: every update went in as a NEW mod folder, enabled only in this profile; the old folder is disabled
here and untouched for the other nine profiles (rollback = re-enable the old folder). plugins.txt / loadorder.txt /
plugingroups.txt were NOT changed (restored byte-identical from `*.bak-batch-20261030`; no plugin names changed,
so the plugin census is unchanged). modlist.txt backup: `modlist.txt.bak-batch-20261030`.
Helper scripts (session scratchpad): inst.py, inst2.py, inst3.py, inst4.py, bottled_build.py.

## Installed
| New folder | Replaces (disabled here) | Notes |
|---|---|---|
| Needs Widget AIO 2.6 | - | new; needs SKSE Menu Framework (present). Settings: F1 menu |
| Needs Widget AIO - NSFW Mod's Icons 1.3.6 | - | new; needs AIO 2.5+ |
| Beam Walking Assist 1.4.0 | Beam Walking Assist 1.3.0 | same 136 files |
| RaySense - Edge Lookdown 1.1 | RaySense - Edge Lookdown 1.0 | same 9 files |
| Walk With Me 0.3.1 | Walk With Me 0.2.5 | keys re-applied: iToggleKey 10, iCommandKey 211, iCompanionKey 207 (reload 88 already default) |
| Walk With Me - Command Gestures 0.3.1 | Walk With Me - Command Gestures 0.2.2 | Nemesis files -> **Pandora rerun owed** |
| Fight With Me 0.5.0 | - | DLL only; ini: iKey 199 (Home), overhead key 0, order keys 0 (per 29 Oct plan) |
| Follower Campfire Tents 2.1.1 | Follower Campfire Tents 1.0.0 | FOMOD: English, no Miraak, Regular Campfire.esm (it is not ESL); new esp is ESL-flagged, masters Skyrim/Update/Dragonborn |
| [NoDelete] Bottled Shaders 1.0.22 | [NoDelete] Bottled Shaders (1.0.11) | see below |
| Bottled - Upscaling runtime 1.0.22 | Bottled - Upscaling runtime 1.0.4 | disabled, like the old one (Upscaling files parked) |

Bottled 1.0.22 details are appended to `local-shader-edits.md` inside the new folder: Skyrim.dds + Tamriel.json carried
over; Markarth/Riften/Solitude/Whiterun/Windhelm snow jsons were retuned upstream, so the six standing edits were
re-applied onto the new stock files. Overwrite `SettingsDefault.json` / `ShaderCache` NOT moved aside (shared by all
profiles) - do that before the first launch if the menu looks wrong.

## Skipped / not done
- SkyTimber 0.2.27: installed copy is already 0.3.5 (newer) - download is obsolete.
- (First-pass list; Khajiit fur, the guard set, Sons of Skyrim Reborn and Sanguine's Trade were handled in the
  "Second pass" section below.)
- Integration checks (Eleonora / HIMBO+UBE / Requiem / Seasons): the installed items add no bodies, armor, weapons or
  world content. Tents 2.1.1 and Walk With Me 0.3.1 ship updated plugins (dialogue/packages only; Tents' lines are
  answered with followers' own voices and its own voice files). NOT yet checked: Tents 2.1.1 plugin vs Requiem follower
  dialogue and any Eleonora need - open item.


## Second pass (same day, user away) - profile still AZURITE E11 TEST only
PG Patcher + Pandora were run by the user before this pass. Plugin census after: 247 of 254 full slots (both new
plugins are ESL).
| Item | What was done |
|---|---|
| Dynamic Khajiit Fur Shaders 1.4 | FOMOD simulated (fomod_tool) and written as one folder: Female CBBE/3BA, Male HIMBO, Paw No; textures = Enhanced Khajiit (female Full Furry, male Abs - judged from the installed 4096 body textures); races Ohmes-Raht; overhauls ja-Kha'jay + M'rissi + Chie; fur length Medium. All files are new `_shell` files, no conflicts. Placed above Fluffy Half-Khajiit 3 - Diamond Texture. Re-run the FOMOD for Extra Fluffy / Subtle. |
| 1GuardArmorSE v2 (no plugin) | New folder BELOW "Authoria - Hold Guard Armor - HIMBO Fit". Real fix found: Authoria's Hold Guard patch references 1stPersonCuirassF_1 / M_1 which NO enabled mod provided; v2 supplies them. The 1GuarfArmor.esp is deliberately left out (Authoria's own patch plugin is used). v2's only changed mesh (Morthal F) is shadowed by the SMP-patched file in HIMBO Fit. |
| HDT-SMP Hold Guard / Militiaman Armor Patch for HIMBO | BodySlide source packs only (nothing built). The installed HIMBO Fit already carries the same physics; building these would shadow it. |
| Sons of Skyrim SMP Reborn 3BA + HIMBO patches | BodySlide source + SMP xml, placed above "Sons of Skyrim v2.0 - 3BA". NOT built. User must build in BodySlide; then UBE copies (me) and a check of "Authoria - Sons of Skyrim SMP Cloaks - Female and Markarth". The "Vanilla Bodies" archive (main meshes for vanilla body) not installed, as planned. |
| Sons of Skyrim - SMP Shield Back Collider + Xtudo Fixes Patch | Two ESL plugins added after SonS_HDT_patch.esp (plugins/loadorder/plugingroups in lockstep, group Gameplay - Armors and Weapons). Smaller-Shields-on-Back option skipped (that Xtudo mod is not installed). |
| Sanguine's Trade 2.0.0 BETA 2 | STAGED DISABLED next to the enabled 1.0. Needs Magelight UI (Nexus 193303), not installed; BETA-3 (29 Oct) fixes the replacer overwriting other mods' files. FOMOD choices match 1.0 (OStim Standalone, replacer, both outfits). Plugin names identical to 1.0. The four ST BodySlide presets from 1.0 were copied across. Only plugin depending on ST: Requiem for the Indifferent.esp (Reqtificator output). |

Trap found: the profile plugins.txt/loadorder.txt/plugingroups.txt are LF files with 2 stray CRs, so `profile_edit.py`
read_lines() splits on CRLF and turns the body into ONE giant line (add_plugin then fails, save() writes an extra blank
line). Plugin lines were edited by hand (LF in, LF out); modlist.txt was normalised to LF.

## Third pass (same day) - Sons of Skyrim SMP Reborn BodySlide builds, done by Claude at the user's request
User: "you do the bodyslide you have the skills now". Built WITHOUT the BodySlide window with `_tools\bodyslide-build`
(see its README). Preset "- Zeroed Sliders -" = set defaults; _0 = small, _1 = big; BuildMorphs -> .tri.
Method proven against a mesh BodySlide built itself (Sons v2.0 Whiterun ArmorF): vertex positions identical, .tri within 0.0001.
- 73 slider sets built, 0 errors, 146 NIFs + 73 .tri; every NIF re-opened with PyNifly (shapes, triangles, bones, HDT + BODYTRI
  extra data, tri indices) - 0 problems. Max vertex move vs source 1.4 units. Normals not recalculated.
- New mods (this profile only), directly ABOVE "Authoria - Bodyslide Output - HIMBO":
  "Sons Of Skyrim SMP Reborn - 3BA Output" (37 women's sets incl. cloaks/helmet) and "... - HIMBO Output" (36 men's sets).
  3BA Output also holds RiftenHelmetHeavy.xml (author left it out of the BodySlide pack; taken from his Vanilla Bodies archive).
- All 51 SMP xml files the meshes point to exist.
- **PGPatcher must be re-run**: "Authoria - PG Output - PBR" holds PBR copies of the OLD Sons meshes and wins over all 146 new
  NIFs (the 73 .tri files already win). Do not play in between: new .tri + old meshes can mis-morph.
- "Authoria - Sons of Skyrim SMP Cloaks - Female and Markarth" is now fully covered by the Reborn cloaks (all 13 of its cloak sets, 26 NIFs);
  left in place, shadowed, not deleted.
- Still owed: Reqtificator run; first Bottled 1.0.22 launch. (UBE copies: see fourth pass.)

## Fourth pass (same day) - UBE copies of the Reborn women's sets
`_tools\bodyslide-build\convert_ube_smp.py` (+ run_ube.py, verify_ube.py, inst_ubeout.py). Like convert_ube.py (DayOnly 3BA->UBE
garment field, UBE slider .tri) but for rigged SMP meshes: body pieces '3BA*' replaced by the in-game UBE body 'BaseShape';
proxy shapes ('XXX Legs Front' ...) moved with the field, own weights; garments using only skeleton bones re-skinned from the UBE
body; garments using rig bones keep their weights and are only field-moved; all rig nodes + the HDT xml string carried; the layer
clearance is the one the author gave over the 3BA body (a fixed push made pants poke through skirts - seen in a render, fixed).
Trap found: proxy shapes have NO shader in the source - copying a "shader" from them gives a nif that nifly cannot open; emit
those with shader_from=None.
- 37 meshes (74 NIFs + 37 .tri), 0 failures; verify_ube.py: opens in PyNifly, shape sets, bone cap, HDT/BODYTRI, tri bounds,
  rig nodes - 0 problems; renders of Whiterun ArmorF, Windhelm Officer, Chainmail match the 3BA originals.
- Installed as "Sons Of Skyrim SMP Reborn - UBE Output", this profile only, above "Authoria - Bodyslide Output - UBE - My Builds".
  21 replace existing UBE meshes (existing UBE ARMAs in "Authoria - UBE Master Patch" already point at them). UNTESTED in game;
  untick the mod to fall back to the old UBE Sons meshes.
- 16 new UBE meshes have NO ARMA pointing at them (no plugin references them): ArmorHideF, BraidedLeatherSCF, BreastplateSCF,
  LamellarF (Stormcloak) and 12 cloaks. Same as before this batch, not a regression; minting UBE ARMAs is the next step if wanted.
- PGPatcher output does not shadow the !UBE meshes (it holds none) - they win now; the non-UBE 3BA/HIMBO meshes still need the PG re-run.

## Fifth pass (same day) - UBE armor records for the 16 pieces (user: "Yes, mint them")
CORRECTION to the fourth pass: the 16 pieces (4 Stormcloak armors + 12 cloaks) did NOT lack UBE records. My earlier scan only
looked for "!UBE" paths. The old converter plugins ("Authoria - Output - UBE Converter.esp", "... 2.esp") already hold UBE-race
ARMAs for all of them, wired by SkyPatcher (mods\Authoria - UBE Converter Output\SKSE\...\armor\*.ini), but their female model
path was the plain 3BA mesh (NordWar\SonsOfSkyrim\...), so UBE women got the 3BA meshes.
Done: instead of minting duplicate records (which would have put a second armature on the same piece), 19 existing converter
ARMAs (12 cloaks + the 4 armors, 7 records because Breastplate/Braided/Lamellar each have a Sons-plugin and a Requiem-patch ARMA)
were overridden to point at the new meshes: WorldModel[1].File = "!UBE\" + old path. Nothing else changed (male path, 1st-person
path, races, slots, priority all untouched).
- New mod "houseCARL - Authoria - UBE Sons Reborn Paths" / plugin "Authoria - UBE Sons Reborn Paths.esp" (19 overrides, ESL-flagged
  by hand = no full slot, masters = the two converter plugins + UBE_AllRace + Immersive Sounds - Compendium (footstep)).
- Enabled in AZURITE E11 TEST only: modlist line above "Sons Of Skyrim SMP Reborn - UBE Output"; plugins/loadorder/plugingroups
  in lockstep right after "Authoria - UBE records only Patch.esp", group "Authoria - Outputs" (inside the terminal block).
  Backups: *.bak-ubepaths-20261030. Helper: _tools\bodyslide-build\inst_ubepaths.py.
- Verified through houseCARL: all 19 ARMAs now win from the new plugin with the !UBE path; 0 dangling refs / missing masters;
  plugin census 247 full (unchanged, ESL).
- Not done on purpose: 1st-person paths for the 4 armors stay on the 3BA 1stperson meshes (no UBE first-person versions exist for
  them); vanilla "StormcloakCuirassAA_UBE" in Converter 3 is not wired by any ini (left alone).
- Integration: no new items, so no Eleonora/Requiem/Seasons work needed; HIMBO/UBE conversions for these pieces are now done.
- Undo: untick "houseCARL - Authoria - UBE Sons Reborn Paths" (and its plugin) - the 3BA meshes are used again.

## Sixth pass (same day, 15:10-15:25) - after the user's PGPatcher + Reqtificator runs
- PGPatcher ran 15:01 into "Authoria - PG Output - PBR"; all 146 Reborn 3BA/HIMBO NIFs in it match the NEW meshes (vertex-compared), so the
  old-mesh shadowing is gone. Reqtificator ran 15:07: SUCCESS, 0 errors, 252 masters (cap 254).
- The user had unticked PG Output - PBR for the run; MO2 pruned PGPatcher.esp + PG_1.esp from plugins/loadorder/plugingroups
  (also pruned stale Picta weather plugins, whose mods are off in this profile - harmless). Restored with user OK at the old slots:
  PGPatcher.esp after "Lux Via - Markarth Entrance and  Farm Overhaul - USMP Patch.esp", PG_1.esp after "Authoria - Sybille Outfit.esp",
  plugingroups lines back in group "Authoria - Outputs"; mod re-ticked. Backups *.bak-pgrestore-20261030. Helper: _tools\bodyslide-build\restore_pg.py.
- Note: PG_1.esp reports 576 dangling refs into Skyrim.esm (not compared with the previous run's file).
- Still owed: first Bottled 1.0.22 launch, in-game look check, Magelight UI + Sanguine's Trade beta 3.

## Seventh pass (same day, ~15:40) - Magelight UI 1.6.0 + Sanguine's Trade 2.0.0 BETA 4 (user supplied both)
- Magelight UI 1.6.0 (zip, Nexus 193303): installed as its own folder "Magelight UI 1.6.0", ENABLED in AZURITE only (no plugin).
- Sanguine's Trade BETA 4 (7z, Nexus 185788): FOMOD simulated by hand (same choices as 1.0: adult notice, OStim Standalone adapter, replacer +
  pinned skin, Vesyra + Brenna outfits). Folder "Sanguine's Trade - An Economy Mod 2.0.0 BETA 4 (needs Magelight UI)" (1,539 files, the four ST
  BodySlide presets carried across), directly under Magelight. Plugin names + ESL flags identical to 1.0 (census unchanged, 247/254).
  Script: _tools\bodyslide-build\inst_st4.py. Backup modlist.txt.bak-st4-20261030.
- STAGED DISABLED (1.0 re-enabled, beta 2 disabled) because two hard requirements are missing:
  1) OStim Standalone 7.5 or newer (installed 7.4.0.0c; latest 7.5.1c, MO2's "newest" cache was stale). Proof: ST's OStim adapter has 256 dangling
     references into OStim.esp (forms 000F40/00080A/000FCD ... that 7.4 lacks).
  2) OSL Aroused (Nexus 65454) or SLO Aroused NG (151502) - neither is in the library at all.
  Also not installed (optional): Tailor 3.0+ (wardrobe), Talk During Sex mod. Game is 1.6.1170 (OK). SkyUI, UIExtensions, PapyrusUtil, po3 Extender,
  SPID, Address Library, SKSE Menu Framework are present. 15 unbound script props reported by houseCARL (look filled at runtime; not investigated).
- To enable later: tick beta 4, untick 1.0, new game, then RE-RUN the Reqtificator (Requiem for the Indifferent.esp overrides ST records).
