---
name: vanity-camera-delay-not-disable-flag
description: "HARD-WON (2026-10-14): bDisableAutoVanityMode=1 only works on a NEW game (the engine bakes allowAutoVanityMode into the save); fAutoVanityModeDelay is read live and is the lever for an existing save. Never install No Idle Vanity Camera SKSE here - it blocks the auto-vanity state that Show Player In Inventory and Character Menu SE use."
metadata:
  node_type: memory
  type: project
  originSessionId: 09261b4e-72de-4147-b48b-835590b3bc2e
  modified: 2026-10-14T18:35:55.812Z
---

The user's AFK "spinning" (the camera orbiting the player after two minutes idle) is the engine's
auto-vanity camera. Windows has no screensaver program set, so the spin is never Windows.

**What failed:** `bDisableAutoVanityMode=1` in every profile's Skyrim.ini (added 2026-10-14 13:41) did nothing
on the user's existing save. The source of No Idle Vanity Camera SKSE (Nexus 166614) shows why: PlayerCamera
carries a runtime `allowAutoVanityMode` flag plus an `idleTimer`; the INI flag only seeds that field on a
new game. Both Nexus 61539 ("Disable Auto Vanity Mode", 706k downloads) and 166614 state it is new-game-only.

**What works:** `fAutoVanityModeDelay=9999999` under `[Camera]` in Skyrim.ini. The delay is read live every
check, so it works on existing saves (61539 ships 3600 for exactly this reason). Applied to all 8 profiles
on 2026-10-14 (backups `Skyrim.ini.bak-vanity2-20261014`); the disable flag was removed at the same time.
The profile Skyrim.ini files are CRLF (228 CRs before and after the write; the diff against each backup is
exactly the one changed line). `cat -A` in this Git Bash does not show `^M`, so never judge line endings by it;
count CRs with `tr -cd '\r' | wc -c` instead.

**Why the flag was removed, not kept:** Show Player In Inventory (178689) and Character Menu SE (173074)
show the player by driving the engine's own auto-vanity state (their DLLs reference fAutoVanityModeDelay and
fVanityModeMin/MaxDist). On a new game `bDisableAutoVanityMode=1` would clear allowAutoVanityMode for that
whole save and could blank their camera. For the same reason No Idle Vanity Camera SKSE is NOT an option in
this list: it hooks TESCamera::SetState and refuses every kAutoVanity transition.

**Windows side (same day):** ScreenSaveActive set to 0 (no SCRNSAVE.EXE was set anyway) and the Balanced
plan's display-off on AC set to never; sleep and hibernate on AC were already never. This is PC-wide.

**How to apply:** if the spin ever returns, check the active profile's `[Camera]` block first (see
[[check-selected-profile-before-profile-writes]]), then suspect a menu mod restoring a hard-coded delay
after closing a menu. Do not reach for the disable flag or the SKSE plugin.
