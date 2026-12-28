---
name: brynjolf-beard-untinted
description: "Brynjolf (GAB replacer) beard read white: hair takes the hair tint, beard and brows render their raw textures; fixed 10-13 with a baked-colour beard texture override"
metadata:
  node_type: memory
  type: project
  originSessionId: 5d4e206c-02a2-415b-a991-88488f69ab10
  modified: 2026-10-13T08:25:23.592Z
---

Measured from the 10-12 tavern screenshot: hair renders dark red (75,25,8) from a pale texture (129,108,94) =
tinted; brows render (99,40,19) from a DARK texture (65,54,49) = untinted but already brown; beard rendered
(125,85,55), brighter than the lit skin, from a pale texture (100,82,67) = untinted. Vertex colours are not
the cause (green 255 everywhere). Auburn HCLF is tweaked to 29,16,15 by Sassy SnW Hair Colors Tweaked.

Fix: mod `Authoria - Brynjolf Auburn Beard` (above GAB; + PICTA / Preset Studio, - elsewhere) with
`Textures\Bryn Gab Replacer_textures\Beards\beardshort01.dds` scaled per channel to mean 49,34,21 (= hair
render / brow light ratio), DXT5 2048 + mips like the original. Builder: session scratchpad
`s19_beard_bake.py`. If it reads too dark or too brown in game, change the target and rebuild. Brows untouched.
Related: [[npc-headpart-facegen-must-match]].
