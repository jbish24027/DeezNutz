---
name: hotkey-reminder-f11-overlay
description: "The user's 'F11 hotkey thing' = Hotkey Reminder (Nexus 115853, iActivateKey 87 = F11); its list lives in mods/Authoria - MCM and INI Settings/Interface/hotkeysreminder_data.json; refreshed 2026-10-23 with 11 key conflicts flagged"
metadata:
  type: reference
---

"F11 hotkey thing" = **Hotkey Reminder** (mod folder `Hotkey Reminder`, MCM settings.ini iActivateKey=87 = F11). The
overlay reads `mods\Authoria - MCM and INI Settings\Interface\hotkeysreminder_data.json` ({"keys": {<keyname>: {label,
color}}}; key names like f11, n8, semicolon, apostrophe, lbracket, add, pad_x). Colors: green 0x79e896 mod actions, red
potions, blue save, yellow 0xebd065 debug/dev, cyan camp. Backup `_backups\hotkeysreminder_data.json.bak-20261023`.

Where real keys live: MCM Helper user settings `Authoria - MCM and INI Settings\MCM\Settings\*.ini`; SKSE inis
(Wayfarer/Walk With Me, RideAlong, AutoCombat, MFO, BackPocket, OutfitWheeler, StancesNG.toml in Authoria - Padborn,
OpenAnimationReplacer, SkyrimUpscaler, dmenu); DirtAndBlood UserSettings.json (Authoria - Controller Configs); Spell Hotbar
NG keys only in its SKSE menu. Scan script pattern: walk enabled mods' SKSE/Plugins for lines named *key*/*hotkey*.

Conflicts found 10-23 (both mods fire): K Bestiary/Ride Along/Auto Combat; G Wheeler/WWM companion; U char sheet/Auto Combat
detach; B horse whistle/Back Pocket; ; water/MFO probe; ' bathe followers/MFO harness; Y helmet/Outfit Wheeler edit; Z
shout/Outfit Wheeler play; Shift+X bear stance/OAR UI; F3 SKSE menu/Upscaler framegen; Insert dMenu/DisplayTweaks.
RESOLVED 10-23 on the user's 'do it': Ride Along F7 (0x41), Auto Combat F4 (62) / detach Num3 (81), WWM companion Num9 (73), Back Pocket Num0 (82), MFO probe/harness Num4/5 (75/76), Outfit Wheeler edit/play Num1/2 (79/80), OAR Ctrl+Insert (210, Ctrl=1), Upscaler framegen 'Pause'. Shift+Insert = DisplayTweaks (ComboKey=1) was never a plain-Insert clash. Backups `_backups6-10-23 - hotkey moves`.

**2026-10-29:** user wants B for Back Pocket -> BackPocket.ini toggle_item_scan_code=48 again. B is SHARED with Horse Whistle on purpose: whistle script skips keys while any menu is open (Utility.IsInMenuMode), Back Pocket acts in item menus, so no real clash. Num0 freed. Fight With Me defaults clash with Num8 (WWM command), Num4 (MFO probe), Num2 (Outfit Wheeler play): planned moves in repo notes/installs-and-updates/WALK WITH ME + FIGHT WITH ME - FOLLOWER PLAN 2026-10-29.md.

**2026-10-29 HARD: NUMPAD KEPT FREE for Spell Hotbar.** Moved: WWM companion End 207, command Delete 211; Outfit Wheeler edit Shift+End, play Shift+Delete; Auto Combat detach period 52; MFO probe/harness 0. Taken: V 47 Dual Wield Parrying, minus 12 stamina potion, PageDown 209 MFEE. Home 199 free (no ReShade) -> planned Fight With Me battle plan, FWM party orders unbound. Backup _backups/2026-10-29 - numpad cleared for Spell Hotbar.

**2026-10-29 Spell Hotbar NG (the enabled one; old 'Spell Hotbar' is off):** keys live in overwrite/SKSE/Plugins/SpellHotbarNG/Hotkeys.ini (mod-maintained, editable with game closed). Slots 1-10 moved from number row 1-0 to Num1-9, Num0 (79,80,81,75,76,77,71,72,73,82); fixed slot 10 vs health potion on 0. In-game confirm owed.

**2026-10-29 recheck (scan script: scratchpad keys/scan.py pattern - winning SKSE/Plugins, MCM/Settings, Interface files of enabled mods + overwrite, regex *key*):**
Community Shaders SettingsUser.json uses WINDOWS VK codes, not DIK: menu Shift+Enter, editor Shift+End, overlay F10, effects Num*, Effects11 Shift+Num*, shader-block PgUp/PgDn (debug). Fixed clashes: WWM toggle F10 -> 9 (DIK 10); Outfit Wheeler edit Shift+End -> Shift+9; SmoothCam shoulderSwapKey Insert -> RShift (54) (dMenu owns Insert). Player Equipment Manager (Enora.json masterkey '.') is DISABLED - ignore. Backup _backups/2026-10-29 - key recheck. Left as-is (different contexts): SoS bend PgUp/PgDn vs MFEE scroll; OStim Num-/Num+/Num/ (scenes) vs VBoS speed; Campfire Num. + ScrollLock.
