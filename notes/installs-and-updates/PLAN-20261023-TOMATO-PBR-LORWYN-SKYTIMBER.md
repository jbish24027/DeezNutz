# Plan 2026-10-23: TomatoRim PBR landscapes, Lorwyn trees, SkyTimber + Woodcutting Tweaks, tree LOD

Status: PROPOSED, waiting for the user's OK. Nothing installed yet.
Profile MO2 currently runs: `DEEZ CS NUTZ - PICTA` (ModOrganizer.ini selected_profile). 4,155 mods on, 236 full plugins of 254 checked (plus the 5 vanilla masters = ~241).

## What the 19 downloads are

| Archive | What it is | Verdict |
|---|---|---|
| TomatoRim PBR - Landscapes 4K 1.6 (4.3 GB) | Full PBR landscape retexture, FOMOD (mountain colour, dirt, tundra, Rift leaves, ash shader patch, Seasons patch, Seasonal Landscapes patch, Unfrozen patch) | Install |
| TomatoRim PBR - Landscapes UPDATE 1.7 | 17 replacement textures + 1 PBRTextureSet json, goes above the 4K | Install |
| TomatoRim PBR - ECSS Landscapes | Extended Cut Saints and Seducers PBR landscape | Install (ECSS is in the list) |
| TomatoRim PBR - Northern Roads | NR road PBR retexture | Install (Northern Roads is in the list) |
| XPMF and SOSSAM Patch | Material-object jsons for XPMF (not installed) + Shaders of Solstheim PBR NIF patch + sulfur textures | Install the SOSSAM half only |
| AutoBlend 1.2.13 | Standalone tool: patches landscape-variant meshes to alpha-blend, writes an output mod + plugin. Must run BEFORE PGPatcher. | Add as MO2 tool; user runs it |
| Skyking Toolkit 2.3 | Standalone tool: converts legacy / complex-parallax texture mods to CS PBR (+ jsons). This is "the PBR kit". | Unpack as tool; I run it on chosen mods |
| TreeLODGen 1.0.6 | Standalone tool: builds 3D tree LOD models for DynDOLOD ultra tree LOD from the trees in the load order. Run after PGPatcher, before TexGen/DynDOLOD. Can read an MO2 instance from the command line. | I run it; user runs TexGen + DynDOLOD |
| Forests of Lorwyn II V.2 1.1 (990 MB) | NO plugin. Replaces vanilla tree/plant/ice meshes by path (treepineforest*, treeaspen*, reachtree*, shrubs, ferns, frozen marsh ice). Built from NOTWL / Happy Little Trees / Quercus Nordica assets. | Do NOT install as a replacer. Harvest a few tree models into private paths and place them as new trees. |
| Sev's Bug Fixes - Forests of Lorwyn II | Fixed copies of Lorwyn's tree + ice meshes | Use these copies for the harvested trees |
| SkyTimber 0.2.26 (two identical copies, md5 match) | SKSE tree felling with physics. FOMOD: runtime (Steam 1.6.1170 = main build, our exe is 1.6.1170) + language. SkyTimber.esp is a FULL plugin (header 1.70, not ESL). Needs Precision (have 2.0.4), SKSE Menu Framework (have 3.8, author tested 3.18), ImGui Icons (have), SkyPrompt (have 2.3.12). Grab And Throw optional (not installed). | Install; delete the duplicate download |
| Woodcutting Tweaks 1.1 + OAR meshes 1.1b | Woodchopping blocks become crafting stations; tree logs harvested from trees with an axe. ESPFE. Conflicts: Campfire (patch provided), CCOR, tree mods (patches below) | Install |
| Woodcutting Tweaks - Campfire Patch | Portable chopping block for Campfire | Install (Campfire is in the list) |
| Woodcutting Tweaks - Override Patch | Late-loading override so WCT wins block/tree conflicts | Install, placed before the outputs block |
| Trees patches for Woodcutting Tweaks 1.6 | FOMOD of WCT_*.esp patches | Pick: Nature of the Wild Lands, Skyrim 3D Trees and Plants, Aspens Ablaze, Aspens Ablaze - Animated Branches |
| MCM Unlocked 2.1.6 | Raises SkyUI's 128 MCM cap | ALREADY INSTALLED, same version, enabled in PICTA. Nothing to do. |
| Bestiary Cats 1.0.0 | 10 cat entries for The Dragonborn's Bestiary, SPID + small SKSE dll, no plugin | Install: English, House Cats FluffyC 2K portraits (Xtudo FluffyC is on), A Cat's Life part inert (not installed) |

## Hard facts that shape the plan

1. **PBR only renders on the Bottled Shaders profiles** (`DEEZ CS NUTZ - PBR`, `DEEZ CS NUTZ - PICTA`, `PICTA x ASTRALITE`, `Preset Studio - HPH`). `DEEEZ NUTTZZZ` and the two Requiem Reforged profiles run ENB + the non-PBR PG output and would show TomatoRim as broken or flat. Target = PICTA (and the sibling PBR profiles get the same entries, enabled).
2. **TomatoRim requires a PGPatcher re-run**, and PGPatcher wipes its last output folder and renumbers texture sets, so **DynDOLOD must be re-run afterwards** (it masters PGPatcher.esp). That is fine: the trees + TreeLODGen need a DynDOLOD run anyway. One generator cycle at the end: AutoBlend -> PGPatcher -> TreeLODGen -> TexGen -> DynDOLOD (without "Create assets for CS Optimized Grass").
3. **Lorwyn as shipped would replace trees NOTWL/Aspens Ablaze/Seasonal Landscapes own** (treeaspen02/04/05/06, reachtree01 are still vanilla-path winners). "Add a few trees" therefore = new TREE records on private mesh paths + hand-placed references + Seasons winter swaps + LOD.
4. Seasons of Skyrim swaps forms per season from `Seasons\<PluginName>_WIN.ini` etc. (`[Forms]`/`[Trees]` pairs). New trees need a summer form and a winter form (Lorwyn ships snow pines; aspens get a bare/snow variant from Lorwyn's aspen set) and a matching ini named after the new plugin.
5. Plugin headroom: ~241/254 full. SkyTimber.esp (+1 full), AutoBlend output (+1, probably full), TomatoRim's three patch plugins and the Campfire patch (flags to check at install; compact to ESL where legal). Lorwyn tree plugin and the Requiem patch will be ESL.
6. Woodcutting Tweaks + SkyTimber are an "addition" under AGENTS.md: Requiem patch required (requiem-patching skill + leveled-list, consumable n/a, weapon n/a; mainly the Tree Log item, COBJ recipes, the perk and FURN changes). Seasons: WCT edits TREE records that Seasons swaps, so the winter variants must carry the same harvest data (check the NOTWL patch covers them). HIMBO/UBE/Eleonora: not applicable (no clothing, no dialogue). Bestiary Cats adds no NPCs: no Requiem work.

## Parts, in order

### Part 1 - TomatoRim PBR landscapes (medium)
- Install 4K + UPDATE + ECSS + Northern Roads + SOSSAM half of the XPMF patch as separate mods, FOMOD choices: Default mountains, Default dirt, Default tundra, Default Rift, Shaders of Solstheim patch, Seasons patch YES, Seasonal Landscapes patch YES, Unfrozen patch YES (Seasonal Landscapes Unfrozen is on).
- Place below Vanaheimr Landscapes / Seasonal Landscapes / Northern Roads textures in the modlist of all 9 profiles; enabled in the 4 PBR profiles, disabled elsewhere. Plugins at exact slots in plugins.txt + loadorder.txt + plugingroups.txt.
- Vanaheimr Landscapes AIO CM stays installed but is overridden (textures) - decide later whether to disable it.
- Add AutoBlend to MO2 executables. **User runs AutoBlend, then PGPatcher** (output folder check first: it is a destructive field).

### Part 2 - "PBR everything" with Skyking Toolkit (large, open-ended)
- Step 1 (cheap): census of texture-winning mods in PICTA that are NOT PBR (no `textures\pbr\` + json), grouped by size. Expect several hundred mods.
- Step 2: user picks the batch. Each converted mod = Skyking legacy->PBR run + json generator + a new `<mod> - PBR (Skyking)` mod above the original, verified with PGPatcher's own logs after the user's run. Known risk: auto-generated roughness/AO looks worse than hand-made PBR on some sets (the Embers XD white-ember class of problem); keep per-mod revert easy.
- Not started until the census is seen.

### Part 3 - Lorwyn trees, placed by hand (large, careful)
- Pick 4-6 Lorwyn models with a snow counterpart (fantasy pines 01/03/05 + snow versions; 1-2 aspens; maybe the reach cliff tree). Copy Sev's fixed meshes to `meshes\authoria\lorwyn\...`, re-path their texture references into `textures\authoria\lorwyn\...` so nothing overrides NOTWL's textures.
- New ESL plugin `Authoria - Lorwyn Trees.esp`: TREE records (summer + winter), ~30-50 placed references in Falkreath pine forest edges, Rift aspen groves and one or two Reach spots, snapped to the ground, away from roads, navmesh and quest markers.
- `Seasons\Authoria - Lorwyn Trees_WIN.ini` (+ AUT/SPR as needed) mapping summer -> winter forms.
- WCT harvest data on the new TREE records (tree log), Requiem: nothing to balance (trees).
- Verification: houseCARL conflict check on every touched cell, in-game visual check by the user.

### Part 4 - SkyTimber + Woodcutting Tweaks + patches + Requiem (medium-large)
- WCT main + OAR meshes + Campfire patch + Override patch + 4 tree patches; SkyTimber (Steam 1.6.1170, English).
- Conflict pass with houseCARL: woodchopping block FURN/ACTI records vs Campfire, CCOR, Lux Via, city overhauls; TREE records vs Seasons winter variants (check the WCT NOTWL patch covers them, extend if not).
- Requiem patch `Authoria - Patch - Requiem - Woodcutting.esp` (ESL): Tree Log value/weight, Firewood recipe balance, perk safety, FURN keyword sanity; Reqtificator run is the user's.
- SkyTimber.ini: leave defaults, AxesOnly=1, persistent trees protected.
- Flag: SKSE Menu Framework 3.8 installed vs 3.18 current - update recommended first (separate small download).

### Part 5 - Tree LOD (TreeLODGen) + generator cycle (user-heavy)
- After the user's PGPatcher run: I run `TreeLODGen.exe --mo2 "C:\1. AUTHORIA" --profile "DEEZ CS NUTZ - PICTA" --output <staging>` into a staging folder, inspect the report, then place it as mod `Authoria - TreeLODGen Output` in the outputs block (above TexGen output).
- **User runs TexGen, then DynDOLOD** (Ultra tree LOD, High preset, NO "Create assets for CS Optimized Grass").
- Then re-check DynDOLOD's PG texture-set references (the PG Texture Fix mod from 08-28 will be stale and must be rebuilt or dropped).

### Part 6 - Bestiary Cats (small)
- Install, enabled in all profiles. Restart-the-game note.

## Rough scope
- Session work: Part 1 + 6 fit in one session; Part 4 one session; Part 3 one to two sessions; Part 2 = census now, then batches of 20-30 mods per session; Part 5 depends on the user's PGPatcher/DynDOLOD runs (hours of their machine time).
- Disk: TomatoRim ~5 GB installed, Lorwyn harvest ~100 MB, TreeLODGen output ~1-2 GB, new PG output and DynDOLOD output regenerate (several GB each).

---

# AS BUILT 2026-10-23 (session 5f81a93c)

User decisions: Lorwyn SKIPPED for now; towers added to the batch; everything targeted at `DEEZ CS NUTZ - PICTA`.
Backups: every profile's modlist/plugins/loadorder/plugingroups as `*.bak-tomato-20261023`; `ModOrganizer.ini.bak-tomato-20261023`.
MO2 and the game were closed for every write. Whole-order houseCARL check after the writes: 0 missing masters. PICTA full plugins: 249/254 (SkyTimber.esp is the only new full plugin).

## Mod folders created (mods/)
| Mod | Enabled in | Modlist position (PICTA) |
|---|---|---|
| TomatoRim PBR - Landscapes 4K (FOMOD-equivalent: Default mountains/dirt/tundra/Rift, Shaders of Solstheim patch, Seasons patch, Seasonal Landscapes patch, Unfrozen patch) | HPH, PBR, PICTA, PICTA x ASTRALITE | directly above `Vanaheimr - Landscapes - AIO - Complex Material` |
| TomatoRim PBR - Landscapes UPDATE, - Shaders of Solstheim Sulfur Patch (SOSSAM half of the XPMF file), - Northern Roads, - ECSS Landscapes | same 4 | stacked above the 4K |
| houseCARL - Authoria - Patch - TomatoRim ECSS x Witchy Wilderness | same 4 | above the ECSS mod |
| Bestiary Cats (English, FluffyC 2K portraits) | all 9 | above `House Cats - My version SE by Xtudo - FluffyC` |
| houseCARL - Authoria - Patch - Woodcutting Tweaks, Woodcutting Tweaks - OAR meshes, - Campfire Patch, Woodcutting Tweaks, SkyTimber (Steam 1.6.1170 + English) | PICTA only | directly below `Wood Chopping Camera Glitch Fix` (the fix keeps winning the three woodchop .hkx) |
| Woodcutting Tweaks - Trees Patches, - Override Patch | DISABLED everywhere (kept for reference) | below SkyTimber |
| Mage Towers of Skyrim (core + NOTWL, The Cause, Water for ENB Shades patches; Witcher Horse patch left out), Dark Watchtowers (Grim Version) | HPH, PBR, PICTA, PICTA x ASTRALITE, PICTA EXPERIMENT (= every profile on the shared DynDOLOD output) | directly above `City Stuff - Misc Worldspace_separator` |

Tools unpacked (not mods): `_tools\AutoBlend` and `_tools\TreeLODGen`, registered as MO2 executables 25 "AutoBlend 1.2.13" and 26 "TreeLODGen 1.0.6".
Deleted: the duplicate `SkyTimber ...(1).zip`. MCM Unlocked 2.1.6 was already installed; nothing done.

## Plugins placed (PICTA load order, group)
- `TomatoRim PBR - Landscapes - ECSS.esp` after `Skyrim Extended Cut - Saints and Seducers.esp` (Quests and Newlands - SSEC)
- `TomatoRim PBR - Shaders of Solstheim Patch.esp` after `Shaders of Solstheim.esp` (Visuals - Core)
- `TomatoRim PBR - Seasons patch.esp` after `SnowOverSkyrim.esp`; `Tomato's PBR Landscapes.esp` after `Better Dynamic Snow SE - No Glacier Snow.esp` (Visuals - Seasons and Landscape). Both are identical to `Authoria - Seasons - White Snow.esp` on the 20 shared snow materials, so White Snow keeps winning with no loss.
- `TomatoRim PBR - Unfrozen Patch.esp` after `Seasonal Landscapes - Unfrozen.esp` (Visuals - Unfrozen)
- `TomatoRim PBR - Northern Roads.esp` after `Vanaheimr - Northern Roads Patch.esp` (Northern Roads)
- `Woodcutting Tweaks.esp`, `Woodcutting Tweaks - Campfire Patch.esp`, `SkyTimber.esp` after `Gotobed-HearthFires-patch.esp` (Gameplay - Early Loaders)
- `Mage Towers of Skyrim.esp`, `- NOTWL - Patch`, `- The Cause - Patch`, `DarkWatchtowersSE.esp` after `FS_BlackreachMists.esp` (Visuals - Misc Worldspace); `Mage Towers of Skyrim - W4ENB Shades - Patch.esp` after `Water for ENB (Shades of Skyrim).esp` (Visuals - Embers and Water)
- `Authoria - Patch - TomatoRim ECSS x Witchy Wilderness.esp` and `Authoria - Patch - Woodcutting Tweaks.esp` after `Authoria - Patch - Requiem - NOTWL.esp` (Authoria - Custom Patches). Both ESL.

## The two authored patches
Authoria - Patch - Woodcutting Tweaks.esp (ESL, 438 overrides). The shipped WCT tree patches were built against the BASE Nature of the Wild Lands plugin: loaded after `Nature of the Wild Lands - Animation Plugin.esp` they would revert BranchFlexibility / LeafAmplitude / the wind bytes and even EditorIDs on every tree. So they stay disabled and this patch does the job winner-based: for every tree WCT's four patches + main plugin cover (306 seeds) PLUS every seasonal swap form reachable through the `[Trees]` sections of all 362 enabled Seasons ini files (closure = 436 trees; 3 DynDOLOD-generated forms excluded, they regenerate), it sets only Ingredient = Tree Log, HarvestSound, and Name. Names come from each record's own species (editorid/model), so a tree reads the same in every season; WCT's own labels were wrong on 85 (aspens called "Ashen Tree", dry pines "Dead Tree", NOTWL oaks "Pine Tree"). Also: snow chopping block = WCT Campfire version with High Poly Project's model forwarded; Tree Log value 7 -> 10 (Requiem Firewood is 5, a log makes 2). Requiem: no NPCs, no armour, nothing else to balance; the perk/quest/global/MGEF are runtime plumbing. Reqtificator run is the user's.
Authoria - Patch - TomatoRim ECSS x Witchy Wilderness.esp (ESL, 1 LTEX). `EC_SS_LSIDementiaMarshMud01`: Witchy's grass list kept, Tomato's PBR texture set applied.

## Checks done / owed
- Mage Towers: its 6 placed NPCs are vanilla bases already won by Requiem (ice wraith, dwarven spiders, ballista, skeleton mage) - no NPC patch needed. One navmesh (106C96) is also edited by `KR2_Deadlands.esp` (loads later, wins). Dark Watchtowers shares 23 of its 38 cells with Lux Via and several with NOTWL/Aspens Ablaze - road-side clashes with Lux Via lamp posts and Northern Roads are an IN-GAME check.
- Winter look of the new tower statics (Snow over Skyrim shader) - in-game check.
- SKSE Menu Framework is 3.8 here; SkyTimber's author tested on 3.18. Update owed before judging SkyTimber bugs.
- Grab And Throw not installed (SkyTimber optional).

## User-run tool order (nothing of this has been run)
1. Synthesis (Worldspace) - Mage Towers carries 2 LAND + navmesh records the worldspace patch overrides.
2. Reqtificator.
3. AutoBlend (new MO2 tool 25) -> output mod must load BEFORE `Authoria - PG Output - PBR`.
4. PGPatcher (tool 23) - check the output folder field first, it wipes the last run's folder.
5. Grass cache: full 5-pass regen (I stage/collect, user presses Play).
6. TreeLODGen (I run it from the command line against the PICTA profile, after PGPatcher).
7. TexGen, then DynDOLOD (Ultra tree LOD, NO "Create assets for CS Optimized Grass"). After it, re-check the PG texture-set references and that DynDOLOD.esp now masters Mage Towers / Dark Watchtowers (the five profiles that share the output all have them enabled).

## Not installed yet - the 11 archives added mid-session
| Archive | What | Note |
|---|---|---|
| The Green Den - A Drunken Huntsman Overhaul 1.2 + Requiem, 3DNPC, JK's Drunken Huntsman, ENB Light Sunlight patches | interior overhaul, all ESL, BSA assets; must load BEFORE Lux | JK's The Drunken Huntsman is in the list -> JK patch applies; 3DNPC in -> patch applies; Requiem patch provided by the author; High Quality Ivy BOS recommended (installed) |
| Simplicity of Snow Sulfur Ash Moss 0.5 | XPMF-based snow/ash/moss/sulfur materials; REQUIRES XPMF (not installed); replaces Shaders of Solstheim + Simplicity of Snow | CONFLICTS with the TomatoRim lane as built (TomatoRim says Simplicity of Snow will not work with it; BDS 3.6 is the chosen snow). Recommend: do NOT install unless the snow lane is re-based on XPMF. |
| IDE Volkihar 1 + SDA patch; IDE Dawnguard and Vigilants 1.0.1 | anbeegod dialogue expansions, ESL, 292 + 308 voice files, scripts, 2 facegen | Requiem: new Vigilant NPCs in IDE D&V (2 facegen) need the NPC skill; DBReV/Eleonora: player-prompt lines -> Eleonora pass; SDA patch needs Serana Dialogue Add-On (check) |
| Grassreach - CS PBR 1.2 | PBR textures + PBRNifPatcher jsons for the installed Grassreach 1.2 | small; goes above Grassreach in the PBR profiles, needs the same PGPatcher run |

---

# ADD-ON BATCH, AS BUILT 2026-10-23 (same session, user's second go)

Installed (Simplicity of Snow Sulfur Ash Moss left out as agreed):
| Mod | Enabled in | Where |
|---|---|---|
| The Green Den - A Drunken Huntsman Overhaul 1.2 + Requiem, 3DNPC, JK's Drunken Huntsman, ENB Light Sunlight patches | PICTA only | five mod folders directly above `JK's The Drunken Huntsman`. Plugins: main + 3DNPC + JK + ENB-light right after `JKs The Drunken Huntsman.esp` (Master Files - Visuals, i.e. long before Lux so Lux keeps the cell lighting - verified: the cell still resolves to Lux's template/imagespace); the Requiem patch after `Requiem.esp` (Gameplay - Requiem n Tweaks). The author's Requiem patch only disables two of its own refs + one vanilla ref. One JK-patch light ref is also edited by `Lux - JK's Drunken Huntsman patch.esp`, which loads later and wins (correct). |
| IDE Volkihar 1 + IDE Volkihar SDA patch | PICTA only | above `Immersive Dialogue Expansion - Dawnguard and Vigilants`; plugins after `IDE Dawnguard Vigilants.esp` (Quests and Newlands - Line Expansions). No NPCs, no items: nothing for Requiem. houseCARL dialogue check on both quests: clean (1 advisory: the shipped .seq is older than the esp, harmless). |
| IDE Dawnguard and Vigilants 1.0.1 | UPDATE of the already-installed 1.0.0 (`Immersive Dialogue Expansion - Dawnguard and Vigilants`, enabled in all 9) | files replaced in place, 1.0.0 backed up to `_backups\2026-10-23 - IDE Dawnguard Vigilants 1.0.0`. Player lines: 97 in both versions, 0 added/changed; the Eleonora pack already covers all of them (95 under the plugin + 2 vanilla Dawnguard topics it re-lists unchanged). Dialogue check on all 15 quests: clean (5 advisory .seq-age notes). |
| houseCARL - Authoria - Patch - Requiem - IDE Dawnguard Vigilants (ESL, 3 overrides) | all 9 (wherever IDE D&V is on) | above the IDE D&V mod; plugin after `Authoria - Patch - Requiem - NOTWL.esp`. Requiem NPC pass over the 14 NPC_ records: 12 are templated with Stats+SpellList onto vanilla bases Requiem already balances (Workflow A skips); `aaDVFlorentiusPre` and `aaDVLynoitPre` lacked the Stats flag (one on PCLevelMult+AutoCalc, one at level 1) -> Stats added so they inherit their vanilla bases' Requiem balance. `aaDVVigilantMace` value 100 -> 65 (Requiem enchanted steel mace comparable; damage/ench amount already match the ladder, damage keyword is the Reqtificator's). GLOB `DLC1VQMinLevel`: IDE sets 25 but loads before Requiem.esp (30 wins) - left alone. |
| Grassreach - CS PBR 1.2 | HPH, PBR, PICTA, PICTA x ASTRALITE | above `Grassreach - A Blackreach Grass Mod`; no plugin; needs the PGPatcher run. |

Eleonora (Luna) voice: IDE Volkihar has 148 player lines (133 topic texts + 15 prompts). Generated with OmniVoice (3 takes each, Whisper/pitch QA picks the flattest ending) by `_tools\ide-voice-20261023\make_voice.py` -> `Notes and Files\ELEONORA LINES\9 - IDE VOLKIHAR\` (manifest.json + other takes), then `install_voice.py "9 - IDE VOLKIHAR" --go` encodes to .fuz with lips into `mods\Eleonora DBReV\Sound\DBReV\eleonora\IDE Volkihar.esp\dbrev_line_<id>.fuz`. Listening pass by the user owed (the wavs are in that folder). Result: 148/148 generated; 147 installed with lips under `IDE Volkihar.esp`; the 148th is the vanilla Dawnguard thralls topic (`014C43`) that IDE re-lists with identical text, so the original Eleonora recording under `Dawnguard.esm` was kept (restored from the .bak the installer made). No line skipped, no best take ends rising. Two lines failed only the Whisper word check on proper nouns and are worth a listen first: 082 "Ambush the patrols. Teach Whiterun fear." and 126 "We have Death Hounds." (`redo_lines.py` in the tools folder regenerates a numbered line with fresh seeds; its import of make_voice needs the lines file argument fixed before use).
Whole-order check after all writes: 0 missing masters. PICTA full plugins still 249/254 (every new plugin is light).

---

# PBR EVERYTHING, AS BUILT 2026-10-24 ("all of it - look for PBR equivalent to CM stuff")

Census: `notes\visuals-and-performance\PBR-CONVERSION-CENSUS-20261024.csv` (109 world-texture mods with non-PBR textures, with "% already covered by an enabled PBR mod"). Scope = the 83 under 50 % covered, minus foliage/grass (3D Trees, Shrubbery Symphony, Reach Fern, Waterplants, Tundra Scrubs, Seasonal Alchemy landscapes, KG's plants, Seasons Additions), terrain-LOD and paper-map mods, actors/armour/clothes (Vigil Enforcer, Ghosts of the Tribunal, Dragon Priests, Common Clothing, Robes, SRW0 Zombies, Moonpath, Kanjs Crabs), Lux, Witchy Wilderness landscape, Seasonal Landscapes, Frozen Heart, Authoria's own patches.

**Official PBR versions found on Nexus and installed instead of converting (4):** Tomato's Riften PBR 4K v1.2 (same mod page as the installed 2K CM; FOMOD: purple-paint wood + purple slate roof with trims = author's recommended; placed above `Tomato - Riften and Ratway - Alt Color`, which only touches non-PBR paths now), Snazzy Location Resources PBR 1.0.3 (Julio005, 174749), GDOS SE PBR 4.0 (TyLuis, 150727; the 2.0 "shinier metal" file archived unused), PBR for Rudy HQ Silverware 1.1 (135776). Nexus MCP downloads worked for two; the user fetched the other two. Checked and NOT equivalents (different looks, listed for the user): Tomato's Whiterun Remake / Windhelm / Solitude Remastered PBR, Riton's PBR Farmhouse, Skyking Farmhouses/Solitude PBR, Noble Furniture PBR Rework, Mrf's College Gate PBR.

**Skyking Toolkit 2.3 conversions (46 in scope -> 42 + 3 reruns):** `_tools\SkykingToolkit` (runtime unpacked by starting the GUI once), driver `_staging\skyking-pbr-20261024\run_batch.py` (resumable; stages a filtered copy of each mod's textures without actors/lod/cubemaps/effects/sky/terrain/interface/grass/puddle; CM mods -> `tools\format_converter\convert.py`, plain/parallax -> `tools\legacy_mod_converter\generate_parallax.py src out pbr 1 1 0 0`; then `tools\pbr_json_generator\generate.py`), log `batch_log.txt`. Output per mod = `mods\<mod> - PBR (Skyking)` (textures\PBR + PBRNIFPatcher json + skyking_material_manifest.json), placed by `place_outputs.py` DIRECTLY ABOVE its original in all 9 profiles, enabled in HPH / PBR / PICTA / PICTA x ASTRALITE only, so any set that looks wrong is one checkbox to switch off. Existing hand-made PBR twins that sit higher (e.g. `Dwemer Metals Retexture SE - PBR Patch`) keep winning. 46 "standalone diffuse requires manual JSON" notes in the log = textures with no normal map that stay non-PBR. First pass: 42 OK, `Unslaad SE` nothing to convert (terrain/LOD only), 3 blocked by one normal-less texture each (Riton Windhelm `whextrawet.dds`, Dwemer Metals a creature texture under creationclub\...\actors, Kaidan tent `clam.dds`) -> rerun with those files skipped: all three OK. Final: 45 Skyking mods (9.9 GB) + 4 official PBR mods placed; PICTA full plugins 250/254 (the extra one came from the parallel brooms/criers session); whole order 0 missing masters. Owed: PGPatcher run, then the in-game look check per city (too glossy = switch that one "- PBR (Skyking)" mod off and re-run PGPatcher).

**AutoBlend (run 2, PG output unticked):** 202 meshes, 47 texture sets, 825 alternate textures, 8 "mesh not found" notes. Its plugin landed at the END of the load order via MO2 and was not ESM-flagged while `PGPatcher.esp` is (0x201), so the game would have loaded it AFTER PGPatcher's: `AutoBlend.esp` header flag set to ESM (backup `AutoBlend.esp.bak-noesm-20261024`) and placed directly before `PGPatcher.esp` (group Authoria - Outputs); mod line directly below `Authoria - PG Output - PBR` in every profile (enabled only in PICTA). MO2 had also pruned PGPatcher.esp / DynDOLOD.esm / PG_1 / PG_2 / DynDOLOD.esp / Occlusion.esp while the two output mods were unticked: re-inserted at their old slots (DynDOLOD.esm after PGPatcher.esp, its master) and both output mods re-ticked.

**PGPatcher settings verified** (cfg\settings.json): truepbr + complexmaterial + parallax patchers on, output `Authoria - PG Output - PBR`, MO2 loose-file order locked, actors/UBE/LOD blocklisted, `--autostart --exclude-facegens`. Unchanged.

## 2026-10-24 PGPatcher run 2 verified + order repair #2

- PG output rebuilt 06:40 (28,027 files, 6.6 GB). PGPatcher.esp (ESM+light, 398 TXST) after Lux - Master plugin.esm; DynDOLOD.esm after it; PG_1/PG_2 after Authoria - Sybille Outfit.esp; DynDOLOD.esp/Occlusion.esp at their slots. Both output mods re-ticked. 0 missing masters. 254/254 full plugins.
- PG_1.esp masters AutoBlend.esp and forwards its 725 shared STATs; 436 of them (AutoBlend alt-texture records) point to `_pgpatcher_dups\1\` copies, 10 of which are unpatched (e.g. mountaincliffslope.nif). **Owed: in-game look at cliff slopes after DynDOLOD.**
- Root cause of both order scrambles: Green Den ESPs anchored after the ESM-flagged `JKs The Drunken Huntsman.esp` inside the master block. Moved to the start of the ESP block (after Picta - Weathers of Aurbis.esm). Rule recorded in memory. Backups: `*.bak-postpg-20261024` (PICTA).
- Next: user runs FasterNGIO (MO2 exe 24) -> I file the cache -> I run TreeLODGen -> user runs TexGen, DynDOLOD -> Reqtificator.
- 2026-10-24 grass: FasterNGIO bake 3 (smooth, rebuild ticked, 5m50s, 418,150 files) filed as `Authoria - Grass Cache - Smooth 2026-10-24` at the 10-15 slot in all profiles (10-15 mod was rewritten in place by the VFS, merged in). Backups `modlist.txt.bak-grass-20261024`.
- 2026-10-24 TreeLODGen 1.0.6: 797 trees / 2391 models (737 from the PG output), 186 mesh-not-found (Beyond Skyrim + unplaced seasonal variants), placed as `Authoria - TreeLODGen Output` directly above `Authoria - TexGen Output` in all 9 profiles, enabled. PICTA: DynDOLOD output unticked + its 3 plugins pruned for the TexGen/DynDOLOD run; re-insert after (DynDOLOD.esm after PGPatcher.esp, DynDOLOD.esp after Water for ENB - Patch - FWMF for Fantasy Paper Maps.esp, Occlusion.esp after it).
- 2026-10-24 grass hole diagnosed: ~50 Tamriel cells (Whiterun surroundings, Reach, Falkreath spots) painted `LFieldGrass01NoGrass` were bare in every season since the 10-15 WW-wins ini edit (Witchy maps it to a 0-grass variant; the SL swap that grassed it was commented). User chose Witchy grass: SUM/SPR x-master-config line -> `WWLFieldGrass01SUM/SPR`, AUT -> `LFieldGrass01`. Backups `_backups/2026-10-24 - Seasons NoGrass tundra Witchy grass/`. Cache mod unticked in PICTA; full FasterNGIO re-bake owed (the Keep test bake had overwritten Tamriel in the live mod via the VFS). Road flicker: suspected parallax on TomatoRim NR materials, unconfirmed.
- 2026-10-24 bake 4 filed as `Authoria - Grass Cache - Smooth 2026-10-24` (418,150 files; Whiterun (5,-2) now 444 KB in SUM/SPR/AUT, was 1 KB). Bake 3 parked in `_backups/2026-10-24 - Grass Cache Smooth 2026-10-24 (superseded, Tamriel = Keep test)` - delete once the new cache is confirmed in game. Next: TexGen -> DynDOLOD (user), then I re-insert DynDOLOD plugins; road flicker still to confirm. CONFIRMED IN GAME by the user (grass looked great); superseded bake deleted.
- 2026-10-24: Northern Roads flicker handled in another session; user confirmed roads good in game. Remaining: TexGen -> DynDOLOD (user), DynDOLOD plugin re-insert + order re-verify (me; another session is also writing the PICTA order), Reqtificator (user).
