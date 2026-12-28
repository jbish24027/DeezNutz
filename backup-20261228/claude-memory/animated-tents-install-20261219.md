---
name: animated-tents-install-20261219
description: Animated tent/banner install 12-19 (AZURITE only) + how Base Object Swapper picks a winner between swap files; lanterns and Patchhub still owed
metadata:
  node_type: memory
  type: project
  originSessionId: ce927e07-d5a1-42f9-8b6d-5e80a322307a
  modified: 2026-12-19T16:02:24.844Z
---

Installed 2026-12-19, AZURITE E11 TEST profile only: `Khajiit Has Tents Animated`, `Khajiit Has Tents - Animated Banner`, `Northern Roads Tents Animated` (Northern Concept option), plus my `Authoria - NR Tents Animated - Regional Cloth Fix` (3 byte-patched meshes; the animated mod was built on an older Northern Concept and pointed every small tent at the Cold cloth). Backups: `*.bak-animtents-20261219`. In-game check owed.

**BOS winner rules (read from po3_BaseObjectSwapper.log CONFLICTS section):** when two `_SWAP.ini` files swap the same form, the file read LATER (alphabetical) wins. Location-conditional `[Forms|Location]` swaps are a separate table and apply before general `[Forms]` swaps. So in the nine holds Northern Concept owns small Nordic tents; elsewhere Utenlands colour variance wins.

**Why:** user asked for "all good matches"; Small Nordic Tent Animated + Utenlands blue patch would have been a no-op for exactly these rules, user agreed to skip them.

**How to apply:** before installing any BOS replacer, grep existing `_SWAP.ini` files for the same base form and check name order. The animated tents are TREE records with no Dynamic Wind config (see [[dynamic-wind-overrides-tree-cnam]]), so they sway at fixed strength; offered to add configs, no answer yet.

**Still owed (user to download):** Dark Elf Lanterns Animated needs the Dovahnique optional (160355) + CS patch (200846), and my Glow Coverage `Authoria_Glow_DunmerLanterns.json` must be retired when it goes in; Patchhub (189483) Windmill Sails + Aspens Ablaze Anim Seasons 2x. Main lantern archive is already in Downloads.
