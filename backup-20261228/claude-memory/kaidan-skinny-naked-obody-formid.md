---
name: kaidan-skinny-naked-obody-formid
description: Kaidan went twig-skinny when undressed (bathing) because his OBody NorseGod entry had a blank FormID; fixed 2026-10-18 to 002F9A
metadata:
  node_type: memory
  type: project
  originSessionId: 425c284b-b151-45f5-b160-a53c64c378a6
  modified: 2026-10-18T10:03:11.755Z
---

Kaidan's naked body (HSFVorstag.esp skin, torso addon) uses the generic MaleBody_1 (HIMBO), so his shape comes only from OBody.
In `Authoria - OBODY Distro` OBody_presetDistributionConfig.json, npcFormID "0Kaidan.esp" had key "" instead of "002F9A",
so "NorseGod --M4ruko" never applied (0Kaidan.esp is also on both plugin blacklists, which is intended). Clothed he looked fine
because outfits are prebuilt meshes; bathing stripped him to the unmorphed base body. Fixed 2026-10-18 (backup
`.bak-pre-kaidan-formid-20261018` beside the file). In-game check owed; if an existing save keeps him thin, assign the preset
via the OBody menu on him.

**Why:** "skinny only when naked" = missing body morph, not a mesh or bath-mod bug.
**How to apply:** for any follower thin only when undressed, check their OBody npcFormID key first. Related: [[dirt-and-blood-bath-strips-player]].
