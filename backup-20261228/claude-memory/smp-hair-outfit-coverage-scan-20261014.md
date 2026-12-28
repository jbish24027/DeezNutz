---
name: smp-hair-outfit-coverage-scan-20261014
description: "2026-10-14 full NPC hair/outfit physics census: 161 named NPCs have SMP hair; ~2,700 named wear a Vanilla Hair Remake SMP style but their baked face lacks the physics link; how to detect it, the scripts, and the open picks"
metadata:
  node_type: memory
  type: project
  originSessionId: 8714b13a-8cba-4f6e-a284-eaf1cd40c73c
  modified: 2026-10-14T18:45:07.149Z
---

Scan done 2026-10-14 (PICTA profile). Scripts kept in `_tools\smp-coverage\` (nifhdr.py = NIF header
string-table parser, bsareader.py = BSA v104/v105 dir + lz4 extract, s1..s11 = pipeline). Per-NPC result:
`C:\1. AUTHORIA\SMP-HAIR-OUTFIT-COVERAGE-20261014.csv`; report `SMP-HAIR-OUTFIT-COVERAGE-20261014.md`.

**Method that works:** an NPC has hair physics only if the WINNING facegen head nif
(`facegendata\facegeom\<plugin>\00xxxxxx.nif`, loose or BSA) carries a `NiStringExtraData` named
`HDT Skinned Mesh Physics Object` in its header string table. The hair HDPT model being SMP is not enough.
Checked 8,632 facegen files: 187 carry the link. Named NPCs with hair: 5,054 = 161 working / 2,697 "remake
SMP mesh wins but old bake" / 293 no bake / 119 static with an installed SMP twin / 1,784 static, no twin.

**Facts learned:**
- `Vanilla hair remake SMP` (mesh-only, loose) wins the vanilla hair paths it covers (146 styles). It does NOT
  cover HairShortHumanM/F, MaleRedguardHair01-07, MaleHumanOldHair01-06, MaleDarkElfHair07 etc. - those stay
  static from `High Poly Head`'s copies (801 named NPCs, incl. the most common male cut).
- VHR optional files exist on Nexus 63979: `Vanilla hair remake SMP - NPCs` (facegen for vanilla NPCs) and
  `Vanilla hair remake SMP - Wigs`. Neither installed. Faithful Faces consistency packs (143247) = drop-in SMP
  facegen for 3DNPC, Bruma, LOTD, Immersive Encounters, Wyrmstooth, Forgotten City, Vigilant, Gray Cowl, SRC,
  Olenveld, CFTO, Alt Perspective, Inigo, Lucien, OBIS, JK's etc. They only fit NPCs whose winning record still
  has the original head parts (face winner = base game / the mod's own BSA).
- NPC looks here come from NPC Plugin Chooser 2.1.6 (`tools\NPC Plugin Chooser 2-1-6`, output mod
  `Authoria - NPC Merge`, plugin `Authoria - Output - NPC Appearances.esp`). Many replacer hairs are baked-only
  with dummy/absent HDPT model paths ("dummy hair Bruma\CzarM.nif") - style identity is only in the bake.
- `True Sons of Skyrim Refined` + `Men of Skyrim Refined` = 514 named NPCs on VHR styles with HPH bakes that
  lack the link; no drop-in pack exists; needs CK regen (no CK installed) or the wig route.
- `SMP-NPC crash fix` (Nexus 91616, jg1) is NOT installed - required before SMP headpart hair goes on NPCs.
- KS Hairdos SMP installed is 1.4.3 (1.5.0 out 2026-05-17: UBE collisions, wig fixes); no KS wigs installed
  (KSHairdosSMP.esp has 0 ARMO). `Hair Colour Sync` (jg1 1.0.0) installed; NG build 156414 exists.
- Outfits: 3,317 named NPCs wear all-static outfits. Male vanilla clothes (farm/merchant/miner/warlock/fine,
  from HIMBO Vanilla Armors prebuilt) have NO SMP copy anywhere. Vanilla ARMORS have unbuilt SMP BodySlide
  projects (`HDT-SMP Vanilla V2 HIMBO` / `3BA`: Imperial, Stormcloak officer, guard, iron, steel plate, elven,
  glass, ebony, daedric, dawnguard, nightingale, vampire...) while static copies win from
  `Authoria - PG Output - PBR` and the HIMBO prebuilt. Female 3BA output already carries cloth xmls.

**How to apply:** rerun `_tools\smp-coverage\s3..s11` after any facegen/BodySlide/PG change to re-census.
Never swap HeadParts without the matching bake ([[npc-headpart-facegen-must-match]]). Related:
[[tullius-sparkler-wig-hair-physics]], [[helmet-toggle-dav-stuck-slot31]] (wigs = slot 31),
[[bodyslide-variant-sets-share-output-paths]], [[pgpatcher-wipes-previous-output]].
