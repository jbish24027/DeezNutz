---
name: hearthfire-build-mode-concept
description: "Hearthfire workbench \"Fallout 4 style placement mode\" concept; Frontier scrapped, SkyBuild is the reference engine"
metadata:
  node_type: memory
  type: project
  originSessionId: 39f32518-1d4f-4232-8e48-a142a460f756
  modified: 2026-11-12T11:54:04.363Z
---

Concept (started 2026-10-30, session "Hearthfire workbench placement mode"): activating a Hearthfire workbench offers "Build normally" or "Placement mode" (Fallout 4 style place-and-snap).

- **Frontier (Nexus 195318) is scrapped** by the user. Do not bring it back.
- 2026-11-12: user pointed at **SkyBuild** (Nexus 196275, v0.0.2, GPL-3, source github.com/Sokco/SkyBuild) and at how Fallout 4 itself does it. Zip is in `C:\Users\User\Downloads\to add to skyrim`. Not installed yet.
- SkyBuild facts read from the zip/source: build mode turns on while the Construction Hammer `SkyBuild.esp|005900` is equipped (no Papyrus/mod-event entry point; only Papyrus natives are weapon-rack ones). Pieces + costs live in JSON packs at `SkyBuild\packs\*.json` (base pack: 42 pieces, costs already use Hearthfire sawn logs `HearthFires.esm|00306C`). Materials come from inventory or nearby owned containers. Has undo, 100% refund, live navmesh, terrain sculpting. Interior support not verified.
- My plan idea (mine, not yet agreed): small bridge = workbench choice box that equips the hammer + a custom Hearthfire pack. Fork the DLL only if a build-area limit or script trigger is wanted.

- 2026-11-12 later: user asked to "rip FO4 building"; explained engine code can't be ported, agreed to recreate the behaviour. **User's must-have: pick ALL furniture and decorations from menus and freely place them in homes, Sims feel.** User said "plan but not start". Plan note: `D:\1. MOD STUFF\authoria-repo\notes\gameplay-and-mods\PLAN-HOME-BUILD-MODE-20261112.md` (4 phases, 4 open questions: which homes, costs or free, all mods or curated, SkyBuild base OK).

- **Decisions 2026-11-12 (do not re-ask):** three Hearthfire homes first; workbench offers vanilla building OR the overhaul; pieces cost materials; extensive catalogue in Fallout-style sections; build on SkyBuild, reuse everything possible. Next = Phase 0 trial install on AZURITE, awaiting user OK.

**Why:** avoids re-discovering this in the next session.
**How to apply:** start from here; ask before installing. Trial belongs on the AZURITE test profile.
