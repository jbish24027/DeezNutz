---
name: housecarl-field-notes-location
description: The distilled cross-session knowledge base lives at C:\Users\User\.claude\skills\housecarl\field-notes\ - read its README.md before starting any substantial job; last consolidated 2026-09-10 (everything since the Authoria 2.0 rebuild)
metadata:
  node_type: memory
  type: reference
  originSessionId: b792edcc-5305-41e3-9333-ab7b9d99af4f
  modified: 2026-09-10T12:53:36.981Z
---

houseCARL's plugin folder carries a `field-notes\` directory that nothing auto-loads. It holds the
distilled, transferable version of this memory store. First written 2026-08-31 (covering 2026-07-23 →
08-31); consolidated again 2026-09-10 when the user asked for "everything we have learned since 2.0 of
Authoria" to be compiled into it. The user calls this folder "the housecarl repo" — it is the local
knowledge base, not the GitHub repository (no clone or credentials for github.com/Avick3110/houseCARL
exist on this machine).

`C:\Users\User\.claude\skills\housecarl\field-notes\README.md` is the index. The files:

- `AUTHORIA_WORKING_AGREEMENTS.md` - the user's standing rules (diagnosis, theirs-vs-mine incl. the
  09-02 "verify yourself" rule, writing to the instance, reporting, accepted states, the flat-maps
  layout)
- `AUTHORIA_2026_09_STATE.md` - CURRENT instance state (profiles, census, tooling, Requiem layer, visual
  stack + the accepted upscaler config, runtime systems, the register of patched third-party files,
  known-open items). `AUTHORIA_2026_08_STATE.md` is kept but superseded where they disagree.
- `AUTHORIA_DBVO_VOICE_PACK.md` - the Eleonora voice pack rules ([[eleonora-dbvo-coverage-audit]])
- `SKYRIM_PLUGIN_AND_RECORD_CRAFT.md`, `SKYRIM_ASSETS_MESHES_AND_FACEGEN.md`,
  `SKYRIM_RUNTIME_LAYERS_AND_SKSE.md`, `SKYRIM_LIGHTING_AND_RENDERING.md`,
  `SKYRIM_CRASHES_INPUT_AND_UPSCALING.md` (new 09-10), `SKYRIM_MO2_AND_GENERATOR_OPS.md` - the
  transferable mechanics, usable on any modlist
- Four `FALLEN_WORLD_*` / `FALLOUT4_*` files predate this and cover the FO4 instance

Correction made during the 09-10 pass: the August notes said the SnowCover.hlsli hue fix was live; the
AIO mod's own `LOCAL-SHADER-EDITS.md` records it RETIRED on 2026-08-24 by the user's instruction
([[cs-flora-color-investigation]] still describes the 08-19 fix as applied - it is not).

**Why:** the per-fact memories are the working record; the field notes are the version organised for
someone about to do a piece of work. Reading the relevant one first saves rediscovering a trap.

**How to apply:** open the matching field note before a substantial job, and when a session produces a
genuinely new durable rule, add it to the right file rather than leaving it only as a memory. Before
each consolidation copy the folder to `C:\1. AUTHORIA\_backups\<date> - field-notes pre-update\` (the
09-10 pass did; the 08-31 originals are in `2026-09-10 - field-notes pre-update`). An update run of
`houseCARL-Setup.exe` may not preserve this folder - it is not part of the shipped distribution
(`C:\Users\User\Documents\houseCARL\`), so back it up before updating houseCARL.
