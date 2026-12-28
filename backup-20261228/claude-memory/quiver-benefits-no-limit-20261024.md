---
name: quiver-benefits-no-limit-20261024
description: SAO quiver capacity limit removed (no-op SAO_QuiverManager) and each of the 17 quivers given a Requiem-ladder enchantment; Reqtificator owed
metadata:
  node_type: memory
  type: project
  originSessionId: fe024b38-a341-45e0-acfd-03a37d695ea4
  modified: 2026-10-24T18:28:58.826Z
---

Built 2026-10-24 at the user's request ("remove the quiver limit, each quiver should have a different benefit"). Mod `houseCARL - Authoria - Quiver Benefits` / `Authoria - Quiver Benefits.esp` (ESL, after `Authoria - Patch - Skyrim Arrow Overhaul - Requiem.esp`, group Authoria - Late Custom Patches) in all 6 SAO profiles (PICTA, HPH, DEEZ CS NUTZ, PBR, PICTA x ASTRALITE, PICTA EXPERIMENT). Backups `*.bak-pre-quiver-benefits-20261024`.

- Script: `SAO_QuiverManager.pex` override = all functions no-op, no OnItemAdded/Removed (source in the mod's `Source\Scripts`). Fixes the 1000-arrow drop flood ([[kaidan-prison-chest-1000-arrows-flood]]); Kaidan's chest left at 1000.
- Benefits (ARMO ObjectEffect + MagicDisallowEnchanting): bags Sneak+10 (REQ 07A118); leather x2 Stamina+20 (04950A); Forsworn stamina regen 25% (new 802); Falmer resist poison 25% (new 803); Draugr resist frost 20 (0AD485); Steel Marksman+5 (07A113); Nordic carry+20 (0AD44C); Orcish health+20 (049509); Dwemer bow draw +10% (new 804, MGEF 800 = clone of Requiem Quick Shot effect 0008F9:Requiem.esp gated GetEquippedItemType Right==7); Dwemer bolt reload +10% (new 805, MGEF 801, ==12); Elven Marksman+10 (0AD46F); Glass speed+4 (07A110); Ebony Marksman+15 (0AD470); Stahlrim frost 40 (0BE02C); Daedric Marksman+15 + draw 10% (new 806).
- `Requiem for the Indifferent.esp` still wins the quivers until the user re-runs the Reqtificator. Untested in game.
- Trap seen: houseCARL writes to a just-created patch sometimes fail with "Unable to remove the file to be replaced" (retry once worked; compact kept failing, so the ESL bit 0x200 was set in the TES4 header directly). plugingroups.txt is sorted by lowercase ordinal: insert one line, never re-sort.
