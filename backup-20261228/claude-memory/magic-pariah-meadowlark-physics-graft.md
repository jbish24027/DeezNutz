---
name: magic-pariah-meadowlark-physics-graft
description: "Mod 'Magic Pariah - Meadowlark Physics' built 2026-09-03: Magic Pariah Fit (Nexus 155585) skirt re-rigged to Meandering Meadowlark's (181245) skirt physics; what was changed, what the source mods got wrong, and what is still the user's step"
metadata: 
  node_type: memory
  type: project
  originSessionId: 8d6204d3-5065-49b7-8bd8-da1d0615990c
  modified: 2026-09-03T14:30:22.887Z
---

User wanted the look of blickRARRI's old **Magic Pariah Fit** (corset top, knee-length skirt)
with the physics of its successor **Meandering Meadowlark** (floor-length dress). Delivered as
`mods\Magic Pariah - Meadowlark Physics\` (built from the two Nexus archives; neither mod was
installed before). Toolkit and worked example: [[nif-block-rewrite-and-reskin-toolkit]].

**What differs between the two mods:** the hat xml is byte-identical (same physics already);
the MP top has its own sleeve physics; the ONLY real gap was the skirt rig. MM = 12-column x
6-row `sk_*` chain under NPC Pelvis, tuned constraints, leg colliders `CollThigh`/`CollCalves`/
`CollFeet` plus an invisible shader-less per-triangle skirt proxy (`Draft Skirt weight test`).
MP = 8 columns x 5 rows, zero-stiffness constraints, and an xml that names shapes
(`skirt_top`/`skirt_bottom`) that do not exist in the mesh, so its skirt never collided.

**What the graft did:** MM chain rows 1-4 (the MP hem sits at z 38, between rows 3 and 4) +
CollThigh/CollCalves + the proxy cut below z 36 copied into the MP skirt nif; Skirt Lower/Upper
re-skinned by kNN from MM's own skirt layers; partitions set to slot 49 to match the MP skirt
ARMA. Removed from the skirt: the old chain, the rigid `Cube` hip collider, and **`UniButt` — a
full 3BA body shipped inside the slot-49 skirt** (the slot-32 top carries its own body, so
stock MP double-rendered the body). `Magic Pariah.esp` was ESL-compacted in place (FormIDs
0x800-0x807) because of [[authoria-full-plugin-cap]]. MM's xml typos fixed in the new one
(`sk_back6` in the row-4 threshold list, `NPC R Thigh [LThg]`).

**Same run, added on request:** `mods\Burlesque Dress\` (Nexus 171116 v1, already ESL, 19 ARMO /
19 ARMA / 39 COBJ, slots 32 corset·52 skirt·57 bustle·58 sleeves·34·60·35·42·37) and
`mods\Authoria - BodySlide Group - Magic Pariah and Burlesque\` — group "Authoria - Magic Pariah +
Burlesque 3BA", 13 members, ONE per output mesh: Burlesque's two skirt projects write the same
file, only the SMP one is in the group ([[bodyslide-variant-sets-share-output-paths]]). The user
asked ME to run the UBE converter after their BodySlide build (explicit, 2026-09-03) — plugins
verified converter-safe (no leading `meshes\` in any model path).

**Still theirs:** the mod ships BodySlide projects only (like the original) and the load order
is UBE ([[ube-outfit-lane-architecture]]), so the BodySlide build is the user's MO2-hosted step
([[mo2-hosted-tools-are-theirs-to-run]]); the converter run after it is MINE this time, by their
explicit ask (two scoped `--mod` runs, own `--out` folders, then the zero-fill + VirtualGround checks). If they also want Meandering
Meadowlark itself installed, its ESP (FormIDs to 0x182B) needs the same ESL compaction.

**Requiem (same day):** Magic Pariah needed NO patch (already Clothing/AR0/no set keyword). Burlesque got `mods/Authoria - Magic Pariah and Burlesque - Requiem Clothing/Authoria - Burlesque Dress - Requiem Clothing.esp` (ESL, 57 records): iron set keyword stripped from 15 pieces, corsets AR 10->0, convention values, jewelry at Requiem silver-garnet tier, temper recipes -> REQ_DisableRecipe, forge recipes gated Craftsmanship / Advanced Blacksmithing, jewelry inputs silver+garnets. Ledger: `MODS-ADDED-20260903-MAGIC-PARIAH-BURLESQUE.md`.

**Enabled 2026-09-03 (user asked):** all four mod folders registered in all 6 profiles, enabled in the 4 non-Reforged ones; plugins after `KW_SerasArmor.esp` / after `Authoria - Reqtificated - Armor Folder.esp`; script `_tools/requiem-clothing-patch/enable_mods.py` (dry-run default, `--apply`), backups `*.bak-pariah-20260903`. Wheeler reindexed + calibrated 77/0. NOTE: houseCARL's in-place compaction (or the mod-folder creation) had left the 4 folders as DISABLED lines at the TOP of the PBR modlist above Testing_separator - always look for and remove such stray registrations before placing.

**UBE lane done 2026-09-03:** user built the group into `Authoria - Bodyslide Output - UBE`; I ran the converter twice (scoped), outputs `Authoria - UBE Converter Output - Magic Pariah` (4 AAs) and `... - Burlesque` (19 AAs), both registered + enabled in the 4 non-Reforged profiles. The grafted skirt survived BodySlide AND the converter with its full rig. Everything on this task is COMPLETE; nothing pending.

**Tune v2 2026-09-03 (user: top good, sleeves good, skirt too rigid):** Meadowlark's rig numbers are for a heavy floor-length skirt - stiff joints (x -0.03..0.3, y/z +-0.03/0.05, springs 60, damping 0.9, angular damping 1) and thigh weighting through the hip band. v2 = `retune.py` (body/thigh weight fades out z 68->60, chain owns everything below) + make_xml.py joints x -0.25..0.5, y/z +-0.2..0.3, springs 15/10/6, ring springs 20/15/12. Applied to ShapeData + BodySlide-built + !UBE meshes (converter re-run needs the INI moved aside first, trap 3). If still stiff next: drop springs toward 0 like the original MP xml (which had zero stiffness and huge rear freedom) and widen row 4. Feedback loop = one game test per step.

## Tune v3 2026-09-06 (user: "flowier esp. the back, butt pokes through, physics looser + start higher in the back")
Diagnosis from the mesh, not a guess: with v2 the back of the skirt was 45-55% pelvis/spine + ~50% row-1
ANCHOR weight from z 64 up, i.e. static over the whole butt, so the (UBE-jiggling) butt pushed through a
skirt band that could not move; the only colliders were thigh/calf, nothing at the pelvis. v3 =
`build_v3.py --apply` (all 5 nifs, backups `.bak-v2-20260906`) + `make_xml.py --install` (TUNE='v3'):
back hand-over raised (body gone < z71, row1->row2 < z73; front 63/66), NEW per-vertex collider
**CollButt** cut from the SAME lane's top-mesh body (rear hips z 54-78, ~950 spheres, skinned to
pelvis/thighs/NPC L/R Butt, flat Butt nodes created in the !UBE nifs), proxy collides with tag Butt,
joints x -0.45..0.9, springs 6/4/2, rings 12/9/7. Also stripped the converter's placeholder shaders on
the 3 collision shapes in the !UBE nifs (purple-square trap, see [[smp-collision-proxy-shader-purple-square]]).
Hinge is physically the row-1 bone height (z 70.4) - the chain cannot start higher without re-rigging.
CollButt has no .osd slider data: after any BodySlide rebuild + converter run, re-run build_v3.py.
In-game result still unconfirmed by the user. If still stiff: springs -> 0 and widen row 2 first.

## v4 2026-09-06 - Helga-style cloth grids (user: "same cloth feel as the Helga dress skirt; skirt AND sleeves move as one piece")
Helga (Fuse00 `Helga_Dress.xml`, mod `Helga Armor 3BA/UBE`) is the reference the user calls perfect:
14 cols x 9 rows, mass 0.13, bone damping 0.75/0.85, gravity 0.7, hinges with ZERO stiffness and small
angular limits, neighbour tethers +-2 units / +-1 rad with zero stiffness, ~4 bones/vertex over ~2 cols x
~3 rows. "One big piece" = few rows + heavy bones + stiff ring springs. v4 replaced the MM chain outright:
`clothrig.py` (generic grid rig on a cylinder axis + gaussian skinning) + `build_v4.py` (skirt 14x7
`psk_*` under Pelvis; sleeves 8x4 `slvL/R_*` under each Forearm, old sl_a2/sl_b2 weight = mask) +
`make_xml_v4.py` (both skirt xmls, both top xmls). Backups `.bak-v3-20260906`. In-game unconfirmed.
**Hard-won convention check:** NIF Matrix33 as read by nifrw/nifparse (9 floats row-major) IS the true
matrix with v' = R v + T and parent@child composition - proven on Helga's nested rotated bones (raw
composition matched inverse-bind for 4 bones; the transposed reading did not). New bone nodes store
R row-major, bind = (R^T, -R^T T). Helga frame = local x up, y tangent, z outward; mine = x along the
chain, z outward, y = z x x. Reordering the rig later: keep this or the rest pose distorts.
