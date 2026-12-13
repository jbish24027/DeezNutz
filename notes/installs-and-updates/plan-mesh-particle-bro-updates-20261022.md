# Plan: three small updates - 2026-10-22

Assorted Mesh Fixes 0.139.1 -> 0.145, Particle Patch 1.3.9 -> 1.4.6, Project Bro He's There 1.8 -> 2.3.
Game 1.6.1170. All three are enabled in all 9 profiles. Nothing changed yet.

## Facts checked
- No plugin in the list uses Particle Patch.esp or ProjectBroHesThere.esp as a master, so nothing breaks when they change.
- ProjectBroHesThere.esp: loadorder slot 259, plugingroups "Essential - BugFixes". 2.3 drops the ESP (SKSE DLL only).
- Particle Patch.esp: slot 1207, plugingroups "Visuals - Weather & Sky". 1.4.6 makes it a compacted ESL + BSA.
- Assorted Mesh Fixes ships loose meshes plus a DynDOLOD folder.

## Step 1 - you: download (MO2 open)
On each Nexus page click "Mod Manager Download" (MO2 saves into C:\1. AUTHORIA\downloads):
- https://www.nexusmods.com/skyrimspecialedition/mods/32117?tab=files (Assorted Mesh Fixes 0.145)
- https://www.nexusmods.com/skyrimspecialedition/mods/65720?tab=files (Particle Patch 1.4.6)
- https://www.nexusmods.com/skyrimspecialedition/mods/175934?tab=files (Project Bro He's There 2.3)
Then close MO2.

## Step 2 - me: inspect (read-only, scratch folder)
- Unpack each archive to its own empty scratch folder. Compare against the installed folder (new / changed / gone files).
- Particle Patch: read the FOMOD. Pick the Community Shaders option; ask you about Light Placer hand FX and the
  "remove yellow glow / candle glow" options. Check whether the plugin name stays "Particle Patch.esp".
- Assorted Mesh Fixes: list any optional Base Object Swapper files (Yngol Barrow, Morthal mill foam); ask before adding.
- Report anything surprising and stop if a file was hand-edited by us.

## Step 3 - me: install (MO2 and game confirmed closed right before each write)
- Back up each old mod folder to D:\AUTHORIA 2.0 DELTA RECOVERY (or the usual mod-update backup spot) first.
- Replace the files inside the SAME mod folders (names unchanged, so MO2 priority stays the same). Update meta.ini.
- Project Bro: remove ProjectBroHesThere.esp from plugins.txt + loadorder.txt (+ plugingroups.txt) in all 9 profiles,
  in lockstep. Nothing is appended anywhere; nothing goes below Authoria - Outputs.
- Particle Patch: if the plugin name is unchanged, it keeps slot 1207 in every profile and no list edit is needed.

## Step 4 - me: verify
- Plugin files consistent in all 9 profiles; houseCARL load-order status + check on Particle Patch.esp.
- Who wins the Particle Patch records and loose meshes after the update.

## Tools to re-run (yours)
- Reqtificator: not needed (no Requiem-relevant records).
- Synthesis / PGPatcher: PG only if Particle Patch's meshes are in its scope - I'll say after inspecting.
- DynDOLOD: not needed for these fixes unless the update changes its DynDOLOD folder - I'll say after inspecting.

## In-game checks (untested)
- Forge/fire/fog effects and Dawnguard spells look right under Picta.
- Followers join combat normally (Project Bro).
- Farmhouses / Riekling buildings render correctly.

## Integration rules
These are updates to existing fixes, not new content: no Eleonora voice lines, HIMBO/UBE, Requiem or Seasons work applies.

## Inspection results (2026-10-22)
Archives came from the browser into C:\Users\User\Downloads (not MO2's downloads folder).
- Assorted Mesh Fixes: list author installed only 155 of 436 files in 0.139.1 (281 left out on purpose). 16 of the 155 changed
  (farmhouse doors/basement, Riekling bridge/fences/stands); none removed; DynDOLOD folder unchanged -> no DynDOLOD run.
  New in 0.145: farmhouse02.nif (loses to Better Dynamic Snow), rockcliffmineentrance.nif (loses to Vanaheimr),
  dlc2rieklinghorse.nif (would win), optional "assorted BOS fixes_SWAP.ini".
  Many of these meshes are won by "Authoria - PG Output - PBR", so the fixes reach the game only after a PGPatcher rerun.
  Farmhouse doors are won by GDOS anyway.
- Particle Patch: installed options = BSA, name "Particle Patch", light shafts ON, fake light glow REMOVED, custom textures ON.
  Plugin is byte-identical to the installed one -> no load-order edit. No-glow meshes are beaten by "Lux (main) - rerun" anyway.
  New version brings 18 extra custom textures. No CS/Light Placer option exists in this installer.
- Project Bro 2.3: just the SKSE DLL (+pdb), in a "Project Bro Hes There\" subfolder to flatten. ESP to remove from 9 profiles.

## DONE 2026-10-22 (installed, untested in game)
Choices used (safe defaults, matching the old install): list's own Mesh Fixes selection + Riekling horse; no BOS ini;
Particle Patch same FOMOD options. Backup: C:\1. AUTHORIA\_backups\2026-10-22 - mesh particle bro update (old mod folders +
plugins/loadorder/plugingroups/modlist of all 9 profiles).
- Mesh Fixes: 16 replaced + 1 added (157 files). Particle Patch: BSA (with light shafts) + 10 no-glow meshes + 43 textures; ESP unchanged.
- Project Bro: DLL 2.3 (Address Library, loads on 1.6.1170); ESP deleted from mod + removed from all 9 profiles' 3 list files.
  Verified: only that line changed in each file; PICTA active plugins 4217 -> 4216, all resolved; Outputs block untouched.
- meta.ini version/fileid updated (812136 / 790711 / 821917).
- Tools: Reqtificator/DynDOLOD not needed. PGPatcher: the changed farmhouse basement meshes are currently won by
  "Authoria - PG Output - PBR", so those fixes show only after the next PG run (fold into the next planned run).
