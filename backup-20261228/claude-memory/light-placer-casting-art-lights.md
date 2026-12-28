---
name: light-placer-casting-art-lights
description: "Spells in hand emit no visible light because vanilla hand lights are radius 30-50; fixed 2026-09-09 with a Light Placer casting-art config (formIDs = ARTO) in Glow Coverage, 165 arts / 83 bulb groups, ISL-tuned; in-game test pending"
metadata: 
  node_type: memory
  type: project
  originSessionId: 1a7f8c8a-a94f-4375-919f-24148225a544
  modified: 2026-09-09T10:16:43.240Z
---

**Symptom (2026-09-09): "light should emit from spells in my hand".** Not a bug. The vanilla
MGEF CastingLight records are intact (USSEP winners): MagicLightFireInHand r36 fade 3,
FrostHand01 r50, ShockHand r30, HealHand01 r50 - a hand's width, so nothing reaches a wall.
Cleared as causes: Requiem MR keeps the vanilla hand lights; LP's Lux CS `skyrim.esm`
blacklist only hits `TESObjectLIGH::Clone3D` / `TESObjectREFR::AttachLight` (placed refs,
torches exempt via kCanCarry), never the caster's light; CS LLF logs "Unlocked magic light
limit"; ISL Helper skips every MGEF/PROJ/EXPL/HAZD-referenced LIGH (magicFXSkipped=405).

**Fix shipped:** `mods\houseCARL - Authoria - Glow Coverage\LightPlacer\Authoria\Authoria_SpellHandLights.json`
(no plugin, save-safe; Glow Coverage is enabled in exactly the 3 profiles that run LP + CS AIO).
Light Placer 4.2.1.1 has casting-art lights since commit e1ca1d8 (2024-12-13): hook
`ActorMagicCaster::AttachEnchantmentVisuals` -> `AddCastingLights`; key = casting ART (ARTO)
FormID via `"formIDs"` (or the art's model path via `"models"`); attach node = the attached
casting art (player 3rd person) or the actor's magic node (NPCs); one light per casting source;
detached with the art. Applies to NPC casters too. `RE::GetFormID` accepts `0x01B211~Skyrim.esm`.
Data keys in 4.2.1: light, color, radius, fade, fov, cutoff, size, shadowDepthBias, offset,
rotation, externalEmittance, conditions, conditionalNodes, flags, controllers.

Bulb per art = the LIGH the load order's own winning MGEFs pair with that art most often
(census: 4278 MGEFs with CastingArt, 230 arts, 131 lights; files casting_art_census.json/.md +
build_spell_hand_lights.py in the 09-09 scratchpad, copies described in
`C:\1. AUTHORIA\SPELL-HAND-LIGHTS-20260909.md` and `...-COVERAGE-20260909.md`). Tuning: fade 0.6
(fire 0.7), cutoff 0.1, radius 350, flags `InverseSquare|IgnoreScale|PortalStrict`. Skipped 60
arts with no paired light and 5 Triumvirate shadow arts whose light is Negative.

**Why:** the obvious fixes (SJG Lights On, LIGH radius overrides) give vanilla-falloff blobs in an
inverse-square world and need a plugin; LP does it per casting art with no plugin and ReloadLP
tuning.

**How to apply:** for any "X should glow while held/cast" request, check the MGEF CastingLight
radius first (30-50 = invisible by design), then add the ARTO FormID to this JSON. With
`InverseSquare` and a vanilla bulb ALWAYS write `cutoff` - the default is the record's
FalloffExponent (1.0) and collapses the light. Do not use Negative-flagged bulbs. Light colours
were never subject to the flora hue bug ([[cs-flora-color-investigation]]), so vanilla school
colours are fine. Related: [[two-light-systems-check-mesh-first]], [[light-placer-model-path-verbatim]],
[[lux-cs-removes-shadow-lights]], [[non-dynamic-lights-sweep]]. In-game verdict pending as of 09-09.
