# Walk With Me 0.3.1 + Fight With Me 0.5.0 - plan for Authoria's followers (29 Oct 2026)

Not installed yet. Waiting on the user's OK.

## What each does
- Walk With Me (WWM, Wayfarer.dll + Wayfarer.esp): moves the party (formations, rest, travel).
  0.3.1 hands the party to Fight With Me during fights, then takes it back.
- Fight With Me (FWM, DLL only, no ESP): battle orders - role, focus, position per follower.
  Needs SKSE Menu Framework 3 (installed). Never changes attacks or abilities.

## Install
1. WWM main 0.2.5 -> 0.3.1 and Command Gestures 0.2.2 -> 0.3.1 together. Re-apply our keys (see Keys).
   Gestures ships Nemesis files -> Pandora rerun (already owed).
2. FWM 0.5.0 as a new mod. No ESP -> no load-order change. No Requiem/UBE/HIMBO/Seasons/Eleonora
   content to patch (no records, no meshes, no voiced lines).

## Keys - NUMPAD KEPT FREE for Spell Hotbar (user, 29 Oct)
Applied 29 Oct (backup _backups/2026-10-29 - numpad cleared for Spell Hotbar):
- WWM companion Num9 -> End (207); WWM command Num8 -> Delete (211)  [exact-match chords]
- Outfit Wheeler edit Shift+Num1 -> Shift+End; play Shift+Num2 -> Shift+Delete
- Auto Combat detach Num3 -> . period (52)
- MFO probe/harness (dev-only, disarmed) Num4/Num5 -> 0 (unbound)
Taken, do not use: V 47 = Dual Wield Parrying parry; - 12 = stamina potion; PageDown 209 = MFEE scroll.
No ReShade installed, so Home (199) is free.
On the WWM 0.3.1 update the new Wayfarer.ini resets keys: re-apply iCompanionKey 207, iCommandKey 211,
iToggleKey 10 (9 key, moved off F10 = CS overlay), iReloadKey 88.
Fight With Me (when installed): battle plan = Home (199); party orders (Attack/To me/Hold back/
As you were) = 0, give them in the battle plan instead; overhead key = 0 (use its on-screen
button). Gamepad: hold LB + D-pad down. Add Home to the F11 overlay.

## Followers
- Kaidan, Val Serano, Inigo, Lucien, Auri, Gore, Remiel, Xelzaz, Flint, Serana use their own
  recruitment, not NFF (Authoria has no NFF).
- WWM: automatic enrollment is off by default. Recommended: enroll each one once - look at them and
  press End (Companion control). It is a saved opt-in. WWM already knows Serana's and Inigo's
  special recruitment/dismiss paths.
- FWM: works on party members; bGuessRoles guesses a role from gear. Set roles out of combat in the
  battle plan. Bruiser needs a two-handed melee weapon. Creatures (Flint?) may count as creatures and
  not get a role.
- MFO overlap (judgment, not tested): MFO gambits also steer follower targets. For followers given a
  FWM role, untick them on MFO's board Followers tab (per-follower checkbox, MFO 1.1.3+), test one
  fight, and turn MFO back on for one follower at a time only if missed.
- Auto Combat - SKSE is the player's autopilot, not followers - leave it.

## Back Pocket on B (done 29 Oct)
Back Pocket toggle_item_scan_code 82 -> 48 (B). Horse Whistle Key also uses B but its script ignores
keys while any menu is open (Utility.IsInMenuMode), and Back Pocket's toggle works in item menus,
so they never fire together. The 23 Oct "conflict" was not a real one. Backup:
_backups/2026-10-29 - Back Pocket back to B.
