---
name: wheeler-rawids-die-on-esl-change
description: "Adding/removing/disabling ANY light plugin shifts every ESL index and invalidates every Outfit Wheeler rawID; one game launch then rewrites the plugin NAMES too, so recovery needs a snapshot taken beforehand"
metadata: 
  node_type: memory
  type: project
  originSessionId: 816646d8-c46e-496c-8adf-d8d5e762ee17
  modified: 2026-08-27T17:25:21.599Z
---

**HARD RULE: after any plugin is added, removed, or disabled, run
`python _tools\outfit-wheeler\add_keepers.py --reindex --apply` BEFORE the game is launched.**

Outfit Wheeler stores each outfit piece as a `rawID` — a RUNTIME FormID with the load-order index
baked in. Disabling one ESL-flagged plugin drops every later light index by one and invalidates
every stored rawID at once. Full-plugin entries are untouched, which is the tell: after a break,
the only surviving pieces are the ones from non-light plugins.

**The corruption is self-healing in the worst way.** On load the DLL re-resolves each stale rawID
against the NEW order, finds whatever mod now occupies that index, and — critically — **rewrites the
entry's `plugin` name to match** before saving the file back. So after one launch:
- entries whose stale index landed on a plugin with no form at that local ID are **dropped**;
- entries that did land on something now name a **completely different mod's item**, and
  `--calibrate` reports them as perfectly consistent, because the file is now self-consistent garbage.

`--calibrate` therefore CANNOT detect this after the fact. It only catches it in the window between
the load-order change and the next launch. Use `--calibrate` as a pre-launch gate; it now also
prints a STALE count.

**Proven case 2026-08-23.** `Third Person First Person Aiming` (ESL-flagged .esp) was disabled that
morning. Every light index fell by 1. The game launched at 11:55, the wheel loaded the stale file,
and at 12:03 it saved the wreck back over it: **77 items across 11 outfits became 24**, two outfits
("cozy pj's", "underwear") were emptied to zero, and every surviving entry pointed at an unrelated
mod — Seras Armor pieces had become `[Imp] Modular Mage.esp`, Corsican Raider had become
`Adventurer's Tunic`, the Einar backpack had become `DD - Einar Wardrobe.esp`. Symptom the user saw:
"it wasn't even switching outfits" — the wheel was equipping items she does not own.
Recovered from `_backups\PrismaOutfitWheel.json.bak-20260822-113521`; the wreck is kept at
`_backups\PrismaOutfitWheel.json.bak-WRECKED-20260823-eslshift`.

**Tooling added 2026-08-23** to `_tools\outfit-wheeler\add_keepers.py`:
- `--snapshot` — writes `outfits.known-good.json` (plugin + localID only, NO rawIDs). This is the
  only load-order-independent record of the outfits and the only thing that survives a break.
  **Re-run it after every deliberate outfit change.**
- `--restore [file]` — rebuilds every outfit's items from the snapshot (default) or from an old
  `PrismaOutfitWheel.json`, recomputing every rawID for the live order. Refuses if a slot's name
  does not match the source.
- `--reindex` — recompute every rawID in place from plugin + localID.
All still dry-run unless `--apply`, and still back up first.

**Why:** the natural assumption is that a load-order change makes outfits fail *loudly* and
recoverably. It does the opposite — it fails silently and then destroys the evidence on save.
**How to apply:** treat the wheel JSON as invalidated by ANY plugin list change. Reindex before
launch, snapshot after every outfit edit. If a break is already saved, do NOT try to repair the live
file — restore from the snapshot or a dated backup.

**2026-08-27 (during the MFO install):** the LIVE overwrite JSON was found MISSING entirely —
vanished some time after the 08-23 recovery, cause unknown, nothing newer than 08-23 in
_backups. The script hard-fails on a missing DATA file (load() runs first), and --restore
cannot run without one either. Fix: seed DATA from the newest structurally-good backup
(bak-20260822-113521), then --reindex --apply (rewrote 77/77 from plugin+localID, also healing
the rawID-0 entries), then --calibrate (77 match / 0 mismatch). Outfit edits made in-game
after 08-23 noon, if any existed, are gone.

Related: [[outfit-wheeler-keep-items]] [[outfit-wheeler-27-wardrobe-esp]]
[[plugin-census-wrong-while-mo2-open]] [[bash-tool-double-backslash-collapse]]
[[mfo-follower-overhaul-install]]

## 2026-08-30 — THE PROFILE TRAP. The tool was reading the wrong load order.

`add_keepers.py` had `PROFILE` **hard-coded to `profiles/DEEZ CS NUTZ`**. The selected profile was
`DEEZ CS NUTZ - PBR`, which carries **10 more active plugins**, so every rawID the 08-27 reindex
wrote was computed against a load order the game never used. Light indices were off by 2 for the
outfit plugins. The wheel loaded, re-resolved, and rewrote the file: **77 items -> 17**, and the 3
outfits with no keepers ("pajama dress", "cozy pj's", "underwear") went to ZERO.

The tell was the rename, not the count: surviving entries kept their localID but their plugin name
moved back exactly 2 light indices — `DD - Vergi jewelry III.esp` 0x824 became
`DD - Vergi jewelry I.esp` 0x824, `Girl's Travel Outfit Recolors.esp` 0xD6B became the Sigrin
armor, `ksssl_dbgc.esp` 0x803 became `SteelheartArmors.esp`. A uniform index delta across unrelated
mods means a load-order mismatch, never per-item corruption.

**`PrismaOutfitWheel.json` lives in `overwrite/`, which is SHARED by all 6 profiles, but a rawID is
only valid for ONE profile's load order.** Switching profiles invalidates the whole file exactly
like adding a plugin does. Reindex after a profile switch, not just after a plugin change.

**FIXED:** `PROFILE` now derives from `selected_profile` in `ModOrganizer.ini` (`_active_profile()`).
Never hard-code it again.

**`--calibrate` is CIRCULAR right after `--restore`/`--reindex`** — both write rawIDs with
`runtime_formid()`, so calibrate then compares that function against itself and always says 0
mismatch. To actually verify the index model, read the plugin lists out of the .ess: the save's own
`plugins` + `light` arrays are the runtime order the session used. On 08-30 that confirmed the model
(OutfitWheeler 247, Vergi I 461, Vergi III 463, KW_SerasArmor 512 — exact match).

## 2026-09-03 - 3.0 resolves plugin+localID FIRST (disassembly-proven, not yet game-proven)

The 3.0 loader (rva 0x56352+) looks the plugin up by name and rebuilds the runtime FormID from its compile
index before ever touching `rawID`, so a light-index shift should no longer scramble outfits by itself. Keep
the `--snapshot` / `--reindex` habit until a launch after a plugin change proves it; `--calibrate` still
reads the file the same way. Details in [[outfit-wheeler-30-update]].
