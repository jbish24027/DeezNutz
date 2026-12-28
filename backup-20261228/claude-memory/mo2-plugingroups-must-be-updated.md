---
name: mo2-plugingroups-must-be-updated
description: "Inserting plugins into the Authoria profile also requires updating plugingroups.txt, or MO2 renders duplicate/split group headers"
metadata: 
  node_type: memory
  type: project
  originSessionId: 6f16c99f-f4bb-4631-b527-e315caecbba1
  modified: 2026-08-01T15:02:03.705Z
---

The Authoria profile uses MO2 **plugin groups**. A fourth profile file,
`profiles/<name>/plugingroups.txt` (~235 KB, ~3.8k lines), maps every plugin to a group:

```
PluginName.esp|Group Name
```

It is sorted alphabetically by plugin name and carries the standard MO2 generated-file header.

**The trap:** editing `modlist.txt` + `plugins.txt` + `loadorder.txt` in lockstep is NOT enough.
A plugin with no `plugingroups.txt` entry renders as ungrouped, which **splits the surrounding
group header in two** in MO2's plugin pane — so one insert into "Essential - BugFixes" makes that
header appear twice, and a run of inserts across the order produces duplicated headers everywhere.
Discovered 2026-07-27 after inserting 96 plugins: the user opened MO2 and immediately saw
"Master Files - Visuals", "Essential - BugFixes", "Gameplay - Early Loaders",
"Gameplay - Armors and Weapons" and "Quests and Newlands - Followers" each appearing 2-3 times.

**How to assign the group:** walk `loadorder.txt` in order and give each new plugin the group of
the nearest PRECEDING plugin that already has one. This is correct precisely because each new
plugin was placed adjacent to a thematically-matching anchor, so the anchor's group is the right
group. Then rewrite the file alphabetically.

**Do not blind-inherit the preceding plugin's group.** ~13 plugins shipped ungrouped from Authoria
itself and sat right below the `Authoria - Papyrus` block; inheriting the neighbour's group would
have filed them under "Authoria - Papyrus", which is wrong. Diff `loadorder.txt` against a
pre-session backup to tell plugins you added from ones that were always there.

**Resolved 2026-08-01 (user asked to "tidy up load order").** All 21 remaining ungrouped plugins
were assigned, by editing `plugingroups.txt` ONLY — zero plugins moved, `plugins.txt` and
`loadorder.txt` untouched. Result: 56 headers, 0 stray rows, 0 duplicate headers.

- Vergi jewelry I/II/III + its UBE patch, the three Einar Wardrobe plugins, and `UBE_AllRace.esp`
  → `Gameplay - Armors and Weapons`. `UBE_AllRace.esp` was already grouped
  "Visuals - Character Visuals" but is deliberately hoisted to ~line 538 so it precedes the armour
  UBE patches; retagging it was the only zero-move way to make the 524-685 armour block contiguous.
  The label is a compromise — if it is ever moved back down, retag it.
- Two NEW groups were created: `Authoria - Late Custom Patches` (the 12 ungrouped
  `Authoria - *` patches plus the Einar/Vergi Requiem patch that was orphaned in
  "Authoria - Custom Patches") and `RFTI` (`Requiem for the Indifferent.esp` alone, sitting between
  the late patches and the pre-existing `After RFTI` group).
- `AMONENB.esp` → `Authoria - Outputs`. It is the genuine last plugin and has been since phase1
  (confirmed across every `loadorder.txt.bak_*`), so the "nothing below the Authoria - Outputs
  block" rule in AGENTS.md (see [[authoria-hotfix-delta-backup]]) still technically conflicts;
  grouping it into Outputs makes it the block's last member rather than a stray below it.

**Why:** the load order can be byte-correct and still look broken in MO2, and the user judges the
result by what the GUI shows.
**How to apply:** whenever inserting plugins into this instance, update all FOUR profile files —
`modlist.txt`, `plugins.txt`, `loadorder.txt`, `plugingroups.txt`.

**2026-09-03 - MO2 enforces masters-first, and that creates wedges.** MO2 (2.5.2) will not keep a non-master
plugin (no ESM flag, .esp extension) inside the master block: on the next launch it slides it down to the head
of the normal-plugin block. The plugin keeps whatever group tag it was given, so a plugin anchored next to a
master (done with Imperial Mail on 08-28 and the two Blackreach plugins on 09-03, both next to
`Natural Waterfalls - Blackreach.esp`) turns into a "Master Files - Visuals" wedge inside "Essential - BugFixes"
and splits both headers. Rule: pick a non-master anchor for a non-master plugin, always. Never anchor a new
insert on a plugin that is itself wedged.

Header-split diagnosis that replicates MO2's pane exactly: walk loadorder.txt (ALL plugins, inactive ones too,
they are shown), map each to plugingroups.txt, count runs per group; a group with more than one run is a
duplicated header. The 09-03 tidy: 5 plugin moves (winner-checked) + 53 relabels across the six profiles; all
six now 0 duplicated headers / 0 ungrouped. Backups `*.bak-groups-20260903`. Doc:
`MODS-ADDED-20260903-BLACKREACH-HEARTH-PADBORN.md`. See [[batch-add-update-20260903]].
