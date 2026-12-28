---
name: verify-yourself-dont-assign-checks
description: HARD RULE - never hand the user a verification step that logs/files/registry can answer; the user only launches, drives NVCP/in-game UI, and reports what they SEE. Also: dxdiag "AdvancedColorEnabled" is NOT Windows HDR on (user's display HDR was off the whole 2026-09 upscaler saga)
metadata:
  type: feedback
---

2026-09-02, user: "you shouldnt be asking me to check things you can see yourself. i dont have HDR on for my display right now and i havent the entire time we've been testing this."

**Why:** my launch checklist told them to confirm the main menu rendered, check HUD ghosting, and toggle Windows HDR - two of those are readable from the logs/registry and the third was based on a wrong reading of dxdiag ("Advanced Color: AdvancedColorSupported AdvancedColorEnabled" on the ROG XG32UCWG = Windows Auto Color Management / advanced-colour capability, NOT HDR mode). They are also the ones who launch, so every extra check is friction on a relaunch they already resent.

**How to apply:**
- After a session, read SkyrimUpscaler.log / CommunityShaders.log / ReShade.log / skse64.log / sampler CSV myself and state the result. Ask the user only for what is subjective or physically theirs: "did the trail/echo look gone", the NVCP/in-game UI actions, the launch itself.
- Do not assert Windows HDR state from dxdiag; if it matters, ask once or read the actual per-monitor setting - and the user has said it is OFF.
- Action lists: "Yours" = launch + what to look at; "Mine" = every verification.

Related: [[helper-scripts-are-mine-to-run]], [[never-launch-mo2-or-game]], [[end-responses-with-action-list]]
