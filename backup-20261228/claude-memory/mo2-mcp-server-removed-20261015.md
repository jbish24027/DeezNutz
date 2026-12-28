---
name: mo2-mcp-server-removed-20261015
description: "The user-scope 'mo2' MCP server (http://127.0.0.1:27015/mcp) was REMOVED from ~/.claude.json on 2026-10-15 at the user's request ('stop with the mo2 connecting') - it never connected (ECONNREFUSED); do not re-add it or report it as a failed connector; houseCARL is the MO2 bridge"
metadata:
  type: project
---

Every session since at least early October opened with "MCP server mo2 failed to connect (ECONNREFUSED)" because a
user-scope entry `mo2` = HTTP `http://127.0.0.1:27015/mcp` sat in `C:\Users\User\.claude.json` with nothing
listening on that port. A friend on Discord (Aaronavich) suggested ditching or reinstalling it; the user said "stop with
the mo2 connecting". Removed 2026-10-15 with `claude mcp remove mo2 -s user`; backup of the whole config at
`C:\Users\User\.claude.json.bak-20261015-mo2`. Remaining user-scope servers: nexusmods, housecarl.

**Why:** the dead connector cost a warning and a connection attempt every session and nothing used it - houseCARL
already exposes the live MO2 instance (records, load order, writes).

**How to apply:** if a session still shows a mo2 connection failure, it is a stale session started before the removal
(the change applies to new sessions). If the user ever wants an MO2 MCP bridge back, ask what server is meant to listen
on 27015 before re-adding anything. Related: [[housecarl-field-notes-location]].
