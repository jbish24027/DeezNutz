# Changelog

## 1.1.2 — 2026-10-28

### Fixed
- **The game could hang before the main menu** with some load orders. At startup, the analysis of container leveled lists walked every path through shared or self-containing sub-lists, which can take practically forever with large mod lists. Each list is now walked once per container. Same safety for the faction lookup that follows NPC templates.
- A leveled list that contains itself is no longer treated as "food only".

### Changed
- The log times each startup step (`[Startup] …: start`, then its duration in ms). If the game ever hangs at startup, the last line names the step.

## 1.1.1 — 2026-10-26

No plugin change. The archive is now a FOMOD installer that asks for a preset: **Light**, **Default** or **Harsh**, for players who don't want to edit the JSON. Reinstall and pick another one to switch (it replaces your config file).

## 1.1.0 — 2026-10-25

### Fixed
- **Food placed by location mods was never removed.** Many location mods (Tactical Valtheim, Lawbringer, Spaghetti's, Undeath, The Brotherhood of Old, Skyrim On Skooma…) place their food as *persistent* references. The game loads those once at startup, before the plugin is active, so 1.0.0 never saw them. They are now decided at startup, with the same rules and the same stable roll as the rest.
- Persistent food placed outdoors is classified with its real exterior cell, found from its position, so food in towns, orc strongholds and other settlements stays where it belongs.

### Changed
- References that a quest names directly (forced quest aliases) are never touched.
- New default location override: Dayspring Canyon (Fort Dawnguard and its approach) counts as `barracks`, so the Dawnguard headquarters keeps its food.
- The log reports the persistent food at startup: `[World] Persistent food: …`, with the counts per plugin and per location.

### Notes
- For persistent food, a changed rate (or `world`) in the config applies after restarting the game, not just after loading a save.
- Food that a mod keeps disabled and turns on later with its own scripts (for example some Lawbringer dungeon states) is not handled.

## 1.0.0 — 2026-10-24

Initial release.
