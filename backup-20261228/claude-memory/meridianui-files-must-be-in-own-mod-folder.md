---
name: meridianui-files-must-be-in-own-mod-folder
description: HARD-WON 10-18 - MeridianUI (Lifecast etc.) refuses (404) any page file overridden from a DIFFERENT MO2 mod folder; patches to Meridian pages must be edited inside the owning mod's folder
metadata:
  type: project
---

2026-10-18: I shipped a patched Lifecast `racesex.js` as a separate higher-priority mod ("Authoria - Lifecast Race Filter"). In game the Lifecast panel lost its Race list AND its Sex buttons (user: "stop gaslighting me" after I told them the Sex buttons were in Body). MeridianUI.log: `ModSchemeHandler: 404 for "mod://lifecast/racesex.js"`. Meridian's author guide: the filesystem layer canonicalises the mod root and the file and refuses anything outside the root; under MO2/usvfs a file supplied by another mod folder resolves outside -> 404.

**Why:** a whole page script silently disappears, taking unrelated features with it.

**How to apply:** for any Meridian-hosted UI (Lifecast, Tailor, Romantasy, Horde...), put edited page files INSIDE that mod's own folder (back up the original), never as an override mod. After any page edit, check MeridianUI.log for 404 lines before telling the user it works. Also: verify a UI claim against the user's screen/log before stating where a button is ([[never-override-user-diagnosis]]).
