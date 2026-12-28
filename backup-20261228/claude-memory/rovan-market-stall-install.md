---
name: rovan-market-stall-install
description: "Rovan's Market Stall (Nexus 190200) - 1.2.1 on 2026-09-03, 1.3.1 on 09-05, 1.4.1 on 09-06, all 6 profiles. Every version ships 7 dirty vanilla overrides (incl. a MOVED Civil War siege trigger) -> drop CELL+WRLD. Since 1.4.x the author's own FormIDs are light-range (kept as shipped, no compaction) but his voice files were named for the OLD INFO IDs (silent barks) -> rename by response text. Requiem patch = GLOB RMS_PriceMultiplier 1.75->1.0 + recompiled InventoryScript (Speech curve mirrors Requiem fBarter 4->3, in BOTH 1.4.1 price paths) + the Market Stall Bag (ALCH 0x801) standing in for the author's craftable kit (recipe suppressed): one use starts placement, E/R/Shout locks in, one bag per stall, up to 5, returned on cancel/fail/pack-up/recall"
metadata: 
  node_type: memory
  type: project
  originSessionId: 9e19a996-fdff-426d-ac0d-0d47a7c9853a
  modified: 2026-09-06T09:04:26.853Z
---

Write-ups: `C:\1. AUTHORIA\MODS-ADDED-20260903-ROVAN-MARKET-STALL.md` (1.2.1), `...20260905-ROVAN-MARKET-STALL-131.md`
(1.3.1), `...20260906-ROVAN-MARKET-STALL-141.md` (1.4.1, current). Backups: `_backups\2026-09-0X - Rovan Market Stall...\`
per version (shipped ESP + SEQ, decompiled-<ver>, roundtrip-<ver>, the whole pre-update mod + patch folders). Profile files
were never touched by any update (same folder names, same plugin names).

- **Every shipped ESP is dirty**: README claims no vanilla cell edits; 1.2.1, 1.3.1 AND 1.4.1 override Tamriel WRLD,
  WhiterunExterior01, a Bethesda test cell and 4 REFRs. Two are REAL edits nothing else touches:
  `CWSiegeAttackTrigge6Whiterun` (0009B95E) dragged ~265 units with altered script properties, a CWThreatTrigger
  (000745B6) nudged 5 units. Fix = drop the CELL + WRLD top-level groups byte-level in Python (`scratchpad` clean script;
  fix the HEDR record count: records + groups kept).
- **FormIDs**: 1.2.1/1.3.1 shipped sub-0x800 IDs (header 1.71) -> houseCARL in-place compaction (carries voice + SEQ).
  1.4.x ships 0x803-0x84E already light -> KEEP the author's IDs, no compaction. Current: `RMS_PriceMultiplier` 0x82F,
  `RMS_MasterQuest` 0x803, kit MISC 0x84B, recipe COBJ 0x84C, recall-confirm MESG 0x84E, INFOs 0x841/0x842/0x843. Always
  re-resolve by EditorID. Masters Skyrim.esm + Update.esm (unused, kept).
- **Voice trap 1.4.x**: the author renumbered but shipped the bark .fuz under the OLD IDs (46/47/48). Map by INFO response
  text ("A pleasure doing business." = purchased, "Let's see what they have here..." = browsing, "A bit too rich for my
  blood." = rejected) and rename `RMS_Master_RMS_Topic_Custo_000008xx_1.fuz` in all 20 voice-type folders. Check this on
  every update: archive names vs. INFO FormIDs.
- **Requiem patch** `houseCARL - Authoria - Patch - Rovan Market Stall - Requiem` (light; folder outranks the mod in
  all 6 so its .pex files win). 5 records: GLOB 0x82F override 1.0; MGEF 0x800 `Authoria_RMS_BagEffect` (Script
  archetype, MasterQuest -> 000803:RovanMarketStall.esp); ALCH 0x801 `Authoria_RMS_StallBag` (knapsack, weight 15, value 0,
  no keywords); COBJ 0x84C override with WorkbenchKeyword removed (kit recipe hidden); MESG 0x84E button "Confirm Recall &
  Return Bag". I4 json: `misc_camping` icon / "Market Stall" label. Patch ESP FormID moves were done by byte edit
  (override FormID + VMAD property dword), the two new overrides via housecarl_set_field into= the patch.
- **1.4.x deployment (author)**: craftable kit dropped from the inventory -> `StartPlacementFromItemDrop()` ->
  `StartPlacementMode()` (ghost outline follows the player) -> `OnKeyDown` E/R/Shout -> `LockInPlacement()` -> MESG
  Build/Cancel -> `ConfirmPlacement()`/`ExecuteStallBuild()` (5 slot arrays) or `CancelPlacement()` (kit refund). Pack-up =
  `DisassembleSlot(i)`; recall = `EmergencyRecallSlot(i)` from the Enterprise Vault menu (ledger button "View Statistics",
  author's mapping); no recall power exists any more. Player alias script strips the legacy powers by name.
- **Bag = the kit**: `Authoria_RMS_BagEffectScript`: in placement mode -> `LockInPlacement()` + `GiveStallBag()`
  (second bag returned); follower-target mode -> refund; >=5 stalls or no slot -> author's message + refund;
  `!ValidateDeployment()` -> refund; else close the menu (Disable/EnablePlayerControls abMenu, the author's own trick) and
  `StartPlacementMode()`. Controller (1.4.1 decompile + edits): helpers `GetStallBag`/`GiveStallBag(abSilent=true)`
  (bag via `GetFormFromFile(0x801, patch)`, no new QUST property; 80 bound properties unchanged); every
  `AddItem(RMS_StallKit...)` (9 sites) -> `GiveStallBag()` (pack-up/recall non-silent); kit wording -> bag wording.
  NOTHING auto-granted (user 2026-09-03: "i don't want bag auto populating in inventory. I'll grab it with searchui").
- **Pricing 1.4.1**: price = (value + enchant power + tempering bonus) x (mult + Speech bonus) x hold (0.85-1.15) x
  tiered rep (1.0/1.05/1.1/1.15/1.2 at 0/25/50/75/100). The Speech block exists TWICE (CalculateRetailPrice AND
  SellOneItem) - edit both: `baseMult x min(Speech,100)/100 x 0.3333` (shipped: flat Speech/100 x 0.75). With mult 1.0:
  Whiterun rep 0 pays 105/117/133% at Speech 15/50/100; Solitude rep 100 tops at 184%. Shipped would be 186-345%.
- **Compile recipe** (order matters): import_dirs = patch `Source\Scripts` FIRST, then `_backups\...\decompiled-1.4.1`,
  then `mods\Skyrim Script Extender (SKSE64)\Scripts\Source`, then `mods\PowerofThree's Papyrus Extender\Source\scripts`;
  output_dir = the patch folder root. Restore `= None` on `CalculateRetailPrice(form, actor TenderActor)` or nothing
  compiles ([[decompiled-scripts-drop-parameter-defaults]]). Round-trip decompile differs only in declaration order,
  comments, and the baked default. Generate the sources with a Python script (string replacements with count asserts on
  the decompile) - a Bash heredoc of the Papyrus text failed on quoting.
- houseCARL decompile/compile drop NEW mod folders into `mods\` (`houseCARL - <patch_name>`): move them to `_backups`
  and delete the folder the same session ([[stale-duplicate-output-mod-trap]]). They are not written to modlist.txt.
- Script quirks left alone (author's design): `PlacementGhostShader` never bound (outline has no shader); customer picker
  has no race/hostility check; tender fallback; gold is conjured; `rvn_*` contraband properties never bound.
- Placement: plugin after `COINMerchantExchange.esp` (Gameplay - Early Loaders); mod folder next to `Trade and Barter`;
  patch after `Authoria - Patch - Mirele Price.esp`; patch folder next to `houseCARL - Authoria - Patch - Requiem -
  Warm Drinks`.

**Why:** the moved siege trigger would silently break the Whiterun Civil War stage; the voice files are keyed by INFO
FormID so a renumber without a rename mutes every bark; the bag is the user's requested UX and must track whatever
deploy mechanic the author ships (power twice in 1.3, kit drop + E in 1.4) or it can never place a stall.
**How to apply:** on any update: back up both folders, decompile all shipped scripts to `_backups`, walk the new
plugin (records, INFO texts, MESG texts for "kit"/"power" wording), re-drop CELL/WRLD, copy assets, check voice names,
re-resolve by EditorID, repoint the patch (GLOB FormID, MGEF property, COBJ/MESG overrides), re-diff the controller +
inventory decompiles against the previous decompile before re-applying the edits, recompile, decompile back and diff,
check_errors + validate_scripts + census. Related: [[batch-add-update-20260903]], [[compact-plugin-renumbers-by-type-group]],
[[decompiled-scripts-drop-parameter-defaults]], [[authoria-full-plugin-cap]], [[mgef-script-needs-script-archetype]],
[[plugin-census-wrong-while-mo2-open]].
