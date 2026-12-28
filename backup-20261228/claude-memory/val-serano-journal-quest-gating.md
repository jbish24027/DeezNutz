---
name: val-serano-journal-quest-gating
description: "Val004 'Stand by Me' journal read is gated to one alias-created reference; LOTD Serano displays live in the Guildhouse, not the museum; setstage Val004 30 is the exact-equivalent skip"
metadata: 
  node_type: memory
  type: project
  originSessionId: 53cc5e6b-e7fe-4f90-8ca7-dc3262c76b58
  modified: 2026-08-09T14:14:54.296Z
---

Val Serano's affinity quest `Val004` "Stand by Me" (3AA4A6:AX ValSerano.esp) objective 20
"Read Val's Journal": the book base record `AX_JournalVal` (060B50) carries NO script. The read is
detected by `AX_Val004JournalAliasScript` on quest alias 10, which is a CreateReferenceToObject
alias — only the ONE runtime-created copy Val hands over counts. A console-added copy is inert.
OnRead at stage==20 does exactly: SetObjectiveCompleted(20) + SetStage(30); stage 30's fragment
itself also completes objective 20, displays 30, and adds the player to AX_ValFaction — so
`setstage Val004 30` is a lossless substitute for reading the aliased copy. Read before stage 20
just sets global AX_ValJournalRead=1 (dialogue-side handling).

Museum side (user hit this 2026-08-09 after displaying the journal unread): `DBM_Serano_Patch.esp`
places ALL Serano item displays (journal, Fathis journal, swords, armor, Sailor's Bargain, etc.) in
the **Explorers Society Guildhouse** cell (DBMGuildhouse 062832:LegacyoftheDragonborn.esm — Val
gets a marked room), EXCEPT the coffee-maker set which is in the Safehouse (DBMDGSafehouse). The
section formlists are misleadingly named `DBM_SectionSH...`. Taking a dynamic display down returns
the stored original (alias survives container moves); `REPLICA_ValJournal` / `REPLICA_FathisJournal`
COBJs exist so the display can hold a replica while the player keeps the original.

**Why:** follower-mod quest items + LOTD displays is a recurring trap — alias-scripted one-off
references stop progressing once donated, and "can't find it in the museum" often means the
display is in the Guildhouse/Safehouse, not the main halls.
**How to apply:** for "read/use X didn't progress" on modded quests, check the base record for
VMAD first; if absent, hunt the quest alias script before blaming the item. Decompile flow:
[[fomod-install-diff-check]]-style verification via housecarl_bsa_extract + decompile works well.
