---
name: flint-follower-alias-autofill-fast-travel
description: "HARD-WON 2026-10-17 - Flint the Minotaur 2.5.0 follower quest alias auto-fills with Flint at game start AND carries CurrentFollowerFaction + PlayerFollowerFaction, so the engine counts him as an active follower (rank 0) before recruitment and fast travel teleports him out of the Falkreath jail to the player; Gore (Vigilant companion) has the same bug on its three chapter copies"
metadata:
  node_type: memory
  type: project
  originSessionId: 50b94e08-1d67-4b01-85d0-fb6c3f1d66d5
  modified: 2026-10-17T09:03:55.229Z
---

**Symptom (2026-10-17 ~04:16, new game started 03:56):** Flint fast traveled with the player who had never
recruited him. Latest save: EGG1FlintRecruited = 0, FollowDistance = 1, Released_Forcegreet = 1 (jail
story untouched). Walk With Me's diag scan at that moment: `teammates=0 in CurrentFollowerFaction=4` =
Flint + Gore CH1/CH2/CH3 (Gore - Vigilant.esp, placed in Gore's prison cell). Wait Your Turn saw Flint
in combat beside the player minutes later.

**Cause:** `EGG1FlintFollower` (Start Game Enabled) alias "Flint" is a copy of vanilla DialogueFollower's
Follower alias (factions CurrentFollowerFaction + PlayerFollowerFaction) BUT with a Unique Actor fill =
Flint. Vanilla's alias has no fill and is only filled by ForceRefTo in SetFollower. So Flint sits at
CurrentFollowerFaction rank 0 from the first frame. The engine treats rank >= 0 in that faction as "active
follower" and moves them on fast travel, teammate flag or not (four such NPCs from two far interiors arrived
together; no installed mod teleports by faction - Walk With Me managed=0 / bRequirePlayerTeammate,
Swiftly Order Squad teleport hotkey unbound, Simple Follower Framework has no teleport, MFO teammate-only).
Gore's quest `HD1GoreVigilant` aliases GoreCH1/2/3 (Unique Actor / Forced Ref fills) carry the same two
factions -> same bug.

Side effects of the same bug: Flint's wait/trade/dismiss menu shows before recruitment (conditions check
CurrentFollowerFaction only); his LIVING sandbox package needs `GetInFaction(CurrentFollowerFaction)==0`
AND the Rumors quest completed, so it never runs on an unrecruited Flint.

**How the mod really recruits him:** saying you will let him out of the Falkreath jail (Rumors stage 20)
already calls SetFollower (teammate + Recruited=1). The post-release forcegreet then offers keep ("Now let's
go", Rumors stage 40) or let go ("Farewell", stage 50 + LeavesGame scene + Dismiss). Dismiss =
EGG1FlintController.DismissFollower: removes CurrentFollowerFaction, teammate false, alias Clear().

**FIX BUILT 2026-10-17 05:02 (game + MO2 verified closed):** mod `houseCARL - Authoria - Patch - Flint the
Minotaur - Follower Alias Fix` / plugin `Authoria - Patch - Flint the Minotaur - Follower Alias Fix.esp`
(light-flagged, 1 QUST override, masters Skyrim.esm + Flint9.esp, .seq beside it). Placed in the five
profiles that carry Flint (HPH, CS, PBR, PICTA, PICTA EXPERIMENT): modlist line directly above `Flint - COTN
Falkreath Patch` (top of the Flint block); plugin directly after `dk_ThograEGGFlint_Banter.esp`, before
`Wayfarer.esp`, group `Quests and Newlands - Followers`. Main/NSFW/DEEEZ NUTTZZZ carry no Flint folders at
all, so nothing was written there. Backups of all 8 profiles' four list files:
`_backups\2026-10-17 - flint-alias-fix\` (pre-place copies in `pre-place\`). Placement script:
session scratchpad `place_flint_fix.py` (CRLF-safe, dry-run by default). In-game check still owed.
The change: alias Unique Actor fill (ALUA) nulled so the alias stays empty until SetFollower fills it. Nothing
in Flint9.esp conditions on GetIsAliasRef, and the quest scripts (FlintFavor/FeelTimer/TanTimer) do not read
the alias, so an empty alias is safe. Existing save: the alias is already filled and saved, so the player
must use the in-game "separate ways" line once (DismissFollower clears alias + factions); the dismissed
Flint then has no routine and stands where he was left until the jail quest is done. Gore would need the
same treatment on its three CH aliases if the user wants it (its fills are needed by the chapter logic, so
there the factions, not the fill, are the thing to drop).

Also seen (unrelated to following): `QF__03F6FBD6` (EGG1FlintGuardInquisitions fragment) is missing from the
install and logs a bind error every session.

**Why:** a follower mod can look recruited to the engine without any recruitment; check the quest alias
fill + factions before blaming a framework.
**How to apply:** when an NPC tags along uninvited, read the save's recruit globals (`_tools\save-forensics\save_globals.py`)
and the Walk With Me diag scan line (`teammates=N in CurrentFollowerFaction=M`), then inspect the mod's
follower-quest alias. Related: [[mfo-follower-overhaul-install]], [[script-name-collision-walk-with-me-wayfarer]],
[[save-file-forensics-for-visual-bugs]].
