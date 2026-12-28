---
name: smp-prisoner-and-ap-start-dress-20261031
description: "10-31 SMP: prisoner clothes women+men and the Alternate Perspective start dress (= Common Clothing Expanded Dress2 via Haberdashery, NOT vanilla farm02) built + installed AZURITE; long-skirt gap = mod-swapped meshes"
metadata:
  type: project
---

User 10-31: "smp not on prisoner rags, or dress on player in start ... any long skirt to be smp".

- **Start dress:** Alternate Perspective (APMQ101.psc) equips ClothesFarmClothes02 (0209A6 = REQ_Cloth_Farm_Body_2). Its
  armature is swapped by `Authoria - Haberdashery.esp` to Common Clothing Expanded `0CCE_Tunic2AA` -> `0CCE\f\Dress\0CCE_Dress2`
  (UBE: `!UBE\0CCE\...`, ARMA UBED_000005 in UBE Master Patch). So the 10-23 Farm02 dressB physics never showed on the player.
- Women's farm 01/03/04 already have SMP from "Somewhere in Between - Farm clothes 0x SMP" (xml under meshes\clothes\farmclothes0x).
- Built with `_tools\coat-smp\designs\make_prisoner_designs.py` (reuses make_women_designs plan(); inputs prisoner_*/cce_* todo +
  survey json made by women_survey.py; cce_todo.py / farm_women_todo.py pick winners in AZURITE). Designs: women\w_wprisoner_*,
  robe_mprisoner_h_* (men: trousers = pants comp; rags = open-sides slit_max_hw 170, only belt rope ends move), women\w_wccedress2_*.
- Installed with `_tools\coat-smp\install_prisoner.py [women|men|dress] <profiles>` (rebuild.py --install refuses: stale Hardanger
  _0 in stage/m older than installed - leave it). 30 new files in Authoria - SMP Vanilla Coats, all win in AZURITE. Untested in game.
- Generator traps: floor skirts need 7 row_margins + ground_z; plan() counts trousers with between == 3 as skirt.
- **Gap for "any long skirt":** the 10-23 women pass only covered vanilla paths paired with men's designs; mod-swapped meshes
  (Haberdashery -> CCE, other replacers) were never swept. Sweep offered 10-31.
Related: [[smp-vanilla-coats-20261018]], [[smp-guard-feel-20261023]].

**Long-skirt sweep 10-31:** `_tools\coat-smp\skirt_sweep.py <housecarl ARMA female-model dump> <out>` (slots 32/49/52-54, AZURITE
loose winners, skips meshes with the HDT tag, flags cloth spanning/between the legs; long = hem z < 45). Result
`designs\skirt_sweep.json` + grouped `designs\skirt_sweep_items.csv`: 832 items = 390 clothes (164 undistributed Northern Folk dresses,
40 Kids in Nirn children's), 382 armour (plate/mail skirts mostly), 56 creatures/other. All 174 meshes we already built still win
with SMP in AZURITE. 462 BSA-only paths not read. User to choose which groups to build.

**Mod-outfit build (user picked "Mod outfits" 10-31):** `designs\sweep_todo.py` -> sweep_todo.json (154 items / 262 lane meshes,
6 batches of 30 items; no creatures, Northern Folk, children; needs _0+_1) -> women_survey.py -> `designs\make_sweep_designs.py
[--fresh] <batch>` (women\sweep\w_ws###_<U|3>_*.py + index.json; NO_SLITS / SKIP sets inside) -> rebuild.py (list from index) ->
**retri.py <designs>** (REQUIRED: builder splits shapes, the body-morph .tri must be rebuilt) -> `install_prisoner.py sweepN <profile>`
(copies nif _0/_1 + xml + the staged BODYTRI .tri, skips unchanged). Batch 1 DONE 10-31: 46 meshes ALL OK, 184 files win in AZURITE.
Skipped: Synod robe S022 (build loses triangles), Kha apprentice S026 (_0/_1 point counts differ), 3 items with no skirt (pants/fur).
Bug fixed: xml path must be 'Sweep\' + name (single backslash). Batches 2-6 owed. Prisoner/dress .tri also rebuilt + installed.
**Batches 2-6 DONE 10-31:** 61 more meshes installed (241 files, all win AZURITE) -> sweep total 107 meshes. Pose-sheet review found
~31 sweep hits are NOT skirts (trousers/tights/leggings/shorts/bodysuits/leg armour) -> NOT_SKIRT set in make_sweep_designs.py; the
sweep heuristic over-counts trousers. install_prisoner.py sweepN installs only designs whose latest verify log has no FAIL.
Held back (owed if user wants): 4 robes with 0.02 rest contacts even at leg_margin 0.25 (commonrobe02/03, extravagantrobe01, robe of
the lich, 3BA only), Asuras 3BA, Sera thigh guard, Nini upper/lower/dress pieces (S115, S122, S123, S126, S133, S134, S140, S141, S143U),
Sheogorath outfit + DBM patron tunics (no islands below the cut). Untested in game.
