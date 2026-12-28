---
name: magpie-manor-plan
description: "Magpie Manor (Nexus 79391) install + Seasons winter + NR landscape patch + grass regen — DONE 2026-08-19; key gotchas (BSA main not loose, compacted Storage Extension ESP, NR LAND merge, no spring tree swap); user owes Synthesis run + in-game checks"
metadata: 
  node_type: memory
  type: project
  originSessionId: 9a43b8e7-0b19-41bd-935d-ecdecbe3c85d
  modified: 2026-08-19T17:38:42.121Z
---

Plan + execution log: `C:\1. AUTHORIA\MAGPIE-MANOR-PLAN.md`. EXECUTED 2026-08-19: six mods installed, NR landscape patch built, Seasons INIs written, grass regenerated for the 70 target cells (see [[grass-cache-partial-regen-method]]). User still owes: Synthesis worldspace re-run, in-game season/terrain checks; later Reqtificator, DynDOLOD/Occlusion, ParallaxGen. Tools/data: `C:\1. AUTHORIA\_tools\magpie-manor\` (landscan.py LAND vertex differ, refscan.py exterior ref census, plugincount.py full/light counter, landmerge_preview.txt).

Key facts:
- Install the BSA main 1.2.1 (4 BSAs + 2 header-only ESL loader plugins), NOT the loose variant (367 shared-path textures: vanilla book covers, SMIM bowl, Dragonsreach windows). 4K optional (v1.0) still overrides 86 of its 90 files in 1.2.1.
- LOTD storage patch (165886): `Magpie_LOTD.esp` was built against the COMPACTED, ESL-flagged `LegacyStorageExtended.esp` shipped as "LegacyStorage Patch". The original Storage Extension 3.31 ESP has different FormIDs (and needs `_ResourcePack.esl`) — use 3.31 only for its meshes/scripts, never its ESP.
- Manor = Tamriel cells (21,-1) main + (20,-1); LAND-only (21,0) (20,0) (21,-2). Northern Roads edits LAND in (21,-1) (20,-1) (21,-2); vertex diff shows ZERO overlapping vertices → merged patch: NR's (21,-2) forwarded, Magpie's (21,-1)/(20,-1) with NR's 15/9 corner vertices grafted (24/11 delta bytes). Paint layers stay Magpie's.
- Plugin budget 2026-08-17: 251 full active → 3 free; MagpieManor.esp is FULL; all other new plugins ESL.
- Seasons: no ESP needed. Ground = existing winter LTEX swaps cover all of Magpie's ground textures; buildings = runtime multipass snow shader; trees = the mod's own `seasons\MagpieManor_WIN/_AUT.ini`. The mod's SPR tree records point at meshes that are NOT shipped (oak09spring / treewillow01d) — never add spring swaps. Add `_NOSNOW` blacklist (glass, cloth) and optional winter greenery hides (`InvisiStatic` 0x844~Seasonal Alchemy Add-on.esp for STAT, `CHA_invisiplant` 0xD62~Seasonal Alchemy.esp for TREE).
- Occlusion.esp wins the exterior CELLs (Magpie's cell Location lost until DynDOLOD re-run — minor). Synthesis Worldspace output wins ALL LAND → see [[synthesis-worldspace-overrides-all-land]].
- Morskom Estate cells for the grass regen: (7..10, 25..28) + fishing (9,31). See [[grass-cache-partial-regen-method]].

**Why:** these are the traps that would silently break the install (wrong Storage Extension ESP, loose textures overriding retextures, road/manor terrain, dangling spring trees).
**How to apply:** follow the plan file phases A→D; user decides positions/options listed in its §7.
