# Install checklist add-ons (ideas from Lewis's skills, adopted 2026-10-30)

Two checks that now go at the end of every install or update report.

## 1. Tools to re-run (last lines of every install report)

Write one line per tool that needs a run and why, or "Tools to re-run: none". The user runs all of these.

| Tool | Run it when the change... | Not needed when... |
|---|---|---|
| **Pandora** | adds/updates behaviour files: `FNIS_*_List.txt`, `Nemesis_Engine` / `Pandora_Engine` folders, behaviour `.hkx` | animations are OAR-only (`meshes\...\OpenAnimationReplacer\`), which load live |
| **Reqtificator** | adds/changes armour, weapons, NPCs or leveled lists in plugins before the Requiem output, or updates Requiem | the plugin adds no balance records (dialogue, voice, scripts, placement only) |
| **Synthesis** | adds/changes records a patcher reads, before the Synthesis output | dialogue/voice/script-only mods |
| **BodySlide** | adds/updates an outfit with BodySlide data (build into the UBE / HIMBO output mods) | meshes ship prebuilt for UBE/HIMBO |
| **UBE converter** | adds armour made for CBBE/3BA that Authoria converts | the mod ships UBE meshes |
| **PGPatcher** | adds/changes meshes or textures (parallax, complex material, PBR) | no mesh/texture changes |
| **DynDOLOD / TexGen / xLODGen** | adds/moves exterior statics, landscape, worldspaces | interior, NPC, dialogue, UI mods |
| **FasterNGIO grass bake** | changes landscape or grass in exteriors | everything else |
| **SEQ file** | a new plugin has start-game-enabled dialogue quests and no `seq\<Plugin>.seq` | the mod ships its own .seq |

How to tell from the files: `.hkx` + FNIS list / engine folders = Pandora; `.hkx` only under OAR folders = nothing; ARMO/WEAP/NPC_/LVLI in the plugin = Reqtificator; `CalienteTools\BodySlide\SliderSets\*.osp` = BodySlide; new WRLD/LAND or many exterior REFRs = LOD tools.

## 2. NPC voice-type check (for any mod that adds NPC dialogue)

A mod's NPC lines live in `Sound\Voice\<Plugin>.esp\<VoiceType>\`. If Authoria changes that NPC's voice type (IVBOS re-voices, SkyPatcher voice lines, NPC overhauls), the game looks in the new voice type's folder and the mod's lines play **silent**.

1. List the folder names under `Sound\Voice\<Plugin>.esp\` in the new mod.
2. For each NPC that speaks the mod's lines, read the **winning** voice type with houseCARL (`housecarl_records`, fields `Voice`), and the SkyPatcher layer too (`source: {"overlay":"skypatcher","state":"post"}`).
3. Folder name differs from the winning voice type = silent lines. Fix: copy the `.fuz` files into a folder named after the winning voice type, in a small override mod above the mod.
4. `housecarl_check` with `findings: ["dialogue"]` confirms each line's `.fuz` exists.

Player lines are separate: they are always covered by the Eleonora DBReV work.

## 3. Gotchas from Lewis's notes (not yet hit here)
- **UBE converter vs SMP robes:** it can detach the thigh bones from the pelvis and add breast/butt weights to a per-triangle SMP robe shape, so the robe stretches to the floor. Fix in Outfit Studio: re-parent the thighs and remove those weights.
- **BodySlide-built meshes lose SMP** unless the ShapeData carries the physics link (prebuilt meshes still work).
- **BodySlide groups:** UBE outfits must be in the "UBE" and "UBE Female" groups, or presets don't show.
- **Papyrus strings are shared and case-insensitive:** an MCM page named "Cycle" showed as "cycle" and came up empty. Use distinctive page names.
- **Dynamic Armor Variants doesn't merge** two json files defining the same variant; one wins outright.
- **Main Menu Video:** 4K AV1 videos crashed the menu; H.264 works.
- **Stale meta.ini file id:** a mod updated by hand keeps the old Nexus file id, so update checks call it outdated. Fix the file id when updating by hand.
