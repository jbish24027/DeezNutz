---
name: pgpatcher-wipes-previous-output
description: "PGPatcher empties the output folder from its LAST run at the start of a new one — retargeting to a new folder destroys the old output, and DynDOLOD masters PGPatcher.esp so the profiles using it break"
metadata:
  node_type: memory
  type: project
  originSessionId: 8e70447e-0cc7-4236-aa5a-200ef768734f
  modified: 2026-08-28T10:09:14.768Z
---

2026-08-28: a PGPatcher run for the new `DEEZ CS NUTZ - PBR` profile, output pointed at a NEW mod
folder `Authoria - PG Output - PBR`, emptied the OLD `Authoria - PG Output` to zero files at 04:26 —
eighteen minutes before it finished writing the new output at 04:44.

**Why this matters more than a lost 6 GB:** `DynDOLOD.esm` and `DynDOLOD.esp` both master
`PGPatcher.esp`. Verified by TES4-header scan across 4,271 plugins — they are the only two
dependents, but both are active in every profile. Delete PGPatcher.esp and DynDOLOD has a missing
master, so any profile still pointing at the emptied output is broken, not merely un-parallaxed.
There was no backup and no VSS shadow copy on C:, so the only fix was a re-run.

**How to apply:** treat the output path in the PGPatcher dialog as a DESTRUCTIVE field. Before any
run, confirm which folder it is aimed at, because it retains the previous run's path and clears it
on start. One output mod per profile means every retarget destroys the previous profile's output
unless that profile is regenerated too. After any PGPatcher re-run, check whether the regenerated
`PGPatcher.esp` still satisfies DynDOLOD, and re-run DynDOLOD for that profile if it does not —
PGPatcher first, DynDOLOD second, always.

Also: a newly created output folder is absent from the OTHER profiles' modlists, so MO2 inserts it
at the TOP on next start, above the flat maps — see [[nothing-below-flat-maps-and-outputs]]. Add it
to those profiles (disabled, in the outputs block) before reopening MO2.

**The deeper coupling (found 2026-08-28).** DynDOLOD bakes PGPatcher's output into its own records
two ways, so re-running PGPatcher silently breaks LOD even when no file is missing:
1. Its STAT/MSTT/ACTI records carry alternate-texture entries pointing at `PGPatcher.esp` TXST
   FormIDs. PGPatcher numbers those in discovery order, so ANY re-run renumbers them and every
   baked reference lands on an unrelated texture — snowdrifts drew cabbage soup, an inn drew a
   coin. Nothing errors; distant objects just wear the wrong material.
2. Its `Model.File` can point into PGPatcher's own per-variant mesh copies under the dups folder.
   Those survived here, but a run that renumbers those folders leaves dead model paths.

**Repairing it without a re-run (done 2026-08-28, verified).** The correct target is derivable:
read the mesh the record points at, take that named shape's diffuse, find the PGPatcher TXST whose
first texture slot is the same path. Entries whose texture has no patched set get REMOVED, so the
mesh's own already-patched textures apply. Do NOT blanket-delete every entry — 11 of 58 here
pointed at sets carrying complex-material slots the mesh lacked, so deletion would cost CS complex
material. Result: `Authoria - DynDOLOD PG Texture Fix - PBR.esp` (ESL, 50 records, 56 remaps +
17 drops), loading directly after `DynDOLOD.esp`, PBR profile only — values are tied to whichever
PG build is enabled, so the plain profiles need their own twin.

Read the WINNER, not the file: several of these records are overridden by `DynDOLOD.esp` or defined
by `Skyrim.esm`, and entry INDICES differ between versions. Match by shape Name, never by position.

Related: [[mo2-hosted-tools-are-theirs-to-run]] (the re-run is theirs to launch),
[[tool-output-awareness]], [[master-dependent-scan-and-verify]], [[stale-duplicate-output-mod-trap]].
