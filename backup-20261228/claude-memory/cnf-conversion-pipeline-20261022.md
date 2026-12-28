---
name: cnf-conversion-pipeline-20261022
description: "Northern Folk -> 3BA/UBE/HIMBO without BodySlide or the UBE converter: _tools\\cnf-convert pipeline (conform, skin cull, weights, .tri morphs, DayOnly 3BA->UBE field, robe-smp rig); prototype Hardanger black built 10-22, in-game check owed"
metadata:
  node_type: memory
  type: project
  originSessionId: 179dbbb9-d7d4-4bcb-90f6-d54e14db8b09
  modified: 2026-10-22T15:43:53.716Z
---

Built 2026-10-22 on the user's OK ("one outfit done fully"): mod `Authoria - Northern Folk Prototype - Hardanger Black`
+ `Authoria - CNF Prototype - UBE.esp` (ESL, after CNFDistribution.esp), PICTA + HPH. State: `_tools\northern-folk-conversion-plan\SESSION-STATE.md`.

Pipeline `_tools\cnf-convert` (BodySlide and the UBE converter are the user's tools, so outputs are built directly):
- `convert_f3ba.py <src _1> <out> <tri path> [f3ba|mhimbo]`: BodySlide's own Vanilla To CBBE / HIMBO VAL conversion
  references move the garment; 3BA/HIMBO skin kept only near the CNF author's skin piece; weights from the body; every
  body slider -> `.tri` (PIRT format) + BODYTRI; _0/_1 at '- Zeroed Sliders -' (hidden sliders at project defaults).
- `convert_ube.py`: DayOnly's 3BA->UBE move learned from 965 3BA/UBE pairs (`build_ube_field.py` -> ube_field_vox.npz);
  in-game UBE body `!UBE\Body\femalebody_tangent` is the zero shape.
- `rig_dress.py`: robe-smp cloth rig (see [[robe-smp-black-necromancer-20261018]]); positions unchanged so .tri stays valid.
- Checks: `render.py`, `poke.py`, `morphcheck.py`.

**SMP collision HARD:** two per-vertex shapes NEVER collide in HDT-SMP/FSMP - one side must be a per-triangle-shape
(Helga: skirt per-triangle margin 0.2 penetration -0.3 vs per-vertex leg collider margin 0.8; robe-smp 22 Oct: leg tube
per-triangle vs per-vertex cloth). User saw "skirt swishing through legs" on 10-22 v2. Legs under a skirt stay
(user: "legs should stay but have collision like Helga").
**v3 FAILED too (user 10-22: "skirt basically the same"):** triangle LEG tube vs point skirt still passed through.
Use Helga's direction exactly: legs = per-VERTEX (margin ~0.8-1.2), skirt = per-TRIANGLE margin 0.2 penetration -0.3
(skirt faces outward), no weight filter on the skirt. v4 = rig_dress.helga_collision(); in-game check owed.
The shared robe builder (_toolsobe-smp\make_xml.py, black/necromancer robes) still writes the v3 direction.

**Traps found:** CNF meshes hide offsets in the shape transform OR in every skin-to-bone transform (knitted boots sat at
z -120 raw) - always compute rest positions as sum w * (bone global @ skin-to-bone @ v) (`bslib.bind_pose`); use the
MALE skeleton for _m meshes. Writing paths via shell heredocs/sed collapses `\1`/`\r` in Windows paths - use chr(92).

Related: [[ube-outfit-lane-architecture]], [[mo2-hosted-tools-are-theirs-to-run]], [[fix-list-20261022-findings]].
