---
name: racemenu-overlay-scripting-rules
description: HARD RULES for applying RaceMenu/NiOverride skin overlays from Papyrus - lowercase [ovl] nodes, player slots are pre-filled with default.dds, and texture+alpha alone does not render
metadata:
  type: reference
---

Learned 2026-08-21 the expensive way: a first attempt applied NOTHING in game and reported no
error, because all three of these were wrong. Two mods already in Authoria do it correctly and are
the reference implementations to copy from:
`mods\Wounds Overlays Applied\Source\Scripts\WoundsOverlaysAppliedScript.psc` and
`mods\OCum Ascended - Cum and Orgasm Mechanics for OStim\Source\Scripts\OCumUtils.psc`.

1. **Node names are LOWERCASE**: `"Body [ovl" + i + "]"`, likewise `Hands`, `Feet`, `Face`.
   skee64.ini's own comment says "Body [Ovl#]" and is MISLEADING. A node name that does not
   resolve is a SILENT no-op - nioverride.psc warns "THESE DO NOT SELF CLEANUP IF THE NODE IS NOT
   FOUND". No error, no log line, nothing drawn.
2. **On the PLAYER every overlay slot already exists** and carries
   `actors\character\overlays\default.dds` (AddOverlays() is a no-op for the player: "Cannot add
   to player, always exists for player"). So a slot counts as FREE when
   `GetNodeOverrideString(...,9,0)` is `""` OR that default string - NEVER by `!HasNodeOverride()`,
   which is false for every slot and makes a "find a free slot" loop return -1.
3. **Set the whole shader-key stack**, not just texture and alpha:
   9/index 0 = texture (String), 7/-1 = tint colour Int (white = 16777215), 0/-1 = emissive
   colour Int 0, 1/-1 = emissive multiple Float 1.0, 8/-1 = alpha Float, 2/-1 = glossiness Float
   0.0, 3/-1 = specular Float 0.0. Then `NiOverride.ApplyNodeOverrides(actor)`.
   Cleanup = set texture back to `actors\character\overlays\default.dds` and RemoveNodeOverride
   the other keys.

Papyrus string compares are case-insensitive, so the default-texture test needs no case juggling.
Texture paths are relative to Data\Textures with no leading backslash. Slot counts come from
GetNumBody/Hand/Feet/FaceOverlays() and follow skee64.ini's iNumOverlays (Authoria: 28/18/18/26,
bPlayerOnly=1).

**Why:** every failure mode here is silent - the script runs, throws nothing, and draws nothing,
so it reads as "the mod did not install" and sends you back to the plugin, which is fine.
**How to apply:** before writing overlay code, open one of the two reference scripts above and
match it. Enable Papyrus logging + Debug.Trace for the first in-game test; blind guessing costs a
whole test cycle each round. Used by [[player-dirt-overlay-bridge]].
