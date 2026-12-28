---
name: illuminous-elementals-install
description: iLluminous Elementals owns the 3 vanilla atronach lights (Glow Coverage cut back to Bruma coldflame + AncientFrostAtronach); its shipped Wispmother.json has U+3000 indentation that breaks JSON and must be re-fixed on every update
metadata: 
  node_type: memory
  type: project
  originSessionId: bde4d828-41d9-4989-b18e-91f1018496e5
  modified: 2026-08-28T10:05:41.077Z
---

Installed 2026-08-28. Light Placer configs only, no plugin. All 16 base-step options live in
`mods\iLluminous Elementals\LightPlacer\iLluminousElementals\`. The FOMOD's whole "Mod Support"
step was skipped — none of the creature mods it supports (Arclight, Atronach Matriarchs, EDMR,
Flamekin, 15 Mihail creatures, Natura Spriggans, Spriggan/Wispmother Variance) is in the list.

**Atronach ownership changed.** User's call: iLluminous now lights the three vanilla atronachs
(Flame, Frost, Storm). `houseCARL - Authoria - Glow Coverage`'s `Authoria_Glow_Atronachs.json` was
cut back to the two creatures iLluminous does NOT cover — the Bruma cold-flame atronach and the
Dawnguard `AncientFrostAtronach`. Old file kept as `.bak-pre-illuminous-20260828`. If atronachs ever
look doubly bright, the cause is one of those two configs re-claiming a shared mesh — Light Placer
STACKS configs that name the same model, it does not pick a winner ([[light-placer-model-path-verbatim]]).

**Upstream bug that returns on every update:** the shipped `_ini\skyrim\wisp.json` (installs as
`Wispmother.json`) indents its `conditions` block with 16 U+3000 IDEOGRAPHIC SPACE characters.
That is not legal JSON whitespace, so the parser rejects the whole file and wispmothers get no
light — silently. Fix is a straight byte replace of U+3000 with a space. Re-check after any
iLluminous update.

**Why:** both facts are invisible in-game until something looks wrong, and neither is recoverable
from the mod folder alone.
**How to apply:** after any iLluminous update, re-run the U+3000 fix and re-diff its model list
against `Authoria_Glow_Atronachs.json` before launching. Related: [[batch-add-update-20260828]],
[[two-light-systems-check-mesh-first]], [[cs-particle-light-census-20260816]].
