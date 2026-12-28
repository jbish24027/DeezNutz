---
name: reqtificator-254-master-cap
description: "Reqtificator output caps at 254 masters (hit 255 on 2026-08-21 after IFD Lydia). HARD FACT: it has NO before/after comparison - it exports every record a transformer calls Modify() on, so 'values already match' does NOT make a record skip. Relief comes from transformer PRECONDITIONS + RFTI_Exclusions keywords. Fix shipped as 'Authoria - Patch - Reqtificator Masterlist Relief' (893 records, 39 plugins, 255 -> ~212)."
metadata: 
  node_type: memory
  type: project
  originSessionId: 1bcb2901-aac4-42f0-ad1e-5f7b71ffb826
  modified: 2026-08-21T18:15:34.614Z
---

**The cap.** `Requiem for the Indifferent.esp` may name at most 254 masters; over that the Reqtificator
refuses with "Patch export failed! ... references more than 254 masters". Light/ESL flags are irrelevant —
every plugin counts. Hit on 2026-08-21: installing Improved Follower Dialogue - Lydia added exactly one
master (`ImprovedCompanionsBoogaloo.esp`, whose NPCs + weapon the patcher rebalances) → 255.

**The Reqtificator only reads plugins BEFORE its own output.** `GameContext.GetRequiemContext` does
`TakeWhile(mod != "Requiem for the Indifferent.esp")`. So re-running Synthesis (whose output loads after)
can never change the master count, and any relief patch placed below RftI is completely inert.

**HARD FACT, proven from the source tree at `mods\Authoria - Reqtificator and Requiem Tweak\Source\Reqtificator\`:**
there is NO before/after comparison anywhere in the program. `TransformationResult.cs` `UnChanged.Modify()`
deep-copies, runs the action and returns `Modified` unconditionally; `Transformer.cs ProcessCollection`
exports exactly the `Modified` results. The export predicate is "did a transformer CALL Modify", never
"did the record change". Counter-example: `WeaponCriticalDamageScaling` always sets
`Critical.Damage = BasicStats.Damage`; feed the patcher its own output and all 1695 weapons are rewritten
byte-identical. **So never build a relief patch on value-matching.**

**What ACTUALLY makes a record skip** — a transformer precondition failing, or an explicit skip keyword:
- armour rating: `ArmorRatingScaling` fires only when rating <= the type/slot threshold in
  `Reqtificator\Config\Requiem\Reqtificator.conf` (heavy body 74 feet/hands 27 head 35 shield 54;
  light body 62 feet/hands 18 head 26 shield 44). Above it, no fire.
- armour keywords: `ArmorKeywordsFromRules` + `ArmorTypeKeyword` are guarded by `keywords_none` over the
  whole assignable set in `ArmorKeywordAssignments_Requiem.esp.conf`. Already-keyworded = no fire.
  **A Requiem update editing that .conf can silently turn every armour back into a write.**
- containers/doors: `CustomLockpicking` fires only when a script named `REQ_LockpickControl` is absent.
- weapons: value state does NOT protect them. Only the explicit keywords do —
  `AD3B2D` NoDamageRescale + `AD3B2E` NoWeaponReachRescale + `AD3B2F` NoBowSpeedRescale, all three.
- non-idempotent / not simulated: NPC, LeveledNpc, LeveledItem passes (`ActorGlobalPerks`, the FromRules
  transformers, `CustomRacePatching`, `LeveledListMerging`). **The trick does not generalise to actors or
  leveled lists.**
- keywords: `AD3B2B` NoArmorRatingRescale, `AE35A8` NoArmorTypeKeyword, `AD3A4F` DoNotInheritRacialTraits,
  `AE3B83` REQ_KW_AlreadyReqtified, `AD3AEC` REQ_Tempering_Craftsmanship — all defined in Requiem.esp.

**The deployed binary is NOT stock.** `Reqtificator.dll` (md5 21a0e11a94607d68a65c00b3b574e5ee) is the
Authoria tweak build, which adds `Skipped<T,TG>` (its `Modify` returns itself) and `WeaponFullExclusionSkip`
first in the weapon chain. Stock "Requiem 6.0.2 - Unbroken Road Bugfix Pack 2" has neither. If the tweak mod
loses the file conflict, all weapon skips die and ~10 plugins return as masters.

**The shipped fix (2026-08-21).** Mod `houseCARL - Authoria - Patch - Reqtificator Masterlist Relief`,
plugin ESL, 893 records (844 ARMO / 38 WEAP / 8 CONT / 3 DOOR) forwarded VERBATIM from the 07:15 RftI output,
covering 39 plugins nothing else in the output references. Registered in **CS profile only**, as the LAST
plugin before `Requiem for the Indifferent.esp`, group "Authoria - Late Custom Patches". 16 armours also got
`AD3B2B` (5 dint999 hair ribbons were a live bug: next run would have taken them 21.3 → 88.29). Expected
255 → 212. Excluded on purpose: Vindictor + DDV Arcane Fencer (their Authoria patch is newer than the run),
RB's Scout (arrow would double-scale), DynDOLOD (tool output). Record list + rebuild recipe:
`relief-manifest.json` in the mod folder; reasoning in its README.

**Why it is safe:** the patch loads before RftI, so it can never outrank a later winner. Of its 893 records,
486 are won by the RftI output and 407 by plugins after it; none by a plugin before it. Post-run it wins only
the 486, with the output's own values. Staleness fails safe — the plugin just reappears as a master.

**How to apply next time:** measure first with a python parse of the output ESP — classify every master as
override-only / reference-only / both, then keep only masters whose records the patcher will decline to touch.
Never assume a skip; check the transformer's precondition for that record type in the Source tree.

Related: [[ifd-lydia-install-plan]], [[authoria-full-plugin-cap]], [[never-launch-mo2-or-game]],
[[ask-before-batch-load-order-writes]], [[synthesis-worldspace-overrides-all-land]]

**CONFIRMED BY A REAL RUN (2026-08-21 14:17).** The Reqtificator exported SUCCESS. Master count 255 -> **212**
(cap 254, ~42 slots of headroom). Exactly 43 plugins dropped, 1 added (ImprovedCompanionsBoogaloo.esp).
The new output writes ZERO records belonging to the 39 relief plugins. Post-run audit (8 agents, whole item
layer diffed morning-live vs now-live, ~32k records): **zero armour ratings changed, zero weapon damage/value/
weight/reach/speed changed**; the only body changes were 43 additive exclusion keywords, 3 inert keyword
re-orderings, Lydia's axe, and one Synthesis-mediated keyword forward. Shared-record diff of the two outputs:
0 structural, 0 value, 0 flag differences across 60854 records; patcher-injected FormIDs identical, so nothing
in a save repoints. Synthesis ran AFTER the Reqtificator (14:18-14:20) and is correctly ordered.

**WATCHLIST - triggers that silently break this (all fail safe except the first two):**
- Requiem update moving the weapon exclusion keywords -> 30 of 38 weapons rescale a SECOND time; worst case a
  two-hander 792 -> 4752, a bow 360 -> 1440. No error. Check the keywords exist before any post-update run.
- Requiem/bugfix update nudging armour thresholds by as little as +2 -> 170 hoods/wigs re-enter the scaler
  (27.90 -> 110.07). Silent; the build still succeeds. Re-entry counts measured: +1 -> 0, +2 -> 170, +10 -> 184, +50 -> 416.
- A Requiem update ADDING armour keyword rules -> all 844 armours return to the output, count back to exactly
  255, export fails again. Loud (build-time), same failure as this morning.
- Disabling the relief patch -> 526 of 844 armours and 29 of 38 weapons revert to un-Requiemised values
  (rating median 51 -> 8). Rebuilding by re-running the patcher fails at 255. DO NOT DISABLE.
- "Authoria - Reqtificator and Requiem Tweak" must stay ABOVE "Requiem 6.0.2 - Unbroken Road Bugfix Pack 2"
  (it wins both Reqtificator.dll and Requiem.esp). If it loses, weapon skips die: values unchanged, count 212 -> 223.
- FROZEN FOREVER: those 893 records no longer regenerate. Source-mod updates are silently buried for the 486
  the patch wins (Ninirim was updated 2026-08-19 — checked, still older than the snapshot, so clean today).
  MASKED hand patches, editing them now does nothing for those records: Authoria - Reqtificated - Armor Folder
  (214), Patch - RaceMenu UI Misc Requiem (8), Patch - Requiem - Einar Wardrobe and Vergi Bow (8),
  Patch - Missives Worldspace Additions (2), Elmlock - Reqtificated (1).

**PRE-EXISTING problems this surfaced (none caused by the relief work, none fixed):** 20 takuya-hair wigs at
armour rating 500 with ArmorCuirass+ArmorLight on the hair slot (Requiem's best light cuirass is 300) — the
hair mod's own numbers; the Elmlock two-handed sword at 792 damage, a double scale because
Elmlock - Reqtificated.esp hand-set 132 in a field the patcher then multiplied by 6 (Requiem's Daedric
greatsword is 144); a Cyrodiil missive board that lost Requiem's lockpicking script because ParallaxGen
overwrites it. Also unreviewed and unrelated: Synthesis's Z-Floor-Patcher relocates 1846 placed references.

**Non-CS profiles:** the relief mod is CS-only while the output is shared, so the other three profiles have
some of the 893 unpatched — but the output already declares 11/26/26 missing masters there, i.e. they were
already hard-broken before today, and today made that smaller.
