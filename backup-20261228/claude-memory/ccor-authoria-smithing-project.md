---
name: ccor-authoria-smithing-project
description: "CCOR-into-Authoria smithing project (no WACCF, player-crafted +20%, mining XP by rarity) — plan written 2026-08-16, awaiting decisions; key measured facts"
metadata: 
  node_type: memory
  type: project
  originSessionId: 88b31957-faaa-48b3-9dd8-68d16673496b
  modified: 2026-08-16T16:46:58.752Z
---

Project: bring Complete Crafting Overhaul Remastered (CCOR 2.6.4) into the Requiem-based Main profile WITHOUT WACCF, plus two custom features: player-crafted gear +20% vs bought/Honed Metal, and mining Smithing XP scaled by ore rarity.

State on 2026-08-16: research + plan only, nothing installed. Plan doc: `C:\1. AUTHORIA\CCOR-AUTHORIA-SMITHING-PLAN.md` (artifact "Authoria Smithing Plan").

Decisions LOCKED 2026-08-16 by the authors: Authoria is a PUBLISHED Wabbajack list → distro-safe Option A only (unmodified CCOR from Nexus + our empty ESL stub master named `weapons armor clothing & clutter fixes.esp` + our ESL patch `Authoria - Patch - CCOR - Requiem.esp` + our own loose scripts; never a modified CCOR.esp, never copied CCOR assets). Scope = REOPENED 2026-08-16 by co-author Aaronavich: "mechanics package + CCOR-inspired recipe complexity pass" (= plan Option D, no CCOR install; my recommendation) vs A-Curated. Menu filters = existing COCKS categories (CCOR token recipes disabled by patch). Recycling = Requiem/Authoria as is (CCOR breakdown disabled). OPEN: player-crafted +20% semantics (head-start temper vs permanent) and the per-set keep list for CCOR's faction/unique recipes. Tools: VS Build Tools 2022 + CMake + toolkit Papyrus compiler/headers already on the machine; I fetch vcpkg; user optionally downloads MCM Helper SDK and "Honed Metal Materials - CCOR" (95502).

Measured facts worth not re-deriving:
- WACCF hard surface in CCOR = 96 refs in ~40 records (10 circlet ARMO MODL, 12 new ARMO, 12 COBJ, LVLI WACCF_NewItems, 5 WACCF LVLI + 5 WACCF COBJ overrides, 1 ARMA alt-tex, 1 MCM property). The 98 WAF_ keywords are Update.esm-injected (01AF01xx) and CCOR ships them — no dependency.
- CCOR = 3613 new + 267 injected + 1363 overrides. 481/487 of its vanilla COBJ overrides collide with Requiem; Requiem REQ_NULLs 111 recipes (REQ_DisableRecipe AD3B01:Requiem.esp) that CCOR would resurrect. Requiem gates by HasPerk on vanilla perk FormIDs (05218E = Advanced Blacksmithing in Requiem, artifacts = Legendary 17B8BF:Requiem.esp).
- Requiem XP: fConstructibleSkillUseMult 0.5 / Exp 1 / Const 0, AVIF Smithing UseMult 1, fSmithingArmor/WeaponMax 60. Requiem recycling = 496 REQ_Smelter recipes (toggle REQ_Skills_HideClutterRecipes 3BA1F3).
- Authoria already runs COCKS crafting categories (`Authoria - Crafting Catergories` JSON + KID) and Vel'dun UI SWFs; CCOR token filters would be redundant.
- Winning mineorescript.pex = `Go To Bed - Requiem` loose file (Requiem 6-ore default + USSEP + Go To Bed Cidhna edit). 590 ore-vein ACTI are won by PG_1.esp/skymojibase.esl; do not ship CCOR's 583 ACTI overrides — infer vein flags from the Ore item instead.
- Honed Metal crafts through the vanilla menu with swapped skill; session marker = perk HM_SkillControl 000810:HonedMetal.esp; NPC gear untempered today (bSkillBasedSmithing=0).
- Player-crafted bonus needs an SKSE plugin to be safe (Papyrus drop/set-health trick can overwrite existing tempered copies).
- Main profile: ~196 full plugins used (~55 free); RFTI in Main masters CS-only plugins → Reqtificator re-run needed regardless.

**Why:** the users love CCOR's feel but refuse WACCF; Requiem/COCKS/Honed Metal already own most of what CCOR overrides, so the plan is a curated CCOR-derived layer, not CCOR-as-a-mod.

**How to apply:** when the project resumes, read the plan doc first, get the 6 decisions, then start Phase 1 offline (houseCARL/xEdit scripts), never touching mods/profiles until MO2 is confirmed closed. Related: [[never-run-loot-manual-order]], [[authoria-full-plugin-cap]], [[never-launch-mo2-or-game]], [[mo2-plugingroups-must-be-updated]], [[arrow-suite-requiem-integration]].
