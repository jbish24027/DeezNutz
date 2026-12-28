---
name: devotion-install-and-patchhub
description: "Devotion (Nexus 185531) on 1.5.0e since 2026-08-18; 63/80 FOMOD options, choices file saved; the bespoke \"Devotion - PatchHub\" is fully superseded and already disabled in the CS profile but still ENABLED and winning in the other three"
metadata: 
  node_type: memory
  type: project
  originSessionId: d28e33fc-d149-4807-b06a-e5dc283cde4d
  modified: 2026-08-18T17:08:25.674Z
---

Devotion - An Immersive Religion Mod (Nexus 185531, author Whisper). Updated 1.5.0 -> **1.5.0e** on
2026-08-18 by rebuilding the mod folder from the archive with the same FOMOD choices — the 1.5.0 archive
was never kept, so choices were reconstructed from installed files. Report:
`C:\1. AUTHORIA\DEVOTION-1.5.0e-UPDATE-20260818.md`. Choices: `_tools\mod-install-helpers\veldun-choices\choices_devotion.txt`.

**Choices: 63 of 80 options.** Every option is dependency-gated on a source .esp via `fileDependency`, so
the correct rule is simply "select every option whose esp is active" — verified: 0 applicable-but-missing,
0 installed-but-esp-inactive. The 17 skipped all need quest mods not in this list. Reconstruction proof:
simulating the 63 gave 335 files vs 335 installed, 0 only-in-sim, 0 only-in-installed.

**The hotfix touches ONLY the required core** — 41 files: `Devotion.esp`, `PDV_ItemRecognition_KID.ini`,
`PDV__ManagerQuest`, all 17 `PDV_DaedricPath_*` + base, and `PDV_MCM`. Zero quest-patch files changed, so a
future hotfix can be applied the same way without re-deciding options. Plugin set unchanged (Devotion.esp
full + 5 ESL patches) => **no profile edits needed at all**, no plugin-cap change.

**KID behaviour change worth remembering:** 1.5.0e adds a "Bottle of Water" name-exclusion because
SunHelm's water-bottle keyword editor-IDs (`_SH_MeadWATERBottleKeyword`) matched the `*Mead` wildcard and
were awarding Sanguine devotion. It also COMMENTS OUT two whole lanes as never-design-approved: Zenithar
trade goods (`*Ingot/*Ore/*Gem/*Circlet/*Necklace/*Ring`) and Hircine hunt trophies
(`*Pelt/*Hide/*Claw/*Fang/*Tusk/*Antler`, which also kills the paired Kyne credit). Both reversible by
uncommenting if the user ever wants them back.

**"Devotion - PatchHub" is superseded — do not reinstate it.** Bespoke package from
`PDV_QuestModPatches_FOMOD_20260716.zip` (path under `C:/Users/Heisen/Downloads/`, i.e. shared by the
author). 40 files: 38 are also shipped by official 1.5.0e options the user has selected (ten
`PDV_QRM_*.json` channels, nine `PDV_TIF_*` scripts + sources, ten docs) and the official copies are newer;
only `PDV_Patch_Authoria_QuestMods.esp` + one doc are unique. That merged esp (21 records, masters
Slays-Many-Beasts / War's Folly / Once We Were Here) is fully covered by the official per-quest ESL patches,
which cover two more besides. The 1.5.0e README says explicitly not to keep any older Devotion
compatibility package alongside it because they overwrite core scripts.

**OPEN ITEM (reported 2026-08-18, user has not decided):** PatchHub is correctly DISABLED in
`DEEZ CS NUTZ`, but still ENABLED with `PDV_Patch_Authoria_QuestMods.esp` active in the other three
profiles, where it sits one modlist line ABOVE `Devotion` and therefore WINS those 38 paths — serving stale
channels/scripts over 1.5.0e. Do not silently fix; it is the user's call. See
[[nothing-below-flat-maps-and-outputs]] for the sibling stale-override trap and
[[stale-duplicate-output-mod-trap]].

**How to apply the next Devotion update:** `fomod_tool.py providers <archive> "mods\Devotion"` to confirm
the choice set still reconstructs, then `simulate ... --inst` (expect only changed files to DIFFER, never
only-in-sim/only-in-installed), then `--out` + robocopy /MIR /XF meta.ini. Check `.seq` files ship (a stale
seq breaks start-enabled quests after an esp change) and that the five `PDV_Patch_*.esp` still load after
`Devotion.esp` AND after their source quest plugins.
