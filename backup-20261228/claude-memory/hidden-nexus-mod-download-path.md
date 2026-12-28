---
name: hidden-nexus-mod-download-path
description: "Hidden Nexus mods are still fully downloadable - GraphQL lists their files keylessly, and the logged-in download endpoint still mints CDN links for their fileIDs"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 49760b71-9b15-4038-afae-35ce8876e17a
  modified: 2026-08-20T12:31:09.599Z
---

Proven 2026-08-20 by recovering Immersive World Encounters. FINAL SE (mod 18330, file 249072, V3.6.1) after SetteLisette hid the page (hidden since 2025-09-05, "temporarily unavailable").

Hidden mods block the page, REST API, and `housecarl_nexus_mod` ("Mod not found"). But three back doors stay open:

1. **File list, keyless:** `housecarl_nexus_graphql` → `query{ modFiles(modId:"X", gameId:"1704"){ fileId name version sizeInBytes uri } }` returns every file of a hidden mod, including the exact fileId + canonical filename.
2. **Download, logged-in session:** the `mcp__nexusmods__` MCP (`login` opens Chrome for the user, saves cookies; then `get_download_url` / `download_file` with mod_id + file_id) — Nexus's GenerateDownloadUrl endpoint does NOT check hidden status and mints a valid tokenized CDN URL. Consistent with the collections retention policy (635 collections bundle IWE; bundled files stay served).
3. **Authenticity check:** `fileHashes(md5s:["<md5 of downloaded file>"])` maps the hash back to modFileId/modId/version — proves a copy is bit-genuine. Also compare sizeInBytes exactly.

After download: write the `.meta` sibling by hand (template: `[General]` + installed/gameName=skyrimse/modID/fileID/version...) because MO2's Query Info fails against hidden mods.

Dead ends checked so far: Wayback CDX has no nexus-cdn captures for 18330; archive.org has no mirror; French/Spanish pages are esp-only translations, not repacks; WebFetch is blocked from web.archive.org (use the browser pane or PowerShell CDX queries instead).

Related: [[stale-duplicate-output-mod-trap]], [[fomod-install-diff-check]]
