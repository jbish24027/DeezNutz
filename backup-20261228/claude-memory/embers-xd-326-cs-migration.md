---
name: embers-xd-326-cs-migration
description: Embers XD 3.1.9→3.2.6 migration done 2026-08-14 - CS flames + Light Placer; choices reconstructed by hash; what is deliberately masked
metadata: 
  node_type: memory
  type: project
  originSessionId: d15e4bd5-fa87-482f-a658-e81378a21451
  modified: 2026-08-14T10:00:55.980Z
---

Embers XD updated 3.1.9 → 3.2.6 on 2026-08-14, profile DEEZ CS NUTZ. New mod folder
`Embers XD 3.2.6`; old `Embers XD - rerun` and `Embers XD (Less Poly)` DISABLED (kept as backup).

**Chosen options (reconstructed from the old install by hash/path fingerprinting, then re-chosen):**
CS flame style + Light Placer lighting (coverage: Embers fires ONLY, intensity 100%),
Standard Master+ESP, Forges add-on ON, Lava Craters ON, STAC compat ON, Torches add-on OFF,
Fire Magick OFF, BlackSmoke OFF (byte-verified vs light gradient), Solitude Braziers ON,
same 9 compat patch esps, Campfire patch deliberately skipped (FYX handles campfires).

**New plugins:** `Embers XD.esm` (full ESM, slot 242/254, after DynDOLOD.esm in Master Files -
Visuals) and `Embers XD - Light Placer.esp` (ESL, after Embers XD.esp). The esp does NOT master
the esm; all 52 dependent patches keyed to `Embers XD.esp` verified intact (19F741 brazier for the
BOS SWAP ini spot-checked). The single-esp flavor was retired upstream — never pick the "Lux Orbis"
plugin variant on a future update, it renames the plugin and orphans every patch.

**Deps added:** `Light Placer` 4.2.1 (AE DLL for game 1.6.1170, next to po3 Tweaks) and
`Embers XD - Candle Glow Fix` (3.2.7 misc, one mesh).

**Deliberately masked (do not "fix" without asking):**
- All 11 of the new esp's LAND edits lose to `Authoria - Output - Synthesis Worldspace.esp` / Lux —
  correct; the terrain pipeline owns those cells. A future Synthesis worldspace regen would fold them.
- `meshes\mps\mpscandleflame01.nif` from Candle Glow Fix loses to the user's own
  `Candle Flame VFX Edit` — their explicit customization, left winning.
- Overlays confirmed still winning over 3.2.6: MIC forge, MIC-ElSopa anvil, FYX, STAC permanent
  torch, EmbersXD Torch Edit. Smelter marker is owned by `Authoria - PG Output` (pre-existing).

**Method note:** old FOMOD choices were recovered by indexing every archive option folder,
matching installed files by Data-relative tail + MD5 (watch the PS 5.1 single-element-list
unroll and the option folders containing their own `meshes\` segment). 3.1.9 leftovers that
3.2.6 dropped entirely: mps candle meshes, fireplacewood01burning.

**Follow-ups pending at write time:** in-game brightness check (if LP too bright, swap jsons to
the `lightplacer_embersonly_50` variant); ENB-era NAT profile still uses particle lights fine.

**Torch white-square regression + fix (2026-08-14, same day):** all permanent/held torches rendered
as fullbright white quads. Cause: 3.2.6 moved `textures\EmbersHD\mx_torchfire01.dds` (the flame
atlas) INTO the Torches add-on option folders; 3.1.9 shipped it in CORE. Torches add-on is
deliberately OFF, but the third-party torch meshes (`Torch Permanent Replacer STAC Embers XD`,
`EmbersXD Torch Edit`) hard-reference that atlas via their BSEffectShaderProperty. Fixed by copying
`assets\torches\textures\new\...\mx_torchfire01.dds` (byte-identical to the 3.1.9 copy) into
`Embers XD 3.2.6\textures\EmbersHD\`. Lesson: when an update moves a shared texture into an
optional folder, raw-grep overlay .nifs for `textures\...dds` refs (effect-shader paths are NOT in
nif_inspect's texture-set section) and asset_status every ref.
