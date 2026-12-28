# Authoria June 2026 HouseCARL Lessons

Use this note when working on the Authoria Bard Workshop profile or similar MO2/Requiem patching tasks.

- Work in `C:\1. AUTHORIA - playthrough\profiles\Authoria - Requiem Reforged - Bard Workshop`; leave the main profile alone.
- Never offer "just disable" as the solution.
- Nothing should ever be placed below Flat Maps in this list.
- Put mod folders and plugins into their real sections/groups; `plugingroups.txt` matters.
- Back up `modlist.txt`, `plugins.txt`, `loadorder.txt`, and `plugingroups.txt` before edits.
- Verify selected profile, duplicate plugin entries, missing masters, and generated ESPs with xEdit/SSEDump.
- For DBVO patch checks, scan active Authoria UI mods and optionals, not only download folders.
- Do not make Skyrim's Got Talent core a requirement for the Authoria bard shim setup.
- Requiem patching must derive from live comparables. Weapons and armor rely on Reqtificator output keywords; ammo carries its own Requiem keywords.
- Bows need Requiem bow class, RFTI exclusions, and `NPCs Use Ammo`.
- Staves need Magic Redone school/tier keywords.
- Extra-slot backpacks/accessories should usually be AR 0 clothing frames.
- Mutagen FormKeys use `XXXXXX:Plugin.esp`; `new GroupMask(true)` worked for full group loading.
- SSEDump temp mirrors should use absolute plugin paths.
- Trust live dumps for master context; `Survival_ArmorWarm` resolved through `Update.esm` in the Vergi work.
