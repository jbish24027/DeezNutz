---
name: lashivious-lashes-shared-mesh
description: Lashivious lashes never render the picked variant because all 25 share one mesh whose baked texture is Deliah; fixed 2026-07-29 with per-variant meshes
metadata: 
  node_type: memory
  type: project
  originSessionId: 1225286a-1b6d-48e1-acb2-2cf81699ccc3
  modified: 2026-07-29T16:00:58.536Z
---

**Symptom:** pick a Lashivious lash in RaceMenu — looks right in the menu, wrong after confirming
and after every reload. Reads as "reverted to default", which sent two sessions chasing the wrong
layer (see [[ube-racemenu-slider-map-conflict]], which is a genuinely separate bug fixed the same day).

**It was never a persistence failure.** Proven by decompressing the save: the player's ActorBase
head-part list in the `.ess` carried `0xFE57C878` = `00UBE_LashiviousLashes21` next to
`00UBE_FemaleHead`/`00UBE_FemaleMouth`, and the race default `00UBE_HumanFemaleLashes`
(`0x95016C8B`) was **absent**. The pick saves fine; it just doesn't render.

**Root cause:** all 50 Lashivious head parts (25 female + 25 `_M`) pointed at ONE shared mesh
`!UBE\Lashes\EyeFemaleLashes.nif` and differed only by TextureSet. That mesh has
`textures\!cor\lashes\eyelashesDeliah.dds` baked into its `BSShaderTextureSet`. Whenever the
runtime TextureSet override doesn't reach the rebuilt head, every variant renders as **Deliah** —
which is also exactly what the race default looks like (its `TextureSet` is a null link), hence the
"it reverted" reading. UBE's own 17 lashes never do this because each ships its own mesh
(`EyeFemaleLashesAda.nif` …) with textures baked in.

**Fix applied 2026-07-29** — do what UBE does for its own:
- Mod `Authoria - Fix - Lashivious Lashes Per-Variant Meshes` — 25 copies
  `EyeFemaleLashesLashivious1..25.nif`, each with tex[0] = `…\LashiviousLashes\lashN.dds`,
  tex[1] = the shared `…\LashiviousLashes\n.dds`.
- Plugin `Authoria - Fix - Lashivious Lash Meshes.esp` (mod folder
  `houseCARL - Authoria - Fix - Lashivious Lash Meshes`) repoints all 50 `Model.File`s.
  TextureSets deliberately LEFT in place — belt-and-braces: if the override applies it names the
  same texture, if it doesn't the mesh now carries it.
- Placed just before `AMONENB.esp`, group `Authoria - Outputs`. It is the **last regular ESP**
  (index 234; the tail plugins `Authoria - Master Patch - FWMF.esp` and `AMONENB.esp` are ESL),
  so nothing shifted on a live save.

**EQUIP-VANISH BUG — SOLVED 2026-07-29 (workflow-verified, primary-sourced).** Lashes vanished on
outfit equip because of **BeardMaskFix.dll** (installed in this order): it hooks the engine's
equip-time head-part visibility pass (`TESNPC::DismemberHeadParts`, AddressLib ID 24724) and hides
the FIRST `Type=FacialHair` head part whenever any worn item's **ARMO slot mask includes biped
slot 44** — sex-agnostic, geometry looked up BY NODE NAME from the record's EditorID, mesh content
never consulted (which is why every mesh-level fix attempt was a no-op). Slot-44 body wear is
abundant here: 123 ARMO records across 27 plugins incl. UBE-converted outfits (verified: DDV Hal's
casual ARMO = 32/34/38/44). Vanilla NEVER hides FacialHair on equip (it only handles kHair) — the
"engine strips FacialHair from females" theory was REFUTED; the default lash is sexless-Playable
and vanished identically. Trap for next time: **the worn mask is built from ARMO BOD2 slots, not
ArmorAddon slots** — diffing ARMA slots proves nothing about equip-time hiding.
**FIX (applied):** retyped all 85 UBE lash HDPTs (50 Lashivious + 17 named F + 17 named M + default
016C8B) from FacialHair to **custom numeric Type 160** in `Authoria - Fix - Lashivious Lash
Meshes.esp`, + slider line `UBE_Lashes = 32, HeadPart, 160` in both [Male]/[Female] of
UBE_Merged.ini. Both the vanilla pass and BMF match strictly on the type enum → type 160 escapes
every hider. Precedents IN THIS ORDER: LDD beards for UBE = type 169 (female facial hair, same
races, same ValidRaces 05A177), Chooey ears 110, Cuyi antlers 109; documented by Horns Aplenty
(needs RaceMenu ≥0.4.15; installed 0.4.20). BMF kept installed (male NPC masked-beards need it).
Type ints in use (avoid): 0-6, 53, 54, 68, 69, 71, 109, 110, and the whole LDD 169–185 band.
Residual caveats: lashes moved off the native Facial Hair slider to the new "UBE_Lashes" slider
(Eyes section); FacialHair auto hair-tint is lost (cosmetic; HairColourSync installed if wanted);
old .jslot presets need one reselect; new-character chargen auto-attach of the retyped default
016C8B (wired into all 10 UBE RACE HeadData entries) should be verified once.
Sub-mystery (named lashes never listed in RaceMenu): record layer exonerated except ONE perfect
discriminator — all 50 listed Lashivious carry a TextureSet, all 34 unlisted named have
TextureSet=null. If they still don't list on the new type-160 slider, add TXSTs pointing at their
own baked textures. Also on the suspect list for playability filtering: po3 Headpart Whitelist
(check Data/HeadpartWhitelist/*.ini if installed).
Mesh-level eliminations (kept for the record — do not re-try): partition value 32 vs 30 (UBE eyes
sit on 32 and never vanish), BSDismemberSkinInstance presence (Elvira's partition-free mesh
vanished identically), NiAlphaProperty (brows identical, never vanish). All mesh experiments
REVERTED; only the per-variant texture fix remains on the meshes.

**SECOND, INDEPENDENT BUG on the same meshes (found after the first fix shipped):** lashes then
survived save/reload but vanished **the moment an outfit was equipped**. Cause: the lash meshes carry
a `BSDismemberSkinInstance` partition of **32 (SBP_32_BODY)** — the *cuirass* slot — so equipping any
slot-32 body piece makes the dismemberment logic hide the lashes along with the skin body. Compare
within UBE itself: `femaleHead_tangent.nif` = **30 (SBP_30_HEAD)** + 43 (EARS), `FemaleBrows.nif` =
plain `NiSkinInstance` with **no** partitions — neither vanishes. Fixed by `nif_set set_partition`
32 → **30** on the templates (+0 bytes, so the same digit-substitution propagation still applies).

UBE's own 18 lash meshes (the 17 named variants + the race-default `EyeFemaleLashes.nif`) had the
same partition-32 flaw and were fixed too — but as OVERRIDE COPIES inside
`Authoria - Fix - Lashivious Lashes Per-Variant Meshes` (mod priority 247 beats UBE's 1851), so
UBE's shipped files stay pristine and a UBE update won't silently revert the fix. 17 needed the
edit; `EyeFemaleLashesElvira.nif` has a plain `NiSkinInstance` with NO partitions (like the brows)
and was already immune — `nif_set` refused it loud rather than inventing one. All 43 lash meshes
(25 Lashivious + 18 UBE) are now partition 30 or partition-free.

**Technique worth reusing:** SE saves are LZ4-block compressed. A ~40-line C# LZ4 block decoder via
`Add-Type` decompresses a 29 MB body in ~40 ms, after which searching for a runtime FormID
(regular = `modIndex<<24|localID`; ESL = `0xFE000000 | slot<<12 | localID&0xFFF`, slot read from
`skse64.log`'s remap table) proves what the save actually holds. That turned this from inference
into fact. Only 4 `nif_set` calls were needed for 25 meshes: edit a 1-digit and a 2-digit template,
then propagate with **length-preserving** byte substitution (`lash1`→`lash2`, `lash10`→`lash11`).

**Why:** the symptom points at the wrong layer — it looks like the head part isn't saving when the
head part is saving perfectly and only the texture is wrong.
**How to apply:** for any "picked head part doesn't stick" on this list, first check whether the
variants share one mesh and differ only by TextureSet; if so it's this bug, not persistence. And in
PowerShell remember variables are CASE-INSENSITIVE — `$pl` clobbered `$PL` here and corrupted two
profile files (recovered from the `.bak_lashplugin` backups taken first; always take them first).

**2026-08-17 CRITICAL side effect found:** the type-160 retype of all lash parts included
`00UBE_HumanFemaleLashes`, which is ALSO the UBE races' DEFAULT female head part. At type 160 nothing
supersedes it, so every female UBE NPC carried a part no baked facegen contains -> the engine rebuilt
every baked UBE NPC head (Lydia's "brownface", Serana's bald+dark, double lashes on both). Fixed by
removing that part from 00UBE_NordRace's female default list in `Authoria - Patch - Serana UBE Face.esp`
(other UBE races still list it — fine while no baked NPC uses them, but remove it from any race that
gets a baked NPC replacer). See [[serana-ube-multiform-bald-dark-face]].
