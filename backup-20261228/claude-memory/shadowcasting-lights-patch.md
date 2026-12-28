---
name: shadowcasting-lights-patch
description: FAILED+REVERTED - flipping LIGH records to shadow-casting breaks lights; the real lever is Community Shaders Light Limit Fix EnableContactShadows
metadata: 
  node_type: memory
  type: project
  originSessionId: d5eb6ef6-cd7c-47a5-9f3a-14fd496af7af
  modified: 2026-08-20T15:47:29.689Z
---

**Do not rebuild this. It failed in game and was rolled back the same day (2026-08-14).**

Attempted: `Authoria - Shadowcasting Lights.esp`, an ESL flipping all 1,317 non-shadow LIGH winners to `ShadowOmnidirectional`. It built clean, passed error checks, and won every record — and it made the game WORSE. Reverted within one test session.

**What it broke:**
1. RaceMenu chargen light reported not working. The patch did override `000803:RaceMenu.esp`, which a dedicated mod (`Racemenu - Character Creation Natural Light.esp`) deliberately sets to `Flags = 0`. **But do NOT treat the patch as the proven cause: the light was STILL off after the patch was fully reverted and the record verified back to Flags = 0.** Cause remains open — see [[racemenu-light-still-unsolved]].
2. Two lanterns in the Alternate Perspective starting room stopped emitting light entirely.
3. Widespread flickering and inconsistent lighting.

**Why it cannot work.** The engine renders only a handful of true shadow-casting lights at once. Community Shaders' Light Limit Fix raises the cap on NON-shadow lights only; the vanilla shadow-map path is untouched. Flipping ~1,300 lights makes them all compete for that tiny budget, so the engine thrashes and DROPS lights — lights go dark and flicker rather than merely popping. "Every light casts a real shadow" is not a state this engine can be put in.

**Also load-bearing: the `NS` suffix means "No Shadow" and is an author's deliberate choice.** Lux / Lux Orbis / Lux Via ship paired shadow and NS variants and place NS where shadows would break the scene or blow the budget. Flipping the NS variants fights the lighting mod's design. Same for any record sitting at `Flags = 0`. See [[cell-container-patch-clobbers-lighting]] for the sibling trap of stomping a lighting author's intent.

**The correct lever (applied 2026-08-14):** `EnableContactShadows: true` under `"Light Limit Fix"` in
`overwrite\SKSE\Plugins\CommunityShaders\SettingsUser.json`. It was `false`; all its tuning values were already set (MaxDistance 1024, MaxSteps 4, MinIntensity 0.25, Stride 2, Thickness 0.2, DepthFade 0.05). This gives screen-space contact shadows from EVERY light LLF handles, including particle lights and Light Placer fires, with no record edits, no plugin, no budget competition, and no conflict with Lux's choices. Toggleable live in the CS in-game menu. Note `"Screen Space Shadows"` (Enable 1) is a SEPARATE feature — that one is the sun/directional light, not per-light.

Trade-off to state honestly: contact shadows are short-range and screen-space. They shade contact points and nearby geometry; they do not throw a long chair-across-the-room shadow the way a true shadow light does.

**Rollback artifacts:** patch ESP still on disk at mod folder `houseCARL - Authoria - Shadowcasting Lights` (disabled in modlist, unwired from plugins/loadorder/plugingroups). Profile backups: `backups\profile-backup-2026-08-14-shadowcasting-lights` (pre-build) and `...-shadowcasting-REVERT-pre` (pre-revert). CS settings backup: `SettingsUser.json.bak-pre-contactshadows-20260814`.

**DRIFT 2026-08-20: EnableContactShadows is FALSE again.** Both 08-19 SettingsUser baks (bak-blue, bak-sskey) already read False, so the 08-14 `true` was lost at or before the 08-19 AIO build's settings regeneration ([[cs-aio-build-update-traps]]) and nobody re-flipped it. Flagged to the user 2026-08-20 (not changed by me). If they want it back: CS menu > Light Limit Fix > EnableContactShadows, or the SettingsUser.json key; tuning values are still in place.
