---
name: gore-vigilant-follow-fix-20261024
description: "Gore 1.8.25: Gore - Vigilant.esp overrides quest HD1GoreFollows (066722) with an older VMAD/alias layout -> patch 10-24 forwards GORE.esp's version. CORRECTION 10-24 evening: the Papyrus 'base types do not match' / HD1GoreFiller 'not the right type' errors are UPSTREAM (shipped pex vs esp) and persist with the patch; Gore-not-following still unexplained, test owed"
metadata:
  node_type: memory
  type: project
  originSessionId: 44029392-f6af-4a94-996b-9a0af325bae1
  modified: 2026-10-24T15:46:59.231Z
---

Symptom 10-24: recruited Gore, fast-travelled to Riverwood, he did not come. Papyrus (every load since at least 08:18):
`Unable to bind script hd1gorecontroller (->Quest->Form) to alias gore on quest HD1GoreFollows (25066722)`, `Property gore /
CampGore on script HD1GoreFiller ... is not the right type`. Scripts all come from the Gore mod itself (nothing overrides them);
Gore 1.8.25 is the newest on Nexus. Cause: `Gore - Vigilant.esp` (inside the Gore mod folder) wins HD1GoreFollows with
NextAliasID 20 (base 21), 16 script properties (base 18) and 42 DialogConditions (base 25) - an older copy of the quest.
Fix: `Authoria - Patch - Gore Vigilant Follow Fix.esp` (ESL, mod `houseCARL - Authoria - Patch - Gore Vigilant Follow Fix`, late
Authoria block, PICTA + HPH): CopyFrom GORE.esp of VirtualMachineAdapter, Aliases, NextAliasID; .seq written. Untested in game.
Also seen: `Authoria_REQ_MajorFollowerBridge`: "trying to register a follower alias, but our storage is exceeded" for Gore -
Requiem's follower slots full; separate issue, not fixed. User dropped the "silent at first meeting" question.

**CORRECTION 10-24 evening (main session):** the patch was active in the 12:17 new game and the SAME errors logged at 12:20:41, so they are
not caused by the Vigilant override. Verified upstream: the Gore mod folder is the 1.8.25 archive with its 3 BSAs unpacked (2 Aug);
every script is byte-identical to the BSA copies (the one GORE/Vigilant overlap that differs, hd1startsceneimproved.pex, resolves to
the Vigilant copy exactly as the BSAs would). GORE.esp itself attaches HD1GoreController (extends Quest) to the Gore alias, and
HD1GoreFiller.pex (Oct 2025) declares `Gore`/`CampGore` as ReferenceAlias while GORE.esp (May 2026) fills them with the placed refs
00B4B1/E0657F -> "not the right type". Harmless-looking author-side mismatch; nothing to fix on our side. Keep the patch (it restores
the current quest layout: HD1GoreRelaxVar + alias 20 that the Vigilant override lacks). Gore-follow after fast travel = still untested;
if it fails again, look at the follow package / HD1NoTeleport global / Requiem follower bridge "storage exceeded", not at these errors.
