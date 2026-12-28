---
name: ied-race-filter-vs-ube-races
description: "IED displays silently never spawn because preset race allow-lists list only vanilla races, and the player is on a UBE race"
metadata: 
  node_type: memory
  type: project
  originSessionId: a9be71a1-1617-41aa-bcf4-8e782a00fd94
  modified: 2026-08-02T11:53:31.249Z
---

The player character (Enora) is race `00UBE_BretonRace` = `005734:UBE_AllRace.esp`, NOT vanilla `BretonRace` (`013741:Skyrim.esm`). Many downloaded IED presets carry a base filter (`bflt.r`) with an `allow` list of only the ~25 vanilla playable/vampire races. Any display carrying that filter is discarded before it ever spawns — no error, no log line, the item just never appears even with the trigger item in inventory.

UBE adds 18 races in `UBE_AllRace.esp` (8 base + 8 vampire + CustomRace01/02); the winner is `Ultimate Body Enhancer - Dirt and Blood.esp`.

**Why:** the symptom looks like a missing mesh or a wrong trigger item, so the natural instinct is to check the model/item FormIDs — which resolve fine. The perfect tell is that displays WITHOUT `bflt` work and displays WITH it don't.

**How to apply:** when an IED display doesn't show, first diff the working vs non-working entries in the profile JSON for a `bflt.r ... allow` block. Confirm the player's race by parsing the `.ess` header (magic `TESV_SAVEGAME`, then hdrSize/version/saveNumber, then wstrings name → level → location → date → **raceEditorId**). Fix by appending the UBE races to every `allow` list — note the profile has separate `f` and `m` copies of each entry, so one entry = two edits. IED encodes FormIDs as `{"id": <lower-24-bit local id decimal>, "plugin": "<file>"}`.

Editing the profile JSON alone does NOT change a running save — IED's live display config lives in the SKSE co-save, so the profile must be re-applied in the in-game IED UI (same trap as [[oes-ng-cosave-authoritative]]). See also [[ube-racemenu-slider-map-conflict]].
