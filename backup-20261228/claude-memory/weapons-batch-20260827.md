---
name: weapons-batch-20260827
description: "2026-08-27 mega-batch DONE (full ledger: MODS-ADDED-20260827-WEAPONS-AND-BATCH.md): Wheeler 2.8 clean/ESL, Embers 3.2.7 = byte-identical stamp, 14 mods installed, 7 weapons Requiem-patched + Starting Choices at 0 tokens + Vibrant Weapons wired; durable traps: SC token pattern, VW FLST logic, VWE shipped broken 3 ways, Requiem crit=FULL damage"
metadata: 
  node_type: memory
  type: project
  originSessionId: a4fcbd39-df28-4d28-bc41-a0f80540dea8
  modified: 2026-08-27T15:10:26.614Z
---

Full ledger: `C:\1. AUTHORIA\MODS-ADDED-20260827-WEAPONS-AND-BATCH.md`. Non-obvious durable facts:

- **Starting Choices token pattern (the "starting sequence")**: starting gear = COBJ "recipes" on
  workbench keyword `SC_ExchangeStationKWYD 00080C:Starting Choices.esp`; cost = Items of
  `SC_Token 000809:Starting Choices.esp`. **CORRECTED 2026-08-27 (later session): a 0-token entry =
  NO Items and NO conditions.** The originally-recorded GetItemCount(SC_Token)>0 visibility
  condition was a PROVEN in-game bug — it hides every free entry once the player spends their last
  token (user saw NO free entries at the station). The station exists only during the start
  sequence anyway, so no gate is needed; the conditions were stripped from all 6 entries in place.
  Curated by "Starting Choices - Noxrim*.esp" overrides. Our 6 free entries live in
  `Authoria - Patch - New Weapons - Requiem.esp` (also carries all weapon/recipe/LVLI work; ESL,
  directly above RFTI). See [[starting-kit-esp]].
- **Requiem live ladder facts** (read 2026-08-27, winners incl RFTI): crit = FULL damage (48/48 steel
  sword — NOT floor/2); reaches shortened (sword 0.7, dagger 0.49, GS 0.91); silver weapons carry BOTH
  WeapMaterialSilver AND WeapMaterialSteel at steel damage, double value; silver craft/temper =
  Craftsmanship gate + silver ingots; REQ_CLI_VendorStocks_Silverweapons A89296:Requiem.esp is the
  silver vendor pool AND a handy Requiem-master anchor for merge eligibility.
- **Vibrant Weapons system**: FX matching is runtime FormList parsing (keywords accumulate, MGEF/WEAP/
  SPEL rows create rules) — coverage needs NO record conflicts; player-enchanted anything with vanilla
  ench MGEFs works on any weapon with the right WeapType keyword. Curved-sword FX = add the WEAP to
  `_JGFX_WeaponExtensionsCurved 0008F7:Vibrant weapons.esl` (our kopis addon esp does this). Quests are
  start-enabled and NEED SEQ files.
- **VWE (VibrantWeaponsExpansion.esp) shipped broken 3 ways** — fixed in place 2026-08-27: (1) declared
  2 CC masters absent here with ZERO real references (byte-scan false positives; verified via houseCARL
  property reads) → MAST strings swapped to free-CC curios/advdsgs (header-only, no remap); (2)
  ESL-flagged with 2 records outside the light range → housecarl_compact_plugin in_place (654 renumbered,
  clean external scan — only safe because NOTHING referenced it yet); (3) no SEQ for 4 start-enabled
  quests → FX would never register; SEQs written for VWE AND base VW.
- **Wheeler 2.8**: ESP now ESL (author's chest fix; full count 253→252). Clean update — outfit JSON
  reset (snapshot `_backups\2026-08-27 - Wheeler json pre-2.8`); rebuild outfits in game; auto-stash
  stays OFF until the manual stash/retrieve test passes (chest local id changed to 0x002 — untested).
- **Embers XD 3.2.7 == 3.2.6 for our choices**: full hash fingerprint proved the installed folder is
  byte-identical to a 3.2.7 install under our FOMOD set (LP Add-On files included, torch-atlas fix =
  3.2.7's own file) → version-stamp only, zero risk to the 52 patches. Fingerprint method: option-root
  aware tail matching (assets/core/meshes/<style>/meshes/... nests TWO levels).
- **Witcher swords are TwoHandSword class** (greatsword lane) by author design; chef's knife re-tiered
  ebony→steel (judgment, flagged to user). DW-Aspens seasons JSONs held (key absent variant esps).
  HeightSizeFix's DOBJ loses to 3BBB+SunHelm (pre-existing singleton chain) — script side still works.
- **Reqtificator rerun pending (user runs it).** Related: [[update-sweep-20260827]],
  [[requiem-npc-add-never-replace-spells-perks]], [[mo2-plugingroups-must-be-updated]],
  [[dynamicsnow-nexus-plan]] (snow still parked, plan gate open).
