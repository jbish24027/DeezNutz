---
name: mfo-follower-overhaul-install
description: "MFO (marth Follower Overhaul) 1.1.4 as of 2026-09-03 (1.0.66 installed 08-27) with conservative INI profile; since 1.1.3 the board's Followers tab has a per-follower on/off checkbox = the per-NPC exclusion that did not exist in 1.0.66; Synthesis git patcher wired with Match versioning"
metadata: 
  node_type: memory
  type: project
  originSessionId: 643a53e5-8b26-4ac8-ac89-3cfa82857b46
  modified: 2026-08-27T17:48:39.415Z
---

MFO = marth Follower Overhaul (Nexus 187445), FFXII gambit system for followers. Installed
2026-08-27: mod `marth Follower Overhaul`, ESL `MFO.esp` after Quick Follower Commands.esp
(group Interface - User Interface), enabled in DEEZ CS NUTZ and DEEZ CS NUTZ - PBR only. Full doc:
`C:\1. AUTHORIA\MODS-ADDED-20260827-MFO.md`. Backup `backups\mfo-install-20260827-131733`.

**HARD-WON — per-NPC exclusion is IMPOSSIBLE outside the in-game board.** Searched the
1.0.68 source exhaustively 2026-08-27 (do NOT redo this):
- NO config key — the DLL parses exactly 84 keys, none an actor list (only FormID-valued
  key is xMerchantPerkID). NO data file except MFO.ini x2 + mfo_items.json. NO Papyrus API
  for gambits (registered natives = MFO_Trade economy bridge only). The AddonManifest is the
  Progression addon's classes/economy globals, unrelated. No keyword/SPID/KID eligibility
  hook. Board presets = roadmap (DESIGN.md 2030), not shipped.
- Eligibility = IsPlayerTeammate + a HARD-COMPILED quirk table (Vilja/Tindra factions,
  Inigo's AV). The one true exclusion is `WaitingForPlayer` AV < -0.5 -> actor invisible to
  MFO — but that AV IS the vanilla wait/hold mechanism (MFO's own DESIGN.md says so), so
  forcing it breaks following. REJECTED, do not revisit.
- Board state lives ONLY in the SKSE co-save = per-playthrough by construction, cannot be
  pre-authored on disk. Co-save injection WOULD work (a pre-existing record makes
  try_emplace skip ApplyDefaultKit forever) but was REJECTED: the .skse is shared with OES,
  whose outfit state is co-save-authoritative — see [[oes-ng-cosave-authoritative]].
- Every tracked follower is AUTO-SEEDED a default kit including "Always -> LootEquipment"
  (`ApplyDefaultKit`, unconditional on record creation). The FAQ's "no rules = untouched" is
  false. A board with BOTH tables empty is RE-SEEDED on load (Serialization.cpp backfill) —
  so a manual exclusion must be ONE "Always -> Wait" per table, never an empty board.

**Therefore the exclusion here is GLOBAL and automatic (7 switches, both INI layers —
`MCM\Settings\MFO.ini` WINS over `SKSE\Plugins\MFO.ini`, edit both or the MCM shows stale):**
`bLogistics=0 bEconomy=0 bAutoRetreat=0 bMagicLoadout=0 bDollsMode=1 bCommandTarget=0
iCastControl=0`. With these, MFO cannot touch anyone's gear, inventory, outfit, appearance,
targeting or casting — so Serana/Ashe/all are hands-off from the first frame of a new game
with no board edits and no per-save step. Protects SDA outfit lock, Ashe AVR gear, Kaidan
scalp, OES, UBE lanes. Only surviving default rule: drink own potion below 30% (harmless).
Opt-in later = MCM Cast control + Commanded targeting ON (restart), and THEN the per-follower
Always->Wait for the fragile ones.

**Hotkeys:** board = the "Field Orders" LESSER POWER, not a key. Focus-fire key defaulted to
DIK 43 (backslash) which COLLIDES with Campfire's hotkey_build_campfire (43) in "Authoria -
MCM and INI Settings\SKSE\Plugins\CampfireData\Profile1.json" — and MFO does NOT swallow the
keypress, so both fire. Rebound to iFocusKey = 26 ('[', verified free across all readable
configs + overwrite). INI-ONLY, no MCM entry. Taken nearby: 27 ']' (Dirt and Blood wash
followers + tent pitcher), 12/13 '-'/'=' (Optimal Potion Hotkey, ENB KeyEditor), 21 (Helmet
Toggle). Dev keys 39 ';' / 40 ''' are gated off.

**Synthesis patcher:** git patcher `MFO.Synthesis` added LAST in group "Authoria - Output -
Synthesis Gameplay" (repo marthofdoom/MFO, project installer\MFO.Synthesis\MFO.Synthesis.csproj,
main pinned 5cf5f2c). MUST use MutagenVersionType/SynthesisVersionType **Match** — the profile's
manual pins (Mutagen 0.53.1/Synthesis 0.35.5) are older than MFO's required 0.54.2/0.36.5.
It writes ONLY `SKSE\Plugins\MFO\mfo_items.json` (catalog schema 1, matches 1.0.66 DLL), zero
records. Group is not named "MFO" — a Synthesis group named MFO would output MFO.esp and
shadow the real plugin (author-documented trap). Re-run Synthesis after load-order changes to
refresh the catalog. `MFO.sln` exists on repo root as of 08-27 (the shipped README claims it's
missing — fixed upstream after the README was written).

**Why:** next MFO update or exclusion request must not rediscover the no-blacklist fact or
re-break the conservative profile.
**How to apply:** exclusions happen on the in-game board, never in config; keep the four
kill-switches off unless the user asks; check MCM registration after first launch (~126/128
slots, see [[mcm-128-slot-ceiling]]).

Related: [[serana-hood-spam-and-outfit-lock]] [[ashe-visual-replacer-swap]]
[[wheeler-rawids-die-on-esl-change]] [[oes-automatic-mode-eats-inventory]]
[[ube-outfit-lane-architecture]] [[mo2-plugingroups-must-be-updated]]

**UPDATE 2026-09-03 - 1.1.4 installed** (doc `MODS-ADDED-20260903-BLACKREACH-HEARTH-PADBORN.md`). The 7-switch
posture + iFocusKey=26 carried into both new ini layers; NEW `bHmsRedistribute` (class-shaped HMS growth) set 0
for the same hands-off reason; upstream defaults fRapportRate 2.0 / fBatchLinger 1.5 adopted; six 1.0.66 MCM
keys upstream dropped were not re-added. The 495 KB Synthesis catalog kept (schema 1 unchanged). **1.1.3 added a
per-follower checkbox on the board's Followers tab** - unchecking it makes MFO leave that follower entirely
alone, so the "exclusion is IMPOSSIBLE outside the board" search above is now moot for new versions (it is still
an in-game, per-save board action). `bSharedGrowth` is a dead key in the 1.1.4 DLL. Pending check after the
user's first session: `MFO.log` `[hms]` lines - a "fixed-stat grant" line means unique followers' stats still get
touched despite bHmsRedistribute=0.

**Synthesis patcher check 2026-09-03:** upstream's `installer/MFO.Synthesis` has not changed since commit 3d4bced (2026-08-12); the pinned 5cf5f2c already carries that code, Catalog.cs at main and at the pin both write schema 1 with the same five arrays (potions/ammo/jewelry/soulgems/exclude) and fields, and the 1.1.4 DLL logs the identical `[catalog] loaded ...` line. Catalog rows are plugin-name + local-ID keyed, so plugin adds/moves do not invalidate them. The 08-28 catalog (78 potions, 298 ammo, 1017 jewelry, 99 soul gems, 1691 exclusions) stays valid; the pin stays as is.

**PROVEN 2026-09-07 (source + binary + 3-lens verification) - MFO STRIPS FOLLOWERS' SIGNATURE WEAPONS AND
HANDS THEM TO THE PLAYER. Not logistics, not equip-to-cast - those two were wrong turns, each disproven by the
next session's log.** Symptom: Kaidan's Nodachi / Ashe's Crucible's Tear in the player's inventory, follower
bare-handed or re-armed with pack junk; log line `[heal] <ref> excluded '<weapon>' -> <sub>, returned-to-player 1x`.
Mechanism: `native/Logistics.cpp` `HealExcludedWeapon()`, called from `ServiceFollower()` every 5 s per follower
out of combat ABOVE the bLogistics gate, NO ini switch on the path; guard fires on `Catalog::IsExcluded(id)` =
every quest/unique weapon in the Synthesis catalogue = every custom follower's signature weapon. Written for
invisible CREATURE weapons; the IsExcluded half is the oversight (everywhere else - IsStockGear, shed, loot,
economy, KeepHeadClear - that predicate means KEEP). Only `mfoEnabled=false` (board -> Followers tab -> MFO
checkbox, per save) stops it. Unchanged v1.1.3 -> v2.0.1 -> HEAD 2026-09-06. Upstream report text is in
`_tools\mfo-heal-patch\README.md`.

**FIX APPLIED 2026-09-07: `_tools\mfo-heal-patch\patch_heal.py`** - 2 bytes at file off 0x9E79F (RVA 0x9F39F)
`75 18`->`90 90`, heal becomes creature-only. Pinned to the upstream 1.1.4 CI artifact (sha 286e2452..., matches
`releases/v1.1.4/MANIFEST.txt`); refuses anything else. **Run `--check` after EVERY MFO update** (same ritual as
Outfit Wheeler / DynamicSnow). Stock backup only in `_tools\mfo-heal-patch\backup\` - the
`_backups\2026-09-03` MFO.dll is an OLDER build, not a revert source. Doc: `MFO-HEAL-PATCH-20260907.md`.

**bLogistics is 0 for a SECOND, independent reason:** the default "Always -> Loot Equipment" gambit scores the
follower's held gear while SKIPPING excluded weapons (`Logistics_Loot.cpp:722`), so a signature-blade wielder
reads as unarmed and loots/equips any corpse 2H in place. Keep it off unless the user asks.

**Save-forensics note:** NPC ACHR inventories parse by brute-forcing the inventory-block offset
(scratch `npcinv.py` pattern: scan every offset for a well-formed list); parse_player's prologue is player-only.
A negative count in an NPC's inventory list = removed relative to the base record (Ashe's Tear showed -1).

**2026-09-08 - MFO.log as a probe:** `[sense]` lines are emitted only while `f->IsInCombat()` (Scheduler.cpp), `foes=` = live non-lost targets of the follower's combat group, `confidence` = 0.6*hp+0.2*st+0.2*mg (x0.9-0.135*foes in combat, floor 0.15). Used to prove Ashe stayed in combat with 0 foes for 5 min while down - see [[essential-stay-down-bleedout-deadlock]].
