---
name: always-say-where-files-are
description: HARD RULE (user angry 10-18): whenever I mention a file the user must open (a sheet, plan, report), give its full location in plain words AND open it for them (reveal_path / clickable link) — never say "the sheet" without saying where it is
metadata:
  type: feedback
---

2026-10-18 the user shouted after I kept saying "the voice test sheet" without ever telling them where it was: "you've never told me where it is. WHEN WILL YOU REMEMBER TO POINT ME THE RIGHT DIRECTION AND TALK TO ME SIMPLY".

**Why:** the no-paths reply rule ([[reports-for-a-person-not-a-spec]]) is about not dumping technical paths as content. It never means hiding where a file the user must use lives.

**How to apply:** every time I tell the user to open or read something, write one plain line: "It's here: <full path>" and open it with mcp__ccd_host__reveal_path (or a clickable markdown link). Keep the rest of the reply short and simple ([[write-reports-in-plain-short-sentences]]).

**Escalation same day:** even a revealed path deep in `_staging` was "WAY TOO HARD TO FIND". Anything the user must read or follow goes on the DESKTOP as a .txt with a plain capitalised name (e.g. "ELEONORA VOICE TEST.txt") and is opened in Notepad for them. Do that by default.
