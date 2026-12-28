---
name: ship-built-patches-as-is
description: "HARD RULE from 2026-09-25: 'bundle up our patches to share' means pack the ALREADY-BUILT files byte-for-byte - never edit, add records to, or drop files from them for the target build"
metadata:
  node_type: memory
  type: feedback
  originSessionId: bf3c79ed-44eb-4283-94f2-f8f013bdf4a6
  modified: 2026-09-25T20:58:34.295Z
---

On 2026-09-25 I bundled the Everdamned patch for public Authoria 2.9.9 but first added a Potion of Blood
record and a new master to the ESP, and left out the SAN distr ini, to fit 2.9.9. The user: "this is nice
but i really wanted my already built patches bundled up to share man".

**Why:** the user shares their finished, tested work. A changed copy is no longer the thing they built and
tested, and it quietly forks their patch.

**How to apply:** copy the live files byte-for-byte (verify by hash), include every file the patch folder
ships (skip only MO2's meta.ini), and repackage for installing without changing contents. If the target build
seems to need a change, say so once in the report as a suggestion and leave the files alone
([[never-override-explicit-choices]]). Related: [[everdamned-bundle-authoria-299]].
