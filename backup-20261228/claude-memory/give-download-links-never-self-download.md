---
name: give-download-links-never-self-download
description: "HARD - when a file/mod download is needed, give the user the direct link; never try to download it myself (browser, Nexus MCP, curl, etc.)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8406af2a-e945-40f3-86f3-a6a1460b451a
  modified: 2026-10-24T10:23:39.196Z
---

When any download is needed (mod, file, tool, update), hand the user the direct link (Nexus mod page + the exact file name/version to grab, or the direct URL). Do not attempt the download myself by any route: browser pane, Claude in Chrome, nexusmods MCP download tools, curl/Invoke-WebRequest.

**Why:** User said (2026-10-24) my download attempts always fail and waste their time.

**How to apply:** As soon as a download is needed, stop and post the link(s) with the exact file to pick (main/optional, version), plus where to save it if relevant (`D:\1. MOD STUFF\1. SKYRIM FILES\<category>`, see [[skyrim-files-archive-layout]]). Looking up the link on Nexus (search/details) is fine; fetching the file is not. Resume work once the user says it's downloaded. Related: [[never-hand-the-user-shell-commands]].
