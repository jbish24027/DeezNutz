---
name: missives-board-locks-while-filling
description: "Missives board 'animation plays but no missives pop up' = the board is activation-blocked for 45-100 s while _M_ActivatorScript starts quests; after that E opens it (QuickLoot) - found 2026-11-30"
metadata:
  type: project
---

User's Test Run note (11-20): "animation plays but no missives pop up". Reproduced and explained 2026-11-30 on AZURITE E11 TEST.

- `_M_ActivatorScript.OnTriggerEnter` (Missives 2.03 SSE) does `MissiveBoard.BlockActivation(true)`, starts quests from four lists one by one, then `BlockActivation(false)` and traces "Missives: Quests Updated". Measured lock: 98 s, 85 s, 46 s in three runs (Papyrus lines "Missives: Update Trigger Triggered" -> "Missives: Quests Updated").
- E during the lock: Immersive Interactions plays its read animation (AR_QuestScript fwavestone -> Playidle(idlestudy) -> Activate) and nothing opens. E after the lock: QuickLoot list "Missive Board" with the jobs (picture results\20261130-0714-missives3\15-after-e-4s.jpg). Board ref 4F0012CC held 8 missives (`inv`).
- The trigger did not fire on arrival by coc; it fired ~15 s after moving next to the board, although `Missives - Bigger Trigger Box Range.esp` makes the box city-sized (6200x4120x1572) - my guess: spawning inside the box does not count as entering it. So in play the lock can start just as the player reaches the board.
- Refresh re-runs every RefreshRate days, locking again each time.
- Not a records/meshes problem: board container, FLM lists (AR_Interact_MissiveBoard), scripts all fine. 1-2 "Failed to Start Quest" per fill is normal.

**Why:** explains a user-reported Problem without any broken file. **How to apply:** do not hunt for conflicts; options are (a) tell the user to wait ~1-2 min at a board, (b) patch the script to show "the board is being updated" when pressed during the lock, (c) drop the block (risk: taking a note mid-reset). Nothing changed yet; user's choice pending. Related: [[unattended-game-test-runs]].
**FIX INSTALLED 2026-11-30 (user: "Yes, add the message"), tested in game.** New mod `Authoria - Missives Board Busy Message` = an edited copy of Immersive Interactions' `AR_QuestScript` (source taken from `Immersive Interactions - Integration Patch`, the previous winner; same date as its pex). Two added checks in `fwavestone`: if the target is activation-blocked (and, in the first-person branch, is a missive board) -> `Debug.Notification("The board is being updated. Try again in a moment.")`. Enabled in AZURITE E11 TEST modlist.txt directly above `+Immersive Interactions - Integration Patch` (backup `modlist.txt.bak-missivesmsg-20261130`); no plugin, no load-order change. Compile needs `import_dirs=_tools\missives-busy-message\stubs` (stand-ins for SimplyKnockConditions and FavorJobsGatherWheatScript.ProcessCrop, which no enabled mod's source provides). Test results\20261130-0728-missives4: early E shows the message top-right; late E opens the full list, no message. **If Immersive Interactions or its Integration Patch is updated, redo this edit on the new AR_QuestScript source** (this copy would otherwise override the update). Other profiles not changed.
