# Field Notes

Durable, hard-won knowledge from real modding sessions. Each file states its class at the top:

- **RULES** — standing directives from the user. Not negotiable, not preferences to weigh.
- **REFERENCE** — verified mechanics and recipes, meant to be reread before doing that kind of work.
- **ARCHIVE** — the state of a project at a point in time, plus the lessons from getting there.

Nothing here is inferred from documentation. Where an entry records being wrong, the wrong turn is
kept deliberately so it is not taken twice.

Last consolidated **2026-09-10**, covering everything learned from 2026-07-23 (the Authoria 2.0
rebuild) to 2026-09-10. The previous consolidation was 2026-08-31; the September pass added one new
Skyrim note, a new Authoria state note, and new sections in every existing Skyrim note.

## Skyrim SE

| File | What it covers |
|---|---|
| [SKYRIM_PLUGIN_AND_RECORD_CRAFT.md](SKYRIM_PLUGIN_AND_RECORD_CRAFT.md) | ESL flags and the 254 cap, hand-written and byte-level plugin work, compaction, master scans, CELL overrides and group anchors, magic-effect silent failures, condition-only event kills, navmesh cutting, Requiem and the Reqtificator, consolidation traps, houseCARL tool behaviour |
| [SKYRIM_ASSETS_MESHES_AND_FACEGEN.md](SKYRIM_ASSETS_MESHES_AND_FACEGEN.md) | Head parts and facegen rebuilds, RaceMenu/skee, re-slotting armour, packed skinning, cutting geometry, block-level NIF rewriting and grafting, cloth rigs, `.tri` morph multipliers, SMP, texture collisions, BodySlide lanes |
| [SKYRIM_RUNTIME_LAYERS_AND_SKSE.md](SKYRIM_RUNTIME_LAYERS_AND_SKSE.md) | Record truth vs runtime truth, co-saves (OES, DAV), save forensics (plugin order, globals, inventory), Outfit Wheeler 2.x and 3.0, OES, Dirt and Blood, MFO, MCM's 128 ceiling and MCM Recorder, config-loader ordering, keyword frameworks, stances and movesets, Papyrus, SKSE plugin analysis and patching, Flash/SkyUI, audio |
| [SKYRIM_LIGHTING_AND_RENDERING.md](SKYRIM_LIGHTING_AND_RENDERING.md) | Community Shaders settings traps, the flora colour bug (and its retirement), Snow Cover and DynamicSnow, Unified Water, Effects 11 (menu, keys, routing, porting an ENB preset), Light Placer and Lux CS, grass and caches, seasons and weather, colour tuning |
| [SKYRIM_CRASHES_INPUT_AND_UPSCALING.md](SKYRIM_CRASHES_INPUT_AND_UPSCALING.md) | Hardware instability and zero-filled files, decrypting the SteamStub exe, crash-frame analysis (keyboard device, unpaused menus), hang dumps, the Papyrus queue, input-lag lanes, binary controlmaps, PureDark upscaler / frame generation / NR / ReShade |
| [SKYRIM_MO2_AND_GENERATOR_OPS.md](SKYRIM_MO2_AND_GENERATOR_OPS.md) | MO2 profile file semantics and master wedges, line endings and glob traps, backups, junctions and VSS, FOMOD diffing and choice reconstruction, hidden Nexus mods, update sweeps, and every generator's traps (ParallaxGen, DynDOLOD, Synthesis, NGIO grass cache, CRDW, the UBE converter) |

## Authoria (Skyrim SE, `C:\1. AUTHORIA`)

| File | What it covers |
|---|---|
| [AUTHORIA_WORKING_AGREEMENTS.md](AUTHORIA_WORKING_AGREEMENTS.md) | **Read first.** The user's standing rules: diagnosis, what is theirs to run and what is yours to verify, writing to the instance, reporting, accepted states, and the flat-maps/outputs layout |
| [AUTHORIA_2026_09_STATE.md](AUTHORIA_2026_09_STATE.md) | **Current.** Instance layout as of 2026-09-10, profiles and census, tooling, the Requiem layer, the visual stack and the ACCEPTED upscaler state, body/outfit lanes, runtime systems, the register of patched third-party files, ledgers, known-open items |
| [AUTHORIA_2026_08_STATE.md](AUTHORIA_2026_08_STATE.md) | August 2026 archive — superseded by the September note where they disagree (its header lists the disagreements) |
| [AUTHORIA_DBVO_VOICE_PACK.md](AUTHORIA_DBVO_VOICE_PACK.md) | The Eleonora player voice pack: extraction rule, filename rule, markup lines, packaging, and the scripts |
| [AUTHORIA_2026_06_LESSONS.md](AUTHORIA_2026_06_LESSONS.md) | June 2026 archive — partly stale (the old instance path and the Bard Workshop profile are gone) |

## Fallen World (Fallout 4, `D:\Fallen World`)

| File | What it covers |
|---|---|
| [FALLEN_WORLD_FO4_PROFILE_OPERATIONS.md](FALLEN_WORLD_FO4_PROFILE_OPERATIONS.md) | Instance layout, profile file semantics, mod-install recipe, sanity sweeps, body/physics gotchas |
| [FALLEN_WORLD_REBUILD_PREVIS_ARCHITECTURE.md](FALLEN_WORLD_REBUILD_PREVIS_ARCHITECTURE.md) | The Rebuild / previs stack |
| [FALLEN_WORLD_2026_07_02_SESSION_LOG.md](FALLEN_WORLD_2026_07_02_SESSION_LOG.md) | Session log |
| [FALLOUT4_2K_FACE_STACK_GUIDE.md](FALLOUT4_2K_FACE_STACK_GUIDE.md) | The 2K face texture stack |

## Maintenance

This folder is not part of the houseCARL distribution and an update run of `houseCARL-Setup.exe` is not
guaranteed to preserve it. A dated copy is kept at `C:\1. AUTHORIA\_backups\<date> - field-notes pre-update\`
before each consolidation; take one before updating houseCARL too.
