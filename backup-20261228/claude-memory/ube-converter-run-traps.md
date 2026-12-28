---
name: ube-converter-run-traps
description: "Authoria-DaysTool traps - a killed run leaves zero-filled meshes that later runs silently reuse; \"blocked\" usually means a redundant Meshes\\ prefix; re-runs no-op until the output INI is moved out"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: c9eb9fab-2e2b-4e07-8e13-1980300e47d1
  modified: 2026-09-09T12:13:18.492Z
---

Learned running `tools\CBBE to UBE\Authoria-DaysTool.exe` on Ninirim, 2026-08-18.

**1. A KILLED RUN POISONS EVERY LATER RUN. Always validate the output meshes.** Incremental reuse
checks only that an output *exists*, never that it is valid. A run killed mid-write leaves
**zero-filled `.nif` files**, and every subsequent run happily reports them as `reused_incremental`
with `blocked: 0`, so the summary looks perfect. 53 of 1066 meshes were all-zero bytes across 9
outfits and nothing in the tool's own reporting hinted at it. Detect with a header check over the
whole output — a real mesh starts with the ASCII `Gamebryo`:

```
head=open(p,'rb').read(16); ok = head.startswith(b"Gamebryo")
```

Delete the bad ones and re-run with `--reconvert`. houseCARL `nif_inspect` is the other tell: it
refuses the file with "NiflySharp could not parse this mesh (Load returned 1)". **Run this check
after every conversion, not just after a crash.**

**2. `blocked ... winning female mesh not found as a loose file` is usually NOT a missing file.**
Model paths are relative to `Data\Meshes\`, so a path that already starts with `Meshes\` resolves to
`Meshes\Meshes\...` and misses even though the mesh is on disk. Skyrim tolerates the double prefix;
the converter does not. Exactly 18 of Ninirim's 1877 ARMA model paths carried it and were exactly
the 18 blocked units. Strip the leading `meshes\` from `MOD2`/`MOD3`/`MOD4`/`MOD5` and re-run.
Diagnose from `conversion_report.json` → `mesh_actions[<edid>].source`: successful entries start
straight at the asset folder. BSA-only meshes are a *different*, genuine cause of the same message.
Related path-literalism trap: [[light-placer-model-path-verbatim]].

**3. A re-run no-ops once the previous output is enabled.** It skips any ARMA already covered by an
active SkyPatcher INI, and does not recognise a custom `--out` folder as its own output. Symptom:
`minted: 0`, `skipped (already patched): 610`, done in ~15s. Disabling the mod in `modlist.txt` is
**not enough** — physically move the INI out of the output folder, run, and let it write a fresh one.

**4. It registers its own output mod at the TOP of `modlist.txt`, DISABLED** — above the FWMF / LOD
blocks, breaking [[nothing-below-flat-maps-and-outputs]], and inert until enabled. Delete that line
and re-insert it enabled beside `Authoria - UBE Converter Output`. It also prunes modlist entries
whose folder no longer exists; diff before assuming damage.

**Always scope it:** `--mod "<plugin>.esp" --out "<new folder>"` leaves the big hand-curated
`Authoria - UBE Converter Output` (which carries manual `_removed-from-skypatcher` edits) untouched.
Launch with `nohup ... &` — a plain background Bash call dies with the session, which is what caused
trap 1 in the first place.

Order matters: BodySlide build first, converter second — it reads the load-order-winning loose mesh.
Afterwards check SMP survival too ([[smp-audit-buried-static]]): the HDT physics link is the string
`HDT Skinned Mesh Physics Object` inside the nif.

**5. It is BLIND to its own output mods, so a re-run DOUBLE-ADDS.** The scan logs
`loaded N mods (… 4 own-output skipped)` and then
`scanned 2 active SkyPatcher armor INIs -> 0 source AAs already given a UBE ArmorAddon`. It never
sees the 4000+ existing `armorAddonsToAdd` lines in `Authoria - UBE Converter Output`, so trap 3's
skip cannot fire for anything that mod covers. Re-running a source plugin therefore mints a SECOND
UBE ARMA for every piece and SkyPatcher adds both — double geometry. Proven 2026-08-28 on Sera:
dry-run said `minted: 285, skipped: 0` against 213 existing Sera lines.
**The fix that works: let it own the whole lane.** Run scoped `--mod X --out <new folder>`, then
strip that source's lines out of the old INIs (filter on the `SourcePlugin.esp|` prefix in
`filterByArmors=`; check for lines that MIX sources and rewrite rather than delete those). The old
minted ARMAs stay behind, unreferenced and inert. Verify coverage before and after — the new INI
should be a strict superset (Sera went 258 -> 348 targeted armors, 0 lost).
Meshes it already converted come back as `cache_hits` and are NOT re-emitted, so the old output mod
must stay enabled; put the new one ABOVE it so the fresh meshes win.

**7. (2026-09-09) IT DEADLOCKS IF NOTHING DRAINS ITS STDOUT.** Run through a pipe whose reader
stops consuming (a foreground PowerShell call piped to `Select-Object` that then times out into
the background), the 12 worker processes fill the pipe buffer and block. Symptom: every worker
alive, memory resident, and **zero CPU accumulated across all of them over a 20-second sample**,
with the mesh phase all but finished and no plugin written. It is not slow, it is stopped — the
same run finished in **26.5 seconds** once relaunched properly. Diagnose by sampling
`(Get-Process Authoria-DaysTool | Measure-Object CPU -Sum).Sum` twice 20s apart; a zero delta is
conclusive. Fix: `Start-Process -RedirectStandardOutput <file> -RedirectStandardError <file>`, so
stdout is a file and can never block. The tool also writes its own log to
`tools\CBBE to UBE\logs\Authoria-DaysTool-<stamp>.log` — tail that for progress rather than the
captured stdout. After killing a stalled run, delete the WHOLE output folder before retrying
(trap 1). **`Start-Process -ArgumentList` given an ARRAY does not quote arguments containing
spaces** — the tool then rejects the split tokens with `unrecognized arguments`. Wrap each
argument in double quotes and join into one string.

**6. (2026-09-03) It mangles the UTF-8 BOM of every SMP xml it copies** - a BOM-bearing source xml comes out starting with the bytes for `ï»¿` before `<?xml`. Fix = replace the 6 bytes C3 AF C2 BB C2 BF with EF BB BF (done for the Burlesque copies). 18 older xml copies in `Authoria - UBE Converter Output` still carry it. Also: the 09-03 runs did NOT register their output in modlist.txt or prune anything (trap 3/4 did not fire), so always diff the profile files rather than assume either way; and freshly converted meshes are logged as `incremental ... reused` (accounting quirk - the worker lines printed above the log header are the real conversions). Registration script pattern: `_tools/requiem-clothing-patch/enable_ube.py` (outputs go directly above `Authoria - UBE Converter Output - Sera`, plugins after `KW_SerasArmor UBE patch.esp` in Authoria - Outputs).
