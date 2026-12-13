# SkyTimber 0.3.4 — experimental compatibility candidate

Procedural tree felling, branch harvesting and log splitting. This candidate adds independent optional Campfire resources, brushwood fuel recipes and experimental SkyParkour support for quiet fallen logs. See `Docs/SkyTimber/CAMPING-COMPATIBILITY.en.md` for recipes, supported resource routes and verification limits.

Install the FOMOD through MO2 or Vortex. Choose your existing SkyTimber plugin type, game runtime and language. Enable only the compatibility options you use. Enable selected recipe ESPs after their masters. No new profile is required. Do not switch an existing full ESP save to the ESL choice without a separately tested migration.

Steam/GOG share the flat DLL: Steam 1.5.97 / 1.6.640 / 1.6.1170 / 1.7.99 / 1.7.104 and GOG 1.6.1179. Use the matching SKSE and Address Library. Precision and SKSE Menu Framework are required; SkyPrompt is recommended. VR 1.4.15 uses a separate experimental DLL, SKSEVR 2.0.12, VR Address Library, HIGGS and a VR-compatible SKSE Menu Framework; PLANCK recommended. VR gameplay has not been verified; prior freeze/context-action reports remain open. SkyParkour integration is flat only.

No save-format, existing main-plugin record bodies, sound or mesh assets are changed relative to 0.3.3. Previous 0.3.3 structural-wood fixes remain included. Branch delivery preserves the existing per-tree budget and charred-tree restrictions. Ordinary collected firewood remains vanilla Firewood01; Woodcutting Tweaks inventory logs still use its existing conversion to six firewood.

Offline verification covers both compiled DLLs and their SKSE query gates, eight tests per backend, recipe/master links, all available installer combinations, source hashes and the .NET/Vortex XML validation boundary. No Skyrim session was started, no live DLL/profile was replaced and no in-game compatibility claim is made. Keep the matching ESS/SKSE pair backed up before testing.
