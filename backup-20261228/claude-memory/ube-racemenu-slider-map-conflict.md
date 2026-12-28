---
name: ube-racemenu-slider-map-conflict
description: UBE races lose all RaceMenu sliders/eyes/lashes/overlays when addon mods re-map them to a vanilla-human slider set; fixed 2026-07-29
metadata: 
  node_type: memory
  type: project
  originSessionId: 1225286a-1b6d-48e1-acb2-2cf81699ccc3
  modified: 2026-07-29T12:01:17.861Z
---

**Symptom:** on a UBE race — chargen looks correct, but after a save→reload the player
loses eyelashes and face overlays, eyes glow, and `showracemenu` shows **no sliders at all**.
Investigated twice before it was pinned (2026-07-25 as "bodypaints don't show", 2026-07-29 in full).

**Root cause.** skee64 reads `meshes\actors\character\FaceGenMorphs\<Plugin>\races.ini` per
plugin **in load order, later wins**. Five mods map the same UBE races:

| Load order | Plugin | maps UBE races to |
|---:|---|---|
| 1262 | `UBE_AllRace.esp` (UBE's own) | `sliders\JohnWick.ini` — **74 KB, correct** |
| 1509 | `ChooeyDintEarsEdit.esp` | `sliders\human.ini` — 2 KB vanilla |
| 1511 | `CuyiAntlersRMIntegration.esp` | `sliders\human.ini` — 2 KB vanilla |
| 1567 | `UBE 2.0 Lashivious Lashes addon.esp` | `sliders\LLfix.ini` — 2 KB |
| 1573 | `LDD_LevisChoice_BeardsForUBE.esp` | `sliders\Human.ini` — 2 KB vanilla ← won |

With a vanilla slider set bound, skee falls back to `NordRace` and **every** morph bind fails:
`RacePartDefaultGen::Accept - Could not bind default morphs for 00UBE_FemaleHead on
00UBE_BretonRace[1] using NordRace. Vertex mismatch (!UBE\Head\femaleHeadCharGen.tri - 11498 |
...\FemaleHeadCharGen.tri - 996)`. Head, mouth, brows and **eyes** all unbound → no sliders,
glowing eyes, no lashes/overlays. Chargen still looks right because RaceMenu renders straight
from the meshes; the reload path goes through the (empty) binding registry, which is why the
break only shows **after** a reload. Read `Documents\My Games\Skyrim Special Edition\SKSE\skee64.log`
— this whole chain is explicit there, and it is the log to check first for any RaceMenu symptom.

**Fix applied 2026-07-29:** mod `Authoria - Fix - UBE RaceMenu Slider Map` (modlist idx 246,
above `Authoria - UBE Patches`). It hosts a `races.ini` + merged `UBE_Merged.ini`
(= JohnWick.ini + the four addons' entries appended to both `[Male]` and `[Female]`) under the
FaceGenMorphs folder of **`Authoria - Master Patch - UBE.esp` (load order 3805)** — an existing
active plugin, deliberately reused so **no new ESP and no mod-index shift** on a live save.
Covers 18 races, including `00UBE_CustomRace01`/`02` which UBE's own races.ini omits.

Two unrelated bugs found alongside: `ChooeyDintEarsEdit` and `CuyiAntlersRMIntegration`
`races.ini` both lack a trailing newline, so their last line (79) fails to parse — RaceMenu's
docs require a blank line at EOF. Not worth fixing while the override wins.

**Why:** this cost two long sessions because nothing survived in memory, and the symptom
misleadingly points at whatever was installed most recently (Helios/MMSF were both wrongly
suspected — the issue predates them).
**How to apply:** any "RaceMenu sliders/overlays/lashes missing" report on this list — read
`skee64.log` for `RacePartDefaultGen` / `ReadRaces` errors BEFORE suspecting new installs, and
check whether anything now loads after 3805 registering UBE races. See
[[authoria-hotfix-delta-backup]] — a hotfix that re-adds those addon mods can reintroduce this.
