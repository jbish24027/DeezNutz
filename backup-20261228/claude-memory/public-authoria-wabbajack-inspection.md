---
name: public-authoria-wabbajack-inspection
description: "The PUBLIC Authoria list (Wabbajack, Nexus 170235, by Deez Devz) is NOT this instance - this instance is the user's 2.5-based fork. Read the real public state from the .wabbajack: modlists.json -> authored-files CDN (definition.json.gz + 2 MB parts) -> 'modlist' JSON with profiles + inline Authoria plugins"
metadata:
  node_type: memory
  type: reference
  originSessionId: bf3c79ed-44eb-4283-94f2-f8f013bdf4a6
  modified: 2026-09-25T08:19:50.577Z
---

The user (Jbish) co-authors "Authoria - Requiem Reforged" with Heisen and Aaron. The public list moved on
without this instance: 2.9.9 went up 2026-09-14 (single profile `Authoria - Requiem Reforged`, many
removals incl. Sacrilege and AVG), and `Changelog.md` in `D:\1. MOD STUFF\1. SKYRIM FILES\authoria own mods
and patches\` already drafts 3.0.0. `C:\1. AUTHORIA` stays on a 2.5.1 base plus the user's own changes. Any
"share with Authoria players" job must target the public version, never this instance.

**How to read the public list exactly:**
- `https://raw.githubusercontent.com/Drheisen1/Authoria-Requiem-Reforged/main/modlists.json` gives the current
  version, size and `links.download` (an authored-files.wabbajack.org URL).
- That URL serves `<url>/definition.json.gz` (part list) and `<url>/parts/<index>` (2 MB each); a plain GET of
  the URL returns HTML. 8 parallel fetches pulled 3.06 GB in under a minute. Downloading needs the user's OK.
- The .wabbajack is a zip. Entry `modlist` is JSON: `Directives` with `To` paths; `InlineFile` entries carry
  their bytes under `SourceDataID` - profile files, ModOrganizer.ini, Synthesis settings and every Authoria
  hand-made plugin (xEdit Output, Requiem Patches, RFTI). Nexus-hosted Authoria misc files are `FromArchive`
  only, so their plugins can't be read from it.
- Sizes on directives let a local copy of the same file stand in (same size = same file in practice).
- The user's July install file (2.5.1) is still at `C:\2. Wabbajack\4.2.1.4\downloaded_mod_lists\`.
- Official tool steps: `Authoria_Tool_Running_Guide.md` in the same GitHub repo (Pandora, Reqtificator, NPC
  Plugin Chooser 2, Synthesis). Rule 11 in its README = no support for added mods.

The nexusmods MCP was logged out on 2026-09-25, so manager-only Nexus files could not be fetched.
Related: [[everdamned-bundle-authoria-299]].
