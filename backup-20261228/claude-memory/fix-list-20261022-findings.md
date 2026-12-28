---
name: fix-list-20261022-findings
description: "22 Oct fix list results: naked UBE women = CNF SkyPatcher outfits without UBE ARMAs (6 named); Balgruuf beard fix mod; needs HUD moved; Ride Along still unknown; full state in _tools\\fix-list-20261022\\STATE.md"
metadata:
  node_type: memory
  type: project
  originSessionId: 179dbbb9-d7d4-4bcb-90f6-d54e14db8b09
  modified: 2026-10-22T13:15:05.693Z
---

Full state: `C:\1. AUTHORIA\_tools\fix-list-20261022\STATE.md` (session 2 section).

- **Naked UBE women cause (22 Oct):** the CNF Immersive Distribution SkyPatcher layer gives Taarie, Sybille, Alva,
  Endarie, Viola, Illia Northern Folk outfits that have NO UBE ARMA. Their vanilla outfits are fine.
  **Why it matters:** read NPC outfits through housecarl_records source={overlay: skypatcher, state: post}; the plain
  winner hides runtime outfit swaps. FIXED 10-22 on user OK: the 6 removed from CNF zzzClothesOfTheNorthernFolk.ini
  (backup _backups\2026-10-22 - CNF UBE women out); re-add once CNF has UBE versions (the 10-22 morning note wrongly blamed Taarie's vanilla dress, which IS covered
  via the UBE Master Patch armorAddonsToAdd INI).
- **Ride Along no dialogue = missing .seq** (SGE quest, mod ships none; DLL logged "0 of 0 lines"). Fixed with
  housecarl_write_seq into the mod's SEQ\. Lesson: any new mod with a Start-Game-Enabled dialogue quest - run the
  houseCARL dialogue check (seeds=quest) at install; it flags a missing .seq.
- Female priests (Senna, Orla) wear a ksssl_dbgc.esp outfit at runtime and Danica a Younglings patch outfit, not monk robes.
- Balgruuf fix mod `Authoria - Balgruuf Beard Fix` (TSOS facegen with one beard shape retinted/retextured).
- Fair stalls: barter menu opens (trace TRUE twice); the user's exact failure is still unknown. Papyrus log floods with
  unbound NSR_* native calls (unknown mod, not investigated).

Related: [[ube-outfit-lane-architecture]], [[holidays-wanderers-fair-install]], [[friend-picks-install-20261022]].
- Witchy Lore-Friendly Accessories (22 Oct): the SSE Port plugin had NO assets installed ("original supplies assets" was
  false) -> every LFA item invisible. Fixed from the user's Google Drive Witchy dump (Downloads\drive-download-20261022*,
  ~32 Witchy mods; only LFA used): asset mod `[Witchy] Lore-Friendly Accessories SE - Assets` + 16 UBE races on all 52 ARMAs.
  The other Witchy archives in those zips are NOT installed.
