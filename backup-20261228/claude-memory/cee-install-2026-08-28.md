---
name: cee-install-2026-08-28
description: Conditional Expressions Extended 2.2.1 installed to all 6 profiles; NPC expressions default OFF
metadata: 
  node_type: memory
  type: project
  originSessionId: 6dd34dd2-a4d9-48b7-8c2e-9d18ad31e372
  modified: 2026-08-28T15:41:59.888Z
---

**Conditional Expressions Extended 2.2.1 installed 2026-08-28**, all six profiles. Plan and full
reasoning in `C:\1. AUTHORIA\CONDITIONAL-EXPRESSIONS-INSTALL-PLAN.md`.

The original Conditional Expressions 1.29 was deliberately **not** installed. CEE ships a complete
replacement and references neither of the two scripts unique to 1.29
(`Condiexp_RandomFrostbite`, `CondiExp_RandomVanilla`) — verified against both sources and the
compiled .pex. Plugin is an author-shipped ESPFE (flag 0x200, form 44), overrides nothing, so it
costs no full slot. Sits at the end of the `Gameplay - Late Loaders` group after
`Simple Follower Framework.esp`. Costs 1 of SkyUI's 128 MCM slots — see [[mcm-128-slot-ceiling]].

Three deliberate edits to the installed mod, all documented in its `meta.ini` notes:
- deleted `SKSE\Plugins\mfgfix.ini` — Mfg Fix NG keeps that file (only diff was `fTrackEyeZ` 40→50)
- deleted `Interface\Translations\CEE_rename.bat`
- `Expression_Random.json`: zeroed indices 16/17 (BlinkLeft/Right) in `female2` and `male2`, which
  otherwise hold the player's eyes shut and fight `Blinking Player Eyes`

**GOTCHA — NPC/follower expressions default to OFF.** `QUST 000846 CondiExp_Followers` has flags
`0x1000`; the Start Game Enabled bit is CLEAR, and nothing in CEE's scripts starts that quest at
load. It is only ever started by the MCM's own "NPCs Support" toggle (`ResetQuest`). Do not assume
the feature is running. Contrast `000D64 CondiExp_StartMod`, flags `0x11`, which IS start-game-enabled.

Despite the name, the follower quest is **not follower-specific**: 16 optional aliases fill on
closest-matching-ref within 2000 units with `ActorTypeNPC`, no faction check. In a city that means
16 townsfolk. Interval set to 7s (default 3) for that reason.

Features left OFF because nothing in this list feeds them: **Trauma** (needs Apropos2 or ZaZ) and
**Aroused** (needs SexLabAroused or OSL Aroused; OStim SA alone does not count). **Dirty** works —
Dirt & Blood is active and CEE reads its effects directly. Cold Detection set to Frostfall (default
is "Vanilla - Snowing", which leaves cold detection dead). Combat expression turned OFF — see
[[ube-expression-strength-fix]].

AudioUtil is not installed. Genuinely optional: the AudioUtil path is player-only and every call is
guarded, with the ESP's own sound descriptors as fallback.

MCM Recorder step added last in all four recordings — authored with raw `$CEE_*` keys, see
[[mcm-recorder-uses-raw-keys]] for why that matters.
