# Plan: Home Build Mode (Fallout 4 style, Sims feel)

Date: 2026-11-12. Status: **PLAN ONLY. Nothing installed, nothing built.**

## The goal, in the user's words

- Pick **all my furniture pieces and decorations from menus** and **freely place them in my homes**.
- It should feel a bit like playing The Sims.
- Walk up to a Hearthfire workbench and choose normal building or placement mode.

## Must-haves

1. A browsable menu of furniture and decorations (categories, pictures, search).
2. Free placement inside homes: move, rotate, raise and lower, nudge.
3. Move or remove things after they are placed.
4. "Build normally" still opens the usual Hearthfire menu.

## Wanted (the Fallout feel)

5. Enter build mode from the workbench, no hammer.
6. A build area around each home with a visible border.
7. A category bar along the bottom with costs.
8. Green or red placement preview.
9. The workbench is the materials stash.
10. Scrap and store.

## Approach

Build on SkyBuild (Nexus 196275, GPL-3, source github.com/Sokco/SkyBuild). It already has
placement, snapping, costs, undo, saving, thumbnails, search and live navmesh.
Fallout 4's own files are not copied; the behaviour is recreated with Skyrim pieces.

## Phases

### Phase 0: Trial of stock SkyBuild (small)
- Install on the AZURITE test profile only, fixed slot, no LOOT.
- User tests on a new game: does placement work **inside** a Hearthfire house, with
  Community Shaders on, and do followers walk through a build after "Update Navmesh".
- **This decides everything.** If interiors fail, Phase 2 must fix that first.

### Phase 1: The catalogue and the workbench choice (about 1 to 2 sessions, normal model)
- No C++. Delivers must-haves 1 to 4.
- A local script scans the load order and writes SkyBuild packs:
  furniture, containers, lights, rugs, wall decor, clutter, plants, crafting stations.
  Sorted into Sims-like categories (Seating, Beds, Tables, Storage, Lighting, Decor, Kitchen, Crafting).
- Hearthfire pieces priced like their Hearthfire recipes; everything else by a simple rule
  or free (user choice below).
- Small plugin: activating a Hearthfire workbench shows "Build normally / Placement mode".
  Placement mode equips the SkyBuild hammer; leaving it puts the hammer away.

### Phase 2: Fork the DLL for the Fallout feel (several sessions, expensive model)
- Items 5 to 10 above. Enter and leave from the workbench, build area per home,
  workbench stash, bottom category bar, scrap and store.
- Before starting: read the user's own Fallout 4 files to match behaviour exactly,
  then give a per-item estimate and wait for OK.
- Each item is separate, so the user can stop after any of them.

### Phase 3: Polish and Authoria integration
- Requiem pass on the hammer (it is a weapon record). Voice, UBE/HIMBO, Seasons:
  expected inapplicable, confirm at install.
- Save the fork source in authoria-repo.

## Risks

- SkyBuild is v0.0.2. Each author update means re-merging the fork.
- It hooks rendering, input and navmesh. Needs testing against Community Shaders.
- Placing "everything" can include objects that misbehave when spawned (scripted or
  quest items). The scan will skip those types and keep a block list.
- Interior support is unverified.

## Decisions (user, 2026-11-12)

1. **Homes:** the three Hearthfire houses to start (Lakeview, Windstad, Heljarchen).
2. **Workbench choice:** vanilla building OR the overhaul, picked at the workbench, so the
   house structures can still be built exactly the vanilla way.
3. **Costs:** yes, pieces cost materials.
4. **Catalogue:** extensive, organised in sections like Fallout
   (top sections, then sub-sections: Structures, Furniture, Decorations, Lighting, Storage, Crafting, Kitchen, Plants).
5. **Base:** build on SkyBuild and reuse whatever exists to keep the scope small.

## Cost rule (my proposal, not yet agreed)

- Hearthfire pieces: same materials as their Hearthfire recipes.
- Everything else: a simple rule by type and size (for example wood furniture = sawn logs
  and nails, metal = iron ingots, cloth = leather or linen), scaled by the object's size.
- SkyBuild's cost multiplier stays available for tuning.

## Next step

Phase 0 trial. Needs the user's OK before any install (writes to mods and the AZURITE profile).
