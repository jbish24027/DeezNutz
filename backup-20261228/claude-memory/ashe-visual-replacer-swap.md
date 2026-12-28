---
name: ashe-visual-replacer-swap
description: "Swapping Lulu's Ashe replacer for urbon's AVR — save-safe but two plugins hard-master Lulu's esp and SMP hair is glued into her skin record"
metadata: 
  node_type: memory
  type: project
  originSessionId: 4c23d312-7a9a-49d7-a1b7-28de2f6088ef
  modified: 2026-08-06T15:25:49.572Z
---

Swap EXECUTED 2026-08-06 (CT v1.0.3, FOMOD: CBBE 3BA / Hair V1 / Eyes v2 purple / no makeup): Lulu mod disabled + plugin removed from all 3 profiles' four files (AVR plugin took Lulu's exact load-order slot after Ashe RCO Patch.esp, group "Quests and Newlands - Followers"); `Ashe - SMP_Hair.esp` deactivated (kept on disk); `Authoria - Reqtificated - Ashe.esp` edited IN PLACE via bulk_apply (7 appearance fields on both 005900 + 77052C mirrored to AVR; masters auto-rebuilt — Lulu dropped, AVR added). Verified: AVR wins all 6 facegen/skin asset paths; 77052C fully coherent. COMPLETE 2026-08-06: user re-ran Reqtificator; new RFTI has 0 missing masters / 0 dangling refs, masters AVR (not Lulu), and its winning 005900 carries AVR's full appearance — record and file lanes agree on both actor bases. Only in-game check remained (face tone, single hair; unequip Seabiscuit Wig from her inventory if hair doubles). Checkpoint to roll all of it back: `D:\AUTHORIA 2.0 DELTA RECOVERY\checkpoint-ashe-avr-swap-2026-08-06\` (48 files, hash manifest + RESTORE.md). Original assessment (still accurate):

Verdict was: **mid-save is fine** (Lulu's esp = 4 HDPT + 2 TXST + 1 NPC_ override of 005900, zero VMAD/QUST/CELL/REFR/items; NPC faces are never save-baked), but a bare toggle breaks launch:

- `Requiem for the Indifferent.esp` (Authoria - RFTI Output) **hard-masters Lulu's esp** → must re-run Reqtificator after the swap, LAST.
- `Authoria - Reqtificated - Ashe.esp` (Authoria - Requiem Patches) **hard-masters Lulu's esp** and forwards her 4 HeadParts on 005900 → must be edited BEFORE removing Lulu (re-point HeadParts to AVR's 040228:Skyrim.esm + 000800/000802/000804:Ashe - Visual Replacer.esp, swap master). Its 77052C override carries ORIGINAL Ashe headparts + vanilla hair color 0A042D (faces currently divergent between the two bases).
- `Ashe - SMP_Hair.esp` overrides skin ARMO 00FB06 to glue Seabiscuit SMP hair into Ashe's worn skin (slot 31) → deactivate with AVR or she gets double hair. Nothing masters it (verified across 4,214 plugins).
- AVR mod folder must sit at higher MO2 priority than "Ashe - Crystal Heart" so its loose facegen (both 00005900 and 0077052C, geom+tint, shipped in both archives) wins.
- CT v1.0.3 variant is the better fit: all master-side FormIDs it needs (ARMO 00FB06, ARMA 00FB03-05, TXST 014C07/08) verified present in installed Ashe - Fire and Blood.esp 1.3.6.0a; its RSV ignore ini is inert (RSV not installed). Both AVR esps are ESL-flagged. Race FormID unchanged (013741), Weight 40 both sides; AVR Height 1.0 vs current 1.04.
- No SPID/KID/BOS/Seasons/IED config anywhere references Lulu's plugin.
- Lulu's plugin is enabled in all 3 profiles — treat every profile that activates the two dependent patches the same way. Manual profile edits need [[mo2-plugingroups-must-be-updated]]; back up per [[authoria-hotfix-delta-backup]].
