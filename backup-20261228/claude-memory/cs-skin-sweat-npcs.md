---
name: cs-skin-sweat-npcs
description: "2026-08-17 NPCs looking sweaty = Bottled Shaders Advanced Skin stamina sweat (StartSweat/FullSweat), applies to ALL actors, no player-only toggle; on-disk StartSweat was still 0.75; options + notes file"
metadata: 
  node_type: memory
  type: project
  originSessionId: f92b4e81-1212-4e6f-a64a-0ae2aad3918b
  modified: 2026-08-17T09:58:10.233Z
---

2026-08-17: user reported some NPCs looking sweaty when they should not and named the
"Stamina Threshold for Sweat" slider (Advanced Skin feature, Bottled Shaders 1.8.0 CS fork) as the cause.
Verified from the CS dev source (Skin::GetWetness): sweat = per-actor current stamina / (permanent + temporary max),
starts below StartSweat, full below FullSweat, rises instantly, fades over WetFadeTime seconds. Applies to the
player and every NPC; this build has no player-only or NPC toggle. StartSweat = 0 (or both sliders equal) disables it.
NPCs with max stamina 0 (mannequins) or stuck near 0 stamina show FULL sweat at any threshold above 0.

Findings: overwrite SettingsUser.json still had StartSweat 0.75 (default) although the screenshot showed 0.26 —
the in-game change was never saved. Likely stuck-low-stamina source in this list: Requiem "Physical Exertion (Attacking)"
drain (REQ_Stress_Attacking 6AA964:Requiem.esp) sticking on NPCs after combat; the installed Exhaustion/Stamina fix
scripts only catch new cases. "Run Stamina Drain" patch is player-only.

Options given (none applied yet): (1) StartSweat ~0.10 / FullSweat ~0.03 or StartSweat 0.00, then Save;
optional Overrides-folder file `Authoria_Skin.json` to pin values; (2) console check `getavinfo stamina` on a sweaty NPC,
`removespell` the stuck exertion ability; (3) one-line player-only gate needs a fork rebuild.
Details: C:\1. AUTHORIA\CS-SKIN-SWEAT-NOTES.md

**Why:** the slider is a global per-actor threshold, so "fixing" it means either lowering/disabling it or fixing the NPCs' stamina; both were laid out for the user to choose.
**How to apply:** if the user comes back with numbers from the console check, branch on them: low-and-not-climbing = stuck drain (fix NPC), climbing = tuning only. Related: [[never-override-user-diagnosis]], [[cs-preplay-audit-20260813]].
