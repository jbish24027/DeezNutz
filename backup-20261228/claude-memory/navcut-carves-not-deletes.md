---
name: navcut-carves-not-deletes
description: "HARD-WON: an L_NAVCUT box CARVES the region it covers; it does NOT delete whole navmesh triangles - proven from 311 vanilla boxes"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 2414245f-266c-4af3-9ed3-5c21dde4bad3
  modified: 2026-08-28T08:36:48.578Z
---

**Skyrim runtime navmesh cutting CARVES the covered region. It does NOT delete whole
triangles.** Proven empirically 2026-08-28 by scanning every L_NAVCUT REFR in Skyrim.esm
against the navmeshes in the same cell:

- 311 vanilla navcut boxes overlap a navmesh.
- Median `box_area / area of the triangles it touches` = **0.58**; p10 = 0.12.
- 21% of boxes cover under a quarter of what they touch.
- Boxes sit **wholly inside one triangle** with ratios as low as **0.005** (an 11,854
  sq-unit box inside a 2,462,427 sq-unit triangle, cell 0001FA4C).

A 0.5% box cannot be intended to delete the whole triangle — Bethesda sizes navcut boxes
to the OBJECT, not to the navmesh. Corroborated by Hearthfire, where wing walls carve the
navmesh tight against the wall instead of blowing holes in it.

**Design consequences.** To sever a route you must cover the **whole shared edge** between
the two regions, with overhang past both endpoints — a strip laid along the wall. A box
tucked inside one triangle carves a hole in the middle and severs nothing. Conversely a
strip that straddles an edge does NOT orphan whatever lies beyond, because it removes only
a band, not the neighbouring triangles.

**Do not model a cut as "delete triangle N."** I did, twice, and both designs it produced
were wrong (see [[imperial-mail-install-plan]]). Model it as a region carve, then test the
result by **shortest-path distance**, not connectivity — with a second opening present,
connectivity stays intact whether or not the cut worked, and only path length shows it.
Method that works: sample every triangle on a ~6-unit grid, drop the samples inside the
box, link surviving samples within ~9 units, run Dijkstra between the two places that
matter, and compare against the uncut distance.

Technique details (record layout, XPRM half-extents, the L_NAVCUT layer index) live in
[[imperial-mail-install-plan]].

Related: [[master-dependent-scan-and-verify]], [[never-override-user-diagnosis]].
