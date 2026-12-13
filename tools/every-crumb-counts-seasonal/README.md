# Every Crumb Counts

SKSE plugin for Skyrim Anniversary Edition that makes food scarce outside towns, inns and shops: placed food is hidden in dungeons and the wilderness, barrels and sacks hold much less food, and hostile NPCs carry little. No ESP, no Papyrus script; everything is applied in memory.

Copyright (C) 2026 narziel.

## License

Every Crumb Counts is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version. See `COPYING`.

It statically links CommonLibSSE-NG (GPL-3.0-or-later with a Modding Exception), which requires this license, and several MIT/BSD libraries. Their notices are in `THIRD_PARTY_LICENSES.txt`.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

## Building

Requirements: Windows, Visual Studio 2022 (C++ workload), CMake 3.25 or later, and vcpkg with the `VCPKG_ROOT` environment variable set.

1. In `CMakePresets.json`, set `binaryDir` and `FETCHCONTENT_BASE_DIR` to folders on your machine (they point to the author's `G:/Skyrim/_build` folder).
2. Configure and build:
   ```
   cmake --preset vs2022
   cmake --build --preset release
   ```
   CommonLibSSE-NG is downloaded at configure time, pinned to v13.0.0. vcpkg installs the other libraries listed in `vcpkg.json`, pinned by its `builtin-baseline`.
3. Optional:
   - `cmake --build --preset release --target package_mod` builds the release archive.
   - `-DDISETTE_DEPLOY=ON -DDISETTE_DEPLOY_DIR=<your MO2 mod folder>` copies the DLL to a Mod Organizer 2 mod after each build.

## Layout

```
src/
  main.cpp            SKSE loading, logs, config, event registration
  Config.*            JSON reading, default values
  FoodFilter.*        is it food? (not raw meat, not excluded)
  LocationRules.*     location category of a cell
  WorldFood.*         reference loading hook: keep or hide placed food
  LeveledLists.*      poorer container lists, copies for hostile NPCs
config/
  EveryCrumbCounts.json   default config, installed to Data/SKSE/Plugins/EveryCrumbCounts/
  presets/                Light.json, Harsh.json: the other choices of the installer
fomod/                    FOMOD installer (target package_mod): DLL always, one preset chosen
```

`CLAUDE.md` describes the design in detail.
