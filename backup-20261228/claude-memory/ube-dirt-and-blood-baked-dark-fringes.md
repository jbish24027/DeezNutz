---
name: ube-dirt-and-blood-baked-dark-fringes
description: UBE Dirt and Blood pack (!UBE filthyfx/bloody) has premultiplied-style dark fringes; player's dirt looks sootier than vanilla-race NPCs; nothing in the instance drifted
metadata:
  type: project
---

Diagnosed 2026-08-21 (read-only). The dirt/blood overlay the player (Enora, 00UBE_BretonRace since
save #1 on 2026-08-02) sees comes from "Ultimate Body Enhancer - Dirt and Blood" (textures\!UBE\,
baked 2026-07-02, the user's own Wabbajack authored file), NOT from the HD Retexture / Keep It Clean
set that vanilla-race actors use. The bake darkened RGB toward black in proportion to transparency
(solid colour matches HD; faint pixels ~3.4x darker; RGB never exceeds alpha) and blurred alpha edges
~15%. With D&B's membrane blend (skin * (colour + 1 - alpha)) HD fringes multiply skin by ~1.0
(invisible), UBE fringes by ~0.87 (dark halo / black speckle / black-red blood edges).

Every texture CRC, shader record winner, mod order and plugin order is identical to the shipped list
in all backups — the "downgrade" is the UBE pack itself, i.e. dates to the UBE migration, not to
anything done in this instance. Full write-up: C:\1. AUTHORIA\DIRT-AND-BLOOD-OVERLAY-DIAGNOSIS-20260821.md

**Why:** Two texture lanes exist (vanilla UV vs UBE UV), gated by keyword UBE_BodyRace in the UBE esp;
comparing the player with a dirty vanilla-race NPC is comparing different files. The user remembers the
pre-UBE look as "what we shipped with".

**How to apply:** Fix = keep the !UBE alpha (it IS the UV layout), rebuild RGB as straight-alpha colour
(dirt ~(56,47,38), blood ~(68,2,1); naive RGB/alpha overshoots to a light halo), re-encode BC7 with
tools\xEdit\Edit Scripts\Texconv.exe, ship as a fix mod above the UBE D&B mod. Do not touch the vanilla
lane. Base D&B folder has its own overlay textures deleted, so HD Retexture + Keep It Clean + Seamless
Soap must stay enabled. Related: [[ube-outfit-lane-architecture]], [[fomod-install-diff-check]].

**Zaki follow-up (same day):** the user believed the list shipped with "Zaki Dirt and Blood Overlays
for Racemenu" (Nexus 106332). It never was (no trace in any list state back to 2026-07-21; the archive
in Downloads was fetched 2026-08-21 08:37). That Nexus file is RaceMenu paint only (CBBE/SOS UV,
4K/8K, no mips); the Dirt-and-Blood-driven variant lives on LoversLab. Its art (all-over grime) is
not what the UBE bake was made from (HD Retexture strokes). Any D&B texture for Enora must be
re-baked to the UBE UV layout; tools\CBBE to UBE converts meshes/records, not textures.
Only UBE-native Zaki set on Nexus is 139868 (Ondine) — but it is for Bathing in Skyrim - Renewed's
per-part overlay system, not D&B's single fill texture; BiSR itself has never been in the list (only
Malignis animations). Neither converter on this machine (tools\CBBE to UBE, D:\...\- 1 TOOLS\UBE-Converter)
converts textures — both are armor mesh/record converters.
