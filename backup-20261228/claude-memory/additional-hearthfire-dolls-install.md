---
name: additional-hearthfire-dolls-install
description: AHD 3.0 installed 2026-08-27 with 11 patches pulled from existing collections; no passives; unpatched doll rooms listed
metadata: 
  node_type: memory
  type: project
  originSessionId: 2ac78d5f-9cff-40e6-a729-c614dbe3ff62
  modified: 2026-08-27T18:01:15.119Z
---

Additional Hearthfire Dolls SE 3.0 (Separate) installed 2026-08-27 into all 5 profiles.
Mod folder `Additional Hearthfire Dolls`, sits in the "City Stuff - Misc Worldspace" modlist section.

Passives patch (`AdditionalHFDollsPassivesPatch.esp`) deliberately NOT installed - user chose to skip
the 24 stacking inventory buffs for Requiem balance. The file is still in the archive if wanted later;
it conflicts with nothing (LOTD's patch overrides only 2 AHD MISC records, neither in the passives set).

11 patches, all already sitting in downloaded collections - none needed a new download:
LOTD Official 6.10.8 (`DBM_AdditionalHFDolls_Patch.esp`), Snozz 2.10.0 (Swindler's Den),
COTN Dawnstar x2 (base + the Snazzy-AIO three-way), COTN Falkreath, GG's Thieves Guild HQ,
Grand Solitude, JK's Interiors (Understone Keep), JK's Interiors of EEK's Whiterun (Warmaiden's),
Snazzy Interiors x2 (Markarth AIO, Solitude AIO). Each ESP went into its parent collection's mod folder.

HARD-WON: every AHD plugin AND every one of those patches carries a full XCLL lighting block on the
cells it touches - a doll-position patch is a CELL override in disguise. Placed AHD base in the
"Visuals - Clutter n Stuff" plugin group and the patches beside their collection siblings, all above
Lux. Verified after: AHD and its patches win ZERO of the 38 cells; Lux/Helios/Authoria patches win all.
See [[cell-container-patch-clobbers-lighting]].

Deliberate supersessions: the standalone Snazzy Dawnstar AIO doll patch and both "separate house"
Snazzy variants are NOT installed - the COTN combined patch masters both and wins, and the user runs
the AIO plugins not the per-house ones.

Doll rooms with an interior overhaul installed but NO patch existing anywhere (checked all 3675
downloaded archives) - these are the ones to eyeball in game for a floating or buried doll:
Jorrvaskr basement, Palace of the Kings upstairs, Windhelm Bloodworks, Hall of Countenance,
Arch-Mage's Quarters, Helgen Keep, Thalmor Embassy, Mistveil Barracks, Winterhold Jail,
Aretino Residence, Dawnstar Sanctuary.

All 12 plugins are ESL-flagged, so the 254-full cap is untouched. See [[authoria-full-plugin-cap]].
Profile backups: `.bak-dolls-20260827` on all 4 MO2 files in all 5 profiles.
