---
name: smp-3dnpc-pass-20261018
description: "2026-10-18 Interesting NPCs (3DNPC) SMP pass: 12 hair grafts STAGED (7 parked KS women regrafted crash-safe by HIDING the bake's HL duplicate + 5 near-miss styles); install owed with MO2+game closed; outfits/armour have no SMP route for 3DNPC"
metadata:
  type: project
---

User asked 10-18: "interesting NPC's should have SMP outfits and hair where possible" = the Interesting NPCs (3DNPC) mod.

**Hair (602 named 3DNPC NPCs):** 351 already grafted; 210 have no SMP twin (custom cuts, no look changes allowed);
~20 failed the style guard; 13 no twin. Built 12: Shelur, Ingarte, Tellevi, Keldi, Baroness x3 (parked 10-16) and
Lurgok, Mojin, Erwen, Aspect of Azura, Maren (guard relaxed to 0.90/0.90 via new `s13 --relax 0.90`; same-named
style, overlaps 0.92-0.94). Darksteel Agent 203922 still misses (0.896).

**Crash-safe method (new):** hairgraft rep `{name, hide: True}` sets NiAVObject flag 0x1 on the bake's own static
shape (kept for the engine's by-name head-part match) instead of grafting a second physics copy; s13 now emits it
for duplicate copies and for physics-skinned companions (KS HL), and strips `*_HL` blocks from the per-NPC xml.
s21 scan on the 12: one physics shape each. Cuyima hair HDPT models are absent -> no s15 twin needed. Lurgok/Mojin
also got the VHR hairline (orc 26). Tool backups `*.bak-20261018`. s30-s32 hairline scripts copied into _tools.
In-game check owed: the hidden HL really hides.

**INSTALLED 2026-10-18 (22 files, sha256-verified, MO2+game closed; full rescan 4,522 bakes, zero doubled). Was staged at:** `_staging\smp-grafts-3dnpc-20261018\files` + `install.py [--apply]` (refuses while
MO2/game run or if a target exists; sha256 verify). MO2 + Skyrim were running on 10-18.

**Outfits:** 3DNPC women's static clothes (fine clothes, roughspun, ragged/monk/warlock/necro robes) have no SMP
version installed or on Nexus. HDT-SMP Vanilla V2 projects (98 outputs) match ZERO 3DNPC static pieces: their armour
is New Legion / Sons of Skyrim / LotD guard paths or steel/orcish/TG. Also PG Output PBR outranks the BodySlide
output mods. Related: [[smp-graft-crash-2-doubled-hair-shape]], [[smp-hair-facegen-graft-tool]].
