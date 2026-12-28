---
name: player-dirt-overlay-bridge
description: Enora's Dirt and Blood dirt is drawn as RaceMenu overlays (Zaki UBE set) by "Authoria - Patch - Player Dirt Overlays"; NPCs keep D&B's shaders; built 2026-08-21, in-game test pending
metadata:
  type: project
---

Built 2026-08-21 at the user's explicit choice ("I'd like this to be the dirt that shows on my
player... the other overlay is fine for NPCs"). Two mod folders: "BISR - Zaki Renewed - UBE Set A"
(Nexus 139868 textures, duplicates omitted) and "houseCARL - Authoria - Patch - Player Dirt
Overlays" (ESL; 4 player-only MGEF mirrors of Dirty_Effect_DirtN_UBE without HitShader + script
Authoria_PlayerDirtOverlay; the _UBE effects get GetIsID Player == 0; the 4 dirt SPELs get the new
effect; GLOB Authoria_PlayerDirtStage arbitrates the add-before-remove stage race).
Placement: above "Ultimate Body Enhancer - Dirt and Blood" / plugin right after its esp, group
"Authoria - Master Patches" — via _tools\mod-install-helpers\insert_player_dirt_overlays.py
(refuses while MO2 runs). Full write-up in C:\1. AUTHORIA\DIRT-AND-BLOOD-OVERLAY-DIAGNOSIS-20260821.md.

**Why:** Zaki's UBE set is per-part skin overlays (made for Bathing in Skyrim), not a D&B fill
texture; bridging D&B's stages to NiOverride is the only way to show it without installing BiSR.
**How to apply:** tune opacity via OverlayAlpha on each _PlayerOvl effect (0.3/0.55/0.8/1.0);
another Zaki set = overwrite the same texture paths. Player clothes no longer dirty (skin overlays);
player blood still the UBE bake. ROUNDS 1-3 FAILED in game ("it's unchanged") - cause was three silent script bugs, NOT the plugin: see [[racemenu-overlay-scripting-rules]]. Fixed + recompiled 2026-08-21 17:15, opacity ramp raised to 0.50/0.65/0.80/1.00, Papyrus logging temporarily ON (backup Skyrim.ini.bak-playerdirt-log-20260821 in the CS profile) with Debug.Trace at every decision. Retest pending: body/hands/feet/face on, wash off, reload mid-stage; if it still fails the log names the half that broke. ROUND 2 cause (found via the log + the .ess plugin list): the GetIsID Player condition never matches - see [[getisid-player-never-matches]]. Round 3 redesign 17:55 removes the player test entirely: the 4 UBE MGEF overrides were dropped from the patch, the baked UBE effect was removed from the 4 PLAYER-ONLY dirt spells instead, and the only gate left is HasKeyword UBE_BodyRace==1. On an existing save use MCM > Dirt & Blood > "Restart Player Effects" so the new effect list applies.
Re-check if UBE D&B esp, D&B, or RaceMenu update. CK PapyrusCompiler path is set in houseCARL
(Steam folder "Skyrim Special Edition 489830"); vanilla psc come from Data\Scripts.zip.
Related: [[ube-dirt-and-blood-baked-dark-fringes]], [[mo2-plugingroups-must-be-updated]].


ROUND 4 (2026-08-21 18:06) - ROOT CAUSE PROVEN: the 4 MGEFs had Archetype=ValueModifier, so their script NEVER ran (silent). Set to Archetype=Script + flags matching the working Authoria_WashRadiusEffect. See [[mgef-script-needs-script-archetype]]. Everything fixed in rounds 2-3 (lowercase [ovl] nodes, default.dds free-slot test, 7-key shader stack, dropping GetIsID, removing the baked UBE effect from the 4 player-only dirt spells) was necessary but not sufficient.

ROUND 5 (18:30): visuals moved OFF the magic effect onto QUST Authoria_PlayerDirtQuest (start-game-enabled, Reference alias forced to PlayerRef, alias script Authoria_PlayerDirtDriver) - a 6s poll of HasSpell(Dirty_Spell_Dirt1..4) + Race.HasKeyword(UBE_BodyRace), mirroring the working Authoria_WashQuest. The 4 MGEFs keep the keyword/perk payload but their script was removed. KEY EVIDENCE: with the archetype correct, a full 15-min session still produced zero traces => the player held NO dirt stage; D&B swaps dirt for a BLOOD stage while bloody and blood is out of scope (Zaki Set A has no blood textures). The driver's FIRST POLL trace now prints race/isUBE/dirtStage, which settles it.

ROUND 6 (08-22 05:15): CONFIRMED WORKING - driver log shows Body[Ovl27]/Hands[Ovl17]/Feet[Ovl17]/Face[Ovl25] <- Zaki DirtFX @0.5 and the .skse co-save now carries those textures. User still saw an OLD visual alongside; co-save proves it is a SHADER not an overlay. Ruled out SPID (its form filters are Falmer/Werewolf), Dirty_Spell_NegativeSideEffects (persuasion+disease only; references dirt effects in CONDITIONS), and a stale save (fresh Enora). Nulled HitShader on the 4 Dirty_Effect_DirtN_UBE records - safe, they are referenced only by the player-only dirt spells. Remaining candidate is BLOOD, which is out of scope and unswappable (Set A has no blood texture); driver now logs a full dirt+blood spell census.

ROUND 7 (08-22 05:45) - REAL ROOT CAUSE: magic-effect conditions do not resolve on the player here, see [[magic-effect-conditions-dont-match-player]]. The lingering 'old dirt' was the VANILLA-lane Dirty_Effect_DirtN (filthyfx via Dirty_Shader_DirtN), gated 'UBE_BodyRace == 0' yet drawing on a UBE player. Fix: the player dirt lane is now CONDITIONLESS - each Dirty_Spell_DirtN holds ONLY its Authoria_PlayerOvl effect (no conditions, null HitShader, keeps the Filthy perk + Dirty_Blood_Keyword); the vanilla effect was removed from all four spells. Trade-off: a non-UBE player would get no D&B dirt visual.
