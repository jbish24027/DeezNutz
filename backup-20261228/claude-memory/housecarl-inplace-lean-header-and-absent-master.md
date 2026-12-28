---
name: housecarl-inplace-lean-header-and-absent-master
description: houseCARL in_place writes prune every unreferenced master (lean header) and work with a missing master once its refs are replaced; but removing records DEFINED in an absent master is refused - temp-enable the master, remove, restore the profile files byte-exact
metadata:
  type: reference
---

Learned 2026-10-17 during the SC Horses switch ([[sc-horses-switch-plan-20261014]]).

- An in_place `housecarl_apply` re-saves the plugin with a lean header: every master no record references is dropped, not just the one you edited away. `Authoria - Reqtificated - Kaidan.esp` went 43 -> 30 masters (USSEP, LotD, CC files, hair packs were declared but unused). Harmless: flags and own-record count unchanged, 0 dangling, 0 missing masters after.
- An in_place apply works while a master is MISSING from the order, as long as the ops replace every reference into it; the saved header then lacks that master.
- `housecarl_remove` in_place of records DEFINED in an absent master is refused. Workaround used: back up modlist.txt + plugins.txt, temp-enable the master's mod and plugin, remove, restore both files from the backup and md5-check them.
- in_place cannot add a NEW override to a plugin; use into= on a houseCARL patch instead.
- CopyFrom refuses an ARMO gendered WorldModel; set `WorldModel.Male.Model.File` directly.
- A very large in_place write (85 MB RftI) can return "Connection closed"; check the file is unchanged, then retry.

**How to apply:** after any in_place write, diff the master list against the backup and run housecarl_check dangling + missing_masters on the file before calling it done. See also [[master-dependent-scan-and-verify]].
