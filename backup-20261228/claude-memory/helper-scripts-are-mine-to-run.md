---
name: helper-scripts-are-mine-to-run
description: "User doesn't know the internal helper scripts by name ('i dont know wtf you mean by wheeler calibrate') - never assign a script/tool invocation as a user action item; I run it and report the result in plain words"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: edbe783d-8cbd-4186-bb54-93606de65333
  modified: 2026-08-27T14:09:47.955Z
---

2026-08-27: I told the user to run `add_keepers.py --calibrate` in an action list. They had no idea
what that meant — the Wheeler tooling from the 08-23 wreck ([[wheeler-rawids-die-on-esl-change]]) was built and
always run BY me, never by them.

**Why:** action lists are for things the user actually knows how to do (launch the game, run the
Reqtificator, click things in MO2). Internal helper scripts, houseCARL checks, and diagnostics are
my side of the work — assigning them just confuses, and scanning is free per
[[ask-before-batch-load-order-writes]].

**How to apply:** before ending a turn, run any owed check myself (e.g. the Wheeler reindex/
calibrate after plugin-list changes) and report the outcome in plain words. Action lists carry only
plain-language user steps; if a step needs a tool the user has never personally used, it belongs to
me, not the list. Related: [[end-responses-with-action-list]], [[reports-for-a-person-not-a-spec]],
[[never-launch-mo2-or-game]] and [[mo2-hosted-tools-are-theirs-to-run]] (game/MO2 launches AND every generator run through MO2 stay THEIRS).
