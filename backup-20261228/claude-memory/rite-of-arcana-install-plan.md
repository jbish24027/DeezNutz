---
name: rite-of-arcana-install-plan
description: Rite of Arcana REVERTED 2026-10-12 (user: too involved) - ISL-DESTified back in all profiles; RoA + DEST API mods kept disabled on disk; notes below kept in case it returns
metadata: 
  node_type: memory
  type: project
  originSessionId: 9d19ee5e-cdc9-48a9-9744-37804ad5098b
  modified: 2026-08-19T18:52:15.235Z
---

REVERTED 2026-10-12 at the user's request ("feels too involved"). In the 5 profiles that had it (HPH, DEEZ CS NUTZ, - PBR, - PICTA, PICTA EXPERIMENT): Rite of Arcana + Don't Eat Spell Tomes (API) disabled, ISL-DESTified + I Just Want to Sit Down and Read re-enabled, DEST_ISL.esp back in RoA's slot in plugins/loadorder/plugingroups. Backups *.bak-roa-revert-20261012. The other 3 profiles never had it. Mod folders left on disk. Do not suggest it again unasked.

Plan file: C:\1. AUTHORIA\RITE-OF-ARCANA-INSTALL-PLAN.md. APPLIED 2026-08-19 (section 0 of the file lists exactly what changed; backups *.bak-roa-20260819). In-game confirmation still pending; user decides new game vs continue.

Facts that were expensive to establish:
- Requiem 6.0.2 (Unbroken Road build) in Authoria has NO spell-tome learning gate: tome BOOKs carry no script, spells carry no perk condition, no tome quest/perk exists. "Requiem - Improved Spell Learning" hands out TOMES via a gift menu on perk take; Requiem's own Spellchoices script would AddSpell directly.
- Only two mods in the whole mods folder hook Don't Eat Spell Tomes' tome-read event: "Immersive Spell Learning - DESTified" (DEST_ISL.esp) and its "I Just Want to Sit Down and Read" patch script. Rite of Arcana must REPLACE ISL, never run beside it (both fire per tome).
- DontEatSpellTomes.dll 1.2.2 already loads in this setup (skse64.log "loaded correctly", SKSE 2.2.6 / 1.6.1170); ISL-DESTified bundles it.
- Rite of Arcana.esp (4.5.7, full ESP, 185 records after cleanup) overrides 30 vanilla CELLs + 6 WRLDs as identical-to-vanilla carriers for its teleport markers. 8 stray fog/mist/static REFR nudges were removed in place 2026-08-19 (backup .bak-fogcleanup-20260819; Update.esm master pruned); refs 106D1C/106D1B looked like strays but carry ROA_AddMusicTriggerSCRIPT (Confluence hooks) - NEVER remove those or 0F25DC/0C28ED. A mod update re-ships the uncleaned 193-record ESP; re-do or accept. It MUST sit early (DEST_ISL.esp's slot in "Gameplay - Early Loaders"); below Lux/outputs/FWMF it reverts interior lighting in Dragonsreach, Blue Palace, Temple of Kynareth, Halls of the Dead, Septimus, Mzark, Alftand.
- Requiem lanes: no patch, no Reqtificator rerun (no NPC/LVLI/ARMO/WEAP/RACE; core spells already IgnoreResistance + NoAbsorbOrReflect, cost 0, no HalfCostPerk).
- ROA_cost_mult default edited 1.0 -> 0.85 in the ESP 2026-08-19 (user wanted the ritual a little easier; it is the MCM "Learning cost multiplier" dial, re-read on every load, also scales XP payout down). A Nexus update resets it to 1.0 along with re-shipping the strays.
- Scripts hold no hard-coded FormIDs, so ESL compaction is possible; recommended full slot anyway (third-party, frequent updates). Full count 2026-08-19: 238/254.

**Why:** the tome-gate question and the cell-carrier hazard are the two things that decide where and whether this mod can go; both took a dozen reads to settle.
Friend export: _export-for-friend-roa\Authoria-RiteOfArcana-Export.zip (2026-08-20, tuned ESP + DEST API + agent-targeted INSTALL-GUIDE.md, same style as the Astralite CS export). Rebuild it after any re-tune or mod update.

**How to apply:** it now sits in DEST_ISL.esp's old slot (plugins.txt ~434, group Gameplay - Early Loaders). Never let it drift below Lux/outputs/FWMF. If the user reports tomes still learning instantly or double prompts, check that ISL-DESTified and IJWSDR are still disabled and the DEST DLL has one source. See [[nothing-below-flat-maps-and-outputs]], [[mo2-plugingroups-must-be-updated]], [[mcm-128-slot-ceiling]], [[cell-container-patch-clobbers-lighting]].
