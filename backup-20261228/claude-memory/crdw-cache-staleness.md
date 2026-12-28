---
name: crdw-cache-staleness
description: "CRDW installed 2026-08-28 - its startup cache goes stale after ANY loose-file change, so every generator run needs a Yes on the next launch popup"
metadata: 
  node_type: memory
  type: project
  originSessionId: 49ed80d2-7f1a-4375-b8ae-d105e1c306bc
  modified: 2026-08-28T08:53:02.106Z
---

Cached Recursive Directory Walk (Nexus 186434, CRDW AE 1.1.5) installed 2026-08-28. Mod folder `Cached Recursive Directory Walk`, sitting in the `Essential - SKSE Fixes` group one slot above `Skyrim Priority`, in all 6 profiles. SKSE DLL only, no plugin, no records, no assets, so it conflicts with nothing and its install position is cosmetic.

It caches the startup walk of `Data\Textures`, `Meshes`, `Interface`, `Music`, `Sound`, `Scripts`, `Strings`, `Grass`. Cache file lands in MO2 Overwrite under `SKSE\Plugins\` (`CacheDirectory=s:Data/SKSE/Plugins/`). Left on the author's stock ini: `ShowPopUp=true`, `Mode=LOAD`.

**Why it matters here:** the cache is only valid for the exact loose-file set that existed when it was built. Authoria regenerates loose files constantly — PGPatcher, DynDOLOD, Synthesis, the Reqtificator, Pandora, BodySlide all write into the VFS, and so does adding or removing any mod. A stale cache means the engine is handed a file list that no longer matches disk.

**How to apply:** after ANY of those, the next launch must answer **Yes** to the CRDW popup to rebuild. Never suggest setting `ShowPopUp=false` — the popup is the only thing standing between a generator run and a stale cache. When an install session ends with "run PGPatcher/Pandora/etc.", the action list should also say to rebuild the CRDW cache on next launch. Related: [[mo2-hosted-tools-are-theirs-to-run]], [[never-launch-mo2-or-game]].

**SUPERSEDED 2026-08-28 — "Automatic CRDW" MO2 plug-in installed.** `plugins\crdw_auto_mode\`
(Nexus 189151, v1.2.7; an MO2 application plug-in, NOT a mod — it does not appear in the left
pane). It now decides the mode itself: it watches mod install/enable/priority/load-order changes
AND marks the profile dirty whenever MO2 launches any executable that is not Skyrim or SKSE (so
Pandora / BodySlide / DynDOLOD / the UBE converter all trigger one rebuild), writes its own
`CRDW.ini` to Overwrite with `ShowPopUp=b:false`, and keeps caches per profile. CRDW's installed
ini is untouched.
So: **the "answer Yes to the popup" action item is retired** — there is no popup any more, and the
rebuild is no longer something to put in an action list. The first launch of each profile is
treated as dirty on purpose and self-rebuilds. Optional refinement not done: pointing
`ini_output_path` at an empty mod to keep Overwrite clean (Settings > Plugins).

**2026-09-03 - the Automatic plug-in cannot see file changes made outside MO2, and a rebuild mid-bake freezes
the wrong picture.** It rebuilds only on MO2 events (mod install/enable/priority/plugin moves, non-Skyrim
executable launches, missing cache files). My scripts write loose files directly (cache collects, mesh
deletions, mod folders created before MO2 ever opens), so: (1) the Blackreach grass bake launch rebuilt the
caches at 06:15 while the old Blackreach cgid files were PARKED and the new ones did not exist yet -> the
rebuilt Data/Grass walk listed no Blackreach file; (2) collect put 37 files back; (3) the next play launch
logged "cache is current; LOAD selected" and NGIO found no Blackreach cache -> no grass at all. Verify with
a byte search of the profile cache (`profiles/<p>/CRDW Automatic Mode/cache/data_grass_.cache` etc.; the
copies in overwrite/SKSE/Plugins are the OLD 08-28 location, ignore them). Fix = delete a REQUIRED cache file (textures, meshes, interface, sound or scripts - grass, music and
strings are OPTIONAL and their absence changes nothing) from the profile cache dir; `_cache_set_complete()` then
marks the profile dirty and the next launch rebuilds all eight in CACHE mode.
RULE: after ANY direct loose-file change in Textures/Meshes/Interface/Music/Sound/Scripts/Strings/Grass done
by script, delete `data_textures_.cache` from the active profile's CRDW cache dir before handing off.
