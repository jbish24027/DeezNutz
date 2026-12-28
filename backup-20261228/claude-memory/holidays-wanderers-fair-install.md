---
name: holidays-wanderers-fair-install
description: "Holidays 2.20A1 + The Wanderer's Fair 2.0.1.2 installed 2026-09-30 to all six profiles with a houseCARL Requiem patch; seven SPID lines in five mods carry -SkyrimFairNPC (the fair-freeze fix); Dance.esp unticked; Holidays decorations vs city overhauls is the open phase 2"
metadata:
  node_type: memory
  type: project
  originSessionId: 2e127a4b-2183-4d41-81ca-2d06f08e3320
  modified: 2026-10-14T11:21:37.242Z
---

Ledger: `C:\1. AUTHORIA\MODS-ADDED-20260930-HOLIDAYS-WANDERERS-FAIR.md`; analysis: `PLAN-HOLIDAYS-WANDERERS-FAIR-20260926.md`.

**What landed (all six profiles, enabled):** Holidays (full esp, loads right after WetAndColdSPIDPatch.esp so
every city overhaul, Lux and Northern Roads win its 136 cell overrides), Holidays 4K, Fixed Script, Holidays -x-
Light Placer, the slightly Better Bunting patch (AnimatedRings variant), a 3-line Descriptions addon, The
Wanderer's Fair (full esp after ImperialMail - Bruma.esp), HSF Holiday Dancing, Professional Dancer (Dance.esp
UNTICKED), the single JK Palace of the Kings Holidays patch pulled from JK's Interiors PC 5.29.1 (collection itself
stays 5.28.1), slightly Better Bunting FYX + Festival Rings Animated (above FYX - 3D Solitude SighPost), and
`houseCARL - Authoria - Patch - Holidays and Fair - Requiem` (ESL, 22 overrides: skeleton HealthOffset 150 +
DoesNotBleed, Eorlkar gets the Traits template flag because Holidays ships no facegen for him, 12 costume ARs to 0,
3 Update.esm shrubs at the fair gate disabled). Census after: PBR 244/254 (this batch = +2 full).

**The fair-freeze fix is a third-party edit set — re-check after any update of those five mods:** Stealth
Detection Fixes (3 inis), Brawling - No Hitting Bystanders, Ash Nomad bedroll BOS patch, Simply Order Summons,
Swiftly Order Squad each got `-SkyrimFairNPC` on their every-NPC Spell line. Check/redo/undo with
`_tools\skyrimfair-spid\skyrimfair_spid_patcher.py "C:\1. AUTHORIA\mods" [--dry-run|--undo]` (the author's tool
with an extended target list). Fearsome Fists was deliberately left alone (stat effect, no script).

**Why:** ~120 fair NPCs × a scripted or cloak ability each = Papyrus flood a minute after arrival (author-documented
for SDF; the other four found by scanning every `*_DISTR.ini` for lines with no filter but ActorTypeNPC).

**Also edited:** `GrassControl.ini` Only-pregenerate-world-spaces += SkyrimFairWorld (the fair has NO grass until
the cache is rebuilt; Only-load-from-cache is true); the ParallaxGen copy of `sropefestivalring.nif` moved to
`_backups\2026-09-30 - Holidays and Fair\` so the animated ring shows.

**Still open:** Holidays lanterns/ropes/pumpkins will clip in every rebuilt town (Grand Solitude, Spaghetti's
Windhelm, Riften Expansion, Markarth mods, Whiterun Has Walls, Northern Roads villages, city tree replacers,
CotN) — no patches exist; phase 2 = force decorations on, screenshot, build per-town move/disable patches. The two
ready-made extras are IN (12:02): mwee's Whiterun Circle Trellis Holidays patch (light esp right after the bunting
patch - it carries stale Whiterun CELL bodies, so it must stay in the early slot) and Random Start Date Fix (two loose
scripts above the inn-script fix). When Dance.esp goes live (after a behaviour rebuild) cut its MCM via the MCM Slot Trim
patch — the list sat at 127/128 and Holidays adds one menu. Saturalia's forced snow weather is 2017-vanilla style.

**How to apply:** treat the seven SPID lines as part of the fair; any new mod that hands every NPC a scripted
ability needs the same `-SkyrimFairNPC` word or the fair freezes again. Related: [[mcm-128-slot-ceiling]],
[[authoria-full-plugin-cap]], [[reqtificator-254-master-cap]], [[install-ledgers-2026-08-09]].

**Phase 2 findings 2026-10-13 (user in-game report):** floaters confirmed in Riften (Hall of the Dead), Solitude
(Jala's house / SolitudeRow) and Falkreath ("REALLY bad"); Whiterun and Morthal look fine. Cause: Holidays hangs its
free lanterns (LanternAnim_* / Lantern_Yellow, no rope) in vanilla trees and on vanilla buildings; City Trees,
City of Crossed Daggers, Grand Solitude, Cities of the North - Falkreath and The Archwood changed those. No plugin
overrides any Holidays ref, so the lanterns sit where Holidays put them. Lantern-to-real-tree distance script
(Skyrim.esm parsed directly, houseCARL REFR scans ran out of memory) flags ~164 lanterns within 400 units of a
vanilla tree; Whiterun/Windhelm have none. Tree proximity does NOT explain Falkreath alone (COTN rebuilt the town).
Scripts left in that session's scratchpad: treescan.py, match.py, m2.py.
**Built 2026-10-13:** `Authoria - Patch - Holidays Floating Lanterns.esp` (ESL, mod `houseCARL - Authoria - Patch -
Holidays Floating Lanterns`, right after the Holidays Requiem patch, group Authoria - Reqtificated, all 8 profiles;
backups in `_backups\2026-10-13 - Holidays floating lanterns`). Hides 123 lanterns (disabled + z -30000 + enable
parent removed): Riften 37 + Solitude 12 tree-hung loose lanterns, ALL 74 Falkreath lanterns incl. rope ones. Ropes,
bunting and ground decor untouched. Not yet checked in game. Markarth (MarkarthKeep ~29 near Reach trees) not reported
by the user and left alone.

**10-14 rework (user: Solitude + Riften now GOOD; Markarth floaters + Falkreath bunting/wreath "attached to nothing";
pick "hide floaters, add new").** Same patch, all in session scratchpad `lant\` (inv.py, vanilla_scan.py, supports.py,
classify2.py, mk_plan.py, fk_plan.py, tilt_test.py). Floater test = parse Skyrim.esm refs + OBND, find the vanilla objects
whose yaw-rotated bounds (+48u) hold each decoration, read their WINNERS: trees count as gone on any change (removed /
moved / re-based / Seasons winter swap); buildings only on removed/sunk/moved; water/crag/cliff/rock never hold anything.
Ancient City of Markarth DISABLED the Reach trees -> 61 loose coloured lanterns floated. Hid 112 more (Markarth 68, Falkreath
44 = every rope line + all 14 rope poles + 10 wreaths + 2 banners). ADDED 67 coloured lanterns on Markarth's 9 kept
winter-visible ropes (+ the rope's own enable parent) and 3 NEW gate ropes (`_WetHolidayRopeLine_Falkreath`, scale ~0.73)
strung between COTN's facing BannerAnchor01 rod tips at the Falkreath gates + 24 lanterns, generic switch 0079B9.
**Geometry learned:** Holidays rope SRopefestivalLine01 local ends (37,-37,0)->(521,-517,149), lantern hooks on curve
z=149*t^1.65; ref rotation convention fitted on Solitude: world = Rx(-rx)Ry(-ry)Rz(-rz).(scale*local)+pos (yaw alone =
clockwise). Lantern origin = hook (bounds z -38..6). Backup `_backups\2026-10-14 - Holidays Markarth Falkreath rework`.
Not yet seen in game.

**2026-10-14:** fair updated to 2.0.1.3 and the No Reseat patch rebuilt on it (crowd cap + furniture-height exclusion); the
SPID set is now 14 lines in 13 files (Wet and Cold x2, Sekiro, SAO, IEA, Use Those Blankets added). See [[wanderers-fair-fps-20261014]].

**2026-10-15 map marker:** the fair's marker (FairSiteMapMarker, Tamriel) changed from the Pass icon to **Camp** by a
one-field override added to `Authoria - Patch - Holidays and Fair - Requiem.esp` (patch now carries SkyrimFair.esp as a
master; fair loads before it in all 8 profiles; houseCARL errors sweep clean). NOT visible yet: the Synthesis Worldspace
output (NoStartingMapMarkers patcher, overrides all 139 starting-visible markers and strips Visible) loads in the Outputs
block and still wins the record with Pass. The user must re-run Synthesis (Worldspace group); the patcher then copies the
Camp winner forward. Lesson: ANY map-marker edit in Authoria needs that rerun - see [[synthesis-worldspace-overrides-all-land]].
**Synthesis Worldspace rerun DONE 2026-10-15 03:50 (user):** the rebuilt output no longer touches the fair marker at all -
NoStartingMapMarkers only overrides markers that still start Visible, and the patch copy already had Visible off (it was
written over the old output's winner), so the patch now wins outright: Camp icon, fast-travel allowed, not shown until
discovered (same as before). Verified by conflict tree; MO2 and game were closed.

