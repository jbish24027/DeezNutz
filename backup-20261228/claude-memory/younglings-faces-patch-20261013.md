---
name: younglings-faces-patch-20261013
description: "2026-10-13 one ESL face patch gives 43 modded kids Younglings 2.11 faces + holds Danica's outfit; outfits for Danica/Henrietta set by SkyPatcher; vanilla kids stay Kids in Nirn Refined"
metadata:
  node_type: memory
  type: project
  originSessionId: 1e1b0d26-7360-403d-9acc-4bdbe9817b2e
  modified: 2026-10-14T09:48:53.712Z
---

Mod `houseCARL - Authoria - Patch - Younglings Faces` (MO2: directly above `Grand Solitude Patch Collection - rerun`; plugin `Authoria - Patch - Younglings Faces.esp`, ESL-flagged, slot = after `Authoria - MCM Slot Trim.esp`, right before `Requiem for the Indifferent.esp`, group `Authoria - Late Custom Patches`) in 6 profiles (DEEEZ, HPH, CS, CS PBR, CS PICTA, PICTA EXPERIMENT; NOT Reforged Main/NSFW - masters missing). Backup: `_backups\2026-10-13 - profiles before Younglings faces + Danica outfit`.

- 43 kids = Younglings 2.11 patches for 3DNPC, Bruma, Gore (+ its child RACE whole), Grand Solitude, Wyrmstooth, Nightgate, Forgotten City, Saturalia, COWQE, LOTD, Ashe. Each record forwarded from its LAST AUTHORED toucher (Authoria - Reqtificated - X / Requiem IN patch / RSC patches) then 7 face fields CopyFrom'd from the Younglings esp (sources kept in `_staging\yl211`). Facegen (86 files) in the same mod.
- Skipped on purpose: AI Overhaul + Alt Perspective patches (vanilla kids are Kids in Nirn Refined, which outranks Younglings), Val Serano kids (own look), CC Farming + Shor's Stone (CC content absent). Younglings MAIN 2.12 not installed - it only changes vanilla kids KINR already covers.
- `SKSE\Plugins\SkyPatcher\npc\Authoria\Authoria - NPC Outfits.ini`: Danica -> new OTFT 000800 in the patch (Novice Witch green dress + Plain Boots + Nirn Necessities Exquisite Cloak); Henrietta -> KiNRefined RSR_OutfitF_Lucia.
- Danica face = ETERNAL, chosen by the user in NPC2 (their tool) - not patched by me.

**Why:** RftI (Reqtificator output) copies faces at build time, so the 30 kids it wins show stale_bake until the user re-runs the Reqtificator. Parallel houseCARL writes into one patch collide (IOException) - write sequentially.

**DONE 2026-10-13 (user ran NPC2 11:38, Reqtificator 11:46, Synthesis 12:22-12:25, all from the PICTA profile):** RftI now 231 masters, SUCCESS; facegen sweep of this patch = 0 findings (43 kids clean); Danica's merged facegen is byte-identical to ETERNAL's; ETERNAL mod back OFF in all 8 profiles. Shared outputs built on PICTA leave 0 missing masters in PICTA / PBR / HPH; plain `DEEZ CS NUTZ` misses DynDOLOD.esm + [Stella]IsekaiNoviceAdventurer3BA.esp (RftI masters); DEEEZ / both Reforged / PICTA EXPERIMENT miss more (legacy, already broken by shared outputs). Synthesis log: 10/10 patchers finished; 19 "runnability" OperationCanceled errors + DisplaySpellTomeLevel 'None' key on 7 books are benign.

**Danica outfit = USER'S OWN SPEC 2026-10-14** (after rejecting my Rosalina gown + Thorn Princess boots: "definitely
not the type of style I want, i hate the boots"): OTFT 000800 = Cosplay Gala Gown 'Hellene' - Athenian (Gala 000C4C) +
its Athenian armlet (000C4D, slot 34) + Wedding Sandals (Skyrim 088958) + [Witchy] LFA Marigold Wreath (000835, slot 42)
+ [Caenarvon] Magecore "Mage Adept Mantle" (000BE3, slot 46, hood DOWN - no head bones) + Wig Evg Modular JL
(EvgModularWigs 000E2E, slots 31/41/43). No slot overlaps; all 3BA-built. New masters Magecore + EvgModularWigs load
earlier in all 6 profiles. Backup `_backups\2026-10-14 - Danica outfit Hellene`. **Lesson:** for this user's NPC looks,
ask for their own picks early instead of proposing my own style; they know their mods by name. Rejected along the way:
Glenmoril Druidess Robe (no 3BA), Rosalina gown, Thorn Princess boots (hates boots). Vergi ships no dresses.

**How to apply:** if a kid face goes dark later, check RftI was rebuilt after this patch; re-verify with housecarl_check findings=facegen plugins=[this esp]. Related: [[npc-headpart-facegen-must-match]], [[reqtificator-254-master-cap]], [[mo2-plugingroups-must-be-updated]].
