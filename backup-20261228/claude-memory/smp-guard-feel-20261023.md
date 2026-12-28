---
name: smp-guard-feel-20261023
description: "2026-10-23: user named the Hold Guard/Militiaman SMP patch (Nexus 195650, already installed) as the target feel for ALL cloth physics incl. men's; 'guard' preset added; pilot = Monk Robes (Eldawyn) men+3BA+UBE installed; women built on finished output meshes, never BodySlide projects"
metadata:
  node_type: memory
  type: project
  originSessionId: 44029392-f6af-4a94-996b-9a0af325bae1
  modified: 2026-10-23T15:53:47.494Z
---

User 10-23: "all, and do northern folk as well. [195650] the physics in this are how most things should behave including mens
outfits - all in output not bodyslide projects". Scope = women's versions of the 39 long clothes (76 meshes without physics),
re-feel the men's coats/robes, and Northern Folk (CNF, owned by the other session; coordinate via SESSION-STATE.md).

**Reference measured:** `mods\Authoria - Hold Guard Armor - HIMBO Fit\meshes\1GuardArmor\HDTGuardArmor.xml` + CuirassFolkM_1:
8 strips x 4 joints ~5 units, mass .2->.12, inertia ~2.7 x m x L^2, damping lin .1->.2 / ang .2->.6, out .4->.3 rad, in ~0,
soft angular springs 2-3, LINEAR springs 50->200 with a little stretch, sprung ring links.

**Toolkit changes (backups `*.bak-20261023-guard`):** smpkit core `chain_default` takes optional llo/lhi/lstiff/ldamp/adamp
(absent = byte-identical old output); skirt builder `PRESETS['guard']` (GRADE top->bottom per row, inertia from each design's
row length) + `graded_rows()`; `links` falls back to the preset's LINKS; stride_check reads GRADE. Coat builder: guard values via vanilla_clothes PHYS_COAT (see below).

**Pilot (installed 11:53, backup coat-smp-backups\GMonkRobes2-guard-pilot-20261023):** `designs\guard_monkrobes2.py` - targets
m (HIMBO), f3 (CBBE 3BA Vanilla Outfits Redone - Prebuilt mesh, legs = Bodyslide Output - 3BA femalebody), fu (Bodyslide
Output - UBE 2.9.10 mesh, legs = Bodyslide Output - UBE femalebody_tangent). All ALL OK; men's mesh byte-identical (XML only);
UBE neck-ring weights kept exactly (scratchpad neck_keep.py). Women's files go into `Authoria - SMP Vanilla Coats` (modlist line
9, outranks the BodySlide outputs) - a later BodySlide build of those outfits is SHADOWED: rebuild through the design.

**FLEET DONE + INSTALLED 12:27 (user: "i already said do ALL")** - backup coat-smp-backups/20261023-1227, 466 files, wins all in PICTA + HPH:
men robes (15, phys='guard' via make_robe_designs) + coats (23, vanilla_clothes PHYS_COAT = guard scaled to 6-unit rows, old kept as
PHYS_COAT_1018); women 74 meshes = `designs\make_women_designs.py` (rules from women_survey.json; OPEN / ONE_SIDE / NO_SLITS / PANELS
/ EXTRA override sets) -> `designs\women\w_*.py`; CNF Hardanger `guard_cnf_hardanger(.py|_m.py)` (shadows the prototype; note in SESSION-STATE).
**BODYTRI bug found:** both builders dropped the BODYTRI link -> since 10-18 the coats ignored HIMBO/OBody morphs. Fixed: builders
carry it (bodytri_of), `_tools/coat-smp/retri.py <designs>` rebuilds each .tri for the new shapes (nearest source point; run AFTER every
rebuild). CCR-sourced coats (farmerrobe, extras, emperor, jarl torso x3) never had a .tri. Residuals: WSmith_U_torso 3 rest contacts 0.13;
WBarkeeper_3_torso duplicate-triangle verify note. Round order: rebuild.py / rebuild_coat.py -> retri.py -> install_stage.py <profiles>. Related: [[smp-vanilla-coats-20261018]]
