---
name: non-dynamic-lights-sweep
description: "LIGH Dynamic-flag sweep + the EEK/Lux CS Light Placer candle gap; fix staged 2026-08-15, blocked on MO2 being open"
metadata: 
  node_type: memory
  type: project
  originSessionId: ec3652d3-7e0f-4fb2-bfeb-1f0749d03f5e
  modified: 2026-08-16T17:05:12.171Z
---

The LIGH `Dynamic` flag is what decides whether a light illuminates ACTORS. Without it a light still lights static geometry, so the symptom is "the room looks lit but characters stay dark". This is the first thing to check for that complaint.

Sweep run 2026-08-15 across the load order: 2300 Light records, 2145 have `Dynamic`, **155 do not**. Roughly 142 of those 155 are spell/projectile/hand lights where `Flags = 0` matches vanilla (Apocalypse 55, Triumvirate 36, DawnguardArsenal 5, AncientBloodII 6). Leave those alone — vanilla's own `MagicLightWhite01` is `Flags = 0`.

The 13 that are genuine world lights:
- `Embers XD - Light Placer.esp` — ALL 8 (`EmbersXD_CampfireLight`, `_CandleLight`, `_EmbersLight`, `_EmbersLightSmall`, `_ForgeLight`, `_GiantCampfireLight`, `_MagickLight`, `_TorchLight`), each `Flags = Flicker`
- `HLIORemi.esp` — `HLIOLanternLight`
- `Radiance - Johnskyrim.esp` — `JS_RadianceGem` (carryable)
- `BSAssets.esm` — `BSKWispStalkLight` (BSHeartland's own `CYRWispStalkMushroomLight` IS Dynamic — internal inconsistency)
- `Vigilant.esm` — `zzzCHMagicJhunalLight`

RESOLVED 2026-08-16 from LP source (`LightData::IsDynamicLight`): Light Placer sets `dynamic` = base LIGH `kDynamic` flag OR the light casts shadows OR the ref is an actor OR the base is an inventory object. So the base-record flag flip below WAS the right lever. Also: LP's JSON `flags` grammar has NO `Dynamic` token, and unknown tokens are skipped one at a time (the whole value is not discarded) — see [[light-placer-model-path-verbatim]]. Original open note kept for history: whether Light Placer honors the base LIGH record's `Dynamic` bit or builds its own runtime flags. Its JSON `flags` field uses tokens (`InverseSquare`, `Linear`, `IgnoreScale`) that appear to be the same TES_LIGHT_FLAGS field — `Lux CS - Bulbs.esp`'s `Lux_FarmEmberFireOmniISL` reads as raw `20489` = 0x5009, i.e. Dynamic + Flicker + two bits Mutagen can't name. NEITHER Lux's nor Embers' JSON sets Dynamic, so the flags are probably OR'd with the record's. That would explain why Lux's Light Placer lights work and Embers' don't. Confirm empirically at a campfire, not from the DLL — strings aren't ASCII-extractable.

Separate, unrelated cause for "candle glows but emits nothing": no light source at all. Lux patches BURY a mod's original light refs (z pushed to about -8300 / -22300 / -30000) and re-light the room themselves. `Lux - JK's Eek Bannered Mare patch.esp` buried `EEK_WRCandkeFlickerNS` under the Bannered Mare candle bowl and placed no replacement. Lux CS's `Lux CS Light - Candles Alt ISL.json` covers 140 candle meshes but only `clutter\` paths, so EEK's own `EEKs Whiterun Interiors\Oaristys\` meshes fall through. Only 2 EEK candle statics are lit variants: `EEK_CandleBowlNord01_On` and `EEK_CandleBowlGlazed02_On`.

SkyPatcher cannot do this — LIGH is not among its 28 record types, so it needs a plugin. Considered fixing the 8 Embers ones in the Light Placer JSON instead, per [[lux-cs-removes-shadow-lights]], but rejected it: that needs the token `Dynamic` in the JSON `flags` string and there is no way to confirm that is legal grammar. If Light Placer rejects the token it may discard the whole flags value and take `IgnoreScale`/`InverseSquare` with it. Adding the bit on the base record is worst-case a silent no-op. This is NOT the mass flag flip that failed in [[shadowcasting-lights-patch]] — that was a shadow-bit sweep across hundreds of records.

DONE 2026-08-15. `Authoria - Dynamic Light Flags.esp` — 12 LIGH overrides (not 13, I miscounted first pass), ESL-flagged via the override-only flag-only lane, loads last, group `Authoria - Outputs`. Verified: 0 dangling refs, 0 missing masters, and the global Dynamic count moved 2145 to 2157 = exactly +12.

**Why:** both halves took a long investigation to separate, and they look identical in game.

GENERALIZED 2026-08-15 to every lit candle mesh. Method, re-runnable: (1) read enabled mods from modlist.txt, with line index = MO2 priority so the lowest index is the VFS winner; (2) collect every `models` path from every enabled `LightPlacer\**\*.json`; (3) walk `mods\<mod>\meshes\**` for `*candle*.nif`; (4) flame test = grep the raw .nif bytes for `AddOnNode` — NIF string tables store node names as plain ASCII, so no NIF parser is needed and node 49 is the vanilla candle flame; (5) subtract covered from lit. MUST exclude DynDOLOD LOD (`*_dyndolod_lod.nif`), ParallaxGen (`_pgpatcher_dups\`, `pg1\`) and `*off.nif` or the result is ~3x noise.

The decisive filter for whether an uncovered mesh is actually BROKEN: does its mod have a Lux patch? Lux buries a patched mod's own light refs, so only then is the mesh truly dark. No Lux patch means the mod's own lights survive and adding a Light Placer light DOUBLE-lights it. Beyond Skyrim Bruma and Ashe were skipped on exactly that test. Result: 298 candle meshes, 111 correctly unlit, gap cut 22 to 9; 13 meshes added in `Authoria - Candle Light Placer Coverage` (no plugin, modlist.txt only). Tuning was inherited per-mesh from Lux CS's entry for its vanilla counterpart rather than invented — except two Snazzy chandeliers whose height came from ObjectBounds, because `_NoChain` sits z -4..66 and would have been lit 100 units below itself using Lux's hanging-chandelier offset.

**How to apply:** for the candle class prefer a Light Placer JSON entry over restoring buried refs — no plugin slot, no save impact, and it covers every instance of the mesh at once. Staged config lives at `scratchpad\EEK_Candles_LP.json` using `Lux_FakeFlickerNS` with Lux's own glazed-candle tuning (cutoff 0.25, fade 0.5) and points lowered to z 11 / 10, because the EEK bowls are only 9-10 units tall vs the 22 Lux tuned for. Install was blocked on MO2 running — see [[never-launch-mo2-or-game]] and [[never-override-explicit-choices]].
