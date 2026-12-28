---
name: time-flies-no-spell-tome-time
description: Time Flies 8.2.2 installed 2026-08-17; spell-tome time disabled by byte-patching TimeFliesMCM.pex (load_defaults spell_learning_hour 2.0->0.0) in its own folder; TimeFlies.esp must load BEFORE Requiem; AE Fishing patch is redundant here
metadata: 
  node_type: memory
  type: project
  originSessionId: d28e33fc-d149-4807-b06a-e5dc283cde4d
  modified: 2026-08-17T20:44:46.581Z
---

Time Flies SE 8.2.2 (Nexus 39426) installed 2026-08-17 at the top of the Gameplay - Survival block; plugins `TimeFlies.esp` (FULL, 1 slot) + `TF-AEFishing Patch.esp` (light) right after `Wounds Overlays Applied.esp` in Gameplay - Early Loaders. The 4 bundled FISS scripts were dropped (byte-identical to FISSES). Time Flies starts DISABLED in its MCM by design.

**Spell tomes take no time:** the only lever is `spell_learning_hour` (MCM slider 0-8 h, default 2.0 set in `load_defaults()`, called from `OnConfigInit`); `pass_time()` returns immediately for <= 0. Compiling was blocked (no SkyUI SDK sources: SKI_QuestBase.psc missing), so `TimeFliesMCM.pex` was BYTE-PATCHED with `_tools\mod-install-helpers\pex_patch.py` (one byte, big-endian float in the ASSIGN temp feeding the PROPSET) and verified by decompiling. Lives in mod "Authoria - Time Flies - No Spell Tome Time" above "Time Flies SE" (patched pex + edited psc). Re-run pex_patch.py after any Time Flies update. Slider dialog "default" button still says 2.0 (not patched).

**Load-order trap:** TimeFlies.esp carries a vanilla copy of SlaughterfishEgg01 (INGR) and the AE patch a near-vanilla CC Slaughterfish food - both would revert Requiem - Alchemy Redone / Food Redone / Authoria CC Fishing values if loaded after them. Keep both BEFORE Requiem.esp. The AE Fishing patch's only edit (VendorItemFoodRaw on the CC Slaughterfish) is already in the Authoria CC Fishing winner, so the patch is inert-by-design here (installed because the user asked).

**Why:** the user asked specifically for spell tomes not to take time, and a script constant was the only clean way. **How to apply:** for any Papyrus default that needs changing when the SkyUI SDK sources are absent, byte-patch the pex with the tool and verify via housecarl_decompile_script (delete its temp mods folder afterwards) instead of hunting for compiler sources.
