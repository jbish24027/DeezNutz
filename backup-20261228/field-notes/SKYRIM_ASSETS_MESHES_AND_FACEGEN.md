# Skyrim SE — Assets, Meshes, Bodies and FaceGen

**Class:** REFERENCE field note. NIF internals, head parts, facegen, body meshes and SMP, learned
2026-07-23 → 2026-09-10 on a UBE-based load order. Every entry is a measured result, and most cost at
least one in-game test cycle.

Sibling notes: [SKYRIM_PLUGIN_AND_RECORD_CRAFT.md](SKYRIM_PLUGIN_AND_RECORD_CRAFT.md),
[SKYRIM_MO2_AND_GENERATOR_OPS.md](SKYRIM_MO2_AND_GENERATOR_OPS.md). The bundled
`facegen-diagnostics` skill covers the record-vs-file precedence split; this note is what was learned
beyond it.

## Head parts and facegen

- **Never change an NPC's `HeadParts` list as a separate, earlier step from producing the matching
  facegen.** The facegeom NIF is baked *against* that list; desyncing them breaks head texture
  resolution and the face renders missing-texture **purple**. The assumption "facegen is
  authoritative, so the record edit is visually inert until the mesh carries the hair" is WRONG — the
  record copy was provably faithful (FaceMorph, TintLayers, TextureLighting, FaceParts, Weight all
  identical) and the swap alone still ruined the face. Order is: build and verify the facegen FIRST,
  then flip `HeadParts`. NPC appearance is not stored in the save, so a reload is enough to see the
  revert.
- **A facegen can legitimately contain shapes no record produces.** Never infer "the record edit is
  safe" from the record side alone — inspect the facegen.
- **Baked shape names are the part EDITORIDs, not the Name fields.** Runtime-generated head shapes are
  named the same way, which is how you tell them apart.
- **`GetNthHeadPart` at runtime enumerates the fully AGGREGATED list** — race defaults + record +
  extra parts. A static record read cannot give you that. Dump it from a probe.

### The rebuild trap that broke every baked NPC head

Symptom (2026-08-17): Serana bald with a face darker than her body; Lydia showing a generic face. Both
had been "fixed" the day before by a tint override that only recoloured the wrong head.

**Root cause: a parts-vs-bake mismatch.** All 85 UBE lash head parts had been retyped to pseudo-type
160 (deliberately, so 25 variants could coexist in RaceMenu). That set included
`00UBE_HumanFemaleLashes`, which is **also the UBE races' default female head part**. At type 160
nothing supersedes it, so every female UBE NPC carried a part no bake contains → the engine rebuilt
every baked UBE NPC head. The rebuilt head takes the generic head TXST, because the unique face
diffuse lives only inside the bake.

Standing rules from that case:

1. **Before retyping or renaming any head part, check every RACE default part list that carries it.**
2. Documented engine rebuild triggers are a missing facegen file **or** a bake-vs-record part mismatch.
   Race is NOT compared.
3. **Diagnose "which head is on the actor" before touching tint.** A baked head reads
   `NiOverride` key 9 slot 0 = an NPC-specific diffuse and slot 6 = a `FaceGenData\FaceTint` path;
   a rebuild reads the generic head diffuse.
4. **NEVER write `NiOverride` ShaderTintColor (key 7) onto a BAKED head.** It converts the material to
   FacegenTint(RGB) and the render thread faults dereferencing a texture pointer holding your floats —
   two CTDs. It is only tolerable on a runtime-rebuilt head, which is the only reason the earlier
   "fix" appeared to work. A persistent override re-applies from the save every load, so the crash
   repeats until you remove it.
5. A **file-writing probe** (a SPID ability that writes to `Data\...txt` in the overwrite folder) is
   the right diagnostic here — readable without screenshots, and it can self-clean stale overrides.

### The brownface case that was not weight

UBE Lydia loaded with a flat dark-brown face on every new game. Console `setnpcweight 79` fixed her;
scripted `setnpcweight` / `UpdateWeight` / `RegenerateHead` / Disable-Enable / `SetRace` all did nothing
across seven launches.

Measured on the actor: `NiOverride.GetNodePropertyInt(actor, false, "00UBE_FemaleHead", 7, -1)` (key 7 =
ShaderTintColor) read `0,0,0`. **RaceMenu source confirms why:** `SKEEHooks.cpp
UpdateModelSkin_Hooked → UpdateModelColor_Recursive` writes the skin tint into every FaceGenRGBTint
material ONLY when the engine calls `UpdateModelSkin` (a model update). The first-load path applies
morphs and transforms, not skin tint. `setnpcweight` was an accidental trigger; the number was
irrelevant.

It only showed on Lydia because her authored skin preset bakes a near-white FaceTint that carries no
colour, so her whole face tone depends on the runtime tintColor. Serana's baked tint already IS her
colour.

**The lesson survives even though the fix was later superseded** (the real fault was the rebuild
above): on a dark custom-head NPC that a console `setnpcweight` fixes, **it is not weight** — read the
head shape's key-7 property first, before any file forensics. Every "the file is fine" result that day
was true and irrelevant.

## RaceMenu / skee

- **Read `Documents\My Games\Skyrim Special Edition\SKSE\skee64.log` FIRST for any RaceMenu symptom.**
  The whole failure chain is usually explicit in it.
- **skee reads `meshes\actors\character\FaceGenMorphs\<Plugin>\races.ini` per plugin in load order,
  later wins.** Five separate mods mapped the same UBE races; the last one bound them to a 2 KB vanilla
  `human.ini` instead of UBE's correct 74 KB set. Every morph bind then failed
  (`RacePartDefaultGen::Accept - Could not bind default morphs … Vertex mismatch … 11498 | … 996`),
  costing all sliders, eyelashes, overlays, and giving glowing eyes.
  - **Chargen still looks right** because RaceMenu renders straight from the meshes; the reload path
    goes through the empty binding registry. **That is why the break only shows after a reload** — and
    why the symptom misleadingly points at whatever was installed most recently.
  - Fix: host a merged `races.ini` under the FaceGenMorphs folder of an **existing active plugin** that
    loads last, so no new ESP and no mod-index shift on a live save.
  - RaceMenu's `races.ini` parser requires a trailing newline; a file without one silently loses its
    last line.
- **A `.jslot` preset that references plugins not in the list still loads** (horns/tail extras from the
  author's own order just do not render; RaceMenu may show a missing-mods warning). Grep the jslot for
  `.esp|.esm` before installing — the page's requirements list under-reports what a preset uses.
- **Overlay scripting has three silent-failure rules** (a first attempt applied nothing and reported no
  error because all three were wrong):
  1. **Node names are LOWERCASE**: `"Body [ovl" + i + "]"`, likewise `Hands`, `Feet`, `Face`.
     `skee64.ini`'s own comment says "Body [Ovl#]" and is MISLEADING. An unresolved node name is a
     silent no-op — `nioverride.psc` even warns "THESE DO NOT SELF CLEANUP IF THE NODE IS NOT FOUND".
  2. **On the PLAYER every overlay slot already exists** and carries
     `actors\character\overlays\default.dds` (`AddOverlays()` is a no-op for the player). A slot is
     FREE when `GetNodeOverrideString(...,9,0)` is `""` OR that default string — **never** by
     `!HasNodeOverride()`, which is false for every slot and makes a find-a-free-slot loop return −1.
  3. **Set the whole shader-key stack**, not just texture and alpha: 9/index 0 = texture (String),
     7/−1 = tint colour Int (white = 16777215), 0/−1 = emissive colour Int 0, 1/−1 = emissive multiple
     Float 1.0, 8/−1 = alpha Float, 2/−1 = glossiness Float 0.0, 3/−1 = specular Float 0.0. Then
     `NiOverride.ApplyNodeOverrides(actor)`. Cleanup = set texture back to the default and
     `RemoveNodeOverride` the rest.
  - Texture paths are relative to `Data\Textures` with no leading backslash. Papyrus string compares
    are case-insensitive. Slot counts come from `GetNumBody/Hand/Feet/FaceOverlays()` and follow
    `skee64.ini`'s `iNumOverlays`.
  - Two reference implementations already in this order to copy from: `WoundsOverlaysAppliedScript.psc`
    and `OCumUtils.psc`.

## Head-part types and the equip-vanish class of bug

- **Variants that share ONE mesh and differ only by TextureSet will all render as whatever texture is
  baked into that mesh** whenever the runtime TextureSet override doesn't reach the rebuilt head. All
  25 Lashivious lashes pointed at one mesh with one lash's texture baked in — which is also what the
  race default looks like, so it read as "my pick reverted". It was never a persistence failure: the
  save's ActorBase head-part list carried the picked part correctly.
  - For any "picked head part doesn't stick", **first check whether the variants share one mesh.**
  - Fix the way the base mod does it for its own: one mesh per variant with the texture baked in, and
    leave the TextureSets in place as belt-and-braces.
- **`BeardMaskFix.dll` hides the FIRST `Type=FacialHair` head part whenever any worn item's ARMO slot
  mask includes biped slot 44** — sex-agnostic, geometry looked up by node name from the record's
  EditorID, **mesh content never consulted**, which is why every mesh-level fix attempt was a no-op.
  Vanilla never hides FacialHair on equip (it only handles kHair).
  - **The worn mask is built from ARMO `BOD2` slots, not ArmorAddon slots** — diffing ARMA slots proves
    nothing about equip-time hiding.
  - Escape hatch: retype to a custom numeric head-part type. Both the vanilla pass and BMF match
    strictly on the type enum. Precedents in this order: LDD beards 169, Chooey ears 110, Cuyi antlers
    109. Types already in use and to be avoided: 0–6, 53, 54, 68, 69, 71, 109, 110, and the LDD 169–185
    band. **But see the rebuild trap above — retyping a race's DEFAULT part is what broke every baked
    head.**
- **A head-part mesh with a `BSDismemberSkinInstance` partition of 32 (SBP_32_BODY) is hidden whenever
  a slot-32 body piece is equipped.** Lashes carried 32; UBE's own head is 30 (HEAD) + 43 (EARS) and
  its brows carry a plain `NiSkinInstance` with no partitions — neither vanishes. Fix is
  `nif_set set_partition 32 → 30`.
- Fix another mod's meshes as **override copies in your own mod folder**, not in place, so an update
  cannot silently revert the fix.
- **Hair-hiding keys off the ARMO's slot-31 occupancy, not the ARMA's** — proven in game 2026-08-27: a
  hood ARMO given slot 31 hid the hair headpart while its ARMA stayed on slot 42 to match the mesh
  partition. A "hood with hair" variant is just an ENLARGED hood on the circlet slot leaving the hair
  visible underneath, which is where the clipping comes from.
- **A custom-race actor renders a headwear ARMA only if it lists the race.** `ArmorRace = null` on UBE
  races means an equip that succeeds still draws nothing (158 hood ARMAs in one order list the race; the
  winter-hood pack a cold-weather framework hands out does not). The converter's SkyPatcher ini is
  FormID-keyed, so grepping it for an EditorID proves nothing — query ARMA `references=[<race>]` instead.
- **A framework that re-applies gear on a timer makes a broken equip loop forever.** A follower add-on's
  12-second tick calls `GetEquippedArmorInSlot(31)` (raw slot number — see the Papyrus note) and re-plays
  the hood animation whenever it reads empty; three independent breaks each sufficed: a patch stripping
  slot 31 off the hood, no hood in her inventory (the script only equips, never adds, and deletes on
  take-off), and an ARMA without the race. The fix was to make the hood WORK (slot 31 back, hood added to
  the outfit, race added to the ARMA) — not to turn the feature off.

## Re-slotting armour

Moving an armour to a different biped slot needs **three** edits: the ARMO
`BodyTemplate.FirstPersonFlags`, the ARMA `BodyTemplate.FirstPersonFlags`, **and** the NIF's
`BSDismemberSkinInstance` body-part id. A shape only draws when its partition corresponds to a slot the
item actually occupies.

**The failure is partial and silent, so it never reads as a re-slot bug.** Shapes with a plain
`NiSkinInstance` carry no partition and can never be culled — they keep rendering. Only the partitioned
shapes vanish. You get a mesh that is *mostly* there, which looks like a missing texture or a bad bake.

Proven case: a wig moved from Hair(31) to slot 44 kept 12 of 13 shapes (plain `NiSkinInstance`) and lost
the one partitioned shape — its scalp cap. Reported as "Kaidan is missing his scalp".

**After any slot change, run `housecarl_nif_inspect sections=partitions` on the worn mesh and confirm
every partition matches the new slot.** When a mod is "mostly rendering", count the partitioned shapes
first — that set is exactly the set that can disappear.

## Skinning: the renderer reads the PACKED data

**Skinned SSE meshes store vertices in `NiSkinPartition`, and the renderer skins from the packed
per-vertex bone indices and weights there — NOT from `NiSkinData`.** A `BSTriShape` reading 0/0/0 for
geometry counts on a skinned mesh is normal, not corruption.

This cost two full rounds on a hand-rebuilt crop-top body: weights, binds, morphs and positions all
"verified clean" against a perfect legacy `NiSkinData`, while the render-side packed skinning had 650
neck-ring verts bound to R UpperArm and ~190 groin verts wrong. **Always decode the packed skinning and
diff it against a known-good twin.**

### The UBE neck pin

The UBE neck seam fix is a **skin-weight pin** baked into every body mesh: Head bone weight → 0 at
Z ≤ 112.5, smoothstepped to full by 116.25, with the mass moved to Spine2, mirrored on the head.

- **Any BodySlide rebuild writes raw weights and strips it.** A rebuild on 2026-08-21 put 483 ring verts
  back to Head 0.21 and the neck gap returned.
- **A "measures Head weight" verdict has a blind spot**: a body whose neck ring is bound to the WRONG
  bone reads "PINNED" while swinging with the arm. Pair the verdict with a **packed bone-index diff
  against the base body**.
- A transplant of the base body's packed skinning (same mesh, same bone table, same vertex order)
  carries the pin along with it — which means after any base-body re-pin, every body-included outfit
  needs re-pinning or re-transplanting too.
- The earlier attempt that made the seam WORSE is instructive: the head was treated as weight-static
  and the `_0` neck band welded to `_1`. **UBE's head follows body weight** — the FaceGen tri contains a
  `SkinnyMorph`, the same morph that differentiates `_0` from `_1` in every UBE `.osp`. Verifying
  body-vs-STATIC-head measured the wrong reference.
- What survived and is still good: `SF2 |= 0x10` (Double_Sided) on the head mesh. UBE has no NPC Neck
  bone, so head-vs-torso rotation shears a short neck skirt whose triangles invert and get
  backface-culled at hard yaw — a see-through hole. Double-sided closes it.
- Second, kept head-side fix: UBE's expression morphs move the neck skirt (phonemes up to 0.57,
  MoodFear 0.53, CombatShout 0.58 — every spoken word drags the skirt). Freezing the skirt deltas in
  override copies of `femaleHead.tri` / `femaleHeadCharGen.tri` fixed it. **Excluded from freezing:**
  `SkinnyMorph` (the weight pair) and the body-paired `X__HEAD>` TRIP morphs.
- **Trap:** the expression tri's previous winner was a *variant* mod ("No Combat Expressions"), not
  base UBE — the override had to be rebuilt from that variant to preserve its reduction.

## Cutting geometry in code

`trishape_cut.py` removes geometry from a mesh without OutfitStudio. **The trick: drop TRIANGLES, keep
VERTICES.** An orphaned vertex is never rasterized, so the visual result is identical to a real delete,
but BodySlide `.osd` slider data (indexed by vertex) stays valid, the edit is tiny, and there is no
vertex compaction, skin-weight rebuild, or tangent recompute.

- Two lanes, both round-tripping **byte-identical** on an empty drop set — always run that check first.
  - Skinned shapes: rewrite only the `NiSkinPartition` block (per-partition `nt`, `tris`, `tris_copy`)
    and patch that block's size in the header size table. The BSTriShape header needs no edit because
    skinned SSE meshes carry 0/0/0 there.
  - Unskinned (ground/inventory) shapes: geometry is in the BSTriShape itself, and **`dataSize` spans
    vertexData AND triangles**, with a 4-byte tail after them. Get the header length from the parse
    (`vbuf_off - base`), not from `block_size - data_size`.
- **`_0` and `_1` MUST get an identical triangle set** — they are morph targets for one index buffer.
  Compute the drop set once and apply it everywhere; a per-file z-cut silently produces different sets.
- **Identify before you cut. Shape NAME lies.** `_Fuse00_Katari_ColNeck` was an 81-vert SMP *collision*
  proxy, not the collar — deleting it would have broken the dress cloth collision. **An EMPTY texture
  set is the tell for a collision proxy.** The real collar was an island inside the jacket shape.
  Connected-component analysis plus a point-splat PNG per island, rendered and looked at, is how you
  decide.

## Rewriting NIFs at block level (graft, re-skin, delete)

`_tools\magic-pariah-mm-rig\nifrw.py` + `graft.py` (2026-09-03) rewrite stream-100 SSE meshes in
Python: `Doc(path)` loads raw blocks + the string table, `tobytes()` re-serialises with a rebuilt
header (byte-exact on Outfit Studio exports), `slots(type, bytes)` knows every block-ref and string-index
offset for NiNode / BSTriShape / BSDismemberSkinInstance / BSLightingShaderProperty (shader type comes
FIRST, before the name) / NiAlphaProperty / NiStringExtraData, and `rebuild()` drops unreachable blocks
and renumbers. Delete = detach from the parent's children list, then `rebuild()`.

- `build_skin()` writes NiSkinData + a single-partition NiSkinPartition (identity vertex map, identity
  bone list, per-vertex f16 weights + u8 indices packed at offset 28 of the 40-byte vertex for the usual
  `0x5B` layout) from a per-vertex `{bone: weight}` map; `knn_transfer()` moves weights between meshes by
  nearest neighbour (k=8, inverse-square).
- **Copying a NiNode subtree between meshes is safe only when both were skinned on the same skeleton** —
  verify by comparing per-bone bind transforms in NiSkinData across the files (worst diff 0.0009 on a
  good pair) and by composing node world transforms.
- **Matrix convention, proven on nested rotated bones:** the nine floats as read row-major ARE the true
  matrix with `v' = R·v + T` and `parent @ child` composition (the transposed reading failed the
  inverse-bind check). A new bone node stores R row-major; its bind is `(Rᵀ, −Rᵀ·T)`. Keep one frame
  convention per rig or the rest pose distorts.
- **Verify pattern:** re-serialise byte-exact, all blocks reachable, no dangling refs, positions
  unchanged, NiSkinData == packed partition weights, and a PIL point-splat PNG coloured by dominant bone —
  look at it before trusting any skinning. On pyNifly-exported files the byte-exact check fails only
  because the header's block-type table is ordered differently; compare parsed blocks/strings/roots.
- houseCARL `nif_inspect` (NiflySharp, BodySlide's own parser) sees only active providers — stage a
  temporary copy in MO2's `overwrite`, inspect, delete. It is the independent second parser.

## Cloth rigs: what makes a skirt move as one piece

Learned re-rigging a corset-and-skirt outfit first with a floor-length dress's chain (too rigid, three
rounds) and then with the grid style of a dress the user calls perfect:

- **Numbers written for a heavy floor-length skirt are wrong for a knee-length one**: stiff joint limits
  (x −0.03..0.3), springs 60, damping 0.9 and thigh weighting through the hip band read as "rigid" and
  let the (jiggling) butt poke through a band that cannot move. Loosen joints and springs in steps — one
  game test per step — and ADD a collider where the body actually moves (a per-vertex `CollButt` cut from
  the same lane's body, skinned to pelvis/thighs/butt bones).
- **"One big piece" = few rows + heavy bones + stiff ring springs** (the reference: 14 columns × 9 rows,
  mass 0.13, hinges with ZERO stiffness and small angular limits, neighbour tethers ±2 units with zero
  stiffness, ~4 bones per vertex over ~2 columns × 3 rows). Sleeves and skirt as separate grids under
  each forearm / the pelvis. `clothrig.py` generates such a grid on a cylinder axis with gaussian
  skinning.
- **The hinge cannot start higher than the row-1 bone height**; raising the hand-over band without moving
  the anchor row changes nothing.
- **Per-vertex colliders carry no `.osd` slider data** — after any BodySlide rebuild + converter run the
  build script must be re-run or the collider is gone.
- **FSMP reads `<bone-default>` as "defaults for every `<bone>` that follows".** Static anchors are simply
  bones declared before any mass>0 default. When a generator emits several rigs into one xml, the second
  rig's anchor row lands after the first rig's `<bone-default>` and silently becomes free dynamic bodies
  with no constraint — the sleeve sinks to the floor, one side only. **Emit ALL anchors of ALL rigs
  first, then the dynamic rows, then constraints.** Checker: no anchor bone after the first
  `<bone-default>`.
- A shipped rig can name shapes that do not exist in the mesh (`skirt_top` / `skirt_bottom`) — it never
  collided; and a slot-49 skirt can ship a **full body inside it** (`UniButt`), double-rendering the body
  under the top. Census the shapes before trusting an outfit's own physics.

## Expression `.tri` files — the multiplier lever

Skyrim expression `.tri` files (magic `FRTRI003`) can be retuned surgically. Each morph carries **one
float multiplier**, and the real vertex delta is `int16_value * multiplier`. The int16 range is already
saturated in every morph (max component is always 32766–32767), so **the multiplier is the only in-file
amplitude control and scaling it is lossless** — no requantisation.

Exact layout, verified byte-exact on 178+ files:

```
[0]    magic "FRTRI003" (8 bytes)
[8]    14 x uint32 = numVerts, numTris, numQuads, u3, u4, numUV, flags,
       numMorphs, numModifiers, numModVerts, then 4 zeros   -> header is 64 bytes
[64]   vertices               numVerts * 3 * float32   (12 B/vert)
       triangle VERTEX indices  numTris * 3 * uint32    (12 B/tri)
       UVs                    numUV * 2 * float32       (8 B/uv)
       triangle UV indices      numTris * 3 * uint32    (12 B/tri)   <-- easy to miss
       morph table
per morph: uint32 nameLength (INCLUDES the trailing NUL), name bytes,
           float32 multiplier, then numVerts * 3 * int16 deltas

size = 64 + 12*V + 24*T + 8*U + sum(4 + len(name) + 1 + 4 + 6*V)
```

Two traps that broke early parses: **triangles cost 24 bytes, not 12** (two separate index blocks), and
`numUV` can differ from `numVerts`. The name length counts the NUL.

**Morphs are NAMED and the engine looks them up by name, not index.** Order differs wildly between
files that all work in game, so a replacement `.tri` only needs matching names, not matching order.

Caveat: **scaling a zero is still zero.** Morphs with no delta data cannot be revived this way.

Applied case: expression strength on UBE. Measured every morph on both UBE and Expressive Facial
Animation, normalised for head size — median UBE/EFA ratio ~0.9, and **UBE is stronger** on anger
(1.9–2.2×), puzzled (1.8–2.7×), squint (2.2×), brow-in, disgusted and fear. **A straight EFA port would
make several expressions worse.** EFA also cannot be ported at all: it is authored for the 996-vertex
vanilla head against UBE's 11,498-vertex sculpt.

## SMP / HDT physics

- **Detection is a header parse for a `NiStringExtraData` named `HDT Skinned Mesh Physics Object`.**
  A bare matching string somewhere in the string table is not enough.
- **BodySlide outputs and the UBE Converter output sit at top priority, so any STATIC build there wins
  and silently kills physics.** Conversion authors routinely drop the `NiStringExtraData` link while
  keeping the physics bones and collision shapes intact — re-adding the link is often the whole fix.
- BodySlide carries a ROOT physics link from ShapeData into builds, so patching the conversion
  ShapeData nifs is the durable fix; the UBE converter cannot be fixed at source.
- **The UBE converter flattens node trees**: it re-parents every NiNode to the root and zeroes
  skeleton-bone transforms. Breast/skirt/butt bones re-parented to root are harmless (they exist in the
  skeleton), but **custom physics bones that hung under a skeleton bone lose their parent**, so SMP
  anchors them at the actor root or cannot build the chain — a shawl that sinks into the floor.
  **Static-vs-SMP scans do NOT catch this class**: the flattened copies still carry the physics link.
  Repair by re-parenting against the mesh's own 3BA build as reference.
- The converter also **strips `VirtualGround` from converted SMP xmls** (its dangling-shape cleanup does
  not know it is an FSMP magic name needing no mesh shape), so converted cloth loses floor collision.
- Some mods ship their xml under a path the mesh does not ask for. An asset-only "SMP XML Fixes" mod
  placing the xml at the path the mesh names is the cheapest fix.
- Skip first-person meshes — `disable1stPersonViewPhysics=true`.
- **Re-run the SMP scans after ANY BodySlide batch build or UBE Converter run.**
- **`smp report [warnings] [gear]`** (FSMP 3.2.0+ console) writes a full xml/nif error report; the xml
  binding lives in the mesh's `NiStringExtraData` (raw-grep for `.xml`), not in `nif_inspect`'s texture
  sections.
- **FSMP 3.5.0 AVX is the working build on this list**; 4.0.1 (still the newest as of 2026-08) reads
  `configs.JSON`, not `configs.xml`, needs SKSE Menu Framework, and simulated NOTHING here. Stay on 3.x.
- **Hair packs that split a style across a wig ARMO and a model-less HDPT** (the visible braids are the
  bodyslide-built wig; the HDPT contributes only `KSSMP_Sparklers` strand meshes and collision helpers,
  both skinned to the same SMP chains) make FSMP's `disableSMPHairWhenWigEquipped` LOOK like the cause of
  frozen strands. It was not — flipping it changed nothing (reverted). The white slivers were a renderer
  feature: see "Hair Specular" in [SKYRIM_LIGHTING_AND_RENDERING.md](SKYRIM_LIGHTING_AND_RENDERING.md).

### Collision proxies must have NO shader (2026-09-06)

SMP collision-only shapes (`VirtualGround`, `VirtualBody`, `bodyC`-style proxies) are kept off
screen by having no BSLightingShaderProperty at all - a shape without a shader is never drawn.
That is how the outfit authors' ShapeData, the BodySlide builds and the Sons guard cloaks ship.
The UBE Converter (pyNifly export) instead mints a placeholder shader with an EMPTY texture set
on every shape and sets the proxies Hidden (flags 0x8000F). The Hidden flag survives the first
equip but not the outfit rebuild on a cell load, and the empty material then draws PURPLE: the
Mage's Daily shawl showed a purple square under the player after every cell change. Fix = clear
the shader ref, flags back to 0x8000E, rebuild the header to drop the orphan blocks
(`strip_collision_shaders.py` in the SMP Restored mod's `_source - scripts`, on `nifrw.py`). Never
'fix' it by adding a texture or by trusting the Hidden flag. Tell: `housecarl_nif_inspect
sections=shapes` shows a collision-named shape with tex slots but no paths. nifrw's byte-exact
round-trip check fails on pyNifly files only because the header's block-type table is ordered
differently - compare parsed blocks/strings/roots instead.

## Two-generation asset collisions

When a mod **bundles another mod's assets under its own mesh path but keeps the ORIGINAL texture
paths**, the source mod's loose updates repaint the stale bundled mesh. A rooster rendered with its head
on its torso: the manor's BSA bundled an old-gen mesh whose embedded paths pointed at the source mod's
original texture location, and the source mod shipped a *remastered* 22 MB texture loose there. Loose
beats BSA → old mesh dressed in a new-layout texture. The skeleton and record layers were completely
healthy.

**How to diagnose:** `nif_inspect` the WINNING mesh's embedded paths, `asset_status` each path for a
loose challenger from the source mod, byte-compare the pairs. **Fix by giving the bundle a private
matched pair** — a same-length in-place path patch keeps the NIF structure untouched.

**The reverse: an update moves a shared texture INTO an optional folder** (Embers XD 3.2.6 moved the
torch flame atlas into the Torches add-on, which was deliberately off). Third-party torch meshes
hard-reference that atlas through their `BSEffectShaderProperty` and rendered as fullbright white
quads. Effect-shader texture paths are NOT in `nif_inspect`'s texture-set section — raw-grep overlay
`.nif` files for `textures\...dds` and `asset_status` every hit after any update that reorganises
options.

**A texture slot can hold the wrong KIND of texture and nothing errors until it renders.** A genital
diffuse was overwritten with the actor's full BODY diffuse (same name, same size, different UV layout);
the mesh sampled body pixels. Only a hash diff against the archive plus a look at the DDS caught it —
newer mtime does not mean better, and a "reinstall" of an already-installed mod should be run as a
hash-diff first.

## Fitting one mod's gear to another mod's body

A packsaddle's girth band hung in mid-air because the saddle is modelled for the **vanilla** horse
barrel while a horse-replacer ships a **slimmer** body.

**Calibration trick worth reusing: the replacer ships its own saddle fitted to its own body.** Measuring
that saddle's standoff gives an exact numeric target instead of eyeballing. Fix was an in-place float
rewrite scaling one shape 0.915 in X/Z about the horse's back line, Y untouched, so the saddle top stays
put while the flaps pull in.

**Check the whole order before assuming one fit is enough:** all 18 replacer horse bodies shared one
identical barrel, so one refit covered every horse — and the fatter bodies still sitting in another
patch mod were **dead** (zero ARMA records point at them). Do not calibrate against a dead mesh.

## Bodies, BodySlide groups and lanes

- **A male outfit's female ARMA models can be vanilla placeholders BY THE AUTHOR** (bandit gear on the
  female record). Never "fix" them, and never convert them to a custom body — you would mint bandit-mesh
  ARMAs.
- **A multi-body BodySlide REFERENCE pack ships loose body meshes and slider sets that write the body
  paths.** Keep it below the BodySlide output mods and NEVER in a batch-build group.
- **An outfit whose BodySlide group was not built for a body renders INVISIBLE on that body** (a heavy
  set with no prebuilt HIMBO meshes vanished on males). Check which groups were built, per body lane.
- **An `.osp` can build to a different path than the ARMA's prebuilt one** (`!UBE\armor\[UBE]_<name>\`
  vs the author's folder). Repoint the ARMAs at the built path so the preset-built mesh wins and future
  rebuilds land right.
- Two BodySlide projects that write the SAME output file (a plain and an SMP skirt) get ONE member in
  the build group — the other silently overwrites.

## Texture bake gotcha

A "the dirt looks sootier than it used to" report traced to a **premultiplied-style bake**: RGB darkened
toward black in proportion to transparency (faint pixels ~3.4× darker; RGB never exceeding alpha) with
alpha edges blurred ~15%. Under a membrane blend `skin * (colour + 1 − alpha)`, correct fringes multiply
skin by ~1.0 (invisible) while these multiply by ~0.87 — dark halos and black-red blood edges.

Every texture CRC, shader winner, mod order and plugin order was identical to the shipped list. **The
"downgrade" was the source pack itself.** Fix is to keep the alpha (it IS the UV layout) and rebuild RGB
as straight-alpha colour — naive `RGB/alpha` overshoots into a light halo.

Also worth knowing: mesh/record converters do **not** convert textures. A texture authored for one UV
layout must be re-baked for another.
