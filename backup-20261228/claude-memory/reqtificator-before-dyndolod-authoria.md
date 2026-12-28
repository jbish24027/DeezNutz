---
name: reqtificator-before-dyndolod-authoria
description: "HARD RULE 2026-09-26: in Authoria the Reqtificator must run BEFORE DynDOLOD. Run after, its output takes DynDOLOD.esm as a master (it patches DynDOLOD's own CONT/DOOR copies, *_DynDOLOD_BASERECORD) and the next DynDOLOD run refuses with 'Found Requiem for the Indifferent.esp. It contains DynDOLOD.esm as a master'. Same for any plugin with DynDOLOD.esm/esp or Occlusion.esp as master (the PBR DynDOLOD texture fix)."
metadata:
  node_type: memory
  type: project
  originSessionId: 44b7cfb5-b3c6-4d20-af39-2729433b285f
  modified: 2026-09-26T11:24:59.069Z
---

**Seen 2026-09-26 07:12:** DynDOLOD Alpha-211 stopped at start: "Found Requiem for the Indifferent.esp. It contains
DynDOLOD.esm as a master. Remove it permanently from the load order" (dyndolod.info/Messages/Found-esm-esp-esl).
Cause: the list author ran DynDOLOD (2026-07-20) BEFORE the Reqtificator, so every Reqtificator run since
(08-21, 08-28) patched 12 records DynDOLOD.esm defines - 4 CONT + 8 DOOR copies named `*_DynDOLOD_BASERECORD`
(CustomLockpicking fires on any container/door without REQ_LockpickControl) - which put DynDOLOD.esm at
master index 47 of 225 in `Authoria - RFTI Output\Requiem for the Indifferent.esp`. A scan of all 4314 plugin
files in the enabled mods + overwrite + Stock Game found exactly two DynDOLOD dependants: that output and
`houseCARL - Authoria - DynDOLOD PG Texture Fix - PBR` (48 STAT/MSTT/ACTI overrides re-applying PGPatcher
texture sets to DynDOLOD copies made before the PBR pass). Synthesis outputs are clean.

**Why:** sheson's rule is "all patches are generated before generating the LOD patch with DynDOLOD"; patch
plugins that require DynDOLOD plugins become obsolete when LOD is regenerated. DynDOLOD checks plugin FILES
in the data folder (an unticked plugin still trips it - disable the mod or .mohidden the file). The
Reqtificator reads only plugins BEFORE its own output (`TakeWhile`), so with DynDOLOD.esm absent from the
order its fresh output cannot take that master, and DynDOLOD then copies the Requiem-patched containers and
doors itself (copies are made from the winning record).

**How to apply:** tool order for this list = Synthesis / Reqtificator / other patchers, THEN TexGen, THEN
DynDOLOD, LAST. If the Reqtificator is ever rerun after DynDOLOD, the next DynDOLOD run needs the RFTI output
regenerated first (with the DynDOLOD output mod unticked). Before any DynDOLOD run: scan enabled plugin files
for masters DynDOLOD.esm / DynDOLOD.esp / Occlusion.esp (TES4 MAST parse, 10 s) and clear every hit. Master
budget for a Reqtificator rerun on 09-26: 225 - 1 + up to 10 new = about 234 of 254 (hard cap, see
[[reqtificator-254-master-cap]]). The PG texture-fix patch is expected obsolete after a DynDOLOD regeneration
that follows the PBR pass; verify the new DynDOLOD.esm copies carry the MODS texture sets before retiring it.
Related: [[grass-lod-generation-project-20260926]], [[stale-override-type-mismatch-after-base-update]],
[[synthesis-worldspace-overrides-all-land]].

**Outcome 09-26:** Reqtificator rerun first (227 masters, no DynDOLOD master), then DynDOLOD run 1 crashed in the test build (EInvalidPointer while gathering Solstheim CELL/LAND; not data, not memory, not repeatable) and run 2 with identical settings completed. Crash logs + zip + draft post: _backups/2026-09-26 - DynDOLOD crash 0803 logs.
Synthesis (10 patchers, Gameplay + Worldspace groups) took NO DynDOLOD masters on 09-03 and again on 09-26 after the new LOD, so only the Reqtificator needs the strict order here - verify masters after every run anyway.
**CURRENT STATE 09-26 10:22:** the user re-ran the Reqtificator AFTER the new LOD was installed, so RftI carries DynDOLOD.esm again (master 47 of 228). Playable, but the next DynDOLOD run will refuse until the Reqtificator is rerun with Authoria - Dyndolod Output unticked (then Synthesis, then DynDOLOD). Plan that sequence in before any future LOD regeneration.
