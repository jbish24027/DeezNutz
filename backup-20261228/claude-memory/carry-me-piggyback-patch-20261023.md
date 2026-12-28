---
name: carry-me-piggyback-patch-20261023
description: "2026-10-23 Authoria - Carry Me.esp (ESL) - Piggyback Ride limited to Kaidan/Val/Gore/Farkas/Vilkas, custom voiced replies, Kaidan offers when hurt/tired; PICTA only. 10-25: stale .seq + truncated quest EDID in voice names FIXED, in-game confirm owed"
metadata:
  node_type: memory
  type: project
  originSessionId: a1586ffc-8b2d-4e13-b3d0-8ad688001b28
  modified: 2026-10-23T17:22:43.891Z
---

User asked 23 Oct: carry (Piggyback Ride, PiggyBackRide.esp + Piggyback SKSE) only via dialogue, only Kaidan, Val, Gore, Farkas, Vilkas. Lines approved as written: Kaidan 30 (incl. offers when hurt/tired), Val 10, Gore 10, Luna 2 (Eleonora DBReV). Script file `Notes and Files\CARRY ME - LINES TO MARK.txt`.

Built: mod `houseCARL - Authoria - Carry Me` (ESL, plugin after 0Kaidan.esp, PICTA only; HPH has Piggyback off). Tools + rebuild scripts `_tools\carry-me-20261023\` (gen_records/gen_ops/gen_ops2 -> houseCARL create/apply, install_voice.py, add_to_profile.py). Voices `Notes and Files\CARRY ME VOICES\`.
- Exclusivity by conditions, not INFO order: the mod's own lines got `GetIsID Farkas OR Vilkas`; ours carry GetIsID Kaidan/Val/Gore + romance gate (Kaidan K04 >= 50, Val AX_Love, Gore HD1GoreRomance1). New INFOs reuse the mod's TIF fragment VMADs (CopyFrom).
- Quest AuthCarryMe (SGE, .seq written) script AuthCarryMeQuest: removes the "Can I Ride You?" power each 20 s, keeps 00PBR_EnableDialog = 1, Kaidan offer via Kaidan.Activate(Player) + Hello lines gated on global AuthCarryOfferPending (1 hurt <34% HP, 2 SunHelm Weary/Exhausted), 1 day cooldown.
- Untested in game; the Activate-opens-dialogue offer is the riskiest part. Compact renumbered IDs (quest 0x83E) - voice filenames use the post-compact IDs.

**10-24:** user: ask lines must only show after full recruitment -> `Authoria - Patch - Carry Me and Banter - Recruited Only.esp` (ESL, late block) adds GetPlayerTeammate == 1 to the 22 AuthCarry_Ask_* lines and the 16 banter 'What does everyone think?' lines. User also reported 'selected a carry me and nothing happened' (Piggyback.log shows no Attach; flow is ask -> style (SelectCarryStyle) -> ControlTopic Go_K/V/G (GetCarried casts 00PBR_CanIRideYouSpell, a TargetActor lesser power, at the mount); data checks clean - needs the user's exact step).

**10-24 '...' menu:** the 12 AuthCarry_Style_* lines were created WITHOUT a Prompt (the menu showed '...'), and 4 of them (arms_G, chest_V, chest_G, shoulders_V) had no Response at all (those did not show at all - the user saw only 2 options). Fixed in `Authoria - Patch - Carry Me and Banter - Recruited Only.esp`: Prompt set to the mod's own wording per style, a blank response added to the 4. Lesson for houseCARL-created player lines: set Prompt AND at least one Response.

**10-25 silent lines fixed (user: carry works, Gore comments play, our lines don't):** two causes. (1) `.seq` was stale: written with 5 masters, 0Kaidan.esp made it 6, so AuthCarryMe (0x0600083E) never started = no Kaidan hurt/tired offers, no Yes/No, script never ran. Regenerated with housecarl_write_seq out_path = the mod folder; check now SEQ OK. (2) all 50 .fuz were named with the quest EditorID cut to 10 (`00PBR_Cont_`, `AuthCarryM_`) - see [[voice-file-quest-edid-not-truncated]]; renamed to `00PBR_Control_` / `AuthCarryMe_`, install_voice.py fixed (q no longer sliced). Topic part = 25 minus quest length (12 for 00PBR_Control: `00PBR_Control_00PBR_Reques_`, `_00PBR_StyleP_` etc; AuthCarryMe keeps full 14-char topics). In-game confirm owed; the "Gore comments" that played were most likely Gore's own follower lines, not ours.
