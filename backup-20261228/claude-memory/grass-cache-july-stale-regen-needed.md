---
name: grass-cache-july-stale-regen-needed
description: "RESOLVED 2026-10-15 (FasterNGIO bake, new mod Authoria - Grass Cache - Smooth 2026-10-15, all 121 worldspaces, flowers halved, Seasons master configs fixed; in-game look pending). History: HARD-WON 2026-10-12: the Tamriel grass cache (all 5 season mods) is dated 2026-07-18 = baked BEFORE Witchy Wilderness (installed 07-27); only the Magpie Manor + Morskom cells were re-baked in August, so the rest of Skyrim shows July's grass; cgid stores FormIDs that have since moved; NGIO runs Only-load-from-cache - a FULL regen (5 passes, user presses Play) is owed after the next plugin changes and before DynDOLOD"
metadata:
  node_type: memory
  type: project
  originSessionId: bfa2cbaf-5c9d-44a0-8690-0c57d3df9199
  modified: 2026-10-12T14:44:46.850Z
---

**Fact (verified 2026-10-12):** `mods\Authoria - Grass Cache - {Default,Spring,Summer,Autumn,Winter}\grass\Tamrielx*.cgid` are
2026-07-18 for 8089 of 8159 Summer cells (same picture in every season); 68 cells dated 08-19 + 2 dated 08-20 are the Magpie Manor
(x6-11, y24-32) and Morskom (x19-21, y-3..1) re-bakes. Witchy Wilderness was installed 07-27, so everywhere except those two areas
the game shows the July grass set, not WW - the user saw WW grass only at home and called the Whiterun tundra "not the right grass";
they were right, and my "it is summer" explanation was wrong.

**Mechanism:** the .cgid type table stores model path + FormID per grass type (e.g. the Whiterun cell holds FE3E8805/806/85E =
light index 1000 on 07-18, which today resolves to `SM_Astrid - OStim.esp`, a non-grass form). `GrassControl.ini` has
`Use-grass-cache = true` + `Only-load-from-cache = true`, so the cache decides everything. Since 08-21 the order gained 103 plugins
and lost 15; WW Resources moved FE441 -> FE468 (script count), so even the August cells are now mis-keyed. Checker: session
scratchpad `s15_lo_index.py` (old vs new plugins.txt index per plugin) and `s15_cgid.py` (type table of a .cgid).

**How to apply:** schedule a FULL regen of every worldspace in `Only-pregenerate-world-spaces`, 5 passes (Default = Season Type 3,
then 1/2/3/4), using the staging rules in [[grass-cache-partial-regen-method]] (stage ALL existing base files out first - appending
corrupts; move outputs per season; MO2 closed for every file move). Order: after every plugin add/remove and after Synthesis
worldspace + landscape patches, before DynDOLOD ([[reqtificator-before-dyndolod-authoria]]). The user presses Play; I prepare and
collect. Do not explain grass colour by season again until the cache matches the load order.

**10-15 user report, same fact again:** "grass was not witchy wilderness which is wrong. grass should be exactly how it was in
july/august." Verified today: Witchy Wilderness Full wins LTundra01 / LFieldGrass01 / LPineForest01 / LFallForestGrass01 with
WW Resources grass lists, Use-grass-cache + Only-load-from-cache still true, Default cache 20,953 files newest 09-03 (Blackreach),
Tamriel body still 07-18. The regen is the fix and the prerequisites are now met (Synthesis Worldspace rerun 10-15 03:50,
Reqtificator 10-14). No bake pending (no PrecacheGrass.txt, overwrite\Grass empty), Season Type 5.

**2026-10-15 flower cut (user: "a bit too many flowers", pick = about half):** written IN PLACE into the user's July grass tuning
plugin DEEZ NUTS.esp (mod "Authoria - xEdit Output", slot just above the Outputs block, ESL-flagged; backup
`_backups/2026-10-15 - WW fewer flowers/DEEZ NUTS.esp.before`, md5 a6996036...). 36 GRAS Density cuts: tundra flower 255->120 (x2),
lupines 160/140->80/70 (ch 70->35), poppy 200->100, red paintbrush 150->75, buttercups 100->50 / 70->35, asters 100->50 / 80->40,
meadow rue 85->45, alpine aster / allium / daisy / calendula / flowering sedum 60->30 (daisy_D 50->25), flax 50->25, scabiosa 40->20.
Rare ones (dandelion, paris, poppy seed, wolfsbane, veratrum, sanguisorba, alliaria, aegopodium) and all grasses untouched; the July
slope widenings untouched. Flower share by density weight before: Reach meadow ~60%, hot-spring ground 50-60%, field grass 2 ~47%,
Rift forest 33-42%, tundra 1 type of 3 at full density. houseCARL lesson: in_place edits only records the file already OWNS - forward
the missing ones in_place first (17 here), then apply; the in-place rewrite also lean-trimmed the header to 10 masters (6 unused
masters dropped: Update/Dawnguard/HearthFires/two CC/0Kaidan). Record count 121 -> 138. Bake with FasterNGIO next, look, adjust.

**RESOLVED 2026-10-15.** Full bake done with FasterNGIO (see [[fasterngio-offline-grass-cache]]): new mod
`Authoria - Grass Cache - Smooth 2026-10-15` at the old Default cache's slot in all 8 profiles, five old season mods unticked
everywhere (kept as fallback), 88,262 grass files (329,888 empty placeholders deleted), 121 worldspaces incl. cities and the fair.
Preceded by the flower cut and the Seasons master-config fix ([[seasons-last-line-wins-ww-vs-seasonal-landscapes]]). CRDW
interface cache deleted in HPH/PBR/PICTA to force the rebuild. Ledger: `C:. AUTHORIA\GRASS-CACHE-20261015.md`.
In-game look not yet done; the game's calendar on a new game = summer.

