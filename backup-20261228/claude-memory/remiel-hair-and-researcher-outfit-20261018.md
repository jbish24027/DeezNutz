---
name: remiel-hair-and-researcher-outfit-20261018
description: "Remiel: visible hair is a slot-31 wig ARMA (69d) + baked hairline, both coloured at runtime by HCLF 00081B:HLIORemiReplacer.esp (66,53,45); the 10-18 bake-tint edit did nothing. user WANTS the Researcher set (10-25) but it must look good: calmer breast physics, better vest fit, and she must stay in it"
metadata:
  node_type: memory
  type: project
  originSessionId: 61e9fbd0-09c1-4ad5-ab63-924d36d0f91b
  modified: 2026-10-25T15:36:43.993Z
---

**Hair (corrected 2026-10-25):** Remiel `005900:HLIORemi.esp`. Her hair is NOT the facegen bake: the COtR replacer's skin
`RemiSkinNaked 000819:HLIORemiReplacer.esp` carries wig ARMA `RemiHairHDTAA` (`meshes\hiloremireplacer\hair\69d_1.nif`,
slots 31+41, SMP). The HDPT `HLIORemiHair` model path (`PHW\69\c\h\Hl.nif`) is ABSENT; only the baked hairline shape shows.
All hair shapes are HairTint shaders over near-grey textures (avg ~152,143,128), so the colour in game comes from the NPC's
HairColor record `RemiHairHDTColor 00081B:HLIORemiReplacer.esp` = (66,53,45), applied at runtime. **The 10-18 edit of the
bake's HairTint bytes (80,66,55) had no visible effect** (backup `.bak-remitint-20261018-1229` still beside the file).
To change her hair colour: override the HCLF colour (or point NPC HairColor at another HCLF) in a patch plugin. User
reported "still wrong colour" 10-25; target colour not yet pinned down.
**10-25 later:** user saw BLONDE and wants **copper/ginger red**. In-game the wig is NOT tinted (wig NIF HairTint colour 1,1,1;
pale textures show raw). Fix INSTALLED 10-25 as mod `Authoria - Remiel Copper Hair` directly above the COtR replacer ('+' PICTA + HPH, '-' other 7
profiles, modlist backups `.bak-remihair-20261025`); wins all 6 paths; in-game check owed. Source copy `_tools\remi-red-hair\`. Contents:
= copper-recoloured 13a/13afor16a45/hl.dds (mean 150,66,32) + 69d_0/69d_1.nif with 14 HairTint shaders -> Default + facegen
00005900.nif with only the HLIORemiHair shader -> Default (shapes untouched). Install: new mod above the COtR replacer, PICTA+HPH.
**10-25 GLOW BUG:** user saw her head glowing red. Cause = my HairTint -> Default shader swap (Hair_Soft_Lighting flag left on
under Default shader). FIXED 10-25: the 3 NIFs moved out of the mod to `_tools\remi-red-hair\backup-glowing-meshes-20261025\`;
COtR originals win again; mod now textures only. **Never swap hair shaders to Default.** Hairline strip may look darker
(HCLF 66,53,45 tints copper hl.dds); if so, patch the HCLF colour. In-game check owed.
Race note: Remi's race is `BretonRaceResearcher 00080D:HLIORemiReplacer.esp`, ArmorRace = DefaultRace (Researcher ARMAs match).

**Outfit (user verdict 2026-10-25, corrected):** user WANTS the Dwemer Research Squad Researcher set on Remi (SkyPatcher ini
in `Authoria - Remiel Researcher Outfit` swaps outfit `11C482:HLIORemi.esp`; confirmed applied in the post-SkyPatcher read).
Complaints: breasts move too much in the vest, "corset" fit off, and she changed OUT of it after leaving the inn.
Findings 10-25: OES has NO assignment for her (co-save scan: only the player key); no SPID outfit line touches her; none of
her 1,176 scripts equips or adds her outfit items. Remi's own `HLIOOutfit` is Light Armor rating 150, the Researcher set is
Clothing rating 0, so if her inventory still holds Remi's Outfit she will re-equip it on every cell change (prime suspect,
unconfirmed; user to check her inventory). 10-25 later: user says "only the researcher gloves show after travel" = matches
only on an OLD save. **WRONG: user tests on NEW saves**, where she never gets the pirate items (SkyPatcher strips them from
the outfit). Still open. Evidence 10-25: OBody.log shows "Removing/Applying clothed preset to actor Remiel" x3 at each cell
change (06:40, 07:03, 07:11, 07:13, 07:23) = 3 items re-equipped and OBody judges her CLOTHED. Remi ref = 91033226. All Researcher
meshes (body/boots/gloves _0/_1/.tri) win from "Authoria - Bodyslide Output - UBE - My Builds", all present, 3BA-based.
User answer 10-25: after travel she wore her PIRATE outfit + Researcher gloves (clothed, not invisible). Unexplained on file
evidence: SkyPatcher.log processed the ini cleanly and only the outfit record references the pirate top/boots. User decided to
handle her outfits with OES in-game instead (their choice; NPC Inventory Mode = Automatic, so OES adds the pieces itself). Researcher meshes (`Authoria - Bodyslide Output - UBE - My Builds`, built 10-19)
carry the SAME 3BA body as her pirate outfit (identical profile), vest breast weights mean 0.43 vs pirate 0.53, so the mesh is
not "more bouncy". CBPC: clothing amplitude 0.9 vs light armor 0.8. Her replacer skin bolts an SMP breast body
(`RemiBodyPhysics`, 3BBB-Amazing.xml) on permanently while CBPC also drives L/R Breast01-03 -> possible double physics.
CBPCMasterConfig supports per-actor conditions (`IsActorBase(HLIORemi.esp|005900)`), so a Remiel-only CBPC rule is possible.
OBody gives her preset "PERFECTION 2 (No UBE Anus)" (modest bust); morphs via researcherf.tri may distort the vest.
Related: [[smp-graft-hair-tint-lost-20261018]].

**2026-11-13 UNDONE (user: "still not right"):** `Authoria - Remiel Researcher Outfit` UNTICKED in AZURITE E11 TEST only (still on in PICTA, PXA, HPH); backup `_backups‚6-11-13 - remi outfit undo`. She wears her own HLIORemiOutfit again (backpack, boots, gauntlets, Remi's Outfit). Glasses: `SkyPatcher - Ronan's Glasses for Remiel` ini had been shipped/left as `.ini.txt` (never loaded) - renamed to `.ini`, post-overlay now shows aGlassesA 000818:[Caenarvon] Glasses Pack.esp in her outfit. User will dress her in game with OES. Do not rebuild a Researcher patch unless asked.
