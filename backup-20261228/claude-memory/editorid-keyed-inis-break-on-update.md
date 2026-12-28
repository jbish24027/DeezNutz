---
name: editorid-keyed-inis-break-on-update
description: A mod update that renames EditorIDs silently breaks any Seasons/BOS/SPID ini keyed by EditorID; re-key those lines to 0xFormID~Plugin.esp form
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 54e98039-a7a7-4014-be5b-b37ee36868ac
  modified: 2026-08-05T13:28:01.895Z
---

Before updating any mod in this instance, grep the load order's `*.ini` files for the mod's
EditorIDs. po3-family runtime configs (Seasons of Skyrim, BOS `_SWAP`, SPID, KID, CID) accept
EITHER an EditorID or a `0xFORMID~Plugin.esp` token, and an EditorID key stops matching the
moment the author renames a record — with **no log error and no visual cue**, the swap just
never fires.

Hit 2026-08-05 updating **Ash Nomad** (Nexus 184382) v1 → Tents 2.6 / Bedrolls 2.4. The
author renamed the six tent statics `DunmerTentSmall01ASH_blue` → `DunmerTentSmallASH_blue`
(dropped the `01`) while keeping FormIDs `000001`–`000006` identical. The user's authored
`Authoria - Seasons Patches\Seasons\xAuthoria{Winter,Summer}MasterConfig_{WIN,SUM}.ini`
keyed those swaps by EditorID, so the winter/summer tent variants in
`Authoria - Seasons - Ash Nomad.esp` would have silently stopped applying.

**Fixed by re-keying to the FormID form** — which is what the rest of those config files
already use, with the EditorID kept as a `;comment` line above:

```
;DunmerTentSmallASH_blue|DunmerTentSmall01ASH_blue_WIN
0x000001~Ash Nomad - Tents - BOS Distributed.esp|0x000806~Authoria - Seasons - Ash Nomad.esp
```

**Why:** FormIDs survive renames; EditorIDs don't, and the failure is invisible until you
stand in the right cell in the right season. The `_WIN`/`_SUM` target EditorIDs on the right
side belong to the user's OWN patch esp and are safe to leave alone — only the left-hand
source key comes from the updated mod.
**How to apply:** on every mod update, (1) diff old vs new EditorIDs with
`housecarl_read_plugin_file type=<SIG>` against the pre-update copy in `_backups`, and
(2) if any renamed record is referenced by an ini anywhere in `mods/`, convert that line to
`0xFORMID~Plugin.esp` rather than just patching the new name in. See
[[fomod-install-diff-check]] for the sibling silent-install trap and
[[mo2-plugingroups-must-be-updated]] for the four-files rule when the update adds a plugin.
