---
name: anita-ube-preset-install
description: Anita UBE face preset installed 2026-08-21; horns+tail refs are absent optional mods; reusable preset-install pattern
metadata: 
  node_type: memory
  type: project
  originSessionId: b65d81a5-b95c-4858-96d2-22e8a2f9e412
  modified: 2026-08-21T10:21:42.672Z
---

"Anita - UBE Face Preset" (Nexus 169357 v1.0, file 707787) installed 2026-08-21. Two jslots: Expression ON / OFF. Enabled in ALL 4 profiles, placed in the Racemenu Presets group directly under "Racemenu Presets - UBE" (modlist file order: between Half Khajiit and UBE lines). No plugin, so no plugin-order/plugingroups edits needed.

Known quirk: the jslots reference two plugins NOT in the build and NOT listed as page requirements — "Pie's Horns.esp" (horns) and "FC_TailsSE.esp" (tail), decorative extras from the author's own load order. RaceMenu loads the face fine and may show a missing-mods warning naming them; the horns/tail just don't render. If the user asks why the horns/tail are missing, this is why. Neither exists on Nexus under those names (author's original preset, mod 41512, doesn't list them either).

Reusable pattern for RaceMenu preset installs: extract to own mod folder ([[val-serano-red-maples]] — separate choices, separate folders); verify archive vs Nexus by fileId+size+date via GraphQL modFiles ([[hidden-nexus-mod-download-path]]); hand-write mod meta.ini AND downloads .meta (copy archive into instance downloads/); insert modlist line in all 4 profiles with MO2 closed ([[plugin-census-wrong-while-mo2-open]]); grep the jslot for `.esp|.esm` refs and check each against plugins.txt — the page requirements list under-reports what the preset actually uses.
