---
name: cs-particle-light-census-20260816
description: "2026-08-16 load-order-wide CS particle-light emitter census: 73k meshes, 1449 emitters; vanilla glow textures must NEVER be registered (Storm Lightning bolts); only pp_black was safe; 7 faint LP bulbs added for the dead-size items"
metadata: 
  node_type: memory
  type: project
  originSessionId: 33d36532-5388-4a2b-acd9-ee2960bb1c7a
  modified: 2026-08-16T18:44:40.557Z
---

Census script: `scratchpad\census_particle_lights.py` (multiprocessing, ~30 s for 73,349 winning loose meshes; parses NIF headers itself, no nifly). Results live in `mods\houseCARL - Authoria - Glow Coverage\LightPlacer\Authoria\PARTICLE-LIGHT-CENSUS-2026-08-16.txt` + `.csv`.

Findings: 1,449 CS-eligible emitters, 433 already registered (fxglowenb, black, fxevgnnsmpglow, glowsoft01_enbl, po3_fullalpha), 1,016 not. Of the unregistered, ~93% are spell/weather/fire VFX using VANILLA effect textures. `glowsoft01` alone = 58 Storm Lightning bolt meshes at radius 128-768; `fxglowspotlinearalpha` = Requiem Magic Redone + giant campfire glow r458. **Never register a vanilla glow texture in `ParticleLights\` — there is no per-mesh scoping.** The only mod-specific, safe unregistered stem was `pp_black` (CC Arcane Accessories ENB Light Addon) → registered 2026-08-16 as `mods\houseCARL - Authoria - Glow Coverage\ParticleLights\pp_black.ini` (Cull = true).

User direction 2026-08-16: "yess all. faint lights" → 7 new bulbs in `Authoria - Glow Coverage.esp` (000810-000816), fade 0.35-0.4, in `Authoria_Glow_DwemerGlass.json` (astrolabe hub/lens, observatory armillary + domes), `Authoria_Glow_MageStatue.json` (blue+red at the hands), `Authoria_Glow_SmallItems.json` (fire salts, Barenziah's box, Dawnbreaker 3rd+1st person, both enchanting tables). In-game test pending. Vent disc question (keep vs cull) left as KEEP.

Later the same day, "i want these to also have a faint glow" (Azura crystal clusters in JK's College, Hall of Attainment): `Authoria_Glow_AzuraCrystals.json` in the same mod, reusing the `Authoria_Glow_SoulGem` bulb with color 150,215,235 / radius 320 / fade 0.5. Keyed by the six vanilla STAT FormIDs (0x55F7A-0x55F7F~Skyrim.esm), not by model path, because Lucien's red recolors reuse the same .nif. Points came from vertex centroids of the USSEP meshes (pulled from the BSA with `C:\1. AUTHORIA\tools\nifcheck\bsa_extract_some.py` (pure Python + the installed lz4 module, extracts only matching files, no full unpack) and read with `tools\nifcheck\nifdump.py`): cluster01's geometry sits at x +228 while its ObjectBounds claim +-228, so ObjectBounds are NOT always trustworthy for offsets - decode the vertices when a mesh's bounds look symmetric-but-suspicious. Test pending.

Also considered and rejected: CSX / "Community Shaders Particle Lights Fork" (Nexus 166950) — whole-DLL fork of CS 1.4.11 lineage, incompatible with Effects11, behind 1.8.0.

**Why:** the user said particle glow matters on "some items"; the census is the complete map of what CS can and cannot do with the ENB-light discs already in the meshes.

**How to apply:** for any future "X should glow" request, look X up in the census CSV first (stem, registered?, CS radius). Registered + radius > ~30 → it already glows. Registered + tiny → LP bulb. Unregistered mod-specific texture → ini. Unregistered vanilla texture → LP bulb, never an ini. Another session was writing the same esp on 2026-08-16 (Blackreach flora, 00080D-00080F) — houseCARL `create_record into=` calls MUST be sequential; two in parallel on one patch fail with "Unable to remove the file to be replaced" (the file stays intact, just re-run). Related: [[two-light-systems-check-mesh-first]], [[reports-for-a-person-not-a-spec]].
