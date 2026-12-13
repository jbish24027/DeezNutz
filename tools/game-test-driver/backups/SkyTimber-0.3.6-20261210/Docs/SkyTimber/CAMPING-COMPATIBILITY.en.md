# Camping resources and fallen-log traversal — 0.3.4 candidate

These integrations are optional. No Skyrim session was launched for this candidate. Recipe links, source behavior, compiled policies and installer combinations were checked offline; gameplay compatibility is not yet verified.

Standalone optional-patch ZIPs require **SkyTimber 0.3.4 or newer**. They do not contain or update the main DLL. Use the full 0.3.4 FOMOD to upgrade an older core.

SkyTimber's ordinary collected firewood is already **Skyrim.esm:0006F993 (Firewood01)**. A different source of that same item needs no duplicate item, new fuel script or replacement of a camping mod's recipes.

| System | Wood/resource route | Evidence and limits |
| --- | --- | --- |
| Campfire | Select **Campfire native branches**. New branch collections give Campfire's own Branches. Existing SkyTimber brushwood converts 1:1. | Official Campfire master and Papyrus sources inspected. Branches local ID 02564C, Create Item keyword 019831. Campfire itself is not installed in the local test profile; native collection/fuel UI remains untested. |
| Frostfall | Use the Campfire option for branches; ordinary firewood already has the native identity. | Frostfall requires Campfire; this is resource integration through Campfire, not a change to Frostfall warmth or exposure. |
| Campsite | Native firewood directly; optional brushwood-to-firewood conversion. | Author documents building fires by selecting vanilla firewood. Existing Campsite inventory-menu limitations still apply. |
| Camping Lite | Native firewood directly; optional brushwood-to-firewood conversion. | Author explicitly supports original Skyrim firewood, in addition to its own small firewood. No conversion to small firewood is necessary. |
| Simple Campfire | Native firewood directly; optional brushwood-to-firewood conversion. | Author documents ordinary firewood as fuel. Its separate hit-tree harvesting feature may award additional resources on the same swings; this patch does not disable or rebalance that feature. |
| Creation Club Camping / Camping Plus Plus | Native firewood in their camping-supplies/crafting recipes; optional brushwood conversion. | Installed Camping Plus Plus recipe and source inspected: Firewood01 is an ingredient and inventory resource. Existing leather/other material requirements still apply. |
| Light a Campfire with Magic | Use native firewood as the ingredient in that mod's own campfire-firewood recipe. | Author describes a separate craftable campfire item made using vanilla firewood and leather strips. SkyTimber does not make its special placeable item directly. |
| SunHelm | Use the chosen camping system's resource route above. | Author supports Campfire, Campsite and Camping Lite. SunHelm's heat detection and needs are outside the scope of this fuel patch. |
| Hunterborn with its Campfire integration | Campfire native Branches remain native Branches. | Author documents Campfire branch/deadwood/kindling integration. No changes to Hunterborn foraging, scrimshaw or animal loot. |
| Usable Campfires | No extra wood-item patch. | Installed sources and author description concern lighting/cooking at placed campfires, not registering a new branch fuel. This patch does not make fallen logs into heat sources. |
| Basic Camp Gear | Reviewed the author's description; no separate native fuel API documented. | Its craftable camping equipment is not a new branch-fuel system. Its gear recipes were not available locally, so specific recipe compatibility is not claimed. |

## Optional recipes

**Universal brushwood fuel** installs `SkyTimber - Brushwood Fuel.esp`: **6 SkyTimber brushwood → 1 vanilla firewood**, at a tanning rack or forge. It requires only Skyrim and SkyTimber; it can be used without any camping mod.

**Campfire native branches** installs `SkyTimber - Campfire.esp` and `SKSE/Plugins/SkyTimber/Compatibility/Campfire.ini`:

- New branch collection gives Campfire Branches, preserving SkyTimber's existing branch budget. Charred trees still give no branches.
- Existing SkyTimber brushwood → Campfire Branches, **1:1**.
- Campfire Branches → vanilla firewood, **6:1**.
- The two conversions are available at a tanning rack, forge and Campfire's **Survival Skill: Create Item** menu. Recipes appear only when enough input is held.
- The recipes create no new inventory items, replace no scripts and override no master records. Both fuel options can coexist without a conversion back to brushwood or a resource multiplication loop.
- Native branch collection falls back to SkyTimber brushwood if Campfire's native item cannot be resolved. The recipe ESP still requires its masters to be installed/enabled.

Collected **Tree Logs** from Woodcutting Tweaks are inventory logs, not firewood. Convert them using its existing SkyTimber-adjusted recipe (**1 Tree Log → 6 firewood**) before feeding systems that require Firewood01. This candidate does not alter that recipe again.

The installer uses ESL-flagged recipe ESPs for Steam/GOG and full recipe ESPs for VR. All new local IDs stay in the legacy 800–FFF range; header 1.70, no compaction and no BEES dependency introduced by these recipe files. Enable the selected ESPs after their masters. Do not switch a recipe plugin's full/light type in an existing save.

## SkyParkour — experimental

The installed SkyParkour v3 3.6.5 uses `SkyParkourNG.dll`. Its public source excludes **Clutter** from climbing/vaulting tests; SkyTimber logs currently use that layer. SkyTimber's optional integration exposes only its own quiet fallen logs to these tests using **AnimStatic**. No SkyParkour DLL, private hooks, copied code or user INI modifications are included.

A log must be loaded, started, released from its hinge, unheld, at least 60 units long and reasonably horizontal. Linear speed must remain at most 0.12 m/s, angular speed 0.05 rad/s and estimated tip speed 0.15 m/s for **1.5 continuous seconds**. Eligibility is sampled at most every 150 ms. Cutting, pushing, collection or a grab action restores the normal layer immediately; renewed motion also withdraws eligibility. Replacement bodies get a fresh timer. Mass, shape and motion type are unchanged: the tree is not frozen in place. Ordinary SkyParkour obstacle-height, clearance and animation restrictions still apply.

This option is **Steam/GOG only** and disabled in the installer for VR. Whether actual vault/climb queries accept every generated compound shape and whether characters disturb the surface during traversal still needs an in-game test. Existing VR freeze/context-action reports are not resolved by this compatibility candidate.

## Sources checked 29 October 2026

- [Campfire source](https://github.com/chesko256/Campfire), inspected revision `50af95932ae57f2f1cf43a13e98cf22da572324c`; master/Papyrus resource identity. No Campfire assets bundled.
- [SkyParkour source](https://github.com/Tsptds/skyrim-SkyParkourNG), inspected revision `15c1697c9824e74c9fcf9f207cd46c5b10ca0d13`; collision exclusions and query behavior. No source code or DLL from this project bundled.
- [Frostfall](https://www.nexusmods.com/skyrimspecialedition/mods/671)
- [Campsite](https://www.nexusmods.com/skyrimspecialedition/mods/22353)
- [Camping Lite](https://www.nexusmods.com/skyrimspecialedition/mods/2370)
- [Simple Campfire](https://www.nexusmods.com/skyrimspecialedition/mods/61384)
- [Light a Campfire with Magic](https://www.nexusmods.com/skyrimspecialedition/mods/132094)
- [SunHelm](https://www.nexusmods.com/skyrimspecialedition/mods/39414)
- [Hunterborn documentation](https://www.nexusmods.com/skyrimspecialedition/mods/7900?tab=docs)
- [Usable Campfires](https://www.nexusmods.com/skyrimspecialedition/mods/140915)
- [Basic Camp Gear](https://www.nexusmods.com/skyrimspecialedition/mods/17492)

These references establish resource routes, not a blanket compatibility claim for every version or combination of these mods.
