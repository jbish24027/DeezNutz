---
name: bodyslide-variant-sets-share-output-paths
description: "3BA/SMP/CBBE sliderSet variants often write the SAME output mesh; group by output path, not by name"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: c9eb9fab-2e2b-4e07-8e13-1980300e47d1
  modified: 2026-08-18T23:08:46.128Z
---

A mod's sliderSets are not all additive. In Ninirim Collection 6.0 the **545** sliderSets resolve to
only **525 distinct output paths**: 10 `- CBBE 3BA` / `- 3BA UNIBOOB` sets and 10 `[SMP]` sets each
write the *same* mesh file as their plain `- CBBE` twin. They are alternatives.

**Why:** batch-building a "complete" group built from names silently has one variant overwrite the
other, non-deterministically, and the losing build is invisible until you see the wrong body in game.
It is also why an author's own group looks incomplete (Ninirim's covers 535/545) — the orphans are
opt-in replacements, not omissions.

**How to apply:** when auditing or authoring a BodySlide group, parse each `.osp` for
`OutputPath` + `OutputFile` and key on that, not the sliderSet name. Emit **one member per output
path**, choosing by preference: author's 3BA-specific mesh > `[SMP]` variant > plain CBBE (this
install runs FSMP — see [[smp-audit-buried-static]]). Assert zero duplicate output paths in the
finished group. Watch the bracket-glob trap on `[SunJeong]` paths — Python `glob` and PowerShell both
read `[...]` as a character class, so use `os.listdir`; see [[powershell-brackets-glob-trap]].
