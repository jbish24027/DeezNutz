---
name: outfit-wheeler-version-resource-lies
description: "Outfit Wheeler's DLL reports FileVersion 2.0.0 in every release — verify by file size/strings, not the version resource"
metadata: 
  node_type: memory
  type: project
  originSessionId: 373259b3-8592-4436-9f78-c01aa5929d0b
  modified: 2026-08-17T19:41:38.278Z
---

Outfit Wheeler - Dynamic Equipment Manager (Nexus 187557) ships a DLL whose embedded
FileVersion/ProductVersion resource still reads **2.0.0** in the 2.6 build. Both the 2.0 and
2.6 DLLs report the same version string. Size differs (2.0 = 811,520 bytes, 2.6 = 839,168).
The author also writes **no changelog** for releases, so Nexus returns UNKNOWN for 2.5 and 2.6.

Updated 2.0 -> 2.6 on 2026-08-17. Backup of the 2.0 folder:
`C:\1. AUTHORIA\_backups\2026-08-17 - Outfit Wheeler 2.0 pre-2.6 update`.

What actually changed 2.0 -> 2.6 (read out of the DLL strings, since there is no changelog):
gamepad/XInput support, a cloud "wardrobe" container with stash/retrieve, auto-stash of
inactive outfits, a state-driven auto outfit changer, and a new
`Data/SKSE/Plugins/OutfitWheeler.json` alongside the old `PrismaOutfitWheel.json` (both still
read). The UI went from one 73 KB `index.html` to `index.html` + `app.js` + `modals.js` +
`wheel.js` + `style.css`, so a partial/overwrite-only install leaves a broken wheel.

The settings INI is backward compatible: same `[Hotkeys]` section, same four keys, plus
`kGamepadPlayKey` / `kGamepadPlayModifier` that the DLL writes itself. The user's custom
Shift+Y / Shift+Z binding lives in a DIFFERENT mod — `Authoria - MCM and INI Settings\MCM\
Settings\OutfitWheeler.ini` — so updating the mod folder never touches it.

Two PrismaUI mods are installed; `PrismaUI 1.5.0` sits above `Prisma UI - Next-Gen Web UI
Framework` (1.4.1) in the modlist, so 1.5.0 is the one that loads.

**Why:** checking this mod's version the normal way (DLL properties) reports 2.0.0 after a
successful 2.6 install, which reads as "the update didn't apply" and invites a needless rollback.

**How to apply:** verify this mod by hashing the installed files against the downloaded archive,
not by reading the version resource. Keep `meta.ini` as the version record. The Wheeler mods in
`mods/` named "Wheeler CTD-Fix", "Wheeler - Show in UI", and
"Authoria - Papyrus - Wheeler UI Fix" belong to D7ry's separate *Wheeler* mod and are unrelated
to this one — do not touch them when updating Outfit Wheeler. See [[fomod-install-diff-check]]
for the general archive-vs-installed diff, and [[never-launch-mo2-or-game]] — the user tests.

## 2026-08-30 — the actual bindings, decoded against the mod's own maps

`app.js` ships both lookup tables, so the INI numbers decode exactly:
`scanCodeMap` (DirectInput scan codes) and `gamepadNames` / `gpModNameMap` (XInput button masks).

- `kEditModeKey=21` (0x15 KeyY) + `kEditModeModifier=42` (0x2A ShiftLeft) = **Shift+Y — Edit Mode**
- `kPlayModeKey=44` (0x2C **KeyZ**) + `kPlayModeModifier=42` = **Shift+Z — Play Mode**
- `kGamepadPlayKey=2` (0x0002 DPad Down) + `kGamepadPlayModifier=512` (0x0200 RB)
  = **RB + D-Pad Down — Play Mode**

**Earlier notes in this file and in the mod folder's `meta.ini` say "Shift+U" for Play Mode. That is
wrong — scan code 44 is Z, not U (U is 22).** The meta.ini note still carries the error.

**There is NO gamepad binding for Edit Mode** — the INI has only the two `kGamepadPlay*` keys, so the
wheel can be opened but not edited from a controller. Mod defaults are LB + DPad Right
(`gamepadPlayKey: 0x0008`, `gamepadPlayModifier: 0x0100` in app.js), so the user's RB + DPad Down is
a deliberate rebind.

## 2026-09-03 - 3.0: the resource is truthful now, but the INI path moved

3.0's DLL reports FileVersion 3.0.0 (2.8's said 2.7.0), so the version resource can be trusted from 3.0 on.
The real trap in 3.0: the DLL reads `Data/SKSE/Plugins/OutfitWheeler.ini`, not `MCM/Settings/...` any more.
The custom Shift+Y / Shift+Z / RB+DPad Down binds now live in
`Authoria - MCM and INI Settings/SKSE/Plugins/OutfitWheeler.ini`; the MCM/Settings copy was deleted.
See [[outfit-wheeler-30-update]].
