---
name: never-launch-mo2-or-game
description: "Never start MO2, SKSE, or Skyrim for the user — they launch and test the game themselves"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 72e75d16-bbcb-4543-974d-348e2dfb39de
  modified: 2026-08-11T10:47:56.040Z
---

Never launch ModOrganizer.exe, skse64_loader.exe, or SkyrimSE.exe on the user's behalf. Stated plainly 2026-08-11: "dont ever try to launch for me". Prepare the config, then hand off and let them start it.

**Why:** the user drives their own play/test sessions. Beyond preference, launching from a Claude shell is actively broken — the Bash tool's PATH carries `C:\Program Files\Git\mingw64\bin`, and MO2 then resolves `libssl-3-x64.dll` from Git (1,026,716 bytes) instead of its own `C:\1. AUTHORIA\dlls\libssl-3-x64.dll` (1,246,720 bytes). MO2 dies on a missing `EVP_MD_CTX_get_size_ex` entry point. The user's persisted USER and MACHINE PATH are both clean of mingw64, so their own double-click launch never hits this — the failure is an artifact of my shell only. If that error ever appears, do NOT send them debugging their MO2 install.

**How to apply:** finish all file/config work, verify MO2 is closed before writing, then stop and tell them what to launch and what to check. Ask them to report back or send a screenshot rather than starting anything myself. Also never run the generators that must launch THROUGH MO2 — see [[mo2-hosted-tools-are-theirs-to-run]]. Related: [[never-override-explicit-choices]], [[desktop-gui-automation-capability]] (that capability does NOT extend to launching the game).
