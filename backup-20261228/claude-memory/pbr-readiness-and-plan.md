---
name: pbr-readiness-and-plan
description: "PBR profile \"DEEZ CS NUTZ - PBR\" built 2026-08-28; PG output is per-profile now"
metadata: 
  node_type: memory
  type: project
  originSessionId: 34b021ee-7189-4b0e-84bf-bbce7058baf4
  modified: 2026-08-28T08:21:54.593Z
---

Built 2026-08-28. Plan + build record at `PBR-PROFILE-BUILD-PLAN-20260827.md`; survey at `PBR-SURVEY-AND-PLAN-20260827.md`.

**New profile `DEEZ CS NUTZ - PBR`** clones DEEZ CS NUTZ + 28 PBR mods (15.3 GB). Non-PBR profiles untouched.

HARD TRAP, HIT FOR REAL: **"Authoria - PG Output" is ONE folder enabled in ALL FIVE profiles.** The PBR profile now uses its own **"Authoria - PG Output - PBR"**. Never point two profiles' patcher runs at one output mod.

**PGPatcher DELETES its whole output folder during startup, BEFORE the mod-priority dialog appears.** Cancelling that dialog does NOT undo it. On 2026-08-28 the wrong MO2 tool entry got launched, the dialog was cancelled, and the shared output was already gone (15,559 files) — leaving four profiles with no parallax/CM meshes and two missing plugins. Fix is a full rerun (~4 min). MO2 tool entries are now named "ParallaxGen 1.0 (NON-PBR profiles only)" vs "PGPatcher 1.2.0 - PBR" so they cannot be confused.

**PGPatcher 1.2.0** at `tools/PGPatcher-1.2.0` (1.0.0.0 kept at `tools/ParallaxGen` for the other profiles). MO2 tool entry 23 = "PGPatcher 1.2.0 - PBR" with `--autostart --exclude-facegens`. Settings forwarded from 1.0.0 with 4 changes: truepbr on, output redirected, armour/weapon blocklist patterns dropped, ARMO/ARMA/WEAP added to record types. `modrules.json` (72 texture mods' cached conflict state) forwarded byte-identical — always forward it, or the patcher re-derives winners.

**PGPatcher REFUSES to run outside MO2's VFS** ("VFS not detected") — it must be launched from MO2, so the run is the user's step. `--ignore-mo2vfscheck` exists but would read a partial file tree.

Two non-obvious gates kept armour/weapon meshes unpatched, not one: the blocklist pattern was `*\armors\*` (plural) which NEVER matched vanilla's singular `meshes\armor\`; the real gate was ARMO/ARMA/WEAP missing from `allowedmodelrecordtypes`. UBE work is protected by the separate `*\!UBE\*` entry — converter output, Ninirim output, BodySlide output and the Corsican fix all live under `meshes\!UBE\`. See [[ube-outfit-lane-architecture]], [[corsican-croptop-firstperson-fix]].

**LOD is never PBR** — object/terrain LOD are separately baked with their own shader and the patcher skips every LOD path. A PBR swap needs NO DynDOLOD/TexGen rerun; worst case is slight near-vs-far colour drift. Contradicts the instinct that changed textures demand a LOD rebuild.

Dropped during build: **Realistic PBR Footprints** — its PBRTextureSets key on TXST EditorIDs inside `Footprints.esp`, and Authoria runs the DLL-only Footprints 1.6.1 with NO plugin. Would have installed silently and done nothing.

**Vanilla PBR AIO hides a full sky replacer** (both moons every phase, aurora, constellations, galaxy, sun, Sovngarde nebulas) plus flame/frost impact decals. Stripped — they fight Praedys Sky and Parallax Spell Impacts. Trimmed 15.9 GB → 6.57 GB by dropping architecture, actors, gear, and the dungeon/clutter categories owned by other PBR mods. See [[flora-color-clean-baseline]].

Related: [[tool-output-awareness]], [[never-run-loot-manual-order]], [[mo2-files-are-crlf-sed-flattens-them]], [[authoria-full-plugin-cap]].
