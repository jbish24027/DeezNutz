---
name: desktop-gui-automation-capability
description: "Claude CAN drive Windows desktop apps (Outfit Studio etc.) via PowerShell SendInput/mouse_event + screenshots read as images — never claim GUI tasks need the user's hands"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: b1d36e2a-7293-41d1-ab2b-138cfcb3ee14
  modified: 2026-08-08T12:54:02.168Z
---

The user challenged "I can't drive Outfit Studio, my automation is browser-only" with "they don't require eyes" — and was right. The dedicated computer tools are browser-pane-scoped, but general code execution closes the gap: `user32` SendInput/`mouse_event`/`SetCursorPos` for hands, `Graphics.CopyFromScreen` → PNG → the Read tool for eyes, `WScript.Shell SendKeys` for keyboard, `GetForegroundWindow` title polling for state guards. A reusable driver lives in the session pattern `osdrive.ps1` (Activate/Snap/Click/RClick/Keys/PasteText, SetProcessDPIAware so screenshot pixels == cursor coords; multiply displayed-image coords by the stated scale factor).

**Why:** the user expects capability claims to be tested, not pattern-matched; a wrong "I can't" forfeits work Claude can actually do (the museum cloak SMP rigging was completed this way end-to-end, see [[smp-cloaks-groups-and-coverage]]).

**How to apply:** before saying a desktop task needs the user's hands, check the scriptable path: (1) real CLI/API, (2) library (verify pip package actually exists — pynifly does NOT), (3) scripted GUI driving with screenshot verification at each step. GUI-driving hard rules: menu open→click in ONE invocation; modal dialogs persist across invocations; title-guard before typing into any dialog; prefer keyboard accelerators/clipboard paste over typed text; never blind-Enter through warning dialogs — read them first.
