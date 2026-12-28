---
name: cpfc-ini-parser-and-lotd-merge
description: "Crafting Pulls Resources From Containers (135613): ini read once at launch so ini changes are save-safe; parser strips ALL spaces so plugins with spaces in the name can never be permalinked; LotD ini (137693) installed 2026-09-06 as a MERGE keeping Range=500/IgnoreOwnership=false"
metadata: 
  node_type: memory
  type: project
  originSessionId: 1219caee-be82-4f89-bac3-ae65ba08449c
  modified: 2026-09-06T16:54:10.936Z
---

**Save safety:** the DLL parses `SKSE\Plugins\CraftingPullFromContainers.ini` once at SKSE kDataLoaded (before any
save loads) and registers no serialization. Any ini change applies to every existing save on the next launch.
Source: github.com/JerryYOJ/CraftingPullFromContainer-SKSE (matches the 1.1.1 DLL strings).

**Parser trap (proven in the DLL's own log 2026-09-06):** `Ini.hpp` `filterData` deletes every space and tab from a
line BEFORE splitting key/value, so `0x6363F7~Kaidan - Immersive Features.esp` becomes
`Kaidan-ImmersiveFeatures.esp` and `LookupFormID` fails (`permaLinksCount:0`). The user's in-game AddLink of the Kaidan
tent chest (2026-08-02) never worked and cannot work while that plugin name has spaces. Only space-free plugin names
(`LegacyoftheDragonborn.esm`) can be permalinked. Also: text-mode streams, so CRLF is fine; a trailing comma only logs
one error line; comments (`;`) anywhere survive the DLL's AddLink write-back.

**Ownership:** `CheckRef` applies `IsAnOwner(player, useFaction=true, requiresOwner=false) || IgnoreOwnership` to
permalinks too. The LotD Safehouse / Gallery Library / Hall of Heroes cells are owned by PlayerFaction and the
`Utility Cell - LOTD` (DBMQA) is unowned, so `IgnoreOwnership=false` works for all 20 Legacy links. The shipped LotD ini's
`Range=1` + `IgnoreOwnership=true` is the author's choice, not a requirement.

**Installed state (2026-09-06):** mod `Crafting Pulls Resources From Containers - LotD ini` directly above the base mod
in all six profiles, modlist.txt only. Its ini = base defaults (Range=500, IgnoreOwnership=false,
IncludeMerchantChest=false) + the dead Kaidan link + the 20 LotD links. Ledger `MODS-ADDED-20260906-CPFC-LOTD-INI.md`,
backups `_backups\2026-09-06 - CPFC LotD ini\`.

**Player-home refs scan (2026-09-06):** `_tools\home-containers\scan_home_containers.py` walks every active plugin
in 3 s and lists every CONT reference in every player-house cell (LocTypePlayerHouse location or PlayerFaction/Player
cell owner) with persistence, ownership, enable-parent, category and the space-in-plugin-name check; outputs
`permalinks_candidates.txt` (2653 linkable), `permalinks_recommended.txt` (821 chests/furniture in the real homes,
461 persistent / 360 temporary) and `home_containers_report.md`. A permalink to a TEMPORARY ref is silently skipped
(`LookupByID` returns null when the cell is unloaded), so vanilla/CC/mod home chests need a persistence override
patch (REFR override, flag 0x400, persistent children group; overrides only = save-safe) before they work away from
home. Unlinkable because of spaces: Mirele Tower, Talos' Tease, Riftweald/Black-Briar (Snazzy), Kaidan's tent,
Gray Fox Cowl homes, Kynesby, SRC shack. Decision pending from the user (which homes, patch yes/no).
`list_playerhouse_chests.py` (same folder) lists every reference of the vanilla safe chest base `PlayerHouseChest`
(000F3923) load-order-wide: 127 refs; the real-home linkable ones are Breezehome 0F3922 (temp) / 10EB84 / HF 004265,
Honeyside 0D721E (temp), Vlindrel 077CAB (temp), Hjerim 0DF5AC (temp), Proudspire 09DA07 (temp), Lakeview 00309E,
Windstad 01205B, Heljarchen 016E04 (HF ones persistent), Autumnwatch 3 (temp), White Pine Lodge 9 (temp). Verified
against the user's in-game console screenshots (09DA07, 0D721E). Hearthfire's `BYOHHouseUtilityCell` holds 40
PlayerHouseChest refs that are NOT player storage. USSEP's file name has spaces, so even its added chests are unlinkable.

**How to apply:** on a 137693 update, re-merge (keep the three settings, swap the Legacy list). Never install the shipped
ini verbatim over the base mod: it silently turns off nearby-container pulling. Related: [[install-ledgers-2026-08-09]],
[[mo2-files-are-crlf-sed-flattens-them]].
