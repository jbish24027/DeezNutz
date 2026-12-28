---
name: cnf-women-smp-20261025
description: "2026-10-25: guard-feel cloth physics on all 45 women's Northern Folk dresses the CNF distribution assigns (3BA + UBE, Tekla's Valdres bunad first) INSTALLED into Authoria - SMP Vanilla Coats; 45 UBE ARMAs added in place to the prototype plugin; in-game check owed"
metadata:
  node_type: memory
  type: project
  originSessionId: 540c3861-4159-4417-8b34-597b6f2239d4
  modified: 2026-10-25T11:37:24.411Z
---

Trigger: user walked past Tekla (FALKREATH, 013656:Skyrim.esm - never Markarth) in a static long dress. Her outfit is NOT vanilla: the CNF SkyPatcher layer gives her
`CNFBunadVeldresForest` (Forest Valdres bunad). Only Fralia's Hardanger Black had women's SMP; the 23 Oct "all" fleet was vanilla
women and the 24 Oct Northern Folk pass was men only. User: "build guard-feel SMP for every Northern Folk women's dress ... (3BA + UBE)".

**Done (installed, wins 360/360 in PICTA / HPH / DEEEZ):** 45 dresses x (3BA + UBE) = 90 meshes + 90 .tri + 90 xmls in
`Authoria - SMP Vanilla Coats` (meshes\clothes\MaidenDressesofNorway\... and meshes\!UBE\...; xmls AuthoriaNorthernFolk\CW*.xml).
Pipeline: `_tools\cnf-convert\convert_women_batch.py` (3BA + UBE conversion, ~5 s each) -> `_tools\coat-smp\designs\make_cnf_women_designs.py`
(designs/cnfw/CW<stem>_3|_U.py) -> `skill\scripts\rebuild.py designs\cnfw\CW*.py` -> `retri.py` -> `install_cnfw.py <profiles>`.
UBE records: 45 `AuthCNF_UBE_AA_*` ARMAs (000803-00082F) written IN PLACE into `Authoria - CNF Prototype - UBE.esp` + 45 SkyPatcher
armorAddonsToAdd lines in that mod's ini (backup `_backups\2026-10-25 - CNF women UBE addons`). The 6 UBE women are still out of the
CNF distribution, so nothing wears the UBE lane yet.

**Traps:** housecarl_create on ARMA gendered fields = `WorldModel.Male.File` / `.Female.File`, `Priority.Male`, `WeightSliderEnabled.Female`
(not list Add). An in-place write once failed "Unable to remove the file to be replaced" - transient lock, retry worked. retri.py's
find_tri assumed sources under mods/; it now looks beside a staged source first. New records are allocated in records= order (0x803 + i).

**Thigh leash round (10-25 later):** user saw Tekla's upper skirt fall behind / clip the thighs (lower legs fine). Static
stride_check can't see lag (it scored the same before/after). Fix: builder preset `guard_leash` (guard + GRADE `out1`=1.4 rad on
row 1 so the leash can follow a seated thigh) + design key `thigh_leash=dict(slack=0.15, cos=0.5)` set in make_cnf_women_designs.py
TEMPLATE; 10 leashes per dress on the front/back chains. All 90 rebuilt ALL OK; XML-only change (meshes + .tri identical).
Backups: build_skirt_rig.py / stride_check.py / make_cnf_women_designs.py `.bak-20261025-leash`, designs `cnfw.bak-20261025-leash`.
INSTALLED 07:35 (90 XMLs replaced, backup coat-smp-backups\cnfw-20261025-0735, wins 360/360 in DEEEZ / PICTA / HPH). In-game check owed; if it still lags, raise slack toward 0.25-0.3 or cos.

**How to apply:** a later re-conversion of a CNF women's dress (BodySlide or cnf-convert) is SHADOWED by this mod - rebuild through the
cnfw designs. In-game check on Tekla owed. Related: [[smp-guard-feel-20261023]], [[gore-smp-20261024]], [[cnf-conversion-pipeline-20261022]],
[[ube-arma-order-skypatcher-append]].
