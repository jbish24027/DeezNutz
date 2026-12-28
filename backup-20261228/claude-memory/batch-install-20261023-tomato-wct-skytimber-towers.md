---
name: batch-install-20261023-tomato-wct-skytimber-towers
description: "2026-10-23 batch in PICTA: TomatoRim PBR landscapes (4 PBR profiles), Bestiary Cats, Woodcutting Tweaks + SkyTimber (PICTA only, winner-based tree patch), Mage Towers + Dark Watchtowers (5 DynDOLOD profiles); Lorwyn skipped; AutoBlend/TreeLODGen registered as MO2 tools 25/26; tool-run cycle owed (Synthesis, Reqtificator, AutoBlend, PGPatcher, grass regen, TreeLODGen, TexGen, DynDOLOD); 11 more archives catalogued, not installed"
metadata:
  node_type: memory
  type: project
  originSessionId: 5f81a93c-0b06-444c-ae6e-41636a438318
  modified: 2026-10-30T07:06:53.975Z
---

Full as-built + owed list: `D:\1. MOD STUFF\authoria-repo\notes\installs-and-updates\PLAN-20261023-TOMATO-PBR-LORWYN-SKYTIMBER.md`
(bottom section "AS BUILT 2026-10-23"). Backups `*.bak-tomato-20261023` in every profile + ModOrganizer.ini.

**State.** Nothing has been run yet: the user still owes Synthesis Worldspace -> Reqtificator -> AutoBlend -> PGPatcher ->
grass regen (5 passes) -> TreeLODGen (mine, command line) -> TexGen -> DynDOLOD (no CS grass assets). Until PGPatcher
re-runs, `Authoria - PG Output - PBR` shadows 98 TomatoRim files (old patched meshes) - expected.

**HARD-WON: Woodcutting Tweaks' shipped tree patches (WCT_Nature of the Wild Lands.esp etc.) were made against BASE
NOTWL, so after `Nature of the Wild Lands - Animation Plugin.esp` they revert BranchFlexibility/LeafAmplitude/wind
bytes/EditorIDs on 298 trees.** They are installed DISABLED. `Authoria - Patch - Woodcutting Tweaks.esp` (houseCARL,
ESL, 438 overrides) replaces them: winner + Ingredient/HarvestSound/Name only, coverage = WCT seeds + closure over every
`[Trees]` pair in all enabled Seasons inis (so winter/spring/autumn swap forms harvest too), names by species of the
record's own editorid (WCT's labels were wrong on 85). The user asked to be "SOOOO careful" with Seasons: re-audit
pair-by-pair after any NOTWL / Seasonal Landscapes / Authoria Seasons config change.

**Other decisions:** Tomato's two snow-material plugins are identical to `Authoria - Seasons - White Snow.esp` on all 20
shared MATOs (White Snow keeps winning, nothing lost). `Wood Chopping Camera Glitch Fix` stays above WCT's OAR meshes (it
is a fixed copy of the same three .hkx). Simplicity of Snow Sulfur Ash Moss 0.5 (XPMF) is NOT installed: it conflicts
with the TomatoRim/BDS snow lane. Mage Towers' 6 placed NPCs are vanilla bases (no Requiem work); Dark Watchtowers
shares 23/38 cells with Lux Via - in-game road-side clash check owed. SKSE Menu Framework 3.8 < 3.18 SkyTimber was
tested on. PICTA full plugins 249/254.

**Add-on batch same day (user's second go):** Green Den set (PICTA, before Lux), IDE Volkihar + SDA patch (PICTA), IDE
Dawnguard & Vigilants was ALREADY installed at 1.0.0 -> updated in place to 1.0.1 (backup `_backups\2026-10-23 - IDE
Dawnguard Vigilants 1.0.0`), Requiem patch `Authoria - Patch - Requiem - IDE Dawnguard Vigilants.esp` (2 Stats flags +
mace value), Grassreach CS PBR (4 PBR profiles). Eleonora: IDE Volkihar 148 player lines via OmniVoice
(`_tools\ide-voice-20261023\make_voice.py` + `install_voice.py`, generic for any plugin: input = [[kind, formid, text]]);
D&V needed nothing (97 lines already in the pack). 147 Volkihar fuz installed with lips (user listen owed; lines 082/126 flagged
by Whisper on proper nouns only). TRAP: `install_voice.py` keys by the DEFINING plugin, so a re-listed vanilla topic lands in
`Dawnguard.esm\` and OVERWRITES the original ElevenLabs recording - it makes a `.bak-20261023`; restore it when the text is
unchanged (done for 014C43). Lesson: check `ls mods | grep -i <series>` BEFORE extracting - the
IDE/FDE series is installed under "Immersive Dialogue Expansion - *" names.

**SkyTimber 0.3.5 update 2026-10-30:** in place, same FOMOD picks (Full ESP, English, Flat-Universal); old 0.2.26 in
`_backups\2026-10-30 - SkyTimber 0.2.26`. SkyTimber.esp records byte-identical (only header text changed), nothing masters
it -> no patch/Seasons/Requiem rework. ini was untouched 0.2.26 defaults, so new defaults taken (pieces 64->256).
Same day the user said yes to the 3 optional add-ons: Campfire ini + `SkyTimber - Campfire.esp` (6 COBJ), Brushwood Fuel
esp (2 COBJ, 6 brushwood -> 1 Firewood01), SkyParkour ini; all copied into mods\SkyTimber. Both ESL, placed right after
SkyTimber.esp in both PICTA profiles (plugins/loadorder/plugingroups, backups `*.bak-skytimber035-20261030`). Requiem: plain
conversion recipes, nothing to patch; no dialogue/armor/worldspace so Eleonora/UBE/Seasons N/A.

**Why:** the user wants TomatoRim PBR + the PBR kit, SkyTimber/WCT Requiem-patched "with all the houseCARL skills",
towers from the skywim catalogue, and full tree LODs; Lorwyn trees deferred.
Related: [[dynamic-wind-overrides-tree-cnam]], [[grass-cache-july-stale-regen-needed]],
[[pgpatcher-wipes-previous-output]], [[dyndolod-cs-grass-assets-break-grass-look]], [[check-selected-profile-before-profile-writes]].
