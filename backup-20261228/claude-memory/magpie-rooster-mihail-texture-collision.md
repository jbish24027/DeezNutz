---
name: magpie-rooster-mihail-texture-collision
description: "Magpie rooster scrambled texture = old-gen mesh bundled in MagpieManor.bsa + Mihail Roosters' loose remastered texture winning at the original path; fixed by asset-only mod 'Authoria - Magpie Manor Rooster Fix' (pending enable+test); general trap: bundled foreign assets keeping ORIGINAL texture paths break when the source mod is also installed at a different asset generation"
metadata: 
  node_type: memory
  type: project
  originSessionId: e9d82cd9-7a7e-4bdb-83f6-b7526874e64d
  modified: 2026-08-20T15:52:59.554Z
---

Magpie Manor's rooster (`_mag_RoosterNPC`, ChickenRace + `_mag_SkinRooster` skin) rendered with its texture misplaced (head on torso). Cause: MagpieManor.bsa bundles Mihail's OLD rooster mesh under `meshes\aproco\magpie\...` but the mesh's EMBEDDED texture paths still point at Mihail's original `textures\mihail monsters and animals\...` location; the installed `mihail - Roosters (se-ae)` ships the REMASTERED 22 MB texture loose there (pairs with the MMOP-provided current mesh). Loose beats BSA → old mesh dressed in new-layout texture. Broken since install day 2026-08-19; unrelated to the blue-manor/Snow Cover rounds that also tinted it.

Fix 2026-08-20: asset-only mod `Authoria - Magpie Manor Rooster Fix` (no plugin, no load-order writes) — bundled mesh copied loose with its two embedded paths same-length byte-patched to private `textures\aproco\magpie\` names + the matched old-gen textures placed there as sole provider. Ledger README inside the mod. Status: ENABLED 2026-08-20 in DEEZ CS NUTZ via modlist.txt edit (MO2 verified closed first; backup `modlist.txt.bak-roosterfix-20260820`; placed above `Authoria - Magpie Manor - Patches`; no plugin so plugins/loadorder/plugingroups untouched); in-game check pending. If a later ParallaxGen run regresses it, check who wins the aproco rooster mesh path.

**Why:** two generations of the same asset can coexist in one VFS when a mod bundles another mod's files under its own mesh path but keeps the ORIGINAL texture paths — the source mod's loose updates then repaint the stale bundled mesh. Skeleton/record layers were healthy; only the texture pairing was broken.
**How to apply:** when a bundled creature/prop renders with misplaced textures, nif_inspect the WINNING mesh's embedded paths, asset_status each path for a loose challenger from the source mod, byte-compare the pairs; fix by giving the bundle a private matched pair (same-length in-place path patch keeps the NIF structure untouched). Audited the rest of MagpieManor.bsa: chair+clock also embed Mihail paths but have no challenger. See [[magpie-manor-plan]]; MMOP flattening/optimizer context in [[smp-audit-buried-static]].
