---
name: mcm-recorder-uses-raw-keys
description: "MCM Recorder steps must use a mod's RAW $translation keys, never the English text SkyUI displays"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 6dd34dd2-a4d9-48b7-8c2e-9d18ad31e372
  modified: 2026-08-28T15:41:40.365Z
---

**HARD RULE for authoring MCM Recorder steps:** the `page`, `option` and `choose` values must be
the RAW string the mod passes to `AddXOption()` / `Pages[]`. If the mod uses SkyUI translation
keys, the step must use `$THE_KEY`, **not** the English text you see in game.

Why: SkyUI translates in Flash at render time. Papyrus never sees the translated string.
`SKI_ConfigBase.AddOption` stores `a_text` raw, and `McmRecorder_Player.AttemptFindOption` does an
exact compare. The page lookup fails first — `RefreshMcmPage` calls
`mcm.SetPage(pageName, mcm.Pages.Find(pageName))`, so a wrong page name returns -1, `OnPageReset`
matches no branch and adds ZERO options.

Failure mode is nasty, not silent-but-harmless: each bad step spins the 30-second `FindOption`
timeout (re-running CloseConfig/OpenConfig/SetPage ~2x/sec) and then throws a blocking
"Could not find MCM option" message box. Five bad steps = ~2.5 minutes of stall and 5 modal prompts.

Tells for which form a mod uses — check the mod's own `.psc`/`.pex`, don't guess:
- Existing steps in `Authoria - Initialization Sequence` already show both: `0004_Frostfall.json`
  uses `"$FrostfallOverviewPage"`, `0012_moreHUD.json` uses `"$mHUD_GeneralPage"`, while
  `0014_Dirt & Blood.json` uses plain `"Settings"` — because Dirt & Blood passes literal English
  to AddOption.
- `McmRecorder\.debug\ProblemMessageDump.json` shows what the recorder actually captured.
- A string scan of the shipped `.pex` settles it: if the `$KEY` is in the string table and the
  English is not, use the key.

Other verified semantics:
- **Toggles are absolute and idempotent**, not flips — the player reads the option's current
  `fltValue` and only clicks when it differs. `"On"`/`"off"`; Papyrus string compare is
  case-insensitive.
- The `Mod` field is the `ModName` string property on the MCM quest's VMAD — a literal, so it is
  NOT a key. CEE's is `Conditional Expressions`, not "…Extended".
- `OPTION_FLAG_DISABLED` does not block playback — the player calls `OnOptionSliderAccept` /
  `OnSelectST` directly. Still order dependent steps correctly (enable the feature before setting
  its slider).
- Put a new step LAST in a recording, so a failure cannot block anything before it.

Related: [[cee-install-plan]], [[mcm-128-slot-ceiling]].
