---
name: animated-carriage-update-20261012
description: "2026-10-12 carriage overhaul (all 8 profiles): Animated Carriage 1.2.1 (ESM now ESL, 31 Solstheim records RENUMBERED), Additional Route 1.6.4 + Terrain Fit patch (2170 markers on OUR ground + bridge decks), Carriage Stops + ACTYE, Skyking via Over-Outputs mesh mod; stop fixes written 10-12 12:20"
metadata:
  node_type: memory
  type: project
  originSessionId: 7b213a74-5dbb-466e-845a-b77c408e90d7
  modified: 2026-10-18T10:45:47.021Z
---

**Built 2026-10-12, all 8 profiles.** Plan/ledger: `C:\1. AUTHORIA\CARRIAGE-UPDATE-PLAN-20261012.md`. Backup of every touched file:
`C:\1. AUTHORIA\_backups\2026-10-12 - carriage update\`. Scripts: session scratchpad `tools\` + copies in `_tools\carriages\`.

- **Animated Carriage 1.1.0 -> 1.2.1** (9 files replaced; the folder never carried the carriage/horse meshes, Witcher mod does).
  1.2.1 ESL-flags the ESM and moved 31 Solstheim records 0x105D7-0x105F5 -> 0xE5D-0xE7B. Remapped in place by EditorID
  (`remap.py`): `Authoria - Reqtificated - Animated Carriages.esp` (7 overrides + 2 refs) and `Authoria - PG Output\PG_1.esp` (1).
  Any future regenerated file is fine; any OLD backup of those two is stale.
- **Routes:** Additional Route 1.6.4 (2 ESPFE) + compat patches GG Markarth Outskirts NR + JKs Solitude. The 2024 NR fork was NOT
  installed (misses 1.6.1-1.6.4 fixes). `Authoria - Patch - Animated Carriage Routes - Terrain Fit.esp` (houseCARL folder, ESL):
  NR-fork xy+height-above-ground where links/base match, ground = our final LAND (Synthesis Worldspace winner), bridges by raycast
  against real bridge meshes (convention: REFR rotation clockwise, Rz(-z)Ry(-y)Rx(-x); SSE BSTriShape positions always float32).
  9 points lifted onto newer decks (Another Riverwood Bridge, NR stone bridges, JK Solitude). 11 ACLine junction refs forwarded from
  ACAR 0 (branch links the old `... NR - No Additional Routes.esp` patch hid). Cell/world headers forwarded from the last NON-output
  toucher (houseCARL first copied Occlusion.esp - never ship that).
- **Stops:** Carriage Stops of Skyrim 1.9 + Animated Carriages Take You Everywhere 2.2.2 (its zxAC_CartSciprt.pex IS the 1.2.1 API).
  ACTYE spawns the approach carriage ~1020 units away and drives it straight at the BENCH'S z to 200 in front of it - bench z must
  sit on our ground; a slide along the bench's long axis keeps the path valid. `Authoria - Patch - Animated Carriage - Witcher x ACTYE.esp`
  = ACTYE VMAD + Witcher AlternateTextures on the 16 carts.
- **DONE 12:20 (after the user closed MO2/game):** applied `stop_ops.json` (17 ops: Riverwood bench slide -75 off Ivy's brazier, Riften
  bench +175 out of a JK wall end, Ivarstead whole stop +225 off Thuldor walls, height fixes Markarth/Dragon Bridge road/Pale) into
  the Terrain Fit patch; 6 new cell headers re-forwarded from non-output sources; light flag kept; 2187 positions re-verified; 0 missing masters; full slots CS 242 / PBR 244 / PICTA 245 / PICTA EXP 245 / DEEEZ 232.
- **Skyking:** 2K + parallax meshes. `Authoria - Skyking Carriages - Over Outputs` in the old wood-fix slot (above PG outputs, every
  profile) = Skyking meshes + PG dup paths + the 11 Animated Carriage meshes with Skyking material blocks byte-copied
  (`skyking_ac.py`). Supersedes [[carriage-pbr-wood-fix]] (disabled, kept). If the horses change, rebuild from the new meshes.
  Skyking beats Ruins Clutter Improved's carriage meshes and HFs Wagon Wheel by choice.

**Why:** the user asked for this "SO CAREFULLY": match the world's patching, Skyking look, horses may change later.
**How to apply:** after any update to AC / ACAR / ACTYE / CSOS rerun the dependent scans (refs.py, fitplan.py) before trusting the
Terrain Fit patch; a new landscape or bridge mod on a route means rebuilding the fit. Related: [[master-dependent-scan-and-verify]],
[[stale-override-type-mismatch-after-base-update]], [[nothing-below-flat-maps-and-outputs]].

**2026-10-15 bridge crowns FIXED (user screenshot ScreenShot342: horse belly-deep in Another Riverwood Bridge).**
Cause: the 10-12 deck fit took the surface nearest the author's z / lowest above it, which on a humped bridge with an
underside is the beam, not the planks. A facing-aware re-audit (`_tools\carriages\bridge-crowns-20261015\`, README) of
all 133 raised markers found 4 real cases: Riverwood (ARB span, hump -167..+75, marker 109 under), Markarth outskirts
(Lux Via hump bridge 0.8 scale, 132-155 under), road west of Rorikstead (Lux Via ViaBridge01 CotN, 120 under), Windhelm
(Lux Via CotN bridge; the NR fork had lowered the markers onto NR's bridge, 89-126 under). The Solitude flag was vanilla
SBridge01, which JK's Solitude Outskirts leaves INITIALLY DISABLED - always read the bridge ref's flags before fitting to it.
Written 10-15 ~16:30 into the Terrain Fit patch (backup `_backups\2026-10-15 - carriage bridge crowns`): 9 heights +
3 NEW crown markers 000800/000801 (Markarth) and 000802 (Rorikstead) spliced into the link chains; light flag kept,
0 dangling, 0 missing masters. Sized residual: sink <= 14 everywhere. In-game check owed; the user's own screenshot of
the Riverwood crossing is the test. Mechanics: zxAC_RqBaseScript moves the cart with TranslateToRef marker to marker
(straight chord, marker rotation = cart pitch), so a convex hump needs a marker near the crown, heights alone cannot do it.
Lux Via's Windhelm dockside gallows stands on the route at marker 966 (noted, not touched).
**Rule for the next fit:** fit to the TOP upward-facing non-roof surface, confirm the ref is enabled, then sample the chord
between markers and add a crown marker where the sag exceeds ~10.

**2026-10-18 Snazzy carts added to the Over-Outputs folder (user screenshot: bleached-white cart at Whiterun stables).**
Snazzy Diverse Carriages BOS-swaps the stable carts (CFTO's Whiterun cart, random CartFurnStatic01 swaps) to its own
GM_cartfurnstatic01A-D meshes, which never had Skyking: hold woods + Snazzy's old atlas, and the PG output made that wood
env-mapped complex material = white wood beside PBR clutter. `_tools\carriages\snazzy_skyking.py` grafts the Skyking
materials onto the cart body by shape name (22 meshes from the JS Knapsacks Patch + 8 PG dup paths = 30 new files, all
profiles, nothing overwritten). In-game check owed. Clutter on those carts is now non-PBR (source meshes, not PG copies).
If Snazzy or its JS Knapsacks patch updates, rerun the script.

**2026-10-22 shine off:** the Skyking EnvMap wood read bleached white under CS dynamic cubemaps (user screenshot).
`_tools\carriages\shine_off.py` set 753 Skyking-wood shaders in the Over Outputs mod to Default. Re-run it after ANY rebuild with
skyking_ac_sc.py / snazzy_skyking.py. Wind: DynamicWind fMinWindStrength restored 0.12 -> 0.2 the same day (user OK).

**2026-10-25 Whiterun stables cart pinned (user screenshot: clutter clipping the cart).** Ref FE065809 = City Trees
`RU_CityTreesSE_WhiterunStables.esl` 000809, a vanilla CartPassengerSTATIC dressed with ~25 crates/sacks/straw for its flat bed;
Snazzy BOS randomly swapped it to GM_CartPassengerSTATIC_C (bench seats). New mod `Authoria - Snazzy Carriages - Whiterun Stables
Cart Pin` (one BOS [References] line back to 0xC7D3E~Skyrim.esm), enabled in all 9 profiles just above Snazzy BOS; modlist backups in
`_backups\2026-10-25 - stables cart pin`. In-game check owed. Other City Trees dressed carts may need the same pin.
