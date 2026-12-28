---
name: oes-automatic-mode-eats-inventory
description: OES NG's Automatic inventory mode physically REMOVES worn armor from the actor's inventory into a hidden virtual stash - the cause of "item vanishes from inventory on outfit switch"
metadata:
  type: project
---

Symptom: a worn item silently LEAVES the player's inventory (not just unequips, not an IED
display issue) when outfits change.

Cause: OES NG has a **Player Inventory Mode** and a separate **NPC Inventory Mode** (MCM,
under "Inventory Management"). Both were set to **Automatic (=1)**. The mod's own menu text
for Automatic reads: "The system will manage inventory by ADDING/REMOVING outfits to the
character's inventory". The DLL backs this with an `ActorVirtualInventoryStash` (a hidden
per-actor armor store) and an `ArmorConflictsWithOutfit` check - so armor that CONFLICTS
with the applied outfit is pulled out of inventory into the stash, not merely unequipped.
`AllowExternalEquipment=false` in its ini also means only OES may EQUIP on tracked actors
(anything may unequip).

Key facts learned:
- The conflict test is slot-based, so changing an item's biped slot changes what OES eats.
- Player and NPC modes are INDEPENDENT - flipping the player to "Immersive" leaves follower
  outfits (Auri/Kaidan/Lucien/Inigo/Remi) on Automatic and untouched.
- Immersive mode = the actor must already HAVE the piece in inventory to wear it; OES then
  stops adding/removing. Cost: a player outfit piece she is not carrying stops rendering.
- OES tracks the PLAYER as `0x14|Skyrim.esm`. Its log names her: "... not found within
  Enora's outfit list, removing current set outfit" - fired 64x in one session, on every
  location change with no outfit assigned.

Diagnostic route that worked (in order, all cheap):
1. mod DLL string dump for inventory verbs -> found the stash + conflict check
2. the mod's UTF-16 translation file -> the authoritative description of each mode
3. the exported settings json -> which mode is actually set
4. the SKSE log -> which actor is being processed and how often

Ruled OUT on evidence, do not re-chase: Outfit Wheeler (its session log had ZERO stash /
retrieve / PerformOutfitSwap lines despite `bAutoStashInactive=1`); SAO's own scripts (they
only EQUIP quivers, never remove; its arrow "remove" script is the pull-arrows-out animation);
a biped-slot collision with her saved wheel outfits (resolved every item in all 11 - they use
slots 31-38, 43, 44, 46, 47, 48, 52, 53, 54, 56, 57, 58, 59, and NOTHING on 60).

TRAP I hit: I read a backpack's slot from the plugin that DEFINES it and announced a wrong
root cause. Always read the load-order WINNER (winner_fields=true) before naming a cause.

FIX (user REJECTED Immersive mode - "I'd have to carry EVERYTHING from each outfit"):
**Remove the player from OES's managed-character list** via MCM -> Remove... -> Enora.
Automatic mode stays on and every follower keeps their outfits; the player loses nothing
because she has NO player outfits in OES at all (all 25 outfits are Auri/Inigo/Kaidan/
Lucien/Remi; her assignment object is empty; today's log did 64 lookups into "Enora's
outfit list" and found nothing every time). She runs her own outfits through Outfit
Wheeler, not OES. Do NOT fix this by importing the on-disk json - see
[[oes-ng-cosave-authoritative]] and the Aug-2 warning that import untracks people.

NOT CAUSED BY THE QUIVER SLOT MOVE. [[oes-permanent-visuals-via-skin]] already recorded on
2026-08-02: "no entry at all for Enora, a 5th tracked actor the log shows being stripped on
a ~2s cadence" - i.e. OES has been stripping the player since three weeks BEFORE the slot
change. Whatever else moved, this did not start with it.

APPLIED 2026-08-22 by direct co-save edit (user said "YOU take me off the list"; game and
MO2 were closed, so the MCM route was unavailable). Every co-save in the CS profile now has
the player assignment removed; followers, all 25 outfits and both Automatic modes untouched.
Backups: `_backups/2026-08-22 - OES player untrack (co-save)`. Method in
[[oes-ng-cosave-authoritative]]. In-game test still pending.

CAVEAT recorded honestly: OES's `actor_virtual_inventory_stashes` field was ABSENT from the
chunk, i.e. empty at save time - so this removes OES from the picture as a clean test rather
than a proven fix. If the quiver still vanishes, OES is exonerated and the next suspect list
must be rebuilt from scratch.

Fix not yet confirmed in game. See [[oes-ng-cosave-authoritative]] (co-save is truth, the json
is only an export) and [[oes-permanent-visuals-via-skin]] (the other fix shape: put must-keep
pieces in EVERY outfit). Related: [[arrow-suite-requiem-integration]]
[[never-override-user-diagnosis]] [[dynamic-wind-overrides-tree-cnam]] (never call a fix
confirmed on file evidence alone).

## 2026-09-05 - "removing current set outfit" is a NO-OP for the player (source-verified)
koukisdevki/SkyrimOutfitEquipmentSystemNG `ArmorAddonOverrideService::setOutfitUsingLocation`: no location or World outfit
-> `setOutfit(g_noOutfitName)`; `RefreshArmorForActor`: `outfit == g_noOutfit` on the player -> EXTRALOG + return (only
untracked NPCs fall back to their default outfit; v1.0.3 "keep what they are wearing"). The AutoOutfitSwitchService thread
(2 s poll) fires it on location/weather/combat/water/swim/sleep/mount changes, so Luna's log shows one line per water
entry/exit - noise, not an outfit change. Luna (new character 09-03) is tracked again in all 18 co-saves
(`0x14|Skyrim.esm`, 21 bytes); a new game always re-adds the player. Untrack only if it ever matters:
`_tools\oes-cosave\oes_cosave.py remove <saves> "0x14|Skyrim.esm" --apply` (dry run verified on 19 files 2026-09-05).
See [[dirt-and-blood-bath-strips-player]].
