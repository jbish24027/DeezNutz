---
name: nsr-faction-lookup-crash-fix-20261204
description: Darklight Tower crash = NPC Situational Reactions faction-by-name search reading a destroyed faction; fixed by patched NSR.dll in its own mod (AZURITE profile)
metadata:
  type: project
---

**Crash:** SkyrimSE+01E7DC8 (14833) with NSR.dll frames, 5 of 5 on arriving at Illia (`player.moveto 4B22E`), dead witch ref 04F4DC on the stack. With NSR's 3 mods off: 2 of 2 clean.

**Cause (disassembly, NSR.dll md5 28998cd3, SE build on 1.6.1170):** lazy one-time init at NSR+102050 looks up factions by name per file ("Dawnguard" in Dawnguard.esm, then Skaal, Battle-Born, Gray-Mane...). Helper NSR+100510 walks TESDataHandler formArrays[FACT] and calls GetName on each; one entry is a destroyed form (its components carry the bare BaseFormComponent vtable SkyrimSE+17662C8), so the virtual call lands in junk. WHICH faction is dead and who destroyed it is NOT known. Type-mismatch overrides ruled out (scan of 4,222 plugins, 0 hits).

**Fix:** mod `Authoria - Patch - NSR Faction Lookup Crash Fix` (only `SKSE\Plugins\NSR.dll`), enabled directly above `NPC Situational Reactions AE` in DEEZ CS NUTZ - AZURITE E11 TEST only. 18-byte code cave at RVA 043E5C: if [form+0x20] == [form+0x30] (both base vtable = destroyed) return null name, else jump to the original GetName (15F2A0); call at 1005E1 redirected. Build script `_tools\nsr-faction-fix\nsrpatch.py`. Tested 12-04: Darklight 3 of 3 clean, NSR.log normal. Undo = disable the mod. Other profiles not touched. If NSR is ever updated, drop or rebuild this patch.

Separate, unfixed: More Informative Console crashes on `prid 4B22E` (Illia) at SkyrimSE+01C8546; prid Lydia fine. See [[unattended-game-test-runs]].
