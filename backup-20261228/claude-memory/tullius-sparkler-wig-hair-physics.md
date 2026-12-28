---
name: tullius-sparkler-wig-hair-physics
description: White slivers in Tullius hairs = FSMP disableSMPHairWhenWigEquipped killing headpart strand physics; flipped to false 2026-08-14
metadata: 
  node_type: memory
  type: project
  originSessionId: d15e4bd5-fa87-482f-a658-e81378a21451
  modified: 2026-08-14T10:59:21.706Z
---

**Symptom (2026-08-14):** short white slashes "in" some Tullius hairs (player wore 0000617_Viki).
Braids simulated fine; small strand pieces froze stiff, poking through, catching light as white
slivers.

**Architecture that makes it possible:** Tullius SMP Hair 3 splits each style across TWO carriers —
the visible braids are an SMP **wig** (ARMO, bodyslide-built, e.g.
`Meshes\SMP Wig7\617_Viki_1.nif` in the UBE Bodyslide output) while the **HDPT** hair record has NO
model and contributes only ExtraParts: hairline + `KSSMP_Sparklers`/`_HL` strand meshes + virtual
collision helpers. 459 sparkler HDPT records across the three Tullius esps (~230 styles). Both
halves skin to the same SMP bone chains (`Sparklers L/R/Back` — those are the braid chain names).

**Root cause:** FSMP 3.5.0's `configs.xml` default `<disableSMPHairWhenWigEquipped>true</>` —
an anti-double-physics guard. Wig equipped → headpart hair physics off → sparkler strands freeze at
bind pose. NOT the 08-13 FSMP downgrade itself, and NOT missing textures/xmls (all verified
resolving; Sanguine's Trade ships a byte-identical stray copy of Sparklers.xml — harmless).

**SUPERSEDED SAME DAY — the FSMP theory was WRONG.** The flag flip changed nothing in game and was
REVERTED to `true`. A sparkler-strip test patch was also built, then reverted before testing
(parked as `mods\_parked - Tullius Sparkler Strip`; profile restored from `.bak-sparkler-20260814`).

**Actual cause (user's tip "only since CS"): Community Shaders "Hair Specular" feature** —
Enabled, HairMode 1, glossiness 70 in `overwrite\SKSE\Plugins\CommunityShaders\SettingsUser.json`.
Its anisotropic highlight follows mesh tangents; Sims-ported hairs (Tullius) have inconsistent
tangent/UV islands, so the highlight breaks into stable random bright/dark patches. ENB never ran
this path. Fix applied 2026-08-14: `"Hair Specular".Enabled` → 0 (backup
`SettingsUser.json.bak-hairspec-20260814`). If the user wants CS hair highlights back, tune in the
CS in-game menu: HairMode 0 (simpler model, forgiving of bad tangents) or lower glossiness —
re-enabling at defaults brings the patches back on ported hairs.

**FSMP version state:** 3.5.0 AVX (2026-07-02 file) works — armor-SMP and (post-fix) headpart-SMP.
4.0.1 is STILL the newest release (2026-07-05, unmoved since); it simulated NOTHING on 08-08
(4.x reads configs.JSON, not configs.xml; needs SKSE Menu Framework — now installed). No 3.x
newer than 3.5.0 exists. Stay on 3.5.0 until 4.x matures.

**Diagnostic tools for next time:** FSMP 3.2.0+ has the `smp report [warnings] [gear]` console
command that writes a full SMP xml/nif error report. Physics xml bindings live in the NIF's
NiStringExtraData (raw-grep for `.xml`), not in nif_inspect's texture sections.
