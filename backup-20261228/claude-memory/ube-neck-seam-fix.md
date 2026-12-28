---
name: ube-neck-seam-fix
description: UBE neck seam = weight PIN + double-sided head + frozen tri neck edge + (10-25) NPC heads BAKED AT RUNTIME WEIGHT - the Oct NPC regression was the GMS body-weights SkyPatcher ini (heads exported at weight 100); fix = bake_weight.py, CONFIRMED in game 10-29; recovery kit in _tools/ube-neck-pin
metadata: 
  node_type: memory
  type: project
  originSessionId: 5e1047d0-0af7-4956-b8a9-e0821adb4625
  modified: 2026-11-13T11:32:00.989Z
---
**2026-10-25 ROOT CAUSE OF THE OCT NPC NECK REGRESSION = RUNTIME WEIGHT (read this first).** `Authoria - GMS Faces - Body
Weights` (SkyPatcher npc ini, 22 Oct) gives the 24 GMS women their pre-GMS weights (Carlotta + Njada 0, Alva 10, Endarie/Sybille/
Taarie/Aela 20, Viola/Iona/Frea/Camilla/Illia/Danica 50, Orla 60, Sapphire/Senna/Saadia 70, Mjoll 75, Borgakh 77, Hilund/Ghorza 80,
Ria 90). GMS had set them all to 100 because its FaceGen heads were exported at the weight-100 shape. The UBE body ring moves 0.85
units between `_1` and `_0`; only the head tri's `SkinnyMorph` follows it and the game never applies that morph to a baked NPC head.
MEASURED (scratchpad weight_gap.py, rebuildable from bake_weight.py): every GMS head sits 0.85 x (1 - w/100) off the runtime ring
(Carlotta 0.91); OriSeranaUBE (50) and UBE Lydia (79) were exported at weight and measure 0.000 - the earlier 'Lydia/Serana
0.10-0.13 ring gap' line below was WRONG (it compared them to the `_1` body). The plain winner reads Weight 100; ONLY
housecarl_records source={overlay: skypatcher, state: post} shows the runtime weight -> read NPC fields through the post overlay.
Everything from 10-23/10-24 (double-sided, ring match, glue, expression freeze) was chasing a weight-100 comparison; the 10-24
'UBE ARMA order' theory for Carlotta is dead ([[ube-arma-order-skypatcher-append]]).
FIX = `_tools/ube-neck-pin/bake_weight.py <backup> <list> --apply` (README has the list format): bakes SkinnyMorph x (1 - w/100 -
already-baked fraction) into each facegen head, rotates the moved verts' stored normals + tangents by the geometric change (median
3 deg, max 16), gates: ring at weight < 0.01, 0 flips, edges x0.72..x1.32, byte diff confined to those verts, re-parse. Pristine
copies + manifest.json in `_backups/2026-10-25 - UBE facegen weight bake`; idempotent (recomputed from pristine; re-run after a
weight change, a facegen regen of a UBE woman, or a UBE tri update; heads already at weight are skipped). 10-25 08:05: APPLIED - 22 heads
written (0 held), live == staged bytes, dry re-run reports every one 'already at weight'. The list used is saved as heads.txt in the backup
dir (re-run = same command with that list, --apply). CONFIRMED IN GAME 10-29 by the user (checked Carlotta, Njada, Saadia: 'good').
OBody CLEARED as a second neck mover (10-25, scratchpad obody_ring/obody_skirt, rebuildable): the 8 presets the OBODY Distro
config assigns to every 00UBE_* race (Becky, UBE_Kpop, Izzie, 029-YI-TABURETKA, Lazarus, Frau Peach, 022/023-YI-ALICE) move no
ring vert (only SkinnyMorph 0.91 / NeckSize__HEAD> 0.75 / UpperChestHeight__HEAD> 0.35 move the ring and none of them use those)
and leave the head skirt's depth in the body unchanged (+0.24 max outside before and after = the known race-head skirt offset).
11-13 RE-CONFIRMED for Frau Peach when the user asked to "add neck fix to the preset": all 83 seam verts move 0.000 (control:
NeckSize__HEAD> 0.71, SkinnyMorph 0.91 with the same script). A preset is only slider values - the neck fixes are mesh-level
and already sit under every preset. User meant FOR THE PLAYER: her RaceMenu body morphs (overwrite\...\CharGen\Presets\bish -
better.jslot) + Frau Peach via OBody, summed = seam 0.000 too. Player gets a preset only through the in-game OBody menu
(preset key, nothing in crosshair). ALL OF THAT WAS THE WRONG READ: "preset" = RACEMENU .jslot presets, "my fix" = the user's
bish*.jslot presets (overwrite + Authoria - RaceMenu Preset - Bish Base). User: seam on every other preset, none on bish.
MEASURED difference: bish = weight 100 + zero head sculpt in the neck column; others = weight 0-75 (Frau Peach 21; body
SkinnyMorph is neck-only, 1583 verts, so weight barely changes the body) and/or sculpt moving the seam (Sofiya 1.2, Joola 0.75).
FIX 11-13 = `_tools/ube-neck-pin/preset_neck_fix.py <backup> --apply`: weight -> 100 + sculpt frozen (z<=114.5, ramp 116.25, jaw
gate) on 36 of 62 UBE jslots (Racemenu Presets - UBE, YI HUB, Anita, Yuki-ra); skips bis*; recomputes from pristine in
`_backups/2026-11-13 - RaceMenu preset neck fix` (idempotent). Re-run after installing new UBE RaceMenu presets. In-game check owed.
LESSON: "preset" + "my player" = RaceMenu jslot first, not BodySlide/OBody xml; compare against the user's own bish presets.
TRIP .tri (BodySlide, 'PIRT' v1) layout: u16 version, then shapes straight away: u8 len+name, u16 nmorphs, per morph u8 len+name,
f32 mult, u16 count, count x (u16 idx, i16 x,y,z); the winning UBE body TRIP is the 2.9.10 output while the nif is the older build.

**CURRENT STATE (2026-08-21) - read this first, the rest is history.**
BLIND SPOT (found 2026-08-21, Corsican crop top): `measure_pin.py` only measures Head weight — a
body whose neck ring is bound to the WRONG bone (crop top: R UpperArm, after its bone table grew
by 10 genital bones) reads "PINNED" while swinging with the arm. Pair the verdict with a packed
bone-index diff against the base body ([[corsican-croptop-firstperson-fix]]).
The working fix is a skin-weight pin (Head bone weight -> 0 at Z<=112.5, smoothstep to full by 116.25,
mass to Spine2) baked into every UBE body / body copy / neck-adjacent shape, mirrored on the head.
**Any BodySlide rebuild writes raw weights and strips it.** 2026-08-21 07:03 the user rebuilt the base
body (zeroed, shape unchanged) -> 483 ring verts back to Head 0.21 -> neck gap. Their diagnosis was
exactly right; confirmed by measurement vs the male body pinned 07-31 (same mesh, Head 0 on the ring).
Re-pinned same day with `_tools/ube-neck-pin/pin_files.py` (scoped copy of pin_fixed, same algorithm),
result byte-verified (weights only) and profile-identical to the male body; raw-rebuild backup in
`backups/bodypin4-rebuild-20260821`. In-game confirm pending.
**The recovery kit lives PERMANENTLY in `C:/1. AUTHORIA/_tools/ube-neck-pin/` (README.md inside):**
measure_pin.py (read-only verdict) -> pin_files.py <backup-dir> <nifs> -> verify_pin.py <backup-dir>.
All the old scripts (pin_fixed, clearance_pass, weight_copy, free_jaw, freeze_skirt, forensic*) were
rescued from the Recycle Bin ($R25H334 = the _superseded-uniques vault, $RJWN38L = neckbib5) - the
scratchpad copies this memory used to point at were GONE. Never park recovery scripts in a scratchpad again.
**Known unpinned (installed after the 07-31 pass, never swept):** Vindicator `VA_Leotard_0/1`
(own body copy, Head 0.21 on the ring) + `VA_Cuirass` (max 0.03); any other UBE outfit installed
after 2026-08-01 (Ninirim converter output etc.) is in the same state. Offered as a follow-up sweep
once the user confirms the body in game. Arcane Fencer = male/HIMBO, irrelevant. Collars/harness/
backpack carry no Head bone.


**What happened:** diagnosed the UBE neck gap (video 11:54), applied a two-part mesh fix,
and it made the seam WORSE (video 13:20, user: "you used up almost all of my tokens making
it fucking worse"). Fully rolled back same day — all 1569 files restored byte-identical from
`C:\1. AUTHORIA\backups\neckweld-20260730\` (hash-verified). Meshes/tris are now EXACTLY the
pre-session state.

**The fatal wrong assumption:** I treated the head as weight-static and "welded" every UBE
body/outfit `_0` neck band to the `_1` shape (plus tapered all TRIP `.tri` morph deltas in the
band). But **UBE's head follows body weight**: `!UBE\Head\FemaleHead.tri` (FaceGen expression
tri) contains a **`SkinnyMorph`** — the same morph whose small=100 default differentiates `_0`
from `_1` in every UBE .osp. UBE keeps head and body matched at any weight by driving both
sides together at runtime. Pinning the body band to weight-100 while the weight-78 head skirt
stays morphed created a permanent ~0.1–0.2-unit step around the whole neck ring, on every
outfit. My "0.0001 separation" verification measured body-vs-STATIC-head — the wrong reference.

**What survived (still in place, benign):** mod `Authoria - Fix - UBE Neck Seam`
(modlist line ~253, wins over UBE) — `FemaleHead_tangent.nif` with SF2 |= 0x10 (Double_Sided).
UBE has no NPC Neck bone; all head-vs-torso rotation shears a short neck skirt whose triangles
invert and get backface-culled at hard head-track yaw → see-through hole showing teeth/mouth
(the original video's "large gap"). Double-sided closes that hole. Removal = delete the folder
+ its modlist.txt line.

**Facts that remain true and verified (don't re-derive):**
- Head skirt (Z 110.6–131.5) meets body (top Z 114.5) at a diagonal ring of 83 coincident
  verts, identical weights (L1≤0.0008), identical bind transforms. Record layer (Hal's UBE
  patch esp, `_UBE` ARMAs, all 16 UBE races) is complete and wins — she DOES render UBE meshes.
- `_0` vs `_1` ring delta 0.73–0.91 (SkinnyMorph) — MATCHED by the head's SkinnyMorph; not a defect.
- The preset's body-only sliders (Skinny2.0, RibcageSize n|p, ShoulderWidth*, SternumDepth —
  NOT in FemaleHead.tri's 36 morph names) displace the band up to ~1.36 with no head
  counterpart — that mismatch is REAL but any fix must leave SkinnyMorph and the `_0` weld
  path untouched, and must first map which sliders are head-paired (FemaleHead.tri names +
  UBE_Merged.ini slider definitions) vs body-only.
- `00UBE_FemaleHeadNPC` points at ABSENT `!UBE\Head\FemaleHead.nif` (task spawned, open).

**SECOND FIX (2026-07-30, head-side only, kept):** the user's precise ask — "the head-part edge
must not move when the face moves." MEASURED cause: UBE's expression morphs move the neck skirt
(phonemes K/BigAah/Eh up to 0.57, MoodFear 0.53, CombatShout 0.58 — every spoken word drags the
skirt while the body stays), and chargen jaw/chin sliders leak ~0.3 into it. Fix: override
copies of `femaleHead.tri` + `femaleHeadCharGen.tri` in `Authoria - Fix - UBE Neck Seam` with
skirt deltas frozen (ramp z≤114.5 frozen → free by 116.25), verified 0.0000 residual.
EXCLUDED from freezing: SkinnyMorph (weight pair), NeckSize + UpperChestHeight_n|p (body-paired
'X__HEAD>' TRIP morphs). TRAP: the expression tri's previous winner was
"Ultimate Body Enhancer - No Combat Expressions", NOT base UBE — the override was rebuilt from
THAT variant to preserve its combat-expression reduction. Residual after this fix: bone-driven
shear when head-tracking turns the head (inherent, TDM-driven) + head/body texture tone step.
User verdict: "nearly PERFECT". Full fix mod + generator scripts backed up to
`C:\1. AUTHORIA\backups\ube-neckfix-final-20260730\` — restore = copy the mod folder back into
mods\ (modlist entry already exists); regenerate after a UBE update = freeze_skirt.py (needs
headtri.py; NOTE it reads the expression tri from the "No Combat Expressions" mod, not base UBE).

**COSPLAY/SOCKS CLIPPING (2026-07-31, resolved by clearance pass):** after the user's 07-30
09:00 zeroed batch rebuild of "Authoria - UBE Converter Output", body poked through the winter
sweater-dress/kneesocks at glutes/knees/belly on the player. Exhaustively ELIMINATED: tri morph
coverage (worn items' shells carry all reaching sliders), records (correct _UBE ARMAs), rig
(old/new shells have identical bones incl. physics/twist), OBody (does NOT manage the player —
verified in the .skse co-save), textures. TRUE cause: zeroed shells sit skin-tight with zero
margin; the pre-rebuild "working" builds had preset-baked clearance. That artifact is GONE
(no VSS; the 07-21 "my UBE output" snapshot is an OLDER conversion generation with incompatible
texture-set shape bindings — restoring it broke sweater colors and was reverted same day).
FIX: `clearance_pass.py` (scratchpad; margin math in the memory of backups dir) baked stepped
clearance (0.20 inner → +0.06/layer, cap 1.25, along true body normals, against her live
weight-78+morphs body) into 31 Caenarvon cosplay + socks items, same delta to _0/_1, skin
copies/jewelry excluded. Backups: `backups\clearance-20260731\` + full pre-state
`backups\ube-outputs-state-20260731\`. NOTE: casual_Dongtancardigan unexplainedly got zero
pushes in the final run (was 2663 in dry-run) — if it clips, rerun the pass for it.
RULE CONFIRMED: user builds everything zeroed for OBody; do NOT suggest preset builds.
A future zeroed rebuild strips the baked margins — rerun clearance_pass.py --apply after.

**SECOND MECHANISM (2026-07-31, the one that mattered):** the clearance pass alone did NOT fix
the sweater — user's screenshots unchanged. User directed "definitely clipping, no other
avenues" (correct). Real cause: the Caenarvon casual DRESS shells are rigged to substantially
different bone weights than the body under them (shell-vs-body weight L1 mean 0.4–1.1 — e.g.
sweater dressN 0.54, dressM 1.0) → pose/physics shears skin through fabric at glutes/knees/
belly regardless of static margin. Socks/legwarmers/cardigan/pants weights were healthy (~0.05).
FIX: `weight_copy.py` — copied body weights onto near-skin shell verts (≤2.0 units) for ~22
dress nifs (_0+_1), written to the NiSkinPartition per-partition arrays AND the SSE global
vertex buffer (what the renderer uses); NiSkinData deliberately left stale (tools-only —
Outfit Studio would show OLD weights; resync there if these files are ever edited in OS).
Verified by partition read-back: L1=0.000 vs body. Backups: `backups\weightcopy-20260731\`.
TRAP for verification: load_mesh/weight_map reads NiSkinData, NOT the partition — post-write
verification MUST read partition arrays or it reports the fix as absent.
A zeroed rebuild also strips this — rerun weight_copy.py --apply after clearance_pass.py.

**MAC'S SOCKS "clipping/torn" (2026-07-31, THE ACTUAL BUG — user was right to insist):** the
six kneesock _UBE ARMAs in "Authoria - Output - UBE Converter.esp" were ORPHANED — no ARMO's
Armature referenced them, so UBE characters rendered the ORIGINAL 3BA sock mesh (real misfit +
its torn-looking state). Every UBE-nif fix was irrelevant because the game never loaded that
file. FIX: forwarded the 6 sock ARMO winners into the converter esp (loads 3922, after
Reqtificated 3429 — Requiem values preserved) and Added each _UBE ARMA to its Armature
(housecarl set_field in_place), check_errors clean. LESSON: when a mesh fix changes nothing
in game, FIRST verify the record layer actually loads that mesh (reverse-reference the ARMA).
Other converter outfits may have the same orphan bug — task chip spawned (task_809538fd).
**TRAP (2026-07-31): the partition weight-writer is validated for BSTriShape outfit nifs ONLY.**
Applying it to the head (BSDynamicTriShape) exploded geometry into a screen-wide stretched plane
— its partition layout differs somewhere my walker doesn't model. Reverted from
backups\neckbib-20260731 (hash-verified). Any future head-weight edit MUST dry-run into a buffer
and re-read weights via TWO independent readers + verify positions/triangles untouched BEFORE
writing. The "soften the neck bib" request (reduce Head influence on skirt so look-up/down
doesn't open the gap) remains UNFULFILLED — Outfit Studio may be the safer tool for it.
RESOLVED same day with `bib_verified.py`: the dynamic head's vbuf is 24 bytes/vert with skin
fields at offset 12 (no positions in vbuf — the old writer assumed 8/16 → the explosion).
The script EMPIRICALLY locates the skin offset (decode-and-match against partition arrays),
applies Head-weight scaling (floor 0.60, ring sealed), and gates deployment on a 7-check
verification (positions/tris byte-identical, sums, intent, untouched, ring). All PASS →
deployed; backup `backups\neckbib2-20260731`. Use this script pattern for ANY future
partition-weight write on unfamiliar block types.
FINAL BIB STATE (2026-07-31, user-directed escalation 0.60→0.20→0.0): the bib BOTTOM
(Z≤112.5, INCLUDING the formerly-sealed 83-vert ring) is now ZERO Head weight = fully
torso-bound ("not move AT ALL" per user); ramp to full head control by Z 116.25. 947 verts.
Backups: neckbib2 (original weights), neckbib3 (0.60), neckbib4 (0.20→pre-0.0 state...
actually neckbib4 holds the 0.20 build; current deployed = 0.0 profile). CONSEQUENCES
ACCEPTED: throat skin stretches at extreme pitch.

**GLOBAL BODY-SIDE PIN (2026-07-31, completes the bib):** the 0.0 bib created a small
INVERSE gap at NEUTRAL pose (idle head ≠ bind pose; body neck ring still carried Head
0.1–0.28). Fix = the SAME profile (Head→0 at Z≤112.5, smoothstep→1 by 116.25, removed
mass → Spine2; fallback Spine1/Spine/Clavicles) applied to EVERYTHING: 730 position-matched
body copies (body_pin.py, backup `backups\bodypin-20260731`) + 1148 more files via the
universal pass (pin_all.py, backup `backups\bodypin2-20260731`): trimmed body copies,
VirtualBody shells, chokers/gorgets/collars/hoods/veils/gaiters/SMP collision proxies,
embedded FemaleHead copies in helmet nifs, the FemaleMaskGash head overlays, the base-UBE
head copy (fallback), and **Lydia+Serana FaceGen heads** (NPCs render BAKED FaceGen nifs,
NOT the shared head — pinning bodies without their FaceGen heads would have CREATED the
neutral gap on them; 12 UBE-race NPCs total per houseCARL, only Lydia/Serana have FaceGen).
UBE ships NO male head. Hair/wig/scalp/beard/brow/lash shapes excluded by name.
REVERTED after review (rigid headgear must follow the head): FalmerSlayer Faceguard
CrownFace+CrownFeathers, FalmerSlayer Helmet WheelF, MiraakSkeleton MiraakHelm02
(head-skin shapes inside those files re-pinned). **DISASTER + CORRECTED REDO (2026-07-31/08-01):** the first universal pass (pin_all.py)
SHATTERED visible meshes (user screenshots: chunky torn ring at the neckline — her worn
Kreis KSA pirate shirt 'collar'). Root cause (byte-forensics vs backups): the empirical
sum≈1 skin-offset locator picked 28 instead of the true 32 on 44-byte (color-channel)
layouts → f16 weights over the real weight field + bone indices into its middle = garbage
skinning on 32 shapes; plus 4 files with multi-partition vertex copies updated in only
one partition. EVERYTHING (1878 files) was restored byte-identical, broken state kept in
`backups\bodypin-bad-20260731`. FACTS PROVEN: (1) true skin offset comes from the
DESCRIPTOR — pos bytes 0 for BSDynamicTriShape (positions live in the block!), else 16/8
by precision, + 4 each for uv/normal/tangent/color flags (40B→28, 44B→32, 24B dynamic→12);
(2) the RENDERER trusts the VBUF skin fields — partition float arrays can be STALE in
third-party conversions (pirate collar's original partitions disagree with its vbuf), so
READ sources from the vbuf; (3) write EVERY partition copy of a duplicated vert.
REDO with pin_fixed.py (v2 writer: descriptor offsets + ≥99% sum-sanity hard gate +
vbuf-authoritative reads + all-copies writes + per-shape index-convention calibration):
**1589 files pinned, 0 failures**, 35 noisy amulet/armor sub-shapes refused by the gate
(kept original behavior, listed in the run log). PROOF: forensic2.py compared all 1631
modified files vs `backups\bodypin3-20260731` — **0 flagged**: every diff byte inside
legitimate weight fields, no partition-copy disagreement. Scripts (pin_fixed/forensic/
forensic2 + deps) preserved in `backups\bodypin3-20260731\_scripts`. pin_fixed is
idempotent (gate: vbuf Head>0.01 at Z≤112.5) — safe to re-run after any zeroed BodySlide
rebuild (recovery order: clearance_pass → weight_copy → pin_fixed). NEVER use pin_all.py
(broken locator) — superseded. Known unpinned (acceptable): Head-only-bone shapes
(Arcane earring ColHead SMP proxy, Plague Doctor grp003:5), hair/wigs + their proxies,
rigid headgear decorations (CrownFace/CrownFeathers/WheelF/MiraakHelm02 excluded by
name), 35 sum-gate refusals, keung muffler (non-!UBE, trace weights).
LESSON REPEATED THE HARD WAY: in-game check of ONE file before fanning out to hundreds —
and a verification gate must check ALL bytes changed (byte-diff vs backup), not just
positions/triangles: the off-by-4 passed the old positions-identical check.

**STIFF CHIN + THE DISTANCE GATE (2026-08-01, current state):** with the seam finally
perfect the user reported the CHIN was stuck. MEASURED cause: the bib was defined purely
by HEIGHT (Z<116.25), but at Z 114-116 the head mesh contains BOTH the neck ring AND the
jaw — 482 of the 974 "bib" verts were >3.5 units from the body (Y forward up to 7.71 =
jaw/chin); the true seam ring is dist 0.00. KEY GEOMETRY (head-local, measured):
seam ring = 83 verts Z 110.63-114.48 dist 0.00; neck column = dist 0-3.5, Y -5.3..+2.0;
jaw/chin = dist 5.5+, Y +3.2..+7.7; chin tip Z 120.55 dist 13.0.
FIX (`free_jaw.py`, backup `backups\neckbib5-20260801` + its `_scripts`): rebuild from
ORIGINAL weights as **s = 1 - (1 - s_Z(z)) * g(dist_to_body)**, g=1 within D0=3.5,
smoothstep to 0 by D1=5.5. Because every BODY vert has dist~0, g=1 there → the body-side
profile is mathematically UNCHANGED and head/body still agree exactly on the ring ⇒ the
seam is preserved while the jaw returns to full head control. Verified on the player head:
dist 0-3.5 head-weight identical to the approved build (0.027/0.077/0.235), dist 5.5+
back to 1.000. 82 files (player head, base UBE head + 3 MaskGash, hoods/hats/veils/
collars/helmets, Lydia+Serana FaceGen heads). forensic3.py: 0 flagged.
TWO GATE CATCHES worth remembering: (a) hair must be excluded — `_OriSeranaUBE_HL`
(highlight) does NOT match /hair|wig|scalp|beard|brow|lash/, so for FaceGen files
restrict to the 11498-vert head shape (what pin_fixed does); (b) the "neck column must
equal the currently-deployed file" check is the strongest safety net — it refused both
Serana files rather than disturb the approved seam. ALWAYS include a
compare-against-known-good-region check when re-profiling.
NOTE: the tri-morph skirt freeze (femaleHead.tri/femaleHeadCharGen.tri) is still purely
Z-banded (frozen z<=114.5 → free by 116.25). If expressions/speech look stiff in the jaw,
that freeze needs the same distance gate (freeze_skirt.py).
**RE-RUN SAFETY / DOUBLE-SCALING TRAP:** re-scaling an already-pinned ramp corrupts it
(0.5→0.25). pin_all.py's gate (only touch a shape with Head>0.01 at some vert Z≤112.5,
read from PARTITION arrays — NiSkinData may be stale) makes re-runs safe: pinned shapes
read zero there and are skipped. After ANY zeroed BodySlide rebuild the recovery order is:
clearance_pass.py --apply → weight_copy.py --apply → pin_all.py (all in scratchpad; copies
in `backups\ube-neckfix-final-20260730` style dirs — pin_all/body_pin also in bodypin2 backup dir).

RESOLUTION (user-confirmed "much better"): the GOOD kneesocks = the **July-21 UBE build from
the disabled "my UBE output" snapshot** (user's own hunch), swapped into
`Authoria - UBE Converter Output\meshes\!UBE\Osare\KneeSocks 2nd\` (binding-safe: same single
'Socks' shape both generations). ALSO removed: a July-21 3BA-preset sock build in
"Authoria - Bodyslide Output - NSFW" that was hijacking Mac's ORIGINAL mesh path
(→ backups\nsfw-sock-override-20260731). Residual knee clipping while running fixed with a
knee-band pass (Z 25-50: 336 verts weight-copied to body, 424 pushed to 0.35 margin, both
weight files → backups\kneesocks-kneefix-20260731). Swap history: kneesocks-preswap-20260731
holds the newer build if ever needed.

**RED JENNY DRESSES (2026-08-01):** "Red Jenny" = **Sera's armor, `KW_SerasArmor.esp`**
(Dragon Age; item NAMES say Red Jenny, editorids say KWA_Sera*), meshes in
`Authoria - UBE Converter Output\meshes\!UBE\kw_stuff\`. Front-side midsection clipping
fixed with the Mac's-socks recipe = weight-copy + clearance push, scripts `jenny_weights.py`
+ `jenny_mid.py` (saved in `backups\jenny-mid-20260801`; backups jenny-weights (10 files)
+ jenny-mid (6)). Shells were rigged well off the body (clth_2 L1 0.27-0.56) and got body
weights; midsection band = body Z percentile 52-78, front/sides only (Y > -1.5),
margin 0.28, cap 0.55 → 45-58 verts/dress, max move 0.49. TWO TRAPS: (1) EXCLUDE
`proxy|collision|virtual` shapes from weight-copy — they are SMP physics shapes, not
rendered, and rewriting them risks the cloth sim; (2) clearance_pass only loaded the `_0`
shell (and interpolated the body to HER weight) when the outfit CARRIES a body copy —
these dresses do not, so the push landed on `_1` only and was ~78% effective. Patched
jenny_mid to always load `_0` and to fall back to the naked body at WEIGHT.
PYTHON TRAP that caused a silent misfile: in a NON-raw patch string, `"...\1. AUTHORIA..."`
is an OCTAL ESCAPE (chr 1) — the `BK =` replace silently no-opped and backups went to the
old clearance dir. Always use r'' when patching Windows paths.

**Why:** one unverified assumption (weight-static head) survived into a batch write across
882 file sets. The pairing existed in plain sight: the .osp head-suffixed sliders
("NeckSize__HEAD>") and the head tri's SkinnyMorph.
**How to apply:** before ANY UBE head/body interface edit, enumerate the HEAD-side morph
channels first (FemaleHead.tri + FemaleHeadCharGen.tri + races.ini slider maps) and verify
against the head AS MORPHED AT THE ACTOR'S WEIGHT/sliders, never the static nif. Batch mesh
writes need an in-game screenshot check on ONE file before fanning out to hundreds.
See [[ube-racemenu-slider-map-conflict]], [[authoria-hotfix-delta-backup]].

**2026-10-23 ROOT CAUSE of the UBE NPC "movement neck gap" (user had reported it many times):** the player's fix is TWO
parts - weight pin AND `Double_Sided` (SLSF2 0x10) on the race head `FemaleHead_tangent.nif`. NPC FaceGen heads
never got the flag (weights were already pinned and matched exactly: |diff| 0.000). Set it on all 30 UBE facegen heads
(24 GMS in Authoria - NPC Merge, Ysolda, Serana x3, Lydia x2) with `_tools/ube-neck-pin/head_dblside.py <backup> <list>`
(list from `neck_gap.py`; backup `_backups\2026-10-23 - UBE NPC head double-sided`). RE-RUN after any NPC2 rerun or new
UBE NPC face. Also: every UBE head (race head included) shows the same 10-vert 0.66 ring offset - harmless, not the gap.
`console moveto IDs are REFS` - never use them as facegen keys.

**10-24 ring fix round 2 (Mjoll's seam):** `_tools/ube-neck-pin/ring_fix2.py <backup> <list.txt> [--dry]` - scans every skinned shape of every file in a list and matches *_0 files against the body's _0 ring (ring_match.py used the _1 ring for both; the _0 rings sit 0.67 off it, so every weight-0 outfit copy was silently skipped on 10-22). 7,064 winning !UBE outfit nifs: 122 mismatched, 110 fixed, 7 skipped ([ELLE] Lastriem top, Twilight Princess cloaks - no Head bone to take the weight). Backup `_backups/2026-10-24 - UBE outfit ring match 2`. Re-run after any BodySlide / converter rebuild (list = housecarl asset_status under meshes/!UBE/**/*_[01].nif, loose winners).

**10-24 NPC NECK = PLAYER NECK (user: 'all ube neck bibs should be restricted like mine ... glued together'):** measured
(Saadia, Mjoll + all 30 UBE facegen heads): weights already identical to the race head; positions differ - ring itself 0.03,
but the column above (Z 112.5-118, neck only) is 0.2-0.95 off the race head (chargen sliders baked into the neck); the
race head's own skirt sits 0.20 mean / 0.66 max from the naked body ring (user calls the player 'fine', so that is the
reference, NOT changed). Outfit body copies match the naked body ring (0.04); OBody presets move no ring vert.
TWO FAILED GLUE ATTEMPTS, both reverted byte-identical (`_backups/2026-10-24 - UBE head glue` holds the originals):
projecting the seam band onto the 32-vert body ring polyline collapsed edges (ratio 0, 16 flipped tris); projecting onto
the body top-band surface moved the hidden inner skirt 0.9 outward (185 flips). A radial azimuth field worked (no flips)
but still left 0.4 and would have changed the player's head too.
APPLIED = `_tools/ube-neck-pin/head_glue2.py` MODE B: every facegen head's neck column (Z<=118, within 3.5 of the body,
jaw gate 3.5->5.5, Z fade 114.5->118) pulled per vertex index onto the race head -> NPC neck band + column == player's
(max move 0.4, edges x0.83..x1.16, 0 flips, gated). Positions only; backup `_backups/2026-10-24 - UBE head glue v2`.
Re-run after new UBE facegen (list: race head first, then facegen winners). Untested in game. Gate rule learned: any
head-position pass must check edge ratios + flipped triangles BEFORE writing (the first pass passed a positions-only check).
Re-running head_glue2.py MODE B is safe: a glued head measures 0 and nothing moves. Backups: _backups/2026-10-24 - UBE head glue v2. Re-run after any facegen regeneration (NPC2/Nifskope export) of a UBE woman.

**10-25 HEAD GLUE v2 MADE NPC NECKS WORSE (user screenshots, Saadia-type + Carlotta-type: lit crease / tone band at the neck).**
Cause measured with scratchpad normcheck.py: MODE B moved ~690 neck verts per head (max 0.36) but wrote POSITIONS ONLY -
the stored vertex normals/tangents in the vbuf were left as they were, so the true surface now disagrees with the lighting
normals by up to 15 deg (100+ verts >5 deg per head, Z 112.5-118). The edge-ratio/flip gate cannot catch this.
ROLLBACK = `_tools/ube-neck-pin/revert_from_backup.py "_backups/2026-10-24 - UBE head glue v2"` (hash-verified, refuses
while MO2/game run). RULE: ANY position write on a lit mesh must also recompute normals (+tangents/bitangents) for the
moved verts and their neighbours, or not be done at all. The NPC neck column stays as FaceGen made it; the 10-23 state
(weight pin + double-sided) is the known-good NPC neck.

**10-25 NPC SEAM - STATIC CAUSES ALL RULED OUT (after the glue v2 rollback; user: "there was still a seam then too").**
Measured on the 10-23 heads (scratchpad seamcheck/tintcheck/texseam.py, rebuildable): NPC Merge heads meet the _1 body ring with
0.000 gap and stored normals within 1.5 deg of the body (player 0.0); face tint at the neck is flat (no dark rim) and EQUALS each
NPC's TextureLighting exactly (orcs green/teal by design); head/body skin sets are paired (Saadia = GMS ALTER Jada, Ysolda = YI
Ysolda, player = BnP Freckles) and their colours match across the seam within 1-3/255, normal-map tilt equal; all main NPCs weight
100 (Lydia 79; Lydia/Serana heads have a real 0.10-0.13 ring gap, only 13-61 of 83 ring verts touching). UBE races have ArmorRace
NULL, so a 3BA ARMA cannot win on a UBE race - the 10-24 "UBE ARMA order" theory is unlikely. Mjoll's head mixes Anwen _sk with
Carlotta _d/_n (minor). REMAINING suspects are runtime only: the worn outfit's own neck piece, or head-track/expression shear.
Decisive test owed from the user: unequip Saadia in game - seam gone = outfit mesh, seam stays = runtime head/body.

**10-25 REAL NPC CAUSE = THE EXPRESSION-TRI NECK FREEZE WAS LOST (user: "we KNOW it's from movement - look at our old notes").**
LESSON: when the user says a seam is movement, go straight to the player's MOVEMENT fixes (bib weights, double-sided, tri skirt
freeze) and check each still wins - do NOT re-measure static geometry/textures (wasted a whole pass on 10-25).
Found: the 07-30 frozen `FemaleHead.tri` was GONE from `Authoria - Fix - UBE Neck Seam` (only CharGen.tri left), and every
current provider of `meshes/!UBE/Head/femaleHead.tri` (Expression Strength Global 10-25 > UBE Expression Strength 08-28 > NCE > UBE)
was unfrozen: 26 morphs moved the neck edge up to 0.51 (MoodFear, BigAah, K, N) - NPCs talk constantly, so their necks opened.
UBE NPC facegen heads (Saadia, Ysolda...) use headpart 00UBE_FemaleHead -> that same tri.
FIX: `_tools/ube-neck-pin/freeze_expr_neck.py <backup> <tri...> [--dry]` - z<=114.5 fully frozen, ramp to free by 116.25 with the
jaw distance gate above the line; SkinnyMorph/NeckSize/UpperChestHeight_n|p untouched; gates: size/header same, residual <0.01,
jaw (dist>5.5) byte-identical. Applied to BOTH the Global and the UBE Expression Strength copies (so a Global rebuild inherits it):
0.51 -> 0.000. Backup `_backups/2026-10-25 - UBE expression neck freeze`. In-game confirm owed.
RE-RUN after ANY rebuild of an expression-strength mod or a UBE update. `meshes/actors/character/facegenmorphs/morphs/John/EXPR_FemaleHead.tri`
(UBE, moves 1.24) left alone - morph-pack file, not used by faces in normal play.
