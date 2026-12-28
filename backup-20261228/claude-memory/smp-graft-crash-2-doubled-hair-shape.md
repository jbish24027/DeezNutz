---
name: smp-graft-crash-2-doubled-hair-shape
description: "HEAD-LOAD CRASH CLASS = a bake with TWO physics-skinned full copies of the hair on the same bones: 10-15 guard template AND 10-16 05:30 Fralia (KS-style graft, hair + HL companion) died in the same engine loop (ID 24836 -> 69166, garbage bone pointer); 2026-10-16 scan found 31 more, PARKED 10-16 ~06:50 to _staging\smp-grafts-parked-20261016-doubled-shape (62 files, hash-verified, rescan clean, FSMP logLevel back to 0); CONFIRMED FIXED 2026-10-17 (user: 'fixed', Whiterun entry loads); 3,354 single-copy bakes with >8 bones load fine; how the FMD/8-bone machinery works"
metadata:
  node_type: memory
  type: project
  originSessionId: 8714b13a-8cba-4f6e-a284-eaf1cd40c73c
  modified: 2026-10-17T00:00:00.000Z
---

**Crash:** `crash-2026-10-15-17-44-30.log`, 18 min in, Whiterun. Worker thread (QueuedHead) building the head of a
spawned "Whiterun Guard" whose face is the Requiem look template `REQ_LookTemplate_EncGuardImperialM04MaleNordCommander`
(0AA8D7:Skyrim.esm, True Sons of Skyrim Refined bake, grafted VHR hair01 into BOTH `0Hair3` and the author's
duplicate `0HairHL`). Fault in `SkyrimSE.exe+0CEC83E` (ID 69166 = BSFixedString assign) called from ID 24836's loop.

**What the engine does (decrypted 1.6.1170, `_tools\smp-coverage` s16-s20 scripts, oracle-verified):**
- ID 24736-chain: 13092 -> 24731 (`npc->faceNPC ? faceNPC : npc`, global flag, then) -> 24727 (loads the facegen
  nif, per head part finds the geometry by EditorID (vtable +0x150), attaches FMD) -> 24836 at the end.
- ID 24836 = walk the head tree; for every geometry with a `BSFaceGenModelExtraData` ("FMD", 0x60 bytes, 8
  BSFixedString bone slots at +0x20): `for i < skinData->numBones: fmd->bones[i] = skinInstance->bones[i]->name`
  via 0x42E7E0 (`this+0x20+i*8`, NO bounds check). FSMP 3.5 patches this (its DLL holds dword 24836): the count is
  capped at 8 - the crash registers showed RBP=8 for a 9-bone shape, so the cap IS active on 1.6.1170.
- The crash read bone index 2 (RDI=2): `skinInstance->bones[2]` pointed into skin-partition index data
  (0x000B000A00090008 = uint16 8,9,10,11), i.e. the bone table of that shape was already bad right after load.
- `SMP-NPC crash fix.dll` (jg1) loads fine, resolves IDs itself from versionlib; its .rdata holds ID 13092.

**Correlation that decided the action:** of 4,545 installed grafts, 4,491 carry ONE physics hair shape (like the
CK+SMP-FaceGen bakes, e.g. Farengar's), 49 are KS grafts (hair + HL companion + VirtualHead, s15-covered), and
exactly 5 are True Sons bakes where the graft duplicated the SMP hair into the author's `0HairHL` copy on the same
bones (Markus, Eorlund Gray-Mane, Hunroor, Jurgen Windcaller, the guard template). The crash hit one of the 5.
Parked those 5 files to `_staging\smp-grafts-parked-20261015-doubled-shape\` (they fall back to the static
True Sons bake). FSMP `logLevel` raised 0 -> 3 in `Authoria - MCM and INI Settings` configs.xml
(`.bak-loglevel-20261015`) so the next session logs facegen/bone errors; drop it back after the test.

**Not yet known:** whether ANY graft visibly moves in game - the user has not reported hair movement; the 10-14,
10-15 and 10-16 sessions all ended in a graft crash (10-14 Fralia = FSMP model-bones class, 10-15/10-16 = this).
2026-10-17: the user reported 'fixed' after the 31 were parked - Whiterun loads again. Movement still unreported; ask.

**How to apply:** never put two physics-skinned copies of a hair on one head in a facegen; if a bake has the
author's HL duplicate, graft the hair once and leave/empty the duplicate. hairgraft's `keep_bake_alpha` duplicate
path must be disabled or changed to an empty shape. Related: [[smp-hair-facegen-graft-tool]],
[[fsmp-facegen-model-bones-must-match-graft]], [[crash-work-token-budget]].

**2026-10-16 05:30 crash (`crash-2026-10-16-05-30-10.log`, 45 min in, entering Whiterun):** SAME fault as 10-15 -
`SkyrimSE.exe+0CEC83E` (69166 BSFixedString assign) inside 24836's loop, RBP=8 (cap), RDI=3, R8=0x3F26800000000002 =
bone pointer 3 of `BloomWomenFrailaVaporMH` (Fralia, 00013B9C) pointing into raw mesh data, right after load, before
FSMP touches anything (hdtSMP64.log at logLevel 3 has NO entry for her - the crash is upstream of FSMP, so logLevel 3
cannot see this class; drop it back to 0). Fralia's bake = KS-style graft: `BloomWomenFrailaVaporMH` 19,185 verts / 10
bones + `BloomOrcWomenGorzaVaporHL` 19,185 verts / same 10 bones (KS "HL" files are FULL duplicates of the hair, not a
hairline strip) + VirtualHead. That is the same shape class as the 10-15 guard template (`0Hair3` + `0HairHL`, both
3,936 verts on 9 bones, RDI=2). The 10-15 pass wrongly classed KS grafts as safe ("s15-covered"); s15 only fixes the
FSMP model-bones crash (10-14), not this engine one.

**Scan 2026-10-16 (`scratchpad\scan_double_phys.py`, 29 s over all 4,541 bakes; copy at
`_staging\smp-grafts-physics-shape-scan-20261016.csv`):** 4,510 bakes carry ONE physics-skinned hair shape (3,354 of them
with >8 bones - so >8 bones alone is NOT the trigger, those have loaded for three sessions); 31 carry two (Afanna Eddici:
three - hair + HL + scalp). All 31 are VirtualHead/KS-style grafts: Cuyima 3DNPC (Shelur, Ingarte, Tellevi, Baroness x3,
Keldi), Gaia/BasicWenches (Steffi, Hilla, Lynea, Saliah, Gisli, Lisette, Eydis, Hilund), PAN (Varona, Cindiri, Fanari,
Bujold, two Requiem vampire look templates), Bloom (Fralia, Uglarz, Dinya, Frida, Inge), Irileth, Nenya, Ulliss, Afanna,
a Val Serano pirate. Names + files: `_staging\smp-grafts-doubled-hair-20261016.txt`. STATUS: PARKED 2026-10-16 ~06:50 (user's choice, MO2 and game verified closed): all 31 nifs + their 31 per-NPC
xmls moved to `_staging\smp-grafts-parked-20261016-doubled-shape\` (README lists NPC | file | shapes), sha256 equal before/after,
rescan with `_tools\smp-coverage\s21_scan_double_phys.py` = 4,510 bakes, zero with two physics shapes. FSMP `logLevel` set back
3 -> 0 in `Authoria - MCM and INI Settings` configs.xml (byte edit). The s15 model twins for these NPCs were left in place (a
static 2-bone bake only reads FMD slots 0-1). In-game check DONE 2026-10-17: user reported 'fixed' - entering Whiterun (Fralia's market) no longer crashes with the
4,510 single-copy grafts installed. This closes the crash class for the installed set; hair movement is still unreported.

**Fix options:** (a) park the 31 like the 10-15 five (NPCs fall back to their static bakes); (b) regraft them with the HL
companion left as the original static HL shape or emptied, so the bake holds exactly one physics copy - hairgraft's
companion/HL duplicate path must not produce a second physics-skinned copy. Either way, walk past Fralia in the Whiterun
market to confirm. All three graft crashes (10-14 FSMP, 10-15, 10-16) were doubled bakes.
