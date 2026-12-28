# Authoria — Instance State and Architecture, August 2026

**Class:** ARCHIVE field note. What the Authoria instance IS as of 2026-08-31, and where the detailed
ledgers live. Successor to [AUTHORIA_2026_06_LESSONS.md](AUTHORIA_2026_06_LESSONS.md), which is now
partly stale (the old `C:\1. AUTHORIA - playthrough` path and the Bard Workshop profile are gone).

**Superseded by [AUTHORIA_2026_09_STATE.md](AUTHORIA_2026_09_STATE.md) (2026-09-10) wherever the two
disagree.** Known disagreements: the `SnowCover.hlsli` hue fix listed below under local shader edits was
RETIRED on 2026-08-24 (the file is stock, by the user's instruction); the AIO build is now 08-24 and has
no fire melt; the upscaler stack is PureDark Build 13 with an accepted configuration; CS Procedural Grass
is ON by choice; the main profile is `DEEZ CS NUTZ - PBR`; the user's archives left `Downloads`.

Read [AUTHORIA_WORKING_AGREEMENTS.md](AUTHORIA_WORKING_AGREEMENTS.md) first — the rules there are not
negotiable and several of them exist because of incidents recorded here.

## Instance layout

- Portable MO2 2.5.2 instance at **`C:\1. AUTHORIA`**. Game root `C:\1. AUTHORIA\Stock Game`.
  Roughly 3,900 mods, ~4,000 active plugins.
- **Six profiles** (check `selected_profile` in `ModOrganizer.ini`, never assume):
  `DEEZ CS NUTZ`, `DEEZ CS NUTZ - PBR`, `DEEEZ NUTTZZZ`, `PICTA EXPERIMENT`,
  `Authoria - Requiem Reforged - Main Profile`, `Authoria - Requiem Reforged - NSFW Profile`.
  The CS profiles are the live ones; the two "Requiem Reforged" profiles are legacy ENB profiles and
  already carry pre-existing missing masters.
- Authored work lands in mod folders named `houseCARL - Authoria - <thing>` (houseCARL-generated) or
  `Authoria - <thing>` (hand-built / asset-only). Around 150 of them.
- **The user's downloaded archives live in `C:\Users\User\Downloads`**, not MO2's downloads folder.
  Scan there with no name filter before claiming an archive is missing.
- Backups: `_backups\<date> - <label>\` for install work, `backups\<label>-<date>\` for session
  scratch, and `D:\AUTHORIA 2.0 DELTA RECOVERY` for the hotfix delta bundles.
- Helper tooling lives in `_tools\` (`mod-install-helpers`, `outfit-wheeler`, `ube-neck-pin`,
  `smp-audit`, `oes-cosave`, `mirele-water`, `eleonora-dbvo`, per-project folders) and `tools\nifcheck`.
  These are **yours to run**, never the user's.

## The four-file profile rule

Inserting a plugin means editing `modlist.txt`, `plugins.txt`, `loadorder.txt` **and**
`plugingroups.txt`. See [SKYRIM_MO2_AND_GENERATOR_OPS.md](SKYRIM_MO2_AND_GENERATOR_OPS.md) for the
mechanics, the CRLF rules, and why a missing `plugingroups.txt` row splits a group header in the MO2 UI.

**The profile modlists are not in sync**, so a mod folder created while one profile is active will be
auto-appended at the top (below everything) in the others. Write its line into every modlist yourself.

## The plugin budget

The CS profile rides the **254 full-plugin cap**. One over = launch failure, and it has happened twice.

- Composition is roughly 5 base masters + 7 Creation Club `.esm` (which are FULL, not light) + the
  starred fulls. Light plugins are far from their own 4,096 cap.
- **Class A (override-only) is exhausted** apart from four third-party plugins deliberately left full,
  because a Nexus update would silently ship a full plugin again and undo the flag. The next tier is
  save-breaking, so headroom now costs a fresh character or a mod removal.
- **Author every new override-only patch ESL-flagged at creation.** houseCARL's `set_field` creates a
  FULL plugin by default, and a file rewrite can clear a flag you already set — re-check after each write.
- **This profile gains full plugins from other sessions.** Recount before AND after any headroom work.
- Ledger: `ESL-HEADROOM-20260818.txt`; tooling `_tools\mod-install-helpers\esl_candidates.py` and
  `plugin_census.py`. Never quote a count taken while MO2 is open.

## The Requiem layer

- **`Authoria - Reqtificated - Armor Folder.esp`** is where every user-added outfit mod gets its Requiem
  balance — 234 records in ten buckets with zero variance inside a bucket. Use that table as the
  comparable rather than re-deriving. Details in
  [SKYRIM_PLUGIN_AND_RECORD_CRAFT.md](SKYRIM_PLUGIN_AND_RECORD_CRAFT.md).
- **`Authoria - Patch - Reqtificator Masterlist Relief.esp`** keeps the Reqtificator's output under its
  254-master cap (255 → 212 on a real run). **Do not disable it** — 526 of 844 armours and 29 of 38
  weapons revert to un-Requiemised values, and rebuilding by re-running the patcher fails at 255.
  Its 893 records are frozen forever: source-mod updates are silently buried for the 486 it wins, and
  five hand patches are masked for those records.
  - Watchlist that silently breaks it: a Requiem update moving the weapon exclusion keywords (weapons
    rescale a second time — a two-hander 792 → 4752, no error); a bugfix nudging armour thresholds by
    as little as +2 (170 hoods/wigs re-enter the scaler); a Requiem update adding armour keyword rules
    (all 844 armours return, count back to 255, export fails loudly).
  - **`Authoria - Reqtificator and Requiem Tweak` must stay ABOVE the Requiem bugfix pack** — it wins
    both `Reqtificator.dll` and `Requiem.esp`, and the deployed binary is a tweak build with weapon-skip
    support that stock does not have.
- The **arrow suite** (Skyrim Arrow Overhaul + Broken Feathers + Ricochet + Archery Locational Damage)
  is fully reconciled with Requiem — 1,232 records — through
  `Authoria - Patch - Skyrim Arrow Overhaul - Requiem.esp`. **Never disable Archery Locational Damage
  as part of a "consolidate locational damage" cleanup**: it is not a redundant locational-damage mod,
  it is Arrow Overhaul's entire per-arrow-type engine (AMMO records have no script/OnHit field, so the
  DLL + ini is the only code path). Verified by resolving all 10 of its named spell effects and finding
  zero references anywhere in the load order.
- **`Authoria - Starting Kit.esp`** carries 1,434 free Starting Choices entries plus a one-click
  "Closet Kit". **Free entries must have NO conditions** — a `GetItemCount(token) > 0` gate hid every
  free entry the moment the player spent their last token.

## Visual stack

- Renderer is **Community Shaders (an unofficial "Bottled Shaders" AIO dev build, not the Nexus
  release)** + Effects 11 + Silent Horizons 2 **1.10** shader core + the Soul Core ENB preset's data +
  Lux CS + Astralite Weathers. The ENB binary, KiLoader and EVLaS are all disabled and must stay so.
- **Do not update the SH2 shader core past 1.10** on a CS profile — 1.15's grafting is unusable under
  Effects 11 and costs every shader.
- **`DEEZ CS NUTZ - PBR`** clones the CS profile plus 28 PBR mods and has its **own**
  `Authoria - PG Output - PBR`. The non-PBR profiles share ONE `Authoria - PG Output`.
  **Never point two profiles' patcher runs at one output mod** — a mis-launched run emptied the shared
  output (15,559 files) and left four profiles with no parallax meshes and two missing plugins.
  The MO2 tool entries are now named to make the two runs unconfusable.
- **LOD is never PBR** — object and terrain LOD are separately baked with their own shader and the
  patcher skips every LOD path, so a PBR swap needs no LOD rebuild.
- Everything else about this stack — the settings traps, the flora bug, Snow Cover, Unified Water, Light
  Placer, Lux CS's shadow removal — is in
  [SKYRIM_LIGHTING_AND_RENDERING.md](SKYRIM_LIGHTING_AND_RENDERING.md).

### Locally patched shader files — re-apply after every AIO update

`LOCAL-SHADER-EDITS.md` in the AIO mod folder is the ledger. As of 2026-08-31:

- `Shaders\SnowCover\SnowCover.hlsli` — the stray `* 2` removed from `ApplyFoliageColor`'s blue branch.
- `Shaders\SnowCover\Skyrim.dds` — the Darkshade valley pocket clamped to 112.
- The six `Shaders\SnowCover\*.json` worldspace configs.
- **Clear the shader cache after any shader edit** — CS does not hash shader sources.

## Body and outfit architecture

The player and two NPCs run on **UBE races**, which means two parallel outfit lanes exist by design:
a vanilla-race lane at original mesh paths (3BA bodies) and a UBE lane at `meshes\!UBE\<orig path>` with
minted `*_UBE` ARMAs and SkyPatcher `armorAddonsToAdd` INIs. **Never "fix" a raw-path mesh for being
3BA.** UBE races have `ArmorRace = null`, so an outfit with no minted ARMA renders *nothing*.

Full mechanics — the neck pin, the packed-skinning trap, the converter's gaps and re-run hazards — are
in [SKYRIM_ASSETS_MESHES_AND_FACEGEN.md](SKYRIM_ASSETS_MESHES_AND_FACEGEN.md) and
[SKYRIM_MO2_AND_GENERATOR_OPS.md](SKYRIM_MO2_AND_GENERATOR_OPS.md).

Standing facts worth not rediscovering:

- **Rigid items need no conversion** — add the UBE races to the ORIGINAL ARMA. A mesh with no skin has
  no body shape to fit, so the only thing stopping it rendering is the race gate. Check
  `nif_inspect sections=bones,partitions` first; empty means take the cheap lane. **SkyPatcher cannot do
  this** — its armor patcher has no ARMA-race operation.
- The **UBE lash retype to type 160** is deliberate (it lets 25 variants coexist in RaceMenu and escapes
  BeardMaskFix). Its collateral — the race's default lashes entry — is fixed by removing that entry from
  `00UBE_NordRace`'s female default list. **Remove it from any other race that gets a baked NPC replacer.**
- **`Authoria - Fix - UBE RaceMenu Slider Map`** hosts the merged `races.ini` under an existing active
  plugin's FaceGenMorphs folder, deliberately, so no new ESP and no mod-index shift. A hotfix that
  re-adds the offending addon mods reintroduces the bug.
- **`Authoria - Fix - UBE Expression Strength`** must load ABOVE "No Combat Expressions", which stays
  above base UBE.

## Runtime systems in play

- **Outfit Wheeler** stores runtime FormIDs. Any plugin add/remove/disable **or a profile switch**
  invalidates the whole file, and one launch destroys the evidence. Reindex before launch, snapshot
  after every outfit change. See [SKYRIM_RUNTIME_LAYERS_AND_SKSE.md](SKYRIM_RUNTIME_LAYERS_AND_SKSE.md).
- **OES NG** manages follower outfits in Automatic mode. **The player was removed from its managed list**
  (by direct co-save edit, 2026-08-22) because Automatic mode physically removes conflicting armour from
  inventory. Followers keep their outfits.
- **MCM is at the 128 ceiling.** Six menus are locked out at any moment. The init sequence rebuilds
  registrations before MCM Recorder playback. Never cut a menu a recording drives; never cut
  At Your Own Pace.
- **Dynamic Wind** owns tree sway and hanging-sign motion — the TREE record's CNAM is never read.
- **Seasonal weather** rides on REGN globals from Seasonal Weathers Framework, carried by three plugins
  (two exterior, one interior). **Unfrozen and Seasons of Skyrim touch zero weather records.** Any
  weather-mod swap must rebuild the region wiring or seasons die silently.
- **Helios** shows outdoor weather indoors by name-matched twin WTHR records — a weather mod that adds
  or renames weathers breaks it.
- **CRDW** caching is now automatic via the `crdw_auto_mode` MO2 plug-in; the old "answer Yes to the
  popup" action item is retired.

## Where the long-form ledgers live

Detailed write-ups sit in the project root (`C:\1. AUTHORIA\*.md`). The ones worth knowing about:

| Topic | File |
|---|---|
| Pre-play audit, fixes vs deferred, deliberate states | `cs-preplay-audit` memory + backups |
| Flora colour root cause | `FLORA-COLOR-ROOT-CAUSE-20260819.md` |
| ESL headroom ledger and class guide | `ESL-HEADROOM-20260818.txt` |
| MCM census and cut analysis | `MCM-CENSUS-AND-CUT-CANDIDATES-20260819.md`, `MCM-CUT-VERIFICATION-20260819.md` |
| PBR profile build | `PBR-PROFILE-BUILD-PLAN-20260827.md`, `PBR-SURVEY-AND-PLAN-20260827.md` |
| Batch installs and updates | `MODS-ADDED-<date>-*.md`, `MODS-ADDED-20260828-BATCH.md` |
| Snow Cover behaviour | `CS-SNOW-COVER-NOTES.md` (section 8 RETRACTED, section 9 current) |
| Missing water | `MIRELE-MISSING-WATER-20260822.md`, `SOLITUDE-DOCKS-MISSING-WATER-20260831.md` |
| Requiem smithing / CCOR plan | `CCOR-AUTHORIA-SMITHING-PLAN.md` |

## Sharing the build

The user exports the Astralite + CS visual build to a friend whose own AI agent applies it. **v2
(2026-08-20) supersedes v1 (2026-08-13) entirely** — v1's guide teaches things since reversed (the RMF
purple retint, the DALC warmth patch, grass SSS 0.35, the boosted willow sway).

**RESTORE HAZARD:** v2's `overwrite-seed/.../SettingsUser.json` was packed two days before the Unified
Water fix and carries `UnifiedWater: false`, so restoring CS settings out of that zip silently
re-enables the missing-water bug. It happened, and cost a fresh investigation nine days later. **Never
restore a seed file wholesale over a live settings file — diff it first and re-check every deliberate
toggle afterwards.** The zip itself is the user's share and was deliberately left unedited.

## Known-open items as of 2026-08-31

- RaceMenu chargen light off — three theories killed by evidence, genuinely unsolved.
- `iNumFocusShadow` drifts back to 0 in `SkyrimPrefs.ini`; something rewrites it.
- `EnableContactShadows` drifted back to false at the 08-19 settings regeneration and was flagged, not
  re-flipped.
- Winter and autumn grass caches remain incomplete (bare cells, not green); NGIO has no working partial
  regeneration path for them.
- Autumn LOD grass deliberately left with summer billboards.
- The CCOR smithing project is plan-only, awaiting six decisions.
