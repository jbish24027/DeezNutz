---
name: voice-file-quest-edid-not-truncated
description: Skyrim voice .fuz file names = FULL quest EditorID + topic EditorID cut to (25 - quest length); NOT 10+15. Banter 10-25 and Carry Me 10-25 shipped wrong names
metadata:
  node_type: memory
  type: project
  originSessionId: 7485f4e7-1f1f-4c51-b5ef-31c8e26d728f
  modified: 2026-10-25T11:24:14.325Z
---

Skyrim SE voice file name = `<full quest EditorID>_<topic EditorID cut to 25 minus the quest EditorID length>_<00 + 6-digit FormID>_<response>.fuz`, all lowercase, under `sound\voice\<plugin>\<voicetype>\`. The "quest cut to 10 characters" rule is an older-game rule and is WRONG for Skyrim: vanilla ships `dialoguegenericcommanded__0006d93a_1.fuz` (24-char quest, empty topic part), Remiel ships `hlioquestcommentarypart2__...`. A missing file with Fuz Ro D'oh installed still shows the subtitle, so "subtitle but silent" = file not found.

**Why:** 25 Oct 2026 the follower banter mod's 160 "What does everyone think?" replies (quest FB_AskParty) and 1,831 FBQ_TRIGGERS lines were silent for exactly this reason; FBQ_<nn> talks (short quest names) were named correctly. gen_plan.py fixed (no truncation), correctly named copies INSTALLED 25 Oct as loose files in the mod's sound folder (loose beats the misnamed BSA entries); staging copy kept in D:/BANTER BUILD/fix-20261025-names. **CONFIRMED in game 25 Oct: user hears voices on "Alright everyone" (FB_AskParty).** FBQ_TRIGGERS lines not separately confirmed yet.

**How to apply:** when naming voice files by hand or in a script, never truncate the quest EditorID; verify against a vanilla file from `Skyrim - Voices_en0.bsa` before trusting any naming rule. Related: [[follower-banter-build-20261023]], [[carry-me-piggyback-patch-20261023]] (same chain, check its quest EditorID lengths).

**Topic cap CORRECTED 10-25 (verified in Skyrim - Voices_en0.bsa against the DIAL EditorIDs):** `mq104_mq104balgruufblockin` = MQ104 (5) + MQ104BalgruufBlockingTopic cut to 20; `c00_c00vilkastrainplayerto` = C00 (3) + 22; `ms01_ms01jarlmarketplaceto` = MS01 (4) + 21. Quest + topic together = 25 characters; a topic with no EditorID gives an empty part (`dialoguefollower__`). So a 13-char quest (00PBR_Control) leaves only 12 for the topic (`00PBR_Reques`, `00PBR_StyleP`); the 10+15 pattern only happens to be right when the quest is exactly 10 long. Town Criers names (quest full + topic 15) were built on the old rule - re-check those quest lengths.
