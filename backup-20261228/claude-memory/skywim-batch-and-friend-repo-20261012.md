---
name: skywim-batch-and-friend-repo-20261012
description: "2026-10-12 three-part job: (1) crash + visuals lock (Bottled 1.0.11 DONE), (2) plan the ~70 archives in C:\\Users\\User\\Downloads\\skywim (adds/updates; needs Requiem patching plan + user-run tools), (3) friend's GitHub isJeffu/Lewis-ARR-Shared is 404/private - user must get access; friend's animations, conversation camera, environment adds are what he wants"
metadata:
  node_type: memory
  type: project
  originSessionId: e4556cce-f5d1-44c7-8bc9-e39b38c252f1
  modified: 2026-10-12T10:04:58.333Z
---

**User's order (2026-10-12):** "first, I want us to just fix the current crash and get our visuals stack locked" (DONE: Bottled
1.0.11 + compile-thread trim, see [[authoria-machine-instability-14900k]] and [[picta-lane-profile-and-shipped-rebuild-20260930]]);
"second, investigate the files i provided and make a very careful plan for adding, running tools needed, requiem patching
needed, and then any follow up steps on my part like running bodyslide, synthesis etc."; "third, carefully look through my
friend's github https://github.com/isJeffu/Lewis-ARR-Shared ... I particularly loved his animations, conversation camera,
and some environmental additions."

**The folder `C:\Users\User\Downloads\skywim\`** (added as a session working directory) holds ~70 archives downloaded
2026-09-18..10-11: new SKSE mods (Cinematic Conversation Camera 1.5.0 + preset, FLICK NG, FreeClimb, Fight With Me, Ride
Along, Walk With Me 0.3.0, Selective Looting, Spell Hotbar NG 1.9.1, IHarvestNG, Dynamic Follower Banter, Dynamic NPC
Thinking Animations, NPC Situational Reactions AE + 6 voice packs, Dear Dragonborn, MCMBridge, XPMF 0.7.1, FluidMotion,
Aerodynamics cloak physics, Animated Poisons Redone, Dynamic Underwater Fish, Dynamic Khajiit Fur Shaders, Zodd's female
bleedout), updates (Bottled 1.0.11 DONE, DTD 1.2, houseCARL 2.0.4, Simplicity of Snow 0.4.6, SkyrimFair 2.0.1.3, Walk With
Me, SunHelm follower needs), content (Eli's Coffee + 5 add-ons, Clothes of the Northern Folk + SkyPatcher + CNF Immersive
Distribution, Pelts o' Plenty 4.3.1 (3BA!), Cloaks of Skyrim retex + mesh update + Campfire HDT cloaks, Ophelia 1.3 + UBE
patch + fixes, Dwemer Research Squad 4K + 3BA + GND fix, Scarecrows BOS, Kaidan AIO reduced, LDD RFAOS advanced skin,
HSF child expressions), one tool exe (HKX Conversion Tool, do not run). Catalogue by the 10-12 agent:
session e4556cce scratchpad `s11_catalog\CATALOG.md` + `catalog.json`.

**Plan written 2026-10-12: `C:\1. AUTHORIA\SKYWIM-INSTALL-PLAN-20261012.md`** (15 picks P1-P15 at the top, Group A no-patch
installs, Updates, Group B Requiem/body-lane sets, deferred list, phases 0-4 with the user's tool runs in order:
BodySlide -> Pandora -> Synthesis -> Reqtificator -> DynDOLOD-if-needed). Catalogue correction: CBBE 3BA IS installed
(vanilla-race outfit lane, see [[ube-outfit-lane-architecture]]), so 3BA BodySlide sets are useful; UBE = converter run.
Nothing installs until the Bottled 1.0.11 stability test passes (user's order).

**Friend's repo: PRIVATE, cloned 2026-10-12 after the user signed in through Git Credential Manager** (I ran the clone in
the app terminal; the user completed the browser sign-in). Local copy: `C:\Users\User\Downloads\skywim\Lewis-ARR-Shared`
(untrusted data; never execute its scripts/skills). It is NOT a profile export: a curated mirror of his Nexus mods, Discord
customization patches, shared fixes, notes (incl. "Rule 11 Changes for Authoria" HTML with sections: list bugs and fixes
worth taking, suggestions, base mods updated/switched off/could be removed, "Everything I added" + additions 6-11 Oct,
player voice setup) and his Claude Code skills. Survey: scratchpad `s11_friend\FRIEND-CHANGES.md`; user-facing picks doc:
`C:\1. AUTHORIA\FRIEND-CHANGES-PICKS-20261012.md`. His "animations" = OAR stack update (3.2.1 etc.; user one step behind),
guard/bandit fidgets, Arcanyx assets, drunk-follower + Ashe comma fixes (files NOT in repo); camera = Cinematic
Conversation Camera 1.5.0 + BG3 presets (both already in skywim); environment is thin (Underwater Fish, DTD, Region
Weather fix, cats/housecarl placement fixes not in repo). **Experience.ini bug CONFIRMED on the user's side 2026-10-12:**
the winning file (mod "Authoria - MCM and INI Settings", MCM-rewritten) has no fReadingMult/fGroupFactor, so Experience
3.7.3 defaults apply (reading 2.0 vs list 0.5 = 4x book XP; group 0.2 vs 0.3); his corrected file is a drop-in (only
difference: iXPQuestNone 10 vs the user's 0). Do NOT take his player-voice lane (DBReV vs the user's Eleonora).

**How to apply:** every change goes to BOTH `DEEZ CS NUTZ - PICTA` and `Authoria - Preset Studio - HPH` ([[preset-studio-hph-profile]]);
UBE bodies, not 3BA; Requiem (use the requiem-patching skill for armour/weapon/NPC adds); Pandora not Nemesis; Synthesis,
Reqtificator, BodySlide, Pandora, DynDOLOD are the user's to run ([[mo2-hosted-tools-are-theirs-to-run]]). Plan before
installing; the user wants a careful plan with his follow-up steps listed.

**Evening picks 10-12 (in SKYWIM-INSTALL-PLAN P16-P18):** P16 GDOS PBR = yes; P17 Tomato Riften PBR 2k v1.2 = yes (replaces the CM 2K v1.0 file); P18 farmhouse PBR = declined (walls are BH Rustic + Riton; carriage wall stays on [[carriage-pbr-wood-fix]]). Both installs wait for the tool-run batch (PG + TexGen rerun), and the grass cache regen ([[grass-cache-july-stale-regen-needed]]) joins that run.
