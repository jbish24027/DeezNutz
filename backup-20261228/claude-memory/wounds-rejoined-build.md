---
name: wounds-rejoined-build
description: Wounds Rejoined hybrid (Simplified fork + restored treatment/per-part infection) — script layer DONE+compiled; record layer + Requiem lanes remaining; full state
metadata: 
  node_type: memory
  type: project
  originSessionId: 1225286a-1b6d-48e1-acb2-2cf81699ccc3
  modified: 2026-08-05T10:41:33.606Z
---

**Goal:** hybrid of "Wounds - Simplified" 0.3 (fork of Wounds 4.0, mod 147567) keeping its cap-5/
notifications/rebalance/cure-potions/Precision layer, PLUS restored original systems the user wants:
treatment items, PER-PART infection, brace/bandage/stitch/cauterize/pack actions. **User explicitly
does NOT want the 22 crafting recipes (COBJ) restored** — vendor/loot only. All restored content must
be Requiem-consistent (requiem-patching router + leveled-list + magic lanes; consumables lane for the
ALCH). Strategy A locked: additive-only on the installed fork (save-safe for Enora; both ESPs share
FormID space — verified `_W_LVLITreatingItems`=00660C in both).

**DONE (2026-07-29):**
- Mod folder `Authoria - Wounds Rejoined` (NOT yet in modlist.txt).
- `Scripts\Source\_W_QuestScript.psc` — Precision variant base + restored: TreatWounds() (both
  original bugs FIXED: NoBrace message missing .Show(); cauterize condition now
  `FindAndRemove(...) < 0` so torch/fire-spell short-circuits before salve consume), brace heal-gate
  (limb breaks rank>=2 refuse heal unbraced), per-part infection (counters via
  _W_ListGlobalInjuriesCutInfection, ability spells via _W_ListInjuriesCutInfection, treatment
  resists Ban15×quality/Pac25/Sti30/Cau50, InfGlobal.Mod(1) on fail, WoundInfectEvent restored),
  bandage decay + dirty notice + cauterize expiry (Rank<3), brace/bandage refunds, Laudanum
  UpdateSpeed branch (_W_KeywordLaud), AddInjury 5-param with None-guarded reset loop (Bruis/Conc
  pass None — their GlobalLists deliberately NOT restored), RemoveInjuries refunds + per-part
  infection strip (also legacy _W_SpellInfection belt-and-braces), RemoveInfections rewritten as
  cure-ALL-parts (fork's _W_EffectCureInfection works unchanged → Cure Infection potion/spell =
  cure-all). Global infection heal-block gate REMOVED. Fork members _W_SpellInfection/_W_KeywordInfection/
  _W_ListInfections kept as properties for save/compat.
- **Compiled OK** → `Scripts\_W_QuestScript.pex` (import_dirs needed:
  `C:\1. AUTHORIA\mods\Skyrim Script Extender (SKSE64)\Scripts\Source` — SKSE fns).
- `Scripts\_W_EffectTreat.pex` + `Source\_W_EffectTreat.psc` staged verbatim from original.
- Original Wounds 4.0 extracted at scratchpad `...\scratchpad\Wounds40\` (esp + full sources).

**STATUS 2026-07-30: BUILD COMPLETE (by Codex) + VERIFIED + DEFECTS FIXED.** Patch
`Wounds - Rejoined.esp` (134 records, ESL-flagged 0x200) now ships from the ENABLED mod
`Authoria - Wounds Rejoined` (modlist idx 152) alongside the merged scripts. 5-agent adversarial
review found the build substantially correct: all 25 must-bind quest properties resolve, all 54 fork
+ 2 Precision properties preserved, formlists in the load-bearing Ban/Cau/Pac/Sti and per-part
orders, infection tier-conditions correctly repointed at the patch's recreated globals, menu button
orders faithful, 0 dangling refs / 0 missing masters.
FIXED BY ME after review: (1) `_W_EffectSpeedCheck` MGEF 00087C shipped VMAD with ZERO properties —
`libs`→015F82:Wounds.esp was missing, so the braced-limb speed recalc silently no-opped (script body
is only `libs.UpdateSpeed()`); re-added matching the original exactly. (2) The ESP existed as a
byte-identical DUPLICATE in the disabled `houseCARL - Wounds - Rejoined` folder; removed (backup
parked in scratchpad) so exactly one copy exists — houseCARL `into=` refuses non-houseCARL folders,
so the edit flow is: stage the esp INTO the houseCARL folder, bulk_apply with
`into="Wounds - Rejoined.esp"`, then move it back and delete the staged copy.
**FOLDER MARKER (2026-08-05):** creating `mods\houseCARL - <PluginBase>\` is NOT enough — houseCARL
refuses "exists but was NOT created by houseCARL (no marker)". It needs a `meta.ini` carrying a
`[houseCARL]` section with `generated=true` + `plugin=<file>.esp` (copy the shape from any existing
houseCARL folder, e.g. `houseCARL - Authoria - Patch - Redcap Sleeping Giant Note`). Then pass the
FOLDER name as `into=` (not the filename) while two copies of the esp exist on disk. Copy back,
hash-verify, delete the staging folder so exactly one copy remains. bulk_apply PRESERVES the ESL
header flag (0x200) and the master list across the rewrite — verified.
LOAD ORDER CALL: `Wounds - Rejoined.esp` sits mid-order at loadorder idx 3707 (after
`Authoria - Patch - Requiem - Wounds.esp`), NOT appended at tail. DELIBERATELY LEFT THERE — it is
ESL so it consumes NO regular mod index (only FE sub-indices of later ESLs shift), it loads after
all 5 masters, it is semantically grouped with the other Wounds/Requiem patches, and the user has
already played+saved since; moving it now would cause a FRESH shift for zero benefit.
SEPARATE FINDING, NOT WOUNDS-RELATED: the mod `my UBE output` was DISABLED (`-my UBE output`) during
that session, dropping `my UBE output.esp` + `my UBE output 2.esp` (both REGULAR ESPs, formerly
indices 230/231) from the order — THAT is the real regular-index shift (-2 for everything after).
Files still on disk (07/21). Unasked-for; flagged to the user, not reverted.

**REQUIEM CONSUMABLE CALIBRATION DONE 2026-07-30** (user: "favor requiem stats"). Live ladders read:
RestoreHealth 20/40/60/80/100 → 500 (Complete "Surpassing"); CurePoison 50; CureDisease 100;
Fortify utility 60/90/120/150, combat 120/160/200. All 7 ALCH now on-ladder, Weight 0.5,
NoAutoCalc (Laudanum keeps Medicine): Laudanum 200→**90** (mid utility; conditional buff w/ regen
drawback), CureCuts 300→**100** (=CureDisease), CureBrok 500→**150** (most severe: 3-day heal,
splint-gated — one band above CureDisease), CureBruis 150→**50** (mildest, 1-day heal =CurePoison),
CureConc **100** / CureInjury **500** (universal cure-all =RestoreHealthComplete) / CureInfection
**100** — all three already on-ladder, unchanged. Keywords left alone (VendorItemPotion; Laudanum
also VendorItemFood = inn-sold tincture, thematic).
KEY DISCOVERY: **`Authoria - Patch - Requiem - Wounds.esp` already existed** and already does Requiem
work on Wounds — ManualCostCalc on `_W_SpellCureInfection`/`_W_SpellCureInjury`, 6 vanilla INGR
overrides (Taproot, TrollFat, MudcrabChitin, MothWingLuna, MountainFlower01Blue/Red), and
REQ_Potion_CureDisease=100. NO overlap with Rejoined's 5 INGR (WispWrappings, FireSalts, MoonSugar,
IceWraithTeeth, DaedraHeart). Rejoined sits at loadorder 3707, DIRECTLY AFTER it (3706) — the
position is correct/deliberate, not an accident.
Remaining known-benign: 2 dead script declarations (_W_ListMsgHealFailInjury/_W_ListMsgHealSuccInjury)
unbound — inherited from the fork, ZERO call sites in the merged script, also unbound in the original
and Precision. Harmless; only fix if a future revision starts using them.

**SPLINT DISPLAY BUG FIXED 2026-08-05.** User reported bracing a broken limb still showed
"Unsupported <limb>" in Active Effects. Cause: the fork stripped the brace system from the SPELLS,
not just the globals — original `_W_SpellBrok{Arm,Leg}{Left,Right}_{0..4}` carry 4 effects
(`[2]` NoSplint gated `GetGlobalValue(<part>Splint) NotEqualTo 1`, `[3]` Splint gated `EqualTo 1`);
the fork's have 3 with ZERO conditions, so Unsupported was unconditional and Splinted unreachable.
The Rejoined patch had recreated the globals + formlists (wiring verified correct end-to-end) but
never re-authored the spells. FIX: 20 SPEL overrides added to `Wounds - Rejoined.esp` (134→154
records, 7→27 SPEL; 31,724→40,100 bytes), 3 ops each — condition onto `Effects[2]`, new
`Effects[3]`, condition onto it. Magnitudes verbatim from original (fork left NoSplint values
untouched, ratios hold): arms `0.05×(rank+1)` (WeaponSpeedMult / LeftWeaponSpeedMultiply),
legs `10×(rank+1)` (SpeedMult). Globals: ArmLeft 000800, LegLeft 000801, ArmRight 000802,
LegRight 000803. All 40 Splint/NoSplint MGEFs were intact and condition-free — additive spell-side
fix only. Head/Torso have NO splint variants by design (script refuses brace on BodyPart 0/1); their
10 spells correctly still win from Wounds.esp. Pre-fix backup: scratchpad
`3168f1d3-.../backup/Wounds - Rejoined.esp.prebrace`.

**OPEN — CUT TREATMENT PAYOFF ALSO STRIPPED (found 2026-08-05, NOT fixed).** Same class of damage on
the cut side, larger: original `_W_SpellCut*_N` carry **13** effects, the live fork's carry **4**
(indices 0-3 only). The 9 dropped ones are the whole treatment-reward layer, all gated on the
Ban/Pac/Sti/Cau globals: `_W_EffectDamageDiseasePoison_Pos` "Treated Wound" (014F05, HideInUI) at
+5/+10 for the two bandage tiers, +15 stitch, +20 cauterize, +30 packing, PLUS cauterize's
side-penalties (DamageWeapLeft 0.01, DamageMagickaStamina 5) and packing's (0.02 / 10). Net effect
in the current build: bandaging/stitching/cauterizing/packing sets its global and gates infection
resist, but gives ZERO reduction of the wound's stat penalties. ~35 spells × 9 effects; touches fork
balance, so awaiting the user's go-ahead.

**REMAINING:**
1. **Records patch** `Wounds - Rejoined.esp` (ESPFE, master Wounds.esp + Requiem.esp): recreate from
   original esp (read values via housecarl_read_plugin_file on scratchpad path): 31 GlobalShorts
   (6 Braced + 20 cut-treatment 4×5 + 5 infection counters), formlists (_W_ListGlobalInjuriesBrok/Cut/
   CutInfection, _W_ListInjuriesCutInfection, _W_ListMisc* incl. Brace/Packing/Cauterize/Torch/Fire —
   read original contents; many point at VANILLA items), messages (~9 treat menus + _W_ListMsgTreatBrok/
   Cut contents + BanDirty), 5 per-part infection SPEL+MGEFs (tiered penalties conditioned on counter
   globals — copy conditions faithfully), Treat Wounds power SPEL+MGEF (_W_EffectTreat attached, VMAD
   libs→_W_Quest), _W_KeywordLaud, 4 MISC (_W_MiscAlcohol FCDF/_W_MiscBandage 55BD/_W_MiscBandageDirty
   55BE/_W_MiscStitching 55BF), ALCH _W_AlchLaudanum 013340 + 4 cure potions 019098/9/B/D, 2 INGR.
   NO COBJ. Then _W_Quest override: VMAD property fill for all new properties + alias/power grant of
   Treat Wounds (original grants via quest — read original _W_Quest record).
2. **Requiem lanes:** consumables (load requiem-consumable-patching; value/weight/keywords per Alchemy
   Redone comparables; user invoked router+LVLI+magic skills — all loaded 2026-07-29), LVLI placement
   ADDITIVE on live winners (fork's vanilla-LVLI overrides are LOSING: LItemPotionRestoreHealth won by
   `Authoria - ATweaks.esp` 5-deep — fork potions likely never spawn; re-place fork's 2 cure potions +
   restored items into Requiem pools, master Requiem.esp, Level=1, tier by repetition; check
   `Authoria - Master Patch - LVLI Merge.esp` contents), magic lane for Treat power/Laudanum MGEF
   (internal abilities mostly skip-with-reason; keywords per comparables).
3. **Wiring:** plugin appended at END like the lash patch (before AMONENB.esp, group Authoria -
   Outputs); mod `Authoria - Wounds Rejoined` into modlist ABOVE Precision mod (its loose scripts must
   WIN over `Wounds - Simplified - Precision` idx 2801 — place near idx ~246 with other Authoria fixes);
   4 profile files per [[mo2-plugingroups-must-be-updated]], no BOM, MO2 closed.
4. **End:** user runs Reqtificator (NEVER run it for them). Test: new injury → Treat Wounds power,
   brace gate, infection tick, cure-all potion. MCM untouched (hash-identical in orig+fork).

**Key facts:** record censuses — original 536 records/14 types, fork 336/13; deletions: 22 COBJ(skip),
4 MISC, 31 GlobalShort, ~44 SPEL, ~42 MGEF, ~32 MESG, ~29 FLST, 2 INGR, Laudanum+4 cure ALCH; fork
adds: _W_AlchCureInjury 01CBE6, _W_AlchCureInfection 01CBEF, CureDisease override, cure tomes in
restoration LVLI overrides, 1 CONT, 2 BOOK, 2 GlobalShort (save-referenced — do not orphan).
Workflow full evidence: `...\tasks\wnebkc9si.output` (scriptdiff complete; recdiff/integ/plan agents
died to session limit — done inline instead).
