---
name: dynamic-wind-sign-coverage
description: "Authoria - Dynamic Wind - Sign Coverage: 23 Push configs filling the upstream pack's gaps; Push only works on meshes carrying a bhkLimitedHingeConstraint, so verify the rig before adding any entry"
metadata: 
  node_type: memory
  type: project
  originSessionId: bde4d828-41d9-4989-b18e-91f1018496e5
  modified: 2026-08-28T10:45:50.189Z
---

Built 2026-08-28. Mod `Authoria - Dynamic Wind - Sign Coverage` — config-only, no plugin,
enabled in the 3 profiles that have Dynamic Wind Framework (DEEZ CS NUTZ, DEEZ CS NUTZ - PBR,
PICTA EXPERIMENT), listed DISABLED in the other 3. Full ledger in the mod's own `README.txt`.

**How hanging signs sway in this build.** Not SMP, not an animation: the signs are vanilla Havok
pendulums (5 bhkRigidBody + 4 bhkLimitedHingeConstraint, node chain Ring01→Ring02→Ring03→Sign),
and Dynamic Wind Framework's **Push** module shoves them. `bPushHandlerEnabled=true` in
`DynamicWind.ini`. FSMP's own wind block (`windStrength 2.0`) is irrelevant here — it only drives
SMP-skinned meshes.

**HARD CHECK before adding any Push entry: the winning mesh must contain a
`bhkLimitedHingeConstraint`.** Pushing a rigid or hinge-less mesh is a silent no-op. Scan for the
block-type string in the nif bytes, or read the block census with `housecarl_nif_inspect`.
Excluded for exactly this reason: `SignRTOrphanage01` (no havok at all), Magpie's `_mag_ForSaleSign`
and Mirele's `_RMP_PurchaseSign` (rigid body, no hinge). Do not "helpfully" add them later.

**Config format** (`SKSE\Plugins\DynamicWind\Push\<anything>.json`): `{"FormID":
"0x0EA621~Skyrim.esm", "windSensitivity": 1.0}`. Filename is arbitrary. The FormID token is the
SPID-style PLUGIN-LOCAL id — exactly what houseCARL prints as `XXXXXX:Plugin.esp`, so its output
can be pasted straight in. Push keys on the base FormID, never the load-order winner, so a
generator that overrides the record (e.g. PG_1.esp winning the Morskom signs) does not break it.

**windSensitivity is the ONLY strength knob** (confirmed against the DLL's PushConfig). The
global `fMinWindStrength`/`fMaxWindStrength` remap in `DynamicWind.ini` moves EVERYTHING —
trees, ivy, banners — so it is never the lever for one object. Upstream's own range is
0.1–2.0 (hanging rabbits/salmon sit at 2.0).

**Overriding an upstream Push entry: reuse its EXACT filename.** The handler scans the whole
`Push\` folder, so a differently-named second file for the same FormID means two configs load
and the winner is undefined. Upstream names files `{FormID:08X}.json`, so an override in a
higher-priority mod must be named the same (`0009624C.json`), and MO2's VFS then replaces it.
Done 2026-08-28 for the 4 blacksmith signs after WiZkiD Diverse Blacksmith Signs replaced
their meshes — raised 1.0 → 3.0. There is NO Windhelm blacksmith sign record in this load
order (the mesh exists, nothing references it).

**Open bug found while doing this, NOT fixed:** `CYRSignSnowStoneRest` (`003AB2:BSHeartland.esm`)
is overridden by `Skyking Signs - Bruma.esp` to point at
`bscyrodiil\Clutter\Signage\Inns\SignWindpeakInn01.nif`, which NOTHING in the load order provides —
loose or in any BSA. That mod folder ships an ESP and nothing else. The sign has no mesh.

**Why:** the hinge-rig precondition is invisible and silent, and the FormID-token convention is
easy to get subtly wrong. **How to apply:** read the mod's README before extending it. Related:
[[batch-add-update-20260828]], [[dynamic-wind-overrides-tree-cnam]],
[[two-light-systems-check-mesh-first]], [[tool-output-awareness]].
