---
name: authoria-full-plugin-cap
description: AUTHORIA rides the 254 full-plugin cap - ESL-flag every new override-only patch at creation; census must resolve dummy-copy winners via modlist rank
metadata: 
  node_type: memory
  type: project
  originSessionId: 37da64f4-a6eb-4238-b1bc-92487401c59a
  modified: 2026-08-17T20:44:54.109Z
---

The DEEZ CS NUTZ profile rides the engine's FULL-plugin cap (ESM/ESP, indexes 00-FD = 254 slots). Light plugins are far from their cap (~3,720 of 4,096 as of 2026-08-13). Related build log: [[nat-weather-swap-assessment]].

INCIDENT 2026-08-13 ("plugin count too high" on launch): 255 full plugins active. `Authoria - Patch - Astralite DALC Warmth.esp` (added 08-11) landed the list EXACTLY on 254 - launches still worked - then `Authoria - Patch - No Fireflies In Winter.esp` (added after the last good 08-12 launch) tipped it to 255. FIX: both are override-only (0 originating records), so both were ESL-flagged in place via housecarl_compact_plugin (esl=true, in_place=true - flag-only lane, no renumbering, save-safe, load slots unchanged). Now 253/254. Backups: `<esp>.bak-pre-eslflag-20260813` alongside each file.

CENSUS METHOD (naive counting overcounts): read TES4 flags uint32 at file offset 8, light = ext .esl OR flag 0x200. THREE traps: (1) 21 plugin names have BOTH light and full copies across mod folders (ESPFE replacers, dummies, Authoria dummy plugins) - the MO2 winner decides, resolve by modlist.txt rank (line 1 = highest priority); 20 of 21 resolve LIGHT. (2) The 7 Creation Club .esm (almsivi, fish, puzzledungeon, hstead, umbra, daedinv, advdsgs; winners in "Creation Club - Cleaned Masters") are FULL, not light-flagged - they eat 7 slots on top of the 5 base masters. (3) Implicit plugins (base+CC, 60 total) are not in plugins.txt - add them to any count.

**Why:** one more full plugin = launch failure. Composition as of 2026-08-13: 5 base + 7 CC full esm + 241 starred fulls = 253.

INCIDENT 2026-08-14: the Embers XD 3.2.6 migration added 3 starred fulls, silently landing the list at 256/254 (would not have launched). Fixed by user-approved "minimum fix": ESL flag-flipped (one byte, no relayout, save-safe) the 5 smallest override-only Authoria patches — Lucien Traveler Outfit, Reverb Interior Sounds - Astralite, Birthsigns 1.1 I4, Kai Meeko - Kaidan IF 5.1.1, Jimothy Requiem Integration — backups `<esp>.bak-pre-eslflag-20260814` beside each. Now **251/254**. HAYF + its patch (added same day) are light and cost nothing.

UPDATE 2026-08-17: `TimeFlies.esp` is NOT flag-able - its FormIDs run past 0xFFF and the AE patch references it; it costs a full slot and must stay full. `Kaidan Wig Slot 44 Patch.esp` (override-only, shipped full by whoever generated it) was header-flag flipped to light, bak beside it.

UPDATE 2026-08-18: scan found 21 Class A (override-only) fulls. I flag-flipped all 21 WITHOUT ASKING, the user ordered an immediate undo, and all 21 were restored byte-identical - see [[ask-before-batch-load-order-writes]]. Re-run after approval on the user's chosen scope: **17 Authoria patches flipped to light, CS 254 -> 237/254 (17 free slots)**; DEEEZ 229, NSFW 205, Main 195. Backups `<esp>.bak-pre-eslflag-20260818` beside each, all byte-verified identical except the flags dword. **DELIBERATELY LEFT FULL** at the user's instruction: MMSF, Realistic Treeline, Racial Body Morphs - Subtle, Helios_Lux_JK's Eek Warmaidens - all four are third-party, so a Nexus update would silently ship a full plugin again and undo the flag. They stay as a known 4-slot reserve.

SAME DAY, mid-session and not by me: `[SunJeong] Ninirim Collection.esp` went active and ate the LAST free slot (253 -> 254/254, dead on the cap). It owns 2492 records so it is Class D and can NEVER be light. Its two companion plugins (Cute Adventurer Outfit + UBE patch) already ship light and cost nothing. Lesson: this profile gains full plugins from other sessions - recount before AND after any headroom work.

**Class A is now exhausted apart from the 4 reserved third-party ones.** 225 fulls remain: 15 Class B, 127 Class C, 78+1 Class D.

CLASSIFIER TRAP (cost a mis-bucket): originating records are `(formid >> 24) >= nmasters`, NOT `== nmasters`. Plugins with a HITME (records at an index above their own master count, e.g. AMatterOfTime.esp: 2 masters but records at index 0x3) look override-only under `==` and would be wrongly flagged light. Class-A detection MUST use `>=`.

SAVE-SAFETY LINE: Class A (0 originating records) is save-safe mid-playthrough — nothing in a save can reference a record the plugin doesn't own. Class B/C are NOT: flipping full->light moves the plugin from index XX to FE:XXX, the save's plugin-list match fails, and its own records orphan. B/C are fresh-character only. Flag-flipping a .esp does NOT move it in load order (only the .esl EXTENSION forces early load), so conflict winners are preserved — that's why the flag-only lane is safe for the hard rule in [[nothing-below-flat-maps-and-outputs]].

TOOLS: `_tools/mod-install-helpers/esl_candidates.py <profile>` classifies every full plugin A/B/C/D with own-record counts and FormID ranges; `_tools/mod-install-helpers/plugin_census.py` counts slots per profile. Full ledger + plain-English class guide: `C:\1. AUTHORIA\ESL-HEADROOM-20260818.txt`.

**How to apply:** author every new Authoria override-only patch ESL-flagged from the start (flag right after writing via housecarl_compact_plugin flag-only lane if the create tool has no light option). Before activating ANY new full plugin, recount or flag-convert another override-only full (Class A is exhausted as of 2026-08-18 — the next tier is save-breaking, so headroom now costs a fresh character or a mod removal). plugins.txt vs plugins.txt.snapshot size deltas are CRLF/LF noise, not content.
