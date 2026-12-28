---
name: check-selected-profile-before-profile-writes
description: "HARD RULE (2026-10-14): read selected_profile in ModOrganizer.ini before touching any profile file - AGENTS.md says the active profile is DEEEZ NUTTZZZ but MO2 actually runs DEEZ CS NUTZ - PICTA; I edited the wrong profile's Skyrim.ini and the fix 'didn't fucking work'"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 1b7e4b83-324c-45d8-bcb1-e7094fd16199
  modified: 2026-10-14T17:41:13.103Z
---

On 2026-10-14 the user asked for the idle vanity camera (the orbit that starts after two minutes AFK) to stop.
I added `bDisableAutoVanityMode=1` to `profiles\DEEEZ NUTTZZZ\Skyrim.ini` because AGENTS.md names that as the
active profile. The game still spun. `ModOrganizer.ini` line 3 says `selected_profile=DEEZ CS NUTZ - PICTA`.
The setting itself is real in SE: `SkyrimSE.exe` carries `bDisableAutoVanityMode:Camera`,
`fAutoVanityModeDelay:Camera` and `bForceAutoVanityMode:Camera`.

**Why:** AGENTS.md's "active profile" line is stale (dated 07-27; the Picta lane came later, see
[[picta-lane-profile-and-shipped-rebuild-20260930]]). Every profile has `LocalSettings=true`, so each one has
its own Skyrim.ini / SkyrimPrefs.ini / skyrimcustom.ini and an edit in one profile does nothing in another.

**How to apply:** before any write under `profiles\`, grep `selected_profile` in `ModOrganizer.ini` and use
that folder. For a user-facing game setting (camera, display, gameplay INI), apply it to every profile's
Skyrim.ini in one pass so a lane switch does not silently undo it. The 10-14 fix script lives in the session
scratchpad; it is idempotent, CRLF-safe and backs up each file as `Skyrim.ini.bak-vanity-20261014`.
See also [[mo2-files-are-crlf-sed-flattens-them]] and [[never-override-user-diagnosis]].

**Update 2026-10-14 (later):** the all-profile `bDisableAutoVanityMode=1` pass still did not stop the spin - that flag is new-game-only. The real fix was `fAutoVanityModeDelay=9999999` and the flag was removed again; see [[vanity-camera-delay-not-disable-flag]].
