---
name: fsmp-bone-default-order-trap
description: "HARD-WON 2026-09-06: in an HDT-SMP/FSMP xml every <bone> declared AFTER a <bone-default> with mass>0 becomes a free dynamic body - a static anchor listed late falls to the ground (Pariah right sleeve sank while the left was fine)"
metadata:
  type: project
---

FSMP reads `<bone-default>` as "defaults for every `<bone>` that follows". Static (kinematic) bones
are simply bones declared before any mass>0 default. When a generator emits several rigs into one
file, the SECOND rig's anchor row lands after the first rig's `<bone-default>` blocks and silently
turns into dynamic bodies with no constraint to the skeleton: they fall under gravity and drag the
cloth to the floor. Symptom is one-sided ("only the right sleeve sinks") because the first rig's
anchors were still early enough.

**How to apply:** emit ALL static/anchor bones of ALL rigs first, then the dynamic rows with their
defaults, then constraints (Helga_Dress.xml is laid out exactly like that). `make_xml_v4.py` now does
this; a checker is trivial: no `_00`/anchor bone may sit after the first `<bone-default>` in the file.
Related: [[magic-pariah-meadowlark-physics-graft]], [[smp-cloaks-groups-and-coverage]].
