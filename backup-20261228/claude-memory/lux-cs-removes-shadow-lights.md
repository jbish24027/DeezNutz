---
name: lux-cs-removes-shadow-lights
description: Fires/lanterns not casting shadows is Lux CS by design — it buries 1004 Lux Orbis light refs and attaches only NS (no-shadow) lights via Light Placer
metadata: 
  node_type: memory
  type: project
  originSessionId: 518370ea-dafe-4122-92d6-05892f0f606c
  modified: 2026-08-15T18:22:12.204Z
---

Lux CS (Nexus 153919, v2.6.0, at `mods\[NoDelete] Lux CS`) is why fires and lanterns stopped casting shadows. Verified 2026-08-15.

Two mechanisms, both by design:

1. `Lux Orbis CS.esp` overrides 1006 placed refs and moves **every one** to Z = -30000. That buries Lux Orbis's own light refs out of the world. 1004 of them win. It also retunes 45 Lux Orbis LIGH records for ISL: FOV 90 to 4, FalloffExponent 5 to 0.05, flags gain bit 0x4000. ShadowOmnidirectional is kept, so this is a falloff conversion, not a shadow strip.
2. The Light Placer JSONs in `LightPlacer\Lux CS Patch\` attach lights to meshes, and every Lux light they use is the `NS` (No Shadow) half of Lux's shadow/NS pair: `Lux_EmberFireOmniNS`, `Lux_FakeFlickerNS`, `Lux_DefaultLanternNS`.

So a fire casts shadows only where Lux's own placed ref survives AND uses the shadow variant.

Proof points:
- Working Northern Roads campfire has `13708F:Lux Via.esp` -> `LuxVia_EmberFireOmni` (ShadowOmnidirectional) sitting on it. Lux Via has no CS plugin, so its refs are untouched.
- Broken Chillfurrow brazier's only light is `00084F:Lux Via.esp` -> `LuxVia_EmberFireOmniNS`.
- Broken Whiterun Kynareth brazier's only light `00081F:Lux Orbis.esp` -> `LuxOrbis_FarmEmberFireOmniNS`, buried at Z -30000 by Lux Orbis CS.esp (was -3528.077).

Shadow-casting twins all exist in Lux.esp and can be referenced by EditorID from a Light Placer JSON: `Lux_EmberFireOmni` 033257, `Lux_EmberFireOmniHalf` 002F7B (ShadowHemisphere, cheaper), `Lux_DefaultLantern` 0FBD43, `Lux_FakeFlicker` 11533B.

**THE SHADOW FLAG IS A TRAP UNDER CS 1.8.0.** Verified 2026-08-15 by reading the installed shader source. `Shaders\LightLimitFix\LightLimitFix.hlsli` gates every Shadow-flagged light on `ShadowBitMask`, and `Shaders\Lighting.hlsl` acts on it with a bare `continue`. So a shadow light that does not hold a shadow-map slot contributes **ZERO light**, not merely zero shadow — the fire goes black, not flat. Only 4 slots exist (`numShadowLights = min(4, ...)`), handed out per draw pass by camera-ranked luminance, and ISL makes that rank collapse as 1/d². Backing away therefore deletes the light outright, in a single frame. Second regression from the same flag: `Effect.hlsl`, `Particle.hlsl` and `Water.hlsl` skip Shadow-flagged lights unconditionally, so the flame sprites, smoke and nearby water stop being lit at any distance. CS PR #1941 fixes this (budget 16, over-budget renders unshadowed) but is NOT in 1.8.0. The cure is to PAIR each shadow bulb with an NS sibling at the same point, so losing the slot costs only the shadow, and to scope shadow blocks with `whiteList` (capital L, sibling of `points`, FormIDs as `"0x00DCC21"` strings).

**Pairing converts the blackout into a dimming, but POP MAGNITUDE == SHADOW STRENGTH.** Measured 2026-08-15. Two co-located bulbs, one shadowed one not: the unshadowed one fills the shadow back in, so the visible shadow is exactly the shadow bulb's share of total light — and that same share is what vanishes when the slot drops. Shadow bulb at 40% gave an invisible shadow and no visible pop; at 77% gave a good shadow and a bad pop. There is no split that gives both. The 4-light cap is ENGINE-level, not just CS (`iShadowMaskQuarter=4`, shader `min(4, ...)`), so the only stable configuration is few enough shadowcasters that they never contend. Light Placer `whiteList`/`blackList` accept a ref ID, base ID, **parent cell ID, worldspace ID or location ID** (the wiki example uses the Location EditorID `WhiterunDragonsReach`), which is the tool for scoping. Whiterun exterior alone has 12 ember refs requesting shadows.

**Why:** the symptom looks random by location, which sends you hunting ENB/CS settings or LIGH flags. It is neither. It is which light record a given spot resolves to.

**Light Placer needs THREE things, not one.** Naming a shadowcaster lightbulb is NOT enough — a Light Placer light stays shadowless unless the JSON `data` block ALSO carries the `Shadow` flag and a `shadowDepthBias`. Per the wiki: "Shadow casting lights require a shadowcaster lightbulb form, `Shadow` flag, and `shadowDepthBias` to prevent shadow striping", with a hard guidance limit of **4 shadowcasters per cell**. That per-cell limit is almost certainly what broke [[shadowcasting-lights-patch]]. So never flip lanterns/candles/chandeliers globally — there are many per cell.

**How to apply:** to restore shadows, edit the Light Placer JSON to name the non-NS twin, add `Shadow` to `flags`, and add `shadowDepthBias` (26.0 is the wiki's example value) — rather than flipping flags on base records. Do NOT repeat the mass LIGH flag flip in [[shadowcasting-lights-patch]] — that one failed and was reverted. Watch for double shadow casters at spots that already have a surviving Lux shadow light. `ISL Helper SKSE` is enabled with convertRefrs=1 and excludeLightPlacer=1, so it converts placed refs at runtime but skips Light Placer's. Mind [[powershell-brackets-glob-trap]] — the folder name starts with `[NoDelete]`. Check MO2 is closed first, per [[never-override-explicit-choices]].
