---
name: end-responses-with-action-list
description: End every response with a bulleted list of what the user needs to do
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 6a56bf85-b995-414d-b5a1-b0a8164cab48
  modified: 2026-10-06T18:57:41.067Z
---

Close every response with a short bulleted list of the actions the user needs to take — decisions to make, things to click in MO2, files to move, or "nothing, I'm continuing". Asked for on 2026-08-02.

**Why:** these are long multi-step Skyrim/Requiem build jobs with lots of tool output, and the user's own to-dos get buried in the findings. They want their part separated from the narrative.

**How to apply:** put it last, under a clear heading. Say so explicitly when there is nothing for them to do — an empty list is a valid, useful answer, better than inventing busywork. Distinguish blocking items (work stops without them) from optional ones. Keep the MO2-closed check ([[never-override-explicit-choices]]) on the list whenever writes are pending.

**Picks (2026-10-06):** user said "stop making my picks so hard to find and understand" after I
buried two picks under a long findings report, written as dense either/or sentences. Put
decisions in the AskUserQuestion tool (clickable options, recommended one first) or, if
in text, at the TOP under a "Your picks" heading. Each pick is one plain question with
labelled options and one line on what each option means in-game. No jargon in the options.

**2026-10-15 correction (user: "am i booting up and what am i looking for? I gave you a rule about clarity with me and you
still arent doing it").** When a step needs the user in game, the hand-over must be a literal checklist: (1) whether to launch
now, (2) which profile and whether a new game or a save matters, (3) the exact places to go, (4) what GOOD looks like there and
what BAD looks like, each in one line, (5) the short list of words to answer with. A paragraph that names the places and
"tell me how it feels" is NOT enough and reads as vague to the user.

