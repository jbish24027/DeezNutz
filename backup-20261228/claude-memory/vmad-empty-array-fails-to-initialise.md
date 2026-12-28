---
name: vmad-empty-array-fails-to-initialise
description: HARD-WON 10-17 - a 0-length array property written into a VMAD makes the game log "Property X ... cannot be initialized because the value is the incorrect type" and leaves it None; never write an empty array, drop the property or keep one disabled entry
metadata:
  type: project
---

Writing an array script property with ZERO elements into a record's VMAD (done 2026-10-16 to empty the fair's Orchestra actor[] list) makes the game refuse the property at load: Papyrus logs `Property Orchestra on script SkyrimFairAudioScript attached to SkyrimFairAudioQuest (7B0014BD) cannot be initialized because the value is the incorrect type`, and the script sees None for the whole session. Arrays with 1+ elements (Dancers2 5, Band 2, Singers 2) loaded fine.

**Why:** the engine cannot type an empty object array from the VMAD, so it rejects it instead of creating an empty typed array. The CK never writes empty arrays (it removes the property); only hand-built or xEdit-built VMADs hit this.

**How to apply:** when trimming an array property, keep at least one entry (for actors, one that is InitiallyDisabled and whose uses are Is3DLoaded-guarded) or remove the property from the VMAD entirely; never splice in a 0-count array. The fair builder now asserts no empty arrays ([[wanderers-fair-stage-trim-20261016]], `_tools\wanderers-fair\build_patch_v3.py`). After any VMAD edit, grep the next Papyrus log for `cannot be initialized`.
