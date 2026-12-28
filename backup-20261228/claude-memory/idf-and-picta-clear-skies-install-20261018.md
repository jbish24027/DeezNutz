---
name: idf-and-picta-clear-skies-install-20261018
description: 10-18 installed Immersive Dungeon's Fire 1.4 + Embers XD/Rudy patches and Picta Lok Vah Koor (Clear Skies) patch + a Requiem keyword fix; PGPatcher + Reqtificator reruns and in-game check owed
metadata:
  type: project
---

Installed 2026-10-18 in all 9 profiles (MO2 closed, backups in `_backups\2026-10-18 - pre IDF + Picta Clear Skies install`).

- Immersive Dungeon's Fire (base, Embers XD patch, Rudy candle patch): mod lines just below `Embers XD - rerun` (lowest priority in the Embers XD lane) ON PURPOSE - the patches' lit `fxfirewithembers01/02.nif` are older than Embers XD 3.2.6, so the user's current lit fires keep winning; only the new `*OFF.nif` meshes come from the patches. Plugin (ESL, new records only) after the last Embers XD patch, group Visuals - Embers and Water. OFF in both Requiem Reforged profiles because OIF is disabled there.
- Picta - Lok Vah Koor patch (ESL): makes Clear Skies work under Picta (Picta sets fWeatherTransAccel=0). Enabled only where `Picta - Weathers of Aurbis.esm` is active (PICTA, PICTA x ASTRALITE, Preset Studio HPH, PICTA EXPERIMENT). Plugin after `Authoria - Patch - Reverb Interior Sounds - Astralite.esp` (after Requiem.esp).
- The patch was built on vanilla: it dropped Requiem's 2 keywords on the 3 Clear Skies self MGEFs and reverted Requiem's REQ_Shout_Thuum EditorIDs on the 3 SPELs. Fix: `houseCARL - Authoria - Patch - Picta Clear Skies x Requiem` (ESL-flagged, loads right after the patch) - patch's version + Requiem keywords/EditorIDs.

**Why:** record the deliberate mesh-priority choice so a later "fix" doesn't swap the lit fires.
**How to apply:** user owes PGPatcher rerun (OFF meshes unprocessed in PBR profiles), Reqtificator rerun, in-game check of dungeon fires + Clear Skies. Rebuild the fix if the Picta patch updates. See [[pg-patcher-pbr-embers-revert]], [[ship-built-patches-as-is]].

**Update 10-18 (after the user's PGPatcher run, PBR output):** the run PBR-retextured the two unlit fire meshes (fxfirewithembers01/02off), the same thing that made lit embers render white. I copied the IDF Embers XD patch's original OFF meshes into `Authoria - Embers XD PBR Revert` (byte-identical, above the PG output). Ruins candle OFF meshes kept their Rudy textures, so no change there. For the run, PICTA had DynDOLOD/TexGen/xLODGen/PG Output - PBR switched off and 6 output plugins removed, so the profile won't launch until they're back on. Also found: DynDOLOD (09-26) was built against the NON-PBR PGPatcher.esp, so in PBR lanes 38 of 40 of DynDOLOD's TXST links already land on the wrong texture. This was already true before today; the fix is a DynDOLOD rerun for the PBR/Picta lane.
Restored 10-18 at the user's request: PICTA's 4 outputs are back on, and the 6 plugins are back at their exact old slots with their groups. 0 missing masters. Backups are the `*.bak-pre-output-restore-20261018` files in the profile.
