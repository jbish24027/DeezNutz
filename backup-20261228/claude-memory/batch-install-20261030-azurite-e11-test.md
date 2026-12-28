---
name: batch-install-20261030-azurite-e11-test
description: 2026-10-30 batch into profile DEEZ CS NUTZ - AZURITE E11 TEST only (Needs Widget AIO, WWM/FWM 0.3.1/0.5.0, Tents 2.1.1, Bottled 1.0.22, Beam, RaySense); skipped/owed items and the update-as-new-folder rule
metadata:
  type: project
---

Ledger: `D:\1. MOD STUFF\authoria-repo\notes\installs-and-updates\MODS-ADDED-20261030-AZURITE-E11-TEST-BATCH.md`.
**Rule the user set:** installs and updates go into the NEW profile only. Updates = new mod folder (version in name) enabled
there, old folder disabled there and untouched elsewhere. Plugin files were never changed (no plugin names changed).
Bottled 1.0.22 ledger is inside the new folder's `local-shader-edits.md` (5 snow jsons retuned upstream, edits re-applied).

**Second pass done 10-30:** Khajiit fur (Medium, Enhanced Khajiit Full Furry/Abs, JKJ+Ohmes-Raht+M'rissi+Chie), guard base v2 (fills missing 1stPerson cuirass meshes) + HIMBO BodySlide packs, SoS SMP Reborn 3BA/HIMBO BodySlide sources, shield back collider (2 ESL), Sanguine's Trade 2.0 B2 STAGED DISABLED (needs Magelight UI 193303; BETA-3 out).
**Owed / open:** user builds SoS Reborn sets in BodySlide, then I make UBE copies + check the female/Markarth cloak patch; Magelight UI + ST BETA-3 downloads (then swap, plugin names unchanged); Reqtificator; Bottled first launch (launch once, quit, edit inside full blocks); Tents 2.1.1 Requiem/voice check; SkyTimber 0.2.27 obsolete (0.3.5 installed).
Traps met: plugin files are LF with 2 stray CRs so profile_edit.py read_lines() makes one giant line (hand-edit them LF; never call helper save() on plugin files);
bash heredocs collapse backslashes and break regex literals - write scripts with the Write tool.

**10-30 16:30 ROLLED BACK to Bottled 1.0.11 in AZURITE:** Bottled 1.0.22 hard-blocks NMN_DeformableTerrain.dll (log: XSEPlugin.cpp:204 'Incompatible DLL', disables ALL hooks). User chose to keep DTD and go back to 1.0.11. 1.0.22 folder kept, flipped '-'; backup modlist.txt.bak-bottled1022off-20261030. Both folders ship TerrainHelper.esp so plugins.txt unchanged. Any future Bottled 1.0.22+ move = choose DTD or Bottled.
