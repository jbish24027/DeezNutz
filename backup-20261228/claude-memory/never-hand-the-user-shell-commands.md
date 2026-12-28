---
name: never-hand-the-user-shell-commands
description: "HARD RULE (2026-10-12): never give the user a command to run or a code block to paste - they do not know where to run it ('run that where? I NEED YOU TO FUCKING REMEMBER IM NOT THAT SMART'); run it myself in the app terminal, or give click-by-click steps with window names"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e4556cce-f5d1-44c7-8bc9-e39b38c252f1
  modified: 2026-10-12T09:46:29.021Z
---

**Rule:** anything that is a command, script, or terminal action is mine to run (in the app's terminal tab or via tools).
The user never gets a shell command, a Run-button block, or "paste this". When something genuinely needs their hands
(a sign-in window, a BIOS screen, a game launch, an MCM toggle), describe it as clicks: which window appears, which
button to press, in order. One step per line.

**Why:** 2026-10-12 I gave a `git clone` block "with a Run button" twice; the user asked "run that where?" and was angry.
They have said repeatedly that picks must be easy to find and understand and that they are not confident with
technical steps (declined BIOS/XMP). Earlier rules point the same way: [[helper-scripts-are-mine-to-run]],
[[verify-yourself-dont-assign-checks]], [[end-responses-with-action-list]].

**How to apply:** if a step needs their credentials (GitHub, Nexus), start the process myself so the sign-in window
pops up for them, and tell them exactly what the window looks like and what to click. If a setting change is theirs
(driver, BIOS, power plan), write the path as menu names, never as a command.
